import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { hyperframesRequire, chromePath, KIT } from './env.mjs';
import { css } from './templates.mjs';

const puppeteer = hyperframesRequire('puppeteer-core');
const sharp = hyperframesRequire('sharp');
const font = f => `data:font/woff2;base64,${fs.readFileSync(path.join(KIT, 'fonts', f)).toString('base64')}`;
const DEVA = 'U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF';
const faces = `
@font-face{font-family:'KV Khand';font-weight:700;src:url(${font('Khand-Bold-devanagari.woff2')});unicode-range:${DEVA}}
@font-face{font-family:'KV Khand';font-weight:700;src:url(${font('Khand-Bold-latin.woff2')});unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:'KV Noto';font-weight:100 900;src:url(${font('NotoSansDevanagari-var-devanagari.woff2')});unicode-range:${DEVA}}
@font-face{font-family:'KV Noto';font-weight:100 900;src:url(${font('NotoSansDevanagari-var-latin.woff2')});unicode-range:U+0000-00FF,U+2000-206F}`;

export const dataUrl = f => `data:image/${path.extname(f) === '.png' ? 'png' : 'jpeg'};base64,${fs.readFileSync(f).toString('base64')}`;

async function openPage(browser, w, h) {
  const page = await browser.newPage();
  await page.setViewport({ width: w, height: h });
  await page.setContent(`<style>${faces}${css}</style><div id="stage" style="width:${w}px;height:${h}px"></div>`);
  await page.evaluate(() => Promise.all(['700 20px "KV Khand"', '700 20px "KV Noto"', '800 20px "KV Noto"'].flatMap(f => [document.fonts.load(f, 'क'), document.fonts.load(f, 'K')])));
  return page;
}
const paint = (page, html) => page.evaluate(async h => {
  document.getElementById('stage').innerHTML = h;
  await Promise.all([...document.querySelectorAll('#stage *')].map(e => getComputedStyle(e).backgroundImage).filter(b => b.startsWith('url(')).map(b => { const i = new Image(); i.src = b.slice(5, -2); return i.decode(); }));
}, html);

// Chrome writes fully opaque frames as RGB. A format change mid-stream makes ffmpeg restart
// its filters and lose the end of the video, so every transparent-mode frame is forced to RGBA.
async function shot(page, options) {
  const png = Buffer.from(await page.screenshot({ optimizeForSpeed: true, ...options }));
  return options.omitBackground && png[25] !== 6 ? sharp(png).ensureAlpha().png({ compressionLevel: 1 }).toBuffer() : png;
}

async function still(page, job) {
  await paint(page, job.html);
  fs.mkdirSync(path.dirname(job.out), { recursive: true });
  const jpg = job.out.endsWith('.jpg');
  await page.screenshot({ path: job.out, omitBackground: !jpg, ...(jpg ? { type: 'jpeg', quality: 92 } : {}) });
}

async function clip(page, job, fps) {
  fs.mkdirSync(path.dirname(job.out), { recursive: true });
  const { w, h } = job, r = job.region || { x: 0, y: 0, width: w, height: h };
  const alpha = job.out.endsWith('.mov');
  const codec = alpha
    ? ['-vf', `pad=${w}:${h}:${r.x}:${r.y}:color=black@0,format=yuva444p10le`, '-c:v', 'prores_ks', '-profile:v', '4444', '-alpha_bits', '8', '-vendor', 'apl0', '-qscale:v', '18']
    : ['-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium'];
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'png', '-i', '-', ...codec, '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', job.out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = once(ff, 'close');
  const n = Math.round(job.duration * fps);
  let last, png;
  for (let i = 0; i < n; i++) {
    const html = job.frame(i / fps, job.duration);
    if (html !== last) { // holds repeat the same frame, so reuse it
      await paint(page, html);
      png = await shot(page, { omitBackground: alpha, clip: r });
      last = html;
    }
    if (!ff.stdin.write(png)) await once(ff.stdin, 'drain');
  }
  ff.stdin.end();
  const [code] = await done;
  if (code !== 0) throw new Error(`ffmpeg failed for ${job.out}`);
}

// Runs jobs across a few separate browsers; biggest clips first.
export async function run(jobs, { fps = 24, workers = 8 } = {}) {
  const queue = [...jobs].sort((a, b) => (b.duration || 0) - (a.duration || 0));
  await Promise.all(Array.from({ length: Math.min(workers, queue.length) }, async () => {
    const browser = await puppeteer.launch({ executablePath: chromePath, headless: true });
    try {
      for (let job; (job = queue.shift());) {
        const page = await openPage(browser, job.w, job.h);
        await (job.frame ? clip(page, job, fps) : still(page, job));
        await page.close();
      }
    } finally { await browser.close(); }
  }));
}

// Draws frame(t) over a video. Identical frames are drawn once, then streamed to ffmpeg in order.
export async function composite({ video, out, frame, from, to, len, hasAudio, w, h, fps, workers = 6 }) {
  const n = Math.round((to - from) * fps), html = Array.from({ length: n }, (_, i) => frame(from + i / fps));
  const uniq = [...new Set(html)], png = new Map(), queue = [...uniq];
  await Promise.all(Array.from({ length: Math.min(workers, uniq.length) }, async () => {
    const browser = await puppeteer.launch({ executablePath: chromePath, headless: true });
    try {
      const page = await openPage(browser, w, h);
      for (let x; (x = queue.shift()) !== undefined;) { await paint(page, x); png.set(x, await shot(page, { omitBackground: true })); }
    } finally { await browser.close(); }
  }));
  fs.mkdirSync(path.dirname(out), { recursive: true });
  const dur = n / fps;
  const graph = [`[0:v]fps=${fps},scale=${w}:${h}:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration=${Math.max(0, to - len) + 1},trim=start=${from}:duration=${dur},setpts=PTS-STARTPTS[b]`,
    '[b][1:v]overlay=format=auto,format=yuv420p[v]'];
  if (hasAudio) graph.push(`[0:a]atrim=end=${len},afade=t=out:st=${Math.max(0, len - 0.25)}:d=0.25,apad,atrim=start=${from}:duration=${dur},asetpts=PTS-STARTPTS[a]`);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-i', video, '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'png', '-i', '-', '-filter_complex', graph.join(';'),
    '-map', '[v]', ...(hasAudio ? ['-map', '[a]', '-c:a', 'aac', '-b:a', '192k'] : []), '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-t', String(dur), out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = once(ff, 'close');
  for (const x of html) if (!ff.stdin.write(png.get(x))) await once(ff.stdin, 'drain');
  ff.stdin.end();
  if ((await done)[0] !== 0) throw new Error('ffmpeg failed');
}

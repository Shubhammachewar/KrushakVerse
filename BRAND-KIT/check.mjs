// Fails if a brand rule is broken: contrast, missing glyphs, text overflow into platform buttons,
// wrong clip length, or a wipe that does not cover the frame.   node BRAND-KIT/check.mjs
import fs from 'node:fs';
import path from 'node:path';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import { brand, KIT } from './source/env.mjs';
import { outline } from './source/logo.mjs';
import { contrast, inkOn } from './source/templates.mjs';

const sh = promisify(execFile), fails = [], ok = [];
const test = (label, pass, detail = '') => (pass ? ok : fails).push(`${label}${detail ? ` (${detail})` : ''}`);
const C = Object.fromEntries(Object.entries(brand.colors).map(([k, v]) => [k, v.hex]));

for (const [n, c] of [...Object.entries(brand.characters), ...Object.entries(brand.pillars)]) {
  const r = contrast(inkOn(c.color), c.color); test(`contrast ${n}`, r >= 4.5, `${r.toFixed(1)}:1`);
}
for (const [a, b] of [['chuna', 'khaprail'], ['chuna', 'bargad'], ['bargad', 'chuna'], ['sagwan', 'chuna'], ['dhoop', 'bargad']]) {
  const r = contrast(C[a], C[b]); test(`contrast ${a} on ${b}`, r >= 4.5, `${r.toFixed(1)}:1`);
}
for (const n of Object.values(brand.names)) for (const s of [n.hi, n.main, n.sign].filter(Boolean)) { try { outline(s); test(`glyphs ${s}`, true); } catch (e) { test(`glyphs ${s}`, false, e.message); } }
for (const c of Object.values(brand.characters)) {
  const right = 72 + Math.max(outline(c.hi).width * 0.124 + 72, 300) + 26;
  test(`name fits ${c.hi}`, right <= brand.video.safe.right, `right edge ${Math.round(right)}px`);
}

const dir = path.join(KIT, 'video'), want = f => (f.startsWith('badge') ? 3 : f.startsWith('name') ? 2.6 : f.startsWith('wipe') ? 0.75 : f.startsWith('note') ? 4 : f.startsWith('endcard') ? 3.5 : 9);
await Promise.all(fs.readdirSync(dir).map(async f => {
  const { stdout } = await sh('ffprobe', ['-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height,pix_fmt,nb_frames', '-of', 'json', path.join(dir, f)]);
  const s = JSON.parse(stdout).streams[0], n = Math.round(want(f) * brand.video.fps);
  test(`video ${f}`, s.width === 1080 && s.height === 1920 && Number(s.nb_frames) === n && (f.endsWith('.mp4') || s.pix_fmt.startsWith('yuva')), `${s.width}x${s.height} ${s.pix_fmt} ${s.nb_frames}/${n} frames`);
}));
const { stdout: raw } = await sh('ffmpeg', ['-v', 'error', '-ss', '0.292', '-i', path.join(dir, 'wipe-gamcha.mov'), '-frames:v', '4', '-vf', 'alphaextract,scale=270:480:flags=area,format=gray', '-f', 'rawvideo', '-'], { encoding: 'buffer', maxBuffer: 1e8 });
test('wipe covers the whole frame at the cut', raw.length === 270 * 480 * 4 && raw.every(v => v >= 254), `lowest alpha ${raw.reduce((a, b) => Math.min(a, b), 255)}`);

if (process.argv.includes('-v')) ok.forEach(l => console.log('  ok  ', l));
fails.forEach(l => console.log('  FAIL', l));
console.log(`${ok.length} passed, ${fails.length} failed`);
process.exit(fails.length ? 1 : 0);

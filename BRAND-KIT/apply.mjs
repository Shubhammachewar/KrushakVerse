// Brands one finished edit: badge, character names, subtitles, gamcha wipe and end card, in one pass.
//   node BRAND-KIT/apply.mjs KV-D001-M --video <clean-edit.mp4>
// Options: --out <file>  --pillar comedy|education|problem|story|innovation  --name <key>  --srt <file>
//          --no-names  --no-badge  --no-endcard  --only <from>-<to> (seconds, for a quick test)
// The input must have NO burned-in subtitles. The input file is never changed.
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { brand, ROOT } from './source/env.mjs';
import * as T from './source/templates.mjs';
import { composite } from './source/render.mjs';

const argv = process.argv.slice(2), id = argv.shift();
if (!/^KV-D\d{3}-[ME]$/.test(id || '')) throw new Error('First argument must be an episode ID such as KV-D001-M');
const opt = k => { const i = argv.indexOf(`--${k}`); return i < 0 ? undefined : argv[i + 1]; };
const off = k => argv.includes(`--no-${k}`);
const video = opt('video');
if (!video || !fs.existsSync(video)) throw new Error(`--video file not found: ${video}`);
const out = opt('out') || path.join(ROOT, 'PRODUCTION/EDITED-VIDEOS', `${id}-branded.mp4`);
if (path.resolve(out) === path.resolve(video)) throw new Error('--out must be different from --video');

const key = opt('name') || brand.activeName, name = brand.names[key];
if (!name) throw new Error(`Unknown name "${key}"`);
const slot = id.at(-1);

const sec = s => { const [h, m, x] = s.replace(',', '.').split(':').map(Number); return h * 3600 + m * 60 + x; };
const srt = opt('srt') || path.join(ROOT, 'PRODUCTION/VOICEOVERS', id, `${id}.srt`);
const cues = fs.readFileSync(srt, 'utf8').replace(/\r/g, '').trim().split(/\n\n+/).map(b => {
  const [, time, ...text] = b.split('\n'), [a, z] = time.split(' --> ');
  return { start: sec(a), end: sec(z), text: text.join(' ') };
});

const scriptFile = ['APPROVED', 'DRAFT', 'PUBLISHED'].map(d => path.join(ROOT, 'SCRIPTS', d, `${id}.md`)).find(fs.existsSync);
const pillarLine = scriptFile ? (fs.readFileSync(scriptFile, 'utf8').match(/^DAY \/ CONTENT PILLAR:(.*)$/m)?.[1] || '') : '';
const guess = [[/innovation/i, 'innovation'], [/comedy|entertainment/i, 'comedy'], [/problem/i, 'problem'], [/education/i, 'education'], [/character|stor/i, 'story']].find(([r]) => r.test(pillarLine))?.[1];
const pillar = opt('pillar') || guess;
if (!brand.pillars[pillar]) throw new Error(`Could not read the content pillar for ${id}. Pass --pillar.`);

// First line each character speaks → when their name appears.
const norm = s => s.replace(/[^\u0900-\u097F]/g, '');
const lines = fs.readdirSync(path.join(ROOT, 'PROMPTS/VOICE')).filter(f => /^week-\d+-lines\.json$/.test(f))
  .flatMap(f => JSON.parse(fs.readFileSync(path.join(ROOT, 'PROMPTS/VOICE', f), 'utf8'))).find(e => e.episode_id === id)?.dialogue || [];
const names = [], seen = new Set();
let from = 0;
for (const l of lines) {
  const i = cues.findIndex((c, n) => n >= from && norm(l.text).startsWith(norm(c.text)));
  if (i < 0) { console.warn(`! No subtitle matches ${l.character_id}: "${l.text.slice(0, 40)}…"`); continue; }
  from = i + 1;
  if (!seen.has(l.character_id)) { seen.add(l.character_id); names.push({ id: l.character_id, start: cues[i].start + 0.1 }); }
}
names.forEach((n, i) => { n.d = Math.min(2.6, (names[i + 1]?.start ?? Infinity) - n.start - 0.05); });

const probe = JSON.parse(execFileSync('ffprobe', ['-v', 'error', '-show_streams', '-show_format', '-of', 'json', video], { encoding: 'utf8' }));
const hasAudio = probe.streams.some(s => s.codec_type === 'audio');
const len = Number(probe.streams.find(s => s.codec_type === 'video').duration || probe.format.duration);
if (cues.at(-1).end > len + 0.05) console.warn(`! Subtitles run to ${cues.at(-1).end}s but the video is ${len.toFixed(2)}s`);

const END = 3.5, WIPE = 0.75, cut = WIPE / 2;
const end = !off('endcard'), total = len + (end ? END : 0);
const frame = t => {
  let h = '';
  if (end && t >= len) h += T.endCard({ name, slot }, t - len);
  else {
    if (!off('badge') && t < 3) h += T.titleBadge({ name, pillar }, t, 3);
    if (!off('names')) for (const n of names) if (t >= n.start && t < n.start + n.d && n.d > 0.9) h += T.lowerThird(n, t - n.start, n.d);
    const c = cues.find(q => t >= q.start && t < q.end);
    if (c) h += T.subtitle(c);
  }
  if (end && t >= len - cut && t < len + cut) h += T.gamchaWipe({}, t - (len - cut), WIPE);
  return h;
};
const [a, z] = (opt('only') || `0-${total}`).split('-').map(Number);
const t0 = Date.now();
await composite({ video, out, frame, from: a, to: Math.min(z, total), len, hasAudio, w: brand.video.width, h: brand.video.height, fps: brand.video.fps });
console.log(`${id} · ${brand.pillars[pillar].hi} · names: ${names.map(n => `${brand.characters[n.id].hi} ${n.start.toFixed(1)}s`).join(', ')}`);
console.log(`Saved ${out} (${(Math.min(z, total) - a).toFixed(1)}s, built in ${((Date.now() - t0) / 1000).toFixed(0)}s)`);

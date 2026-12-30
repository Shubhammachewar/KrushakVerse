// Rebuilds the whole kit from brand.json.
//   node BRAND-KIT/build.mjs                     everything, for the active name
//   node BRAND-KIT/build.mjs logo social         only those parts (logo | social | video | previews)
//   node BRAND-KIT/build.mjs --name khetipur     use another name from brand.json
//   node BRAND-KIT/build.mjs --file wipe         only files whose name contains this text
import fs from 'node:fs';
import path from 'node:path';
import { brand, KIT, ROOT } from './source/env.mjs';
import { lockup, emblem } from './source/logo.mjs';
import * as T from './source/templates.mjs';
import { brandSheet, nameSheet } from './source/sheets.mjs';
import { run, dataUrl } from './source/render.mjs';

const args = process.argv.slice(2), ni = args.indexOf('--name');
const key = ni >= 0 ? args.splice(ni, 2)[1] : brand.activeName;
const fi = args.indexOf('--file'), only = fi >= 0 ? args.splice(fi, 2)[1] : '';
const name = brand.names[key];
if (!name) throw new Error(`Unknown name "${key}". Known: ${Object.keys(brand.names).join(', ')}`);
const PARTS = ['logo', 'social', 'previews', 'video'], bad = args.filter(a => !PARTS.includes(a));
if (bad.length) throw new Error(`Unknown part: ${bad.join(', ')}`);
const want = p => !args.length || args.includes(p);
const out = (...p) => path.join(KIT, ...p), V = { w: brand.video.width, h: brand.video.height };
const jobs = [];

if (want('logo')) {
  fs.mkdirSync(out('logo'), { recursive: true });
  const { box } = lockup(name, 'dark', { bare: true });
  for (const theme of ['dark', 'light', 'mono-white', 'mono-black']) {
    const svg = lockup(name, theme), base = `${key}-${{ dark: 'on-dark', light: 'on-light' }[theme] || theme}`;
    fs.writeFileSync(out('logo', `${base}.svg`), svg);
    const w = 1600, h = Math.round((w * box.h) / box.w);
    jobs.push({ w, h, out: out('logo', `${base}.png`), html: svg.replace(/width="\d+" height="\d+" role/, `width="${w}" height="${h}" role`) });
  }
  fs.writeFileSync(out('logo', 'emblem.svg'), emblem());
  jobs.push({ w: 1000, h: 1000, out: out('logo', 'emblem.png'), html: emblem() });
}
if (want('social')) {
  const aerial = dataUrl(path.join(ROOT, 'ENVIRONMENT-LIBRARY/AERIAL-OVERVIEW/master-aerial.jpg'));
  jobs.push({ w: 1080, h: 1080, out: out('social', 'avatar-1080.jpg'), html: emblem({ round: false, size: 1080 }) },
    { w: 150, h: 150, out: out('social', 'youtube-watermark-150.png'), html: emblem({ size: 150 }) },
    { w: 2560, h: 1440, out: out('social', 'youtube-banner-2560x1440.jpg'), html: T.banner({ name, photo: aerial, w: 2560, h: 1440, logoW: name.sign ? 372 : 620 }) },
    { w: 1640, h: 720, out: out('social', 'facebook-cover-1640x720.jpg'), html: T.banner({ name, photo: aerial, w: 1640, h: 720, logoW: name.sign ? 470 : 560 }) },
    { w: 4200, h: 700, out: out('social', 'linkedin-cover-4200x700.jpg'), html: T.linkedinCover({ name, photo: aerial, w: 4200, h: 700 }) });
}
if (want('social')) {
  const board = f => dataUrl(path.join(ROOT, 'PRODUCTION/STORYBOARDS', f));
  for (const [file, d] of Object.entries({
    'village-stories': { title: ['गांव की', 'कहानियां'], sub: 'Village Stories', pillar: 'story', photo: board('KV-D007-E/s3a-keyframe.jpg'), focusY: 0.55 },
    'crop-education': { title: ['खेती की', 'पाठशाला'], sub: 'Crop Education', pillar: 'education', photo: board('KV-D001-E/s4a-keyframe.jpg'), focusY: 0.4 },
    'village-comedy': { title: ['चाय की', 'टपरी'], sub: 'Village Comedy', pillar: 'comedy', photo: board('KV-D005-M/s2a-keyframe.jpg'), focusY: 0.85 },
  })) jobs.push({ w: 1920, h: 1080, out: out('social', `youtube-playlist-${file}-1920x1080.jpg`), html: T.playlistCover({ name, ...d }) });
}
if (want('previews')) {
  jobs.push({ w: 1920, h: 1500, out: out('previews', 'brand-sheet.png'), html: brandSheet(name) },
    { w: 1920, h: 900, out: out('previews', 'name-comparison.png'), html: nameSheet() });
  const frame = f => dataUrl(path.join(ROOT, 'PRODUCTION/STORYBOARDS/KV-D001-M', f));
  jobs.push({ ...V, out: out('previews', 'cover-KV-D001-M.jpg'), html: T.cover({ name, photo: frame('s2a-keyframe.jpg'), hook: ['स्वागत है', 'गांव में!'], pillar: 'story' }) },
    { ...V, out: out('previews', 'cover-KV-D001-E.jpg'), html: T.cover({ name, photo: frame('s4a-keyframe.jpg'), hook: ['रोज़ दस मिनट', 'खेत में!'], pillar: 'education' }) });
}
if (want('video')) {
  const mov = (n, duration, fn, data, region) => jobs.push({ ...V, duration, region, out: out('video', n), frame: (t, d) => fn(data, t, d) });
  const top = { x: 0, y: 220, width: 1080, height: 300 };
  for (const [p] of Object.entries(brand.pillars)) mov(`badge-${p}.mov`, 3, T.titleBadge, { name, pillar: p }, top);
  for (const id of Object.keys(brand.characters)) mov(`name-${id}.mov`, 2.6, T.lowerThird, { id }, { x: 0, y: 1000, width: 1080, height: 360 });
  mov('wipe-gamcha.mov', 0.75, T.gamchaWipe, {});
  mov('note-kvk.mov', 4, T.safetyNote, {}, top);
  mov('checklist-KV-D001-E.mov', 9, T.checklist, { title: 'रोज़ देखो चार चीज़ें', points: [
    { at: 0.5, text: 'मेड़ मज़बूत है?' }, { at: 2.2, text: 'पानी बराबर है?' }, { at: 4.2, text: 'पत्ती का रंग कैसा है?' }, { at: 6.2, text: 'खरपतवार या कीड़ा?' }] }, { x: 0, y: 280, width: 1080, height: 680 });
  for (const slot of ['M', 'E']) jobs.push({ ...V, duration: 3.5, out: out('video', `endcard-${slot === 'M' ? 'morning' : 'evening'}.mp4`), frame: t => T.endCard({ name, slot }, t) });
}
const t0 = Date.now();
const todo = jobs.filter(j => path.basename(j.out).includes(only));
await run(todo, { fps: brand.video.fps });
console.log(`${todo.length} files built for "${name.en}" in ${((Date.now() - t0) / 1000).toFixed(0)}s`);

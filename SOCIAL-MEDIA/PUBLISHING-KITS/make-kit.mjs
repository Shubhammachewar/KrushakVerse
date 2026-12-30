// Makes the publishing kit: cover, ready-to-paste text, subtitles and a posting checklist.
//   node SOCIAL-MEDIA/PUBLISHING-KITS/make-kit.mjs KV-D001-M     (one or more episodes)
//   node SOCIAL-MEDIA/PUBLISHING-KITS/make-kit.mjs all           (every episode in episodes.json)
// Captions come from the episode's script. The cover, first comment, WhatsApp text and poll come from episodes.json.
// The kit and the video are also copied to the episode's folder in OUTPUT/.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { brand, ROOT } from '../../BRAND-KIT/source/env.mjs';
import * as T from '../../BRAND-KIT/source/templates.mjs';
import { run, dataUrl } from '../../BRAND-KIT/source/render.mjs';

// Day 1. It must be a Monday: the Day 6 and Day 7 videos say that Day 7 is a Sunday. If it moves, run "all" again.
const START = '2026-12-28';
if (new Date(START).getUTCDay() !== 1) throw new Error(`START is ${START}, which is not a Monday`);
const PLAYLISTS = { story: 'Welcome to Krushak Village — Village Stories', education: 'खेती की पाठशाला — Crop Education', comedy: 'चाय की टपरी — Village Comedy', problem: 'खेती की पाठशाला — Crop Education' };
const FOLLOW = 'गांव की नई कहानियों के लिए कृषक विलेज को फ़ॉलो करें 🌾', SUBSCRIBE = 'गांव की नई कहानियों के लिए कृषक विलेज को सब्सक्राइब करें 🌾';

const here = path.dirname(fileURLToPath(import.meta.url));
const episodes = JSON.parse(fs.readFileSync(path.join(here, 'episodes.json'), 'utf8')), covers = [], kits = [];

function makeKit(id) {
const ep = episodes[id];
if (!ep) throw new Error(`Add ${id} to episodes.json first`);
const folder = ['PUBLISHED', 'APPROVED', 'DRAFT'].find(d => fs.existsSync(path.join(ROOT, 'SCRIPTS', d, `${id}.md`)));
const script = fs.readFileSync(path.join(ROOT, 'SCRIPTS', folder, `${id}.md`), 'utf8').replace(/\r/g, '');
const part = h => { // text under a heading, without the markdown stars that apps would show as they are
  const m = script.match(new RegExp(`^${h}:\\n([\\s\\S]*?)(?=\\n\\n[A-Z][A-Z /&-]+:|$(?![\\s\\S]))`, 'm'));
  if (!m) throw new Error(`${id}: no "${h}" in the script`);
  return m[1].replace(/\*+/g, '').trim();
};
const tags = part('HASHTAGS'), title = part('YOUTUBE SHORTS TITLE'), t = script.match(/^TITLE: (.*)$/m)[1];
const text = {
  'instagram.txt': `${part('INSTAGRAM CAPTION')}\n\n${FOLLOW}\n\n${tags}`,
  'facebook.txt': `${part('FACEBOOK CAPTION')}\n\n${FOLLOW}\n\n${tags.split(' ').slice(0, 4).join(' ')}`,
  'youtube-title.txt': title,
  'youtube-description.txt': `${part('YOUTUBE DESCRIPTION')}\n\n${SUBSCRIBE}\n\n${tags}`,
  'first-comment.txt': ep.pinned,
  'whatsapp.txt': ep.whatsapp,
  'alt-text.txt': ep.alt,
  'story-poll.txt': [ep.poll.question, ...ep.poll.options].join('\n'),
};
const bad = Object.keys(text).filter(f => !text[f]).map(f => `No text for ${f} in episodes.json`);
if ([...title].length > 70) bad.push(`YouTube title is ${[...title].length} characters; the limit is 70`);
const n = tags.split(/\s+/).length; if (n < 4 || n > 8) bad.push(`${n} hashtags; use 4 to 8`);
if (!fs.existsSync(path.join(ROOT, ep.video))) bad.push(`Video not found: ${ep.video}`);
if (/NEEDS FACT-CHECK/.test(script)) bad.push('The script still has a claim marked NEEDS FACT-CHECK');
if (bad.length) throw new Error(`${id}: ${bad.join('; ')}`);

const [, dd, slot] = id.match(/D(\d+)-([ME])/), day = Number(dd), date = new Date(Date.parse(START) + (day - 1) * 864e5);
const posting = date.toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
const out = path.join(here, id);
fs.mkdirSync(out, { recursive: true });
for (const [f, s] of Object.entries(text)) fs.writeFileSync(path.join(out, f), s + '\n', 'utf8');
fs.copyFileSync(path.join(ROOT, 'PRODUCTION/VOICEOVERS', id, `${id}.srt`), path.join(out, 'subtitles.srt'));
covers.push({ w: 1080, h: 1920, out: path.join(out, 'cover.jpg'), html: T.cover({ name: brand.names[brand.activeName], photo: dataUrl(path.join(ROOT, ep.cover.photo)), hook: ep.cover.hook, pillar: ep.pillar, focus: ep.cover.focus, zoom: ep.cover.zoom, day: [`दिन ${day}`, slot === 'M' ? 'सुबह' : 'शाम'] }) });

const week = `KV-LI-W${String(Math.ceil(day / 7)).padStart(2, '0')}`; // LinkedIn has its own kit, one per week
const block = f => '```text\n' + text[f] + '\n```';
const ids = Object.keys(episodes).sort((a, b) => a.slice(0, 7).localeCompare(b.slice(0, 7)) || (a.endsWith('M') ? -1 : 1)), prev = ids[ids.indexOf(id) - 1];
const readme = (dir, video) => { // links differ between the kit folder and the OUTPUT folder
const up = p => path.relative(dir, path.join(ROOT, p)).replace(/\\/g, '/');
const linkedin = fs.existsSync(path.join(here, week)) ? `the [LinkedIn kit for this week](${up(`SOCIAL-MEDIA/PUBLISHING-KITS/${week}/README.md`)})` : 'the LinkedIn posts for this week';
return `# Publishing Kit — \`${id}\`

**${t}**

| | |
|---|---|
| Video | [${path.basename(ep.video)}](${video || up(ep.video)}) |
| Cover | [cover.jpg](cover.jpg) |
| Script | [${folder}/${id}.md](${up(`SCRIPTS/${folder}/${id}.md`)}) (\`${folder}\`) |
| Planned date | ${posting}, if Day 1 goes out on its planned Monday |
| Best time to test | ${ep.time} |
${ep.warning ? `\n> **Before posting:** ${ep.warning}\n` : ''}
## Every platform

- [ ] Watch the video once with sound.
- [ ] Say **yes** when asked if the video is AI-made. Leave Google's "Veo" mark as it is.
- [ ] Don't add music from the app. The video already has its own.
- [ ] If Day 1 moves, move it to another Monday. The Day 6 and Day 7 videos say that Day 7 is a Sunday.

## Instagram Reel

- [ ] Turn off "Share to Facebook" for this Reel. Facebook gets its own upload and its own caption.
- [ ] Upload \`cover.jpg\` as the cover, and check how it looks cropped in the profile grid.

${block('instagram.txt')}

Alt text (Advanced settings → Accessibility):

${block('alt-text.txt')}

## Facebook Reel

- [ ] Upload the video here separately and paste the Facebook caption below, not the Instagram one.
- [ ] Upload \`cover.jpg\` as the cover.

${block('facebook.txt')}

## YouTube Short

Title:

${block('youtube-title.txt')}

Description:

${block('youtube-description.txt')}

- **Playlist:** ${PLAYLISTS[ep.pillar]}
- **Cover:** use \`cover.jpg\` if the app lets you upload one. If it only lets you pick a frame, pick a clear face from the video.
- **Related video:** ${prev ? `link \`${prev}\`, if YouTube shows this option` : 'none, this is the first episode'}.
- **Made for kids:** No. The series is for farmers and families, not mainly for children.
- **Subtitles (optional):** upload [subtitles.srt](subtitles.srt) as Hindi.

## WhatsApp

Send the video with this text, or paste the video's link under it:

${block('whatsapp.txt')}

## LinkedIn

Don't post this video there. Use ${linkedin} instead.

## After posting

First comment, then pin it:

${block('first-comment.txt')}

Instagram Story poll: **${ep.poll.question}** — ${ep.poll.options.join(' / ')}

- [ ] Reply to comments in Hindi.
- [ ] Add the date and links to the [publishing log](${up('SOCIAL-MEDIA/publishing-log.md')}), one row for each platform.
- [ ] Fill in views and average watch time there after 24 hours and after 7 days.
- [ ] Move the script to \`SCRIPTS/PUBLISHED/\`.
`; };
fs.writeFileSync(path.join(out, 'README.md'), readme(out), 'utf8');
kits.push({ id, ep, out, dd, slot, readme, files: [...Object.keys(text), 'subtitles.srt', 'cover.jpg'], note: `title ${[...title].length} characters · ${n} hashtags` });
}

// Every file sits directly in the episode's OUTPUT folder, with no subfolders.
function copyToOutput({ id, ep, out, dd, slot, readme, files, note }) {
  const root = path.join(ROOT, 'OUTPUT'), name = fs.readdirSync(root).find(d => d.startsWith(`DAY-${dd.slice(-2)}-${slot}-`));
  if (!name) return console.log(`${id} kit saved · ${note} · no OUTPUT folder yet, so nothing was copied there`);
  const dir = path.join(root, name), video = path.basename(ep.video), from = path.join(ROOT, ep.video), to = path.join(dir, video);
  for (const f of files) fs.copyFileSync(path.join(out, f), path.join(dir, f));
  if (!fs.existsSync(to) || fs.statSync(to).size !== fs.statSync(from).size || fs.statSync(to).mtimeMs < fs.statSync(from).mtimeMs) fs.copyFileSync(from, to);
  fs.writeFileSync(path.join(dir, 'README.md'), readme(dir, video), 'utf8');
  const old = fs.readdirSync(dir).filter(f => f.endsWith('.mp4') && f !== video);
  console.log(`${id} kit saved and copied to OUTPUT/${name} · ${note}${old.length ? ` · older video still there: ${old.join(', ')}` : ''}`);
}

const asked = process.argv.slice(2), failed = [];
if (!asked.length) throw new Error('Name an episode, such as KV-D001-M, or use "all"');
for (const id of asked[0] === 'all' ? Object.keys(episodes) : asked) {
  try { makeKit(id); } catch (e) { failed.push(e.message); }
}
await run(covers, { workers: 4 });
kits.forEach(copyToOutput);
if (failed.length) { console.error(`Not made:\n${failed.join('\n')}`); process.exitCode = 1; }

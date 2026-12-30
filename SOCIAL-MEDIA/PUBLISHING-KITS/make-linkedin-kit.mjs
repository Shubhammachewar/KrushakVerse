// Makes the LinkedIn publishing kit for one week: ready-to-paste posts, pictures and a posting checklist.
//   node SOCIAL-MEDIA/PUBLISHING-KITS/make-linkedin-kit.mjs W01
// Posts and times come from SOCIAL-MEDIA/LINKEDIN/week-01-posts.md. Pictures come from linkedin.json.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { brand, ROOT } from '../../BRAND-KIT/source/env.mjs';
import { outline, emblem } from '../../BRAND-KIT/source/logo.mjs';
import { run, dataUrl } from '../../BRAND-KIT/source/render.mjs';

const here = path.dirname(fileURLToPath(import.meta.url)), week = process.argv[2];
if (!/^W\d\d$/.test(week || '')) throw new Error('Give the week, for example W01');
const src = `SOCIAL-MEDIA/LINKEDIN/week-${week.slice(1)}-posts.md`;
const md = fs.readFileSync(path.join(ROOT, src), 'utf8').replace(/\r/g, '');
const extras = JSON.parse(fs.readFileSync(path.join(here, 'linkedin.json'), 'utf8'));
const status = md.match(/\*\*Status:\*\* `([^`]+)`/)[1];

const bad = [];
const posts = md.split(/\n---\n/).slice(1).map(s => {
  const [, id, title] = s.match(/^## `([^`]+)` — (.*)$/m);
  const field = f => s.match(new RegExp(`^\\*\\*${f}:\\*\\* (.*?)\\s*$`, 'm'))?.[1];
  const time = field('Planned Time'), check = field('Check');
  // The post itself: everything after the "**Field:** value" lines, without the markdown marks LinkedIn would show.
  const text = s.slice(s.indexOf('\n', s.indexOf(title))).replace(/^\*\*[A-Z][A-Za-z ]+:\*\* .*\n/gm, '').replace(/[*`]+/g, '').trim();
  const [, day, date] = time?.match(/^(\w+), (\d+ \w+ \d+), \d+:\d\d [AP]M IST$/) || [];
  if (!day || new Date(`${date} UTC`).toLocaleDateString('en-GB', { weekday: 'long', timeZone: 'UTC' }) !== day) bad.push(`${id}: the planned time "${time}" is missing or has the wrong weekday`);
  if ([...text].length > 3000) bad.push(`${id}: ${[...text].length} characters; LinkedIn allows 3000`);
  if (extras[id] && !/AI-made/.test(text)) bad.push(`${id}: has a picture, so say that it is AI-made`);
  return { id, title, time, check: check?.replace('[NEEDS FACT-CHECK] ', ''), text, ...extras[id] };
});
if (bad.length) throw new Error(bad.join('; '));

const W = 1080, H = 1350; // 4:5, the tallest picture LinkedIn shows without cutting it
const picture = ({ photo, focus, hook }) => {
  const size = 150, lines = hook.map((l, i) => {
    const o = outline(l), k = Math.min(size, 930000 / o.width) / 1000;
    return `<svg style="display:block;overflow:visible;margin-top:${i ? 24 : 0}px" width="${o.width * k}" height="${size * 1.12}"><g transform="translate(0 ${size * 0.95}) scale(${k})"><g fill="#0B2A1C">${[8, 16, 24, 32].map(q => `<path transform="translate(${q} ${q})" d="${o.d}"/>`).join('')}</g><path d="${o.d}" fill="${i ? '#FFC814' : '#FBF3E2'}"/></g></svg>`;
  }).join('');
  return `<div style="inset:0;background:url('${dataUrl(path.join(ROOT, photo))}') ${focus}/cover"></div>
    <div style="inset:0;background:linear-gradient(180deg,#0b2a1c99 0,#0b2a1c00 22%,#0b2a1c00 50%,#0b2a1ce6 80%,#0b2a1c 100%)"></div>
    <div style="left:70px;bottom:80px">${lines}</div>
    <div style="left:64px;top:60px;display:flex;align-items:center;gap:20px"><div style="width:96px;height:96px">${emblem({ size: 96 })}</div>
      <div class="khand" style="font-size:66px;line-height:96px;padding-top:7px;text-shadow:0 3px 14px #0b2a1ccc">${brand.names[brand.activeName].hi}</div></div>`;
};

const kit = `KV-LI-${week}`, out = path.join(here, kit);
fs.mkdirSync(out, { recursive: true });
for (const p of posts) fs.writeFileSync(path.join(out, `${p.id}.txt`), p.text + '\n', 'utf8');
await run(posts.filter(p => p.photo).map(p => ({ w: W, h: H, out: path.join(out, `${p.id}.jpg`), html: picture(p) })));

fs.writeFileSync(path.join(out, 'README.md'), `# LinkedIn Publishing Kit — \`${kit}\`

${status === 'APPROVED' ? '**Status:** `APPROVED` by the project owner. Tick the steps below as you post.' : `> **Status:** \`${status}\`. Don't post these until the project owner approves them.`}

| When (India time) | Post | Picture |
|---|---|---|
${posts.map(p => `| **${p.time.replace(' IST', '')}** | [${p.title}](${p.id}.txt) | ${p.photo ? `[${p.id}.jpg](${p.id}.jpg)` : 'None'} |`).join('\n')}

These times are a first test, not a guarantee. Compare the results after 3–4 weeks.

## For each post

- [ ] Copy the text below and paste it into LinkedIn.
- [ ] Add the picture and its alt text, if the post has one.
- [ ] Use LinkedIn's clock button to set the day and time, or post it by hand then.
- [ ] Reply to comments the same day.
- [ ] Add the date and link to the [publishing log](../../publishing-log.md).

Don't post the daily comedy videos on LinkedIn.
${posts.map((p, i) => `
## Post ${i + 1}: ${p.time.replace(' IST', '')}

**${p.title}** (\`${p.id}\`)
${p.check ? `\n> **Check before posting:** ${p.check}\n` : ''}
\`\`\`text
${p.text}
\`\`\`
${p.photo ? `
Picture: [${p.id}.jpg](${p.id}.jpg). Alt text:

\`\`\`text
${p.alt}
\`\`\`
` : ''}`).join('')}`, 'utf8');
console.log(posts.map(p => `${p.id} · ${p.time} · ${[...p.text].length} characters · ${p.photo ? 'picture' : 'no picture'}${p.check ? ' · needs a check' : ''}`).join('\n'));

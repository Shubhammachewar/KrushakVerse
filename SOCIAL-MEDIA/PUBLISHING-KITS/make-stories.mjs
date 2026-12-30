// Renders Instagram/Facebook Story teaser cards (1080×1920) + 4 Highlight covers (1080×1080).
// Usage:
//   node SOCIAL-MEDIA/PUBLISHING-KITS/make-stories.mjs KV-D001-E KV-D002-M KV-D002-E
//   node SOCIAL-MEDIA/PUBLISHING-KITS/make-stories.mjs --highlights
import fs from 'node:fs';
import path from 'node:path';
import { brand, KIT, ROOT } from '../../BRAND-KIT/source/env.mjs';
import * as T from '../../BRAND-KIT/source/templates.mjs';
import { run, dataUrl } from '../../BRAND-KIT/source/render.mjs';

const args = process.argv.slice(2);
const wantHighlights = args.includes('--highlights') || args.length === 0;
const stickerZone = args.includes('--sticker-zone');
const ids = args.filter(a => !a.startsWith('--'));
const episodes = JSON.parse(fs.readFileSync(path.join(ROOT, 'SOCIAL-MEDIA/PUBLISHING-KITS/episodes.json'), 'utf8'));
const name = brand.names[brand.activeName];

function outputDirFor(id) {
  const m = id.match(/^KV-D(\d{3})-([ME])$/);
  if (!m) return null;
  const prefix = `DAY-${m[1].slice(-2)}-${m[2]}-`;
  const outRoot = path.join(ROOT, 'OUTPUT');
  const match = fs.readdirSync(outRoot).find(d => d.startsWith(prefix));
  return match ? path.join(outRoot, match) : null;
}

const STORY_OVERRIDES = {
  'KV-D003-E': { focus: '50% 0%' },
  'KV-D004-E': { focus: '50% 0%' },
  'KV-D006-M': { focus: '50% 0%' },
};

const jobs = [];
const copies = [];

for (const id of ids) {
  const ep = episodes[id];
  if (!ep) throw new Error(`Episode not found in episodes.json: ${id}`);
  const m = id.match(/^KV-D(\d{3})-([ME])$/);
  const dayNum = m ? Number(m[1]) : 1;
  const slot = m ? m[2] : 'M';
  const day = [`दिन ${dayNum}`, slot === 'M' ? 'सुबह' : 'शाम'];
  const slotLabel = slot === 'M' ? 'नया सुबह का एपिसोड • सुबह 8 बजे' : 'नया शाम का एपिसोड • शाम 6 बजे';
  const outPath = path.join(ROOT, 'SOCIAL-MEDIA/PUBLISHING-KITS', id, 'story.jpg');
  const photo = dataUrl(path.join(ROOT, ep.cover.photo));
  jobs.push({
    w: 1080,
    h: 1920,
    out: outPath,
    html: T.storyCard({
      name,
      photo,
      hook: ep.cover.hook,
      pillar: ep.pillar,
      focus: STORY_OVERRIDES[id]?.focus || ep.cover.focus || '50% 35%',
      zoom: STORY_OVERRIDES[id]?.zoom ?? ep.cover.zoom,
      day,
      slotLabel,
      pollQuestion: ep.poll?.question,
      pollOptions: ep.poll?.options || [],
      stickerZone,
    }),
  });
  const outDir = outputDirFor(id);
  if (outDir) copies.push([outPath, path.join(outDir, 'story.jpg')]);
}

if (wantHighlights) {
  const chuna = brand.colors.chuna.hex;
  const icons = {
    'highlight-cast.jpg': {
      bg: brand.colors.khaprail.hex,
      icon: `<circle cx="60" cy="38" r="18" stroke="${chuna}" stroke-width="8"/><path d="M24 98c4-22 18-32 36-32s32 10 36 32" stroke="${chuna}" stroke-width="8" stroke-linecap="round"/><path d="M36 22c14-10 34-10 48 0" stroke="#FFC30D" stroke-width="7" stroke-linecap="round"/>`,
    },
    'highlight-tips.jpg': {
      bg: brand.colors.bargad.hex,
      icon: `<path d="M60 100V44" stroke="${chuna}" stroke-width="8" stroke-linecap="round"/><path d="M60 66c-22 0-34-14-34-30 22 0 34 14 34 30Z" fill="#FFC30D"/><path d="M60 54c22 0 34-14 34-30-22 0-34 14-34 30Z" fill="${chuna}"/><path d="M38 100h44" stroke="${chuna}" stroke-width="8" stroke-linecap="round"/>`,
    },
    'highlight-comedy.jpg': {
      bg: brand.colors.tapri.hex,
      icon: `<path d="M26 48h56v26c0 18-12 28-28 28S26 92 26 74V48Z" stroke="${chuna}" stroke-width="8" stroke-linejoin="round"/><path d="M82 54h10c8 0 12 6 12 12s-4 12-12 12H82" stroke="${chuna}" stroke-width="8" stroke-linecap="round"/><path d="M40 32c0-8 8-8 8-16M58 32c0-8 8-8 8-16M76 32c0-8 8-8 8-16" stroke="#FFC30D" stroke-width="6" stroke-linecap="round"/>`,
    },
    'highlight-polls.jpg': {
      bg: '#7A2B3A',
      icon: `<rect x="20" y="54" width="20" height="44" rx="4" fill="${chuna}"/><rect x="50" y="26" width="20" height="72" rx="4" fill="#FFC30D"/><rect x="80" y="42" width="20" height="56" rx="4" fill="${chuna}"/><path d="M16 102h88" stroke="${chuna}" stroke-width="7" stroke-linecap="round"/>`,
    },
  };
  for (const [file, cfg] of Object.entries(icons)) {
    jobs.push({ w: 1080, h: 1080, out: path.join(KIT, 'social', file), html: T.highlightCover(cfg) });
  }
}

await run(jobs, { workers: 4 });
for (const [src, dst] of copies) fs.copyFileSync(src, dst);
console.log(`Rendered ${jobs.length} story/highlight image(s).`);

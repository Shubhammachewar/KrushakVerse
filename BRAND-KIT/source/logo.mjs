// Logo geometry. The village always stands on the shirorekha (top line) of the wordmark.
// Letters are outlined from Khand Bold, so the SVGs need no installed font.
import path from 'node:path';
import { hyperframesRequire, KIT } from './env.mjs';

const fontkit = hyperframesRequire('fontkit');
const khand = fontkit.openSync(path.join(KIT, 'fonts/Khand-Bold-devanagari.woff2'));
const khandLatin = fontkit.openSync(path.join(KIT, 'fonts/Khand-Bold-latin.woff2'));
export const HEAD = 671; // shirorekha top edge in font units

export function outline(text) {
  // The Devanagari file has no Latin punctuation, so "!" and "." come from the Latin file.
  const runs = text.match(/[\u0900-\u097F\u200C\u200D ]+|[^\u0900-\u097F\u200C\u200D ]+/g) || [];
  let x = 0, d = '';
  for (const part of runs) {
    const run = (/^[\u0900-\u097F\u200C\u200D ]/.test(part) ? khand : khandLatin).layout(part);
    run.glyphs.forEach((g, i) => {
      if (g.id === 0) throw new Error(`Khand has no glyph for part of "${part}"`);
      const p = run.positions[i];
      d += g.path.scale(1, -1).translate(x + p.xOffset, -p.yOffset).toSVG();
      x += p.xAdvance;
    });
  }
  return { d, width: x };
}

// Banyan: trunk base at (0,0), about 900 wide and 640 tall.
export function banyan({ leaf, leafLight, trunk }) {
  const puffs = [[-300,-330,150],[-170,-440,165],[10,-490,180],[190,-430,165],[310,-320,145],[-60,-340,190],[130,-320,180]];
  const roots = [[-335,150],[-262,205],[-190,120],[205,130],[272,215],[342,140]];
  return `<g>
    <g stroke="${trunk}" stroke-width="17" stroke-linecap="round">${roots.map(([x, l]) => `<path d="M${x} -270V${-270 + l}"/>`).join('')}</g>
    <path fill="${trunk}" d="M-150 0C-92-22-84-120-96-300H100C84-120 96-22 156 0H64C52-40 44-92 40-150C34-92 26-40 14 0H-20C-30-40-38-84-42-140C-46-84-54-34-66 0Z"/>
    <g fill="${leaf}">${puffs.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}"/>`).join('')}<rect x="-430" y="-330" width="870" height="92" rx="46"/></g>
    <g fill="${leafLight}"><path d="M-300-395a120 120 0 0 1 116-84a150 150 0 0 0-70 96a60 60 0 0 0-46-12Z"/><path d="M-60-560a150 150 0 0 1 190 6a170 170 0 0 0-140 60a90 90 0 0 0-50-66Z"/><path d="M190-500a130 130 0 0 1 120 88a120 120 0 0 0-104 6a80 80 0 0 0-16-94Z"/></g>
  </g>`;
}

// Tiled-roof house, base-left at (0,0), 420 wide.
export function house({ wall, roof, roofDark, door, lamp }, w = 420, h = 180) {
  const tiles = [1, 2, 3, 4, 5].map(i => `<path d="M${62 + ((w - 124) * i) / 6} ${-h - 124}L${-18 + ((w + 36) * i) / 6} ${-h + 10}"/>`).join('');
  return `<g><rect x="26" y="${-h}" width="${w - 52}" height="${h}" fill="${wall}"/>
    <path fill="${roof}" d="M62 ${-h - 128}H${w - 62}L${w + 18} ${-h + 14}H-18Z"/>
    <g stroke="${roofDark}" stroke-width="9">${tiles}</g>
    <rect x="${w / 2 - 34}" y="-122" width="68" height="122" fill="${door}"/>
    <rect x="72" y="-122" width="56" height="56" fill="${lamp || door}"/><rect x="${w - 128}" y="-122" width="56" height="56" fill="${lamp || door}"/></g>`;
}

// Tea stall, base-left at (0,0), 300 wide.
export function stall({ post, tin, counter, kettle }) {
  return `<g><path stroke="${post}" stroke-width="18" d="M34 0V-210M266 0V-240"/>
    <path fill="${tin}" d="M-14-214L292-262L306-222L-2-172Z"/>
    <rect x="16" y="-96" width="268" height="96" fill="${counter}"/>
    <path fill="${kettle}" d="M112-96a42 40 0 0 1 84 0ZM194-122l34-20l6 12l-34 28Z"/>
    <path fill="none" stroke="${kettle}" stroke-width="9" d="M128-134a26 26 0 0 1 52 0"/></g>`;
}

export const THEMES = {
  // letters / shade / line / sign / signText / sun …
  dark:  { letters: '#F7F0E1', shade: '#0B2A1C', line: '#FFC30D', sign: '#A94B2A', signText: '#F7F0E1', sun: '#FFC30D', leaf: '#3E8F55', leafLight: '#6DB26F', trunk: '#8A5A3C', wall: '#F7F0E1', roof: '#C4603A', roofDark: '#A94B2A', door: '#3B271B', post: '#8A5A3C', tin: '#B9C3C2', counter: '#4B8690', kettle: '#FFC30D', rope: '#F7F0E1' },
  light: { letters: '#143F2B', shade: '#E2D3B4', line: '#A94B2A', sign: '#A94B2A', signText: '#F7F0E1', sun: '#FFC30D', leaf: '#1F6B3A', leafLight: '#4B9A5B', trunk: '#5B3F2E', wall: '#EADBBE', roof: '#A94B2A', roofDark: '#87391D', door: '#3B271B', post: '#5B3F2E', tin: '#7F8B8C', counter: '#2F6069', kettle: '#D99A00', rope: '#3B271B' },
};
THEMES.night = { ...THEMES.dark, shade: '#071C12', sun: '#F7F0E1', lamp: '#FFC30D', leaf: '#2F7A48', leafLight: '#4B9A5B', wall: '#D8CDB4' };
const mono = (c, k) => ({ letters: c, shade: 'none', line: c, sign: c, signText: k, sun: 'none', leaf: c, leafLight: 'none', trunk: c, wall: c, roof: c, roofDark: 'none', door: k, post: c, tin: c, counter: c, kettle: c, rope: c });
THEMES['mono-white'] = mono('#FFFFFF', 'KNOCK');
THEMES['mono-black'] = mono('#111111', 'KNOCK');

// k: optional 0..1 progress per part for animation (line, letters, village, sign, sun)
export function lockup(name, theme, { k = {}, bare = false, uid = '' } = {}) {
  const t = THEMES[theme], p = { line: 1, letters: 1, village: 1, sign: 1, sun: 1, ...k };
  const isMono = theme.startsWith('mono');
  const main = outline(name.main);
  const L = -40, R = main.width + 40, W = R - L;
  const { from, to } = name.village, span = to - from;
  const wide = span > 1200;
  const S = wide ? 1 : 0.8;
  const pal = isMono ? { ...t, door: 'none', lamp: 'none' } : t;
  const rise = v => `translate(0 ${(1 - v) * 760})`;
  const at = (x, s, body) => `<g transform="translate(${x} ${-HEAD}) scale(${s})">${body}</g>`;
  const scene = wide
    ? at(from + 40, 1, house(pal)) + at(from + 960, 1, banyan(pal)) + at(from + 1410, 1, stall(pal))
    : at(from + 412, S, banyan(pal)) + at(from + 628, 0.62, house(pal, 380, 165));
  const sunX = wide ? from + 545 : from + 700;
  const sunR = wide ? 205 : 170;
  const sun = t.sun === 'none' ? '' : `<circle cx="${sunX}" cy="${-HEAD - (wide ? 110 : 235) + (1 - p.sun) * 420}" r="${sunR}" fill="${t.sun}"/>`;
  const shade = t.shade === 'none' ? '' : `<g fill="${t.shade}">${[7, 14, 21, 28, 34].map(o => `<use href="#w${uid}" x="${o}" y="${o}"/>`).join('')}</g>`;

  let sign = '', bottom = 60;
  if (name.sign) {
    const s = outline(name.sign), scale = 0.55, pad = 72;
    const sw = s.width * scale + pad * 2, sh = 622, sx = R - sw, sy = 92;
    const text = `<path transform="translate(${sx + pad} ${sy + 558}) scale(${scale})" d="${s.d}" fill="${t.signText === 'KNOCK' ? 'black' : t.signText}"/>`;
    const board = `<rect x="${sx}" y="${sy}" width="${sw}" height="${sh}" rx="18"/>`;
    const ropes = `<path stroke="${t.rope}" stroke-width="16" d="M${sx + 130} -8V${sy + 6}M${sx + sw - 130} -8V${sy + 6}"/>`;
    const body = t.signText === 'KNOCK'
      ? `<mask id="sg${uid}"><rect x="${sx}" y="${sy}" width="${sw}" height="${sh}" fill="white"/>${text}</mask><g fill="${t.sign}" mask="url(#sg${uid})">${board}</g>`
      : `<g fill="${t.sign}">${board}</g><rect x="${sx + 18}" y="${sy + 18}" width="${sw - 36}" height="${sh - 36}" rx="8" fill="none" stroke="${t.signText}" stroke-opacity=".55" stroke-width="7"/>${text}`;
    sign = `<g transform="translate(${sx + sw / 2} 0) rotate(${(1 - p.sign) * -9}) translate(${-(sx + sw / 2)} 0)" opacity="${Math.min(1, p.sign * 3)}">${ropes}${body}</g>`;
    bottom = sy + sh + 30;
  } else bottom = 320;

  const top = -HEAD - (wide ? 700 : 620);
  const lw = W * p.line;
  const defs = `<defs><path id="w${uid}" d="${main.d}"/><clipPath id="ab${uid}"><rect x="${L - 200}" y="${top - 100}" width="${W + 400}" height="${-HEAD - top + 100}"/></clipPath>
    <clipPath id="be${uid}"><rect x="${L - 60}" y="${-HEAD - 330}" width="${W + 200}" height="2200"/></clipPath></defs>`;
  const body = `${defs}
    <g clip-path="url(#ab${uid})">${sun}<g transform="${rise(p.village)}">${scene}</g></g>
    ${isMono ? '' : `<rect x="${L - 34}" y="${-HEAD - 26}" width="${lw + 68 * p.line}" height="40" rx="6" fill="${t.line}"/>`}
    ${sign}
    <g clip-path="url(#be${uid})" opacity="${Math.min(1, p.letters * 2.5)}"><g transform="translate(0 ${(1 - p.letters) * -260})">${shade}<use href="#w${uid}" fill="${t.letters}"/></g></g>
  `;
  const box = { x: L - 60, y: top, w: W + 130, h: bottom - top };
  if (bare) return { body, box };
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${box.x} ${box.y} ${box.w} ${box.h}" width="${Math.round(box.w / 2)}" height="${Math.round(box.h / 2)}" role="img" aria-label="${name.en}">${body}</svg>`;
}

// Name-independent emblem for avatars and the corner bug: sun, banyan, line.
export function emblem({ round = true, ground = '#A94B2A', size = 1000 } = {}) {
  const t = { leaf: '#143F2B', leafLight: '#2C7447', trunk: '#143F2B' };
  const inner = `<rect width="1000" height="1000" fill="${ground}"/><clipPath id="up"><rect width="1000" height="730"/></clipPath>
    <circle cx="500" cy="470" r="372" fill="#FFC30D" clip-path="url(#up)"/>
    <g transform="translate(500 740) scale(.8)">${banyan(t)}</g>
    <rect x="0" y="730" width="1000" height="54" fill="#F7F0E1"/>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="${size}" height="${size}">${round ? `<defs><clipPath id="c"><circle cx="500" cy="500" r="500"/></clipPath></defs><g clip-path="url(#c)">${inner}</g>` : inner}</svg>`;
}

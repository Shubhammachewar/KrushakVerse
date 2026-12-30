// Every on-screen graphic. Each function returns the HTML of one frame at time t (seconds).
// One motion rule: the gold line draws first, then everything hangs from it.
import { lockup, emblem, outline } from './logo.mjs';
import { brand } from './env.mjs';

const C = Object.fromEntries(Object.entries(brand.colors).map(([k, v]) => [k, v.hex]));
const clamp = v => Math.max(0, Math.min(1, v));
const seg = (t, a, b) => clamp((t - a) / (b - a));
const out = v => 1 - (1 - v) ** 3;
const inn = v => v ** 3;
const settle = v => (v >= 1 ? 1 : 1 + 2.2 * (v - 1) ** 3 + 1.2 * (v - 1) ** 2);
const lum = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255).map(c => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4)).reduce((s, c, i) => s + c * [0.2126, 0.7152, 0.0722][i], 0);
export const contrast = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
export const inkOn = bg => (contrast(C.chuna, bg) >= contrast(C.bargad, bg) ? C.chuna : C.bargad);

export const css = `
  *{box-sizing:border-box;margin:0} html,body{background:transparent}
  #stage{position:relative;overflow:hidden;font-family:'KV Noto';font-weight:700;color:${C.chuna}}
  #stage>*,.abs{position:absolute}
  .khand{font-family:'KV Khand';font-weight:700;line-height:1.2}
  .gamcha{background-color:${C.chuna};background-image:
    repeating-linear-gradient(90deg,${C.gamcha}b8 0 var(--g),transparent var(--g) calc(var(--g)*2)),
    repeating-linear-gradient(0deg,${C.gamcha}b8 0 var(--g),transparent var(--g) calc(var(--g)*2))}`;

const hung = (text, size, fill) => { // Khand text whose shirorekha top sits exactly at y=0
  const o = outline(text), k = size / 1000, w = Math.ceil(o.width * k);
  return { w, svg: `<svg class="abs" style="left:0;top:0;overflow:visible" width="${w}" height="${size}"><path transform="translate(0 ${671 * k}) scale(${k})" d="${o.d}" fill="${fill}"/></svg>` };
};

// Character name. Same place, same size, every episode. Colour comes from the character's wardrobe.
export function lowerThird({ id }, t, d) {
  const c = brand.characters[id], ink = inkOn(c.color);
  const io = (a, b) => out(seg(t, a, b)) * (1 - inn(seg(t, d - 0.34, d - 0.06)));
  const line = io(0, 0.25), panel = io(0.12, 0.42), role = io(0.34, 0.62);
  const n = hung(c.hi, 124, ink), w = Math.max(n.w + 72, 300), above = 40, body = 132;
  return `<div style="left:72px;top:1020px;width:${w}px;height:330px">
    <div class="abs" style="inset:0 auto auto 0;width:${w}px;height:${above + body}px;background:${c.color};clip-path:inset(0 0 ${(1 - panel) * 100}% 0)">
      <div class="abs" style="left:36px;top:${above + 6 - (1 - panel) * 70}px">${n.svg}</div></div>
    <div class="abs" style="top:${above + body}px;left:0;white-space:nowrap;clip-path:inset(0 ${(1 - role) * 100}% -20px 0)">
      <div style="background:${C.chuna};color:${C.sagwan};font-size:40px;line-height:1;padding:17px 36px 19px;min-width:${w}px">${c.role}</div>
      <div class="gamcha" style="--g:8px;height:16px"></div></div>
    <div class="abs" style="left:-26px;top:${above - 6}px;width:${(w + 52) * line}px;height:12px;background:${C.dhoop};border-radius:3px"></div>
  </div>`;
}

// Series badge, first 3 seconds only. It sits on top of the hook and never delays it.
export function titleBadge({ name, pillar }, t, d) {
  const p = brand.pillars[pillar];
  const io = (a, b) => out(seg(t, a, b)) * (1 - inn(seg(t, d - 0.34, d - 0.06)));
  const line = io(0, 0.28), panel = io(0.14, 0.46), chip = io(0.4, 0.68);
  const n = hung(name.hi, 76, C.chuna), w = 72 + 104 + 24 + n.w + 40;
  return `<div style="left:0;top:236px;width:900px;height:260px">
    <div class="abs" style="left:0;top:0;width:${w}px;height:120px;background:${C.bargad};clip-path:inset(0 0 ${(1 - panel) * 100}% 0)">
      <div class="abs" style="left:200px;top:${39 - (1 - panel) * 60}px">${n.svg}</div></div>
    <div class="abs" style="left:200px;top:120px;background:${p.color};color:${inkOn(p.color)};font-size:36px;line-height:1;padding:13px 24px 15px;white-space:nowrap;clip-path:inset(0 0 ${(1 - chip) * 100}% 0)">${p.hi}</div>
    <div class="abs" style="left:0;top:33px;width:${(w + 30) * line}px;height:8px;background:${C.dhoop};border-radius:0 3px 3px 0"></div>
    <div class="abs" style="left:72px;top:8px;width:104px;height:104px;clip-path:inset(0 0 ${(1 - panel) * 100}% 0)">${emblem({ size: 104 })}</div>
  </div>`;
}

// Gamcha wipe between scenes. Fully covers the frame from 0.30s to 0.45s, so cut at 0.375s (frame 9).
export function gamchaWipe(_, t, d) {
  const x = -2450 + 4900 * seg(t, 0, d);
  const threads = Array.from({ length: 64 }, (_, i) => `<i class="abs" style="top:${i * 42}px;width:${46 + ((i * 37) % 34)}px;height:11px;background:${i % 2 ? C.gamcha : C.chuna};border-radius:6px"></i>`).join('');
  return `<div style="left:-720px;top:-420px;width:2500px;height:2700px;transform:rotate(-9deg) translateX(${x}px)">
    <div class="abs" style="right:0;top:0;width:0;height:100%">${threads}</div>
    <div class="abs" style="left:-60px;top:0;width:80px;height:100%;transform:scaleX(-1)">${threads}</div>
    <div class="abs gamcha" style="--g:58px;inset:0"></div>
    <div class="abs" style="inset:0;background:linear-gradient(90deg,#3b0c1055,transparent 12%,#3b0c1026 24%,transparent 38%,#ffffff2e 50%,#3b0c1030 63%,transparent 78%,#3b0c104d)"></div>
  </div>`;
}

export function endCard({ name, slot }, t) {
  const s = brand.slots[slot], day = slot === 'M', theme = day ? 'light' : 'night';
  const k = { line: out(seg(t, 0, 0.3)), letters: out(seg(t, 0.18, 0.55)), village: settle(seg(t, 0.4, 0.85)), sign: settle(seg(t, 0.55, 1.0)), sun: out(seg(t, 0.6, 1.4)) };
  const { body, box } = lockup(name, theme, { k, bare: true });
  const w = name.sign ? 640 : 820, h = (w * box.h) / box.w, top = 330 + (660 - h) / 2;
  const ink = day ? C.bargad : C.chuna;
  const tag = out(seg(t, 0.9, 1.2)), cta = out(seg(t, 1.15, 1.45)), next = out(seg(t, 1.4, 1.7));
  return `<div style="inset:0;background:${day ? C.chuna : '#0E2E20'}"></div>
    <div style="left:540px;top:${1080 - 420 * k.sun}px;width:0;height:0"><div class="abs" style="left:-460px;top:-460px;width:920px;height:920px;border-radius:50%;background:${day ? '#FFE6A3' : '#17452F'}"></div></div>
    <div style="left:0;top:1030px;width:1080px;height:890px;background:${day ? C.chuna : '#0E2E20'}"></div>
    <svg style="left:${(1080 - w) / 2}px;top:${top}px;overflow:visible" width="${w}" height="${h}" viewBox="${box.x} ${box.y} ${box.w} ${box.h}">${body}</svg>
    <div class="khand" style="left:0;width:1080px;top:1066px;text-align:center;font-size:66px;color:${ink};opacity:${tag};transform:translateY(${(1 - tag) * -24}px)">${brand.tagline}</div>
    <div style="left:0;width:1080px;top:1186px;display:flex;justify-content:center"><div style="background:${C.khaprail};color:${C.chuna};font-size:46px;font-weight:800;line-height:1;padding:28px 40px 32px;border-top:10px solid ${C.dhoop};clip-path:inset(0 0 ${(1 - cta) * 100}% 0)">${s.cta}</div></div>
    <div style="left:0;width:1080px;top:1326px;text-align:center;font-size:42px;color:${day ? C.sagwan : '#DDE7D6'};opacity:${next}">${s.next}</div>
    <div class="gamcha" style="--g:26px;left:0;bottom:0;width:1080px;height:104px;transform:translateY(${(1 - out(seg(t, 0.1, 0.5))) * 110}px)"></div>`;
}

// Teaching board for evening episodes: up to 4 short points, each timed to the voice.
export function checklist({ title, points }, t, d) {
  const io = (a, b) => out(seg(t, a, b)) * (1 - inn(seg(t, d - 0.34, d - 0.06)));
  const line = io(0, 0.28), panel = io(0.14, 0.5), rowH = 112, h = 140 + points.length * rowH + 26;
  const rows = points.map((p, i) => {
    const on = settle(seg(t, p.at, p.at + 0.3)), tick = seg(t, p.at + 0.12, p.at + 0.36);
    return `<div class="abs" style="left:44px;top:${152 + i * rowH}px;width:740px;height:88px;display:flex;align-items:center;gap:30px;font-size:52px;font-weight:800;color:${C.bargad};opacity:${0.28 + 0.72 * clamp(on)}">
      <svg width="68" height="68" viewBox="0 0 68 68" style="transform:scale(${0.86 + 0.14 * on});flex:none"><rect x="3" y="3" width="62" height="62" rx="8" fill="${on > 0.05 ? '#1F6B3A' : 'none'}" stroke="#1F6B3A" stroke-width="5"/><path d="M17 36L29 48L52 21" fill="none" stroke="${C.dhoop}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="60" stroke-dashoffset="${60 * (1 - tick)}" opacity="${tick > 0 ? 1 : 0}"/></svg><span>${p.text}</span></div>`;
  }).join('');
  return `<div style="left:72px;top:300px;width:828px;height:${h + 40}px">
    <div class="abs" style="inset:0 0 40px 0;background:${C.chuna};clip-path:inset(0 0 ${(1 - panel) * 100}% 0)">
      <div class="abs khand" style="left:0;top:0;width:828px;height:122px;background:${C.khaprail};color:${C.chuna};font-size:72px;line-height:134px;padding-left:44px">${title}</div>${rows}
      <div class="gamcha abs" style="--g:8px;left:0;bottom:0;width:828px;height:16px"></div></div>
    <div class="abs" style="left:-26px;top:-6px;width:${880 * line}px;height:12px;background:${C.dhoop};border-radius:3px"></div></div>`;
}

export function safetyNote(_, t, d) {
  const io = (a, b) => out(seg(t, a, b)) * (1 - inn(seg(t, d - 0.34, d - 0.06)));
  const line = io(0, 0.28), panel = io(0.14, 0.46);
  return `<div style="left:72px;top:250px;width:828px;height:190px">
    <div class="abs" style="left:0;top:0;width:828px;background:${C.bargad};color:${C.chuna};font-size:38px;line-height:1.5;padding:28px 36px 26px;clip-path:inset(0 0 ${(1 - panel) * 100}% 0)">${brand.safetyNote.join('<br>')}</div>
    <div class="abs" style="left:-26px;top:-6px;width:${880 * line}px;height:12px;background:${C.dhoop};border-radius:3px"></div></div>`;
}

export const subtitle = ({ text }) => `<div style="left:130px;width:820px;bottom:${1920 - brand.video.subtitleBottom}px;text-align:center;font-size:62px;font-weight:800;line-height:1.32;text-wrap:balance;color:${C.chuna};-webkit-text-stroke:13px #0B2A1C;paint-order:stroke fill;filter:drop-shadow(0 4px 10px #0009)">${text}</div>`;

// day (such as ['दिन 1', 'सुबह']) is optional. It adds the day badge and a dark panel that keeps the logo readable.
export function cover({ name, photo, hook, pillar, focus = '50% 40%', zoom, day }) {
  const p = brand.pillars[pillar], size = hook.length > 1 ? 178 : 200;
  const lines = hook.map((l, i) => {
    const o = outline(l), k = Math.min(size, 900000 / o.width) / 1000;
    return `<svg style="display:block;overflow:visible;margin-top:${i ? 30 : 0}px" width="${o.width * k}" height="${size * 1.12}"><g transform="translate(0 ${size * 0.95}) scale(${k})"><g fill="#0B2A1C">${[8, 16, 24, 32, 40].map(q => `<path transform="translate(${q} ${q})" d="${o.d}"/>`).join('')}</g><path d="${o.d}" fill="${i ? C.dhoop : C.chuna}"/></g></svg>`;
  }).join('');
  return `<div style="inset:0;background:url('${photo}') ${focus}/${zoom ? `${zoom * 100}% auto` : 'cover'}"></div>
    <div style="inset:0;background:linear-gradient(180deg,#0b2a1c99 0,#0b2a1c00 24%,#0b2a1c00 48%,#0b2a1ce6 82%,#0b2a1c 100%)"></div>
    <div style="left:80px;top:1080px">${lines}</div>
    <div style="left:80px;top:${1080 + hook.length * (size * 1.12 + 30) + 34}px;background:${p.color};border-top:10px solid ${C.dhoop};color:${inkOn(p.color)};font-size:46px;line-height:1;padding:20px 30px 24px">${p.hi}</div>
    ${day ? `<div style="left:0;top:250px;width:640px;height:152px;background:${C.bargad}"></div>
    <div class="khand" style="right:80px;top:250px;height:152px;min-width:230px;padding:18px 26px 0;background:${C.dhoop};color:${C.bargad};text-align:center;font-size:74px;line-height:70px">${day[0]}<div style="font-size:46px;line-height:50px">${day[1]}</div></div>` : ''}
    <div style="left:80px;top:270px;display:flex;align-items:center;gap:24px"><div style="width:112px;height:112px">${emblem({ size: 112 })}</div>
      <div class="khand" style="font-size:78px;line-height:112px;padding-top:8px;text-shadow:0 3px 14px #0b2a1ccc">${name.hi}</div></div>`;
}

export function banner({ name, photo, w, h, logoW, dy = 0 }) {
  const { body, box } = lockup(name, 'dark', { bare: true }), lh = (logoW * box.h) / box.w;
  return `<div style="inset:0;background:url('${photo}') 50% 46%/cover"></div>
    <div style="inset:0;background:radial-gradient(ellipse 62% 78% at 50% 50%,#0b2a1cf2 0,#0b2a1cd0 48%,#0b2a1c66 100%)"></div>
    <svg style="left:${w / 2 - logoW - w * 0.012}px;top:${(h - lh) / 2 + dy}px" width="${logoW}" height="${lh}" viewBox="${box.x} ${box.y} ${box.w} ${box.h}">${body}</svg>
    <div class="khand" style="left:${w / 2 + w * 0.012}px;top:0;height:${h}px;display:flex;align-items:center;font-size:${w * 0.0275}px;line-height:1.35;border:0"><span style="border-top:${w * 0.003}px solid ${C.dhoop};padding-top:${w * 0.008}px">खेती की बातें,<br>गांव वालों के साथ!</span></div>`;
}

// LinkedIn Page cover (6:1). The Page logo covers the lower left, so everything sits from the middle rightwards.
export function linkedinCover({ name, photo, w, h }) {
  const { body, box } = lockup(name, 'dark', { bare: true }), lh = h * 0.86, lw = (lh * box.w) / box.h, x = w * 0.37;
  return `<div style="inset:0;background:url('${photo}') 50% 42%/cover"></div>
    <div style="inset:0;background:radial-gradient(ellipse 42% 150% at 63% 50%,#0b2a1cf2 0,#0b2a1cd0 50%,#0b2a1c59 100%)"></div>
    <svg style="left:${x}px;top:${(h - lh) / 2}px" width="${lw}" height="${lh}" viewBox="${box.x} ${box.y} ${box.w} ${box.h}">${body}</svg>
    <div class="khand" style="left:${x + lw + w * 0.024}px;top:0;height:${h}px;display:flex;align-items:center;white-space:nowrap;font-size:${h * 0.17}px;line-height:1.3;border:0"><span style="border-top:${h * 0.016}px solid ${C.dhoop};padding-top:${h * 0.045}px">खेती की बातें, गांव वालों के साथ!<br><span style="font-size:.62em">One village. Many farmers. Endless farming stories.</span></span></div>`;
}

// YouTube playlist cover (16:9). Text stays left and off the bottom edge: YouTube puts the video count at the lower right.
export function playlistCover({ name, photo, title, sub, pillar, focusY = 0 }) {
  const p = brand.pillars[pillar], pw = 1010, ph = pw * 16 / 9, maxW = 750;
  const o = title.map(outline), size = Math.min(265, ...o.map(l => (maxW * 1000) / l.width)), k = size / 1000;
  const lines = o.map((l, i) => `<g transform="translate(0 ${size * 0.95 + i * size * 1.12}) scale(${k})"><g fill="#0B2A1C">${[8, 16, 24, 32].map(q => `<path transform="translate(${q} ${q})" d="${l.d}"/>`).join('')}</g><path d="${l.d}" fill="${i ? C.dhoop : C.chuna}"/></g>`).join('');
  const titleTop = 285 + (560 - size * 2.12) / 2;
  return `<div style="inset:0;background:${p.color}"></div>
    <div style="right:0;top:0;width:${pw}px;height:1080px;background:url('${photo}') 0 ${-focusY * (ph - 1080)}px/${pw}px ${ph}px no-repeat"></div>
    <div class="gamcha" style="--g:12px;left:${1920 - pw - 24}px;top:0;width:48px;height:1080px"></div>
    <div style="left:0;top:80px;width:660px;height:152px;background:${C.bargad}"></div>
    <div style="left:80px;top:100px;display:flex;align-items:center;gap:24px"><div style="width:112px;height:112px">${emblem({ size: 112 })}</div>
      <div class="khand" style="font-size:82px;line-height:112px;padding-top:8px">${name.hi}</div></div>
    <svg style="left:80px;top:${titleTop}px;overflow:visible" width="${maxW}" height="${size * 2.3}">${lines}</svg>
    <div style="left:80px;top:900px;background:${C.chuna};border-top:10px solid ${C.dhoop};color:${C.bargad};font-size:52px;font-weight:800;line-height:1;padding:22px 32px 26px;white-space:nowrap">${sub}</div>`;
}

// Instagram/Facebook Story card (1080×1920). Keeps top 250px & bottom 220px clear of app UI.
// Renders pollOptions cleanly as finished reply-prompt chips (for web-scheduled Stories / WhatsApp Status),
// or an open dashed safe zone when stickerZone is true (for adding a native IG/FB Poll sticker on mobile).
export function storyCard({ name, photo, hook, pillar, focus = '50% 35%', zoom, day, slotLabel, pollQuestion, pollOptions = [], stickerZone = false }) {
  const p = brand.pillars[pillar], size = 128;
  const lines = hook.map((l, i) => {
    const o = outline(l), k = Math.min(size, 860000 / o.width) / 1000;
    return `<svg style="display:block;overflow:visible;margin-top:${i ? 14 : 0}px" width="${o.width * k}" height="${size * 1.1}"><g transform="translate(0 ${size * 0.92}) scale(${k})"><g fill="#0B2A1C">${[6, 12, 18, 24].map(q => `<path transform="translate(${q} ${q})" d="${o.d}"/>`).join('')}</g><path d="${o.d}" fill="${i ? C.dhoop : C.chuna}"/></g></svg>`;
  }).join('');
  const cols = pollOptions.length >= 4 ? '1fr 1fr' : '1fr';
  const body = stickerZone || !pollOptions.length
    ? `<div style="margin-top:26px;height:210px;border-radius:18px;border:3px dashed #FFC30D88;background:#0B2A1C77"></div>`
    : `<div style="margin-top:24px;display:grid;grid-template-columns:${cols};gap:16px">${pollOptions.map((o, i) =>
        `<div style="display:flex;align-items:center;gap:16px;background:${C.chuna};color:${C.bargad};border-radius:14px;padding:18px 22px;font-size:38px;font-weight:800;line-height:1.15"><span style="flex:none;width:48px;height:48px;border-radius:50%;background:${C.dhoop};color:${C.bargad};display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:800">${i + 1}</span><span>${o}</span></div>`
      ).join('')}</div>
      <div style="margin-top:22px;text-align:center;font-size:36px;font-weight:700;color:${C.dhoop}">रिप्लाई में नंबर लिखें!</div>`;
  return `<div style="inset:0;background:#0B2A1C"></div>
    <div style="left:0;top:0;width:1080px;height:1220px;background:url('${photo}') ${focus}/${zoom ? `${zoom * 100}% auto` : 'cover'}"></div>
    <div style="inset:0;background:linear-gradient(180deg,#0b2a1cbb 0,#0b2a1c00 22%,#0b2a1c00 44%,#0b2a1ce8 62%,#0b2a1c 74%,#0b2a1c 100%)"></div>
    <div style="left:0;top:250px;width:640px;height:136px;background:${C.bargad}"></div>
    ${day ? `<div class="khand" style="right:72px;top:250px;height:136px;min-width:210px;padding:14px 24px 0;background:${C.dhoop};color:${C.bargad};text-align:center;font-size:66px;line-height:62px">${day[0]}<div style="font-size:40px;line-height:46px">${day[1]}</div></div>` : ''}
    <div style="left:72px;top:268px;display:flex;align-items:center;gap:20px"><div style="width:100px;height:100px">${emblem({ size: 100 })}</div>
      <div class="khand" style="font-size:70px;line-height:100px;padding-top:6px">${name.hi}</div></div>
    <div style="left:72px;top:830px">
      <div style="display:inline-flex;align-items:center;gap:14px;background:${p.color};border-top:8px solid ${C.dhoop};color:${inkOn(p.color)};font-size:38px;line-height:1;padding:14px 24px 16px;margin-bottom:24px">${slotLabel || p.hi}</div>
      ${lines}
    </div>
    <div style="left:72px;top:1285px;width:936px;border-top:10px solid ${C.dhoop};background:#143F2B;border-radius:0 0 24px 24px;padding:30px 36px 30px">
      <div style="font-size:44px;font-weight:800;line-height:1.25;color:${C.chuna};text-align:center">${pollQuestion || 'आज का एपिसोड देखिए!'}</div>
      ${body}
    </div>
    <div class="gamcha" style="--g:18px;left:0;bottom:0;width:1080px;height:44px"></div>`;
}

// Instagram Story Highlight cover (1080×1080). Simple flat emblem centered for circular crop.
export function highlightCover({ icon, bg }) {
  return `<div style="inset:0;background:${bg}"></div>
    <div style="left:190px;top:190px;width:700px;height:700px;border-radius:50%;border:20px solid ${C.dhoop};display:flex;align-items:center;justify-content:center;background:#0B2A1C33">
      <svg width="360" height="360" viewBox="0 0 120 120" fill="none">${icon}</svg>
    </div>`;
}

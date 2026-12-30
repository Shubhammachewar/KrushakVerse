// Overview images for people: the one-page brand sheet and the name comparison.
import { lockup, emblem } from './logo.mjs';
import { brand } from './env.mjs';
import { inkOn, lowerThird, titleBadge } from './templates.mjs';

const C = Object.fromEntries(Object.entries(brand.colors).map(([k, v]) => [k, v.hex]));
const fit = (name, theme, w, uid) => lockup(name, theme, { uid }).replace(/width="\d+" height="\d+" role/, `width="${w}" role`);
const LABEL = { khaprail: 'खपरैल', bargad: 'बरगद', chuna: 'चूना', dhoop: 'धूप', tapri: 'टपरी', gamcha: 'गमछा', sagwan: 'सागवान' };
const scaled = (html, x, y, s) => `<div style="left:${x}px;top:${y}px;width:1080px;height:1920px;transform:scale(${s});transform-origin:0 0"><div style="position:relative;width:1080px;height:1920px">${html.replace('<div style="', '<div class="abs" style="')}</div></div>`;

export function brandSheet(name) {
  const sw = Object.entries(brand.colors).map(([k, v]) => `<div style="flex:1;background:${v.hex};color:${inkOn(v.hex)};padding:26px 22px;height:210px;display:flex;flex-direction:column;justify-content:flex-end;${k === 'chuna' ? `box-shadow:inset 0 0 0 2px #dccfb2` : ''}"><span class="khand" style="font-size:44px">${LABEL[k]}</span><span style="font-size:22px">${v.hex}</span></div>`).join('');
  const cast = Object.values(brand.characters).map(c => `<div style="background:${c.color};color:${inkOn(c.color)};padding:12px 20px 14px;border-top:7px solid ${C.dhoop}"><div class="khand" style="font-size:44px;line-height:1.25">${c.hi}</div><div style="font-size:21px">${c.role}</div></div>`).join('');
  return `<div style="inset:0;background:${C.chuna}"></div>
    <div style="left:0;top:0;width:960px;height:800px;background:${C.bargad};display:flex;align-items:center;justify-content:center">${fit(name, 'dark', 610, 'a')}</div>
    <div style="left:960px;top:0;width:560px;height:800px;display:flex;align-items:center;justify-content:center">${fit(name, 'light', 390, 'b')}</div>
    <div style="left:1520px;top:0;width:400px;height:800px;background:#8b9a86;overflow:hidden">
      <div class="abs" style="left:92px;top:60px">${emblem({ size: 216 })}</div>
      ${scaled(titleBadge({ name, pillar: 'story' }, 1.5, 3), 0, 180, 0.6).replace('<div style="', '<div class="abs" style="')}
      ${scaled(lowerThird({ id: 'CHR-RAJU' }, 1.2, 2.6), 0, -90, 0.6).replace('<div style="', '<div class="abs" style="')}</div>
    <div style="left:0;top:800px;width:1920px;display:flex">${sw}</div>
    <div class="gamcha" style="--g:16px;left:0;top:1010px;width:1920px;height:48px"></div>
    <div style="left:70px;top:1100px;color:${C.bargad};width:760px"><div class="khand" style="font-size:104px;line-height:1.25">खेती की बातें</div><div style="font-size:24px;color:${C.sagwan}">Khand Bold: names, titles, hooks</div>
      <div style="font-size:50px;font-weight:800;margin-top:26px">गरमा-गरम चाय से!</div><div style="font-size:24px;color:${C.sagwan};margin-top:4px">Noto Sans Devanagari 700 and 800: subtitles, roles, lists</div></div>
    <div style="left:880px;top:1104px;width:980px;display:grid;grid-template-columns:repeat(4,1fr);gap:14px">${cast}</div>`;
}

export function nameSheet() {
  const a = brand.names['krushak-village'], b = brand.names.khetipur;
  const col = (n, x, bg, theme, w, uid, tag) => `<div style="left:${x}px;top:0;width:960px;height:900px;background:${bg}"></div>
    <div style="left:${x}px;top:40px;width:960px;height:720px;display:flex;align-items:center;justify-content:center">${fit(n, theme, w, uid)}</div>
    <div style="left:${x}px;top:772px;width:960px;text-align:center;color:${inkOn(bg)};font-size:34px">${n.en}<br><span style="font-size:25px;font-weight:600">${tag}</span></div>`;
  return col(a, 0, C.bargad, 'dark', 600, 'c', 'Current name') + col(b, 960, C.chuna, 'light', 800, 'd', 'PROPOSED, not approved');
}

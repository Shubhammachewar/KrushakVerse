// Brand graphics for KV-D009-E over the joined shots, in the same style as the approved morning reel.
import fs from 'node:fs';
import path from 'node:path';
let R=process.cwd().replace(/\\/g,'/'); while(!fs.existsSync(R+'/BRAND-KIT/brand.json')){ const up=path.posix.dirname(R); if(up===R) throw new Error('Run this from a folder inside the project, such as PRODUCTION/WORK/<EPISODE-ID>'); R=up; }
const K='file:///'+encodeURI(R)+'/BRAND-KIT/source/';
const T=await import(K+'templates.mjs'), {brand}=await import(K+'env.mjs'), {composite}=await import(K+'render.mjs'), {lockup}=await import(K+'logo.mjs');
const C=Object.fromEntries(Object.entries(brand.colors).map(([k,v])=>[k,v.hex])), name=brand.names['krushak-village'];
const words=JSON.parse(fs.readFileSync('words.json','utf8')), END=810/24;
const cl=v=>Math.max(0,Math.min(1,v)), seg=(t,a,b)=>cl((t-a)/(b-a)), out=v=>1-(1-v)**3, settle=v=>(v>=1?1:1+2.2*(v-1)**3+1.2*(v-1)**2);
const labels=[['CHR-GANESH',2.95,2.4,0,30],['CHR-SAGAR',5.7,2.4,0,30]];
// the three stages, then the delicate time, in the script's words
const traits=[[8.67,12.667,'मिट्टी की जांच','1',250],[13.48,18.55,'पौधे की उम्र','2',250],[19.67,22.208,'अब तक का हिसाब','3',250],[31.22,33.7,'थोड़ी और: एंट्री बंद!','!',250]];
function trait(t){ const i=traits.findIndex(([a,b])=>t>=a&&t<b); if(i<0) return ''; const [a,,w,no,y]=traits[i], p=out(seg(t,a,a+.32)), s=settle(seg(t,a+.05,a+.4));
  return `<div style="left:72px;top:${y}px;height:116px;display:flex;clip-path:inset(0 ${(1-p)*100}% 0 0)"><div class="khand" style="position:static;width:104px;height:116px;background:${C.dhoop};color:${C.bargad};font-size:84px;line-height:132px;text-align:center"><span style="display:inline-block;transform:scale(${s.toFixed(3)})">${no}</span></div><div style="position:static;height:116px;background:${C.bargad};color:${C.chuna};font-size:56px;font-weight:800;line-height:112px;padding:0 40px 0 32px;white-space:nowrap">${w}</div></div>`; }
function sub(t){ const s=words.find(s=>t>=s.a&&t<Math.min(s.b,END)); if(!s) return '';
  let k=0; s.w.forEach((w,i)=>{ if(t>=w[1]-.05) k=i; }); const p=out(seg(t,s.a,s.a+.13));
  const html=s.w.map((w,i)=>`<span style="white-space:nowrap;${i===k?`color:${C.dhoop}`:''}">${w[0]}</span>`).join(' ');
  return `<div style="left:130px;width:820px;bottom:${1920-brand.video.subtitleBottom}px;text-align:center;font-size:66px;font-weight:800;line-height:1.32;text-wrap:balance;color:${C.chuna};-webkit-text-stroke:13px #0B2A1C;paint-order:stroke fill;filter:drop-shadow(0 4px 10px #0009);opacity:${p.toFixed(3)};transform:translateY(${((1-p)*14).toFixed(2)}px)">${html}</div>`; }
function end(t){ if(t<0) return '';
  const k={line:out(seg(t,0,.3)),letters:out(seg(t,.18,.55)),village:settle(seg(t,.4,.85)),sign:settle(seg(t,.55,1)),sun:out(seg(t,.4,1.2))};
  const {body,box}=lockup(name,'dark',{k,bare:true}), w=640,h=w*box.h/box.w,top=330+(660-h)/2, tag=out(seg(t,.8,1.1)),cta=out(seg(t,1,1.3)),next=out(seg(t,1.2,1.5));
  return `<div style="left:0;top:0;width:1080px;height:1030px;overflow:hidden"><div class="abs" style="left:80px;top:${660-420*k.sun-0}px;width:920px;height:920px;border-radius:50%;background:#2C6B49;opacity:${(.55*k.sun).toFixed(3)}"></div></div>
  <svg style="left:${(1080-w)/2}px;top:${top}px;overflow:visible" width="${w}" height="${h}" viewBox="${box.x} ${box.y} ${box.w} ${box.h}">${body}</svg>
  <div class="khand" style="left:0;width:1080px;top:1066px;text-align:center;font-size:66px;color:${C.chuna};opacity:${tag};transform:translateY(${(1-tag)*-24}px)">${brand.tagline}</div>
  <div style="left:0;width:1080px;top:1186px;display:flex;justify-content:center"><div style="background:${C.khaprail};color:${C.chuna};font-size:46px;font-weight:800;line-height:1;padding:28px 40px 32px;border-top:10px solid ${C.dhoop};clip-path:inset(0 0 ${(1-cta)*100}% 0)">${brand.slots.E.cta}</div></div>
  <div style="left:0;width:1080px;top:1330px;text-align:center;font-size:46px;color:${C.chuna};opacity:${next}">आप कौन-सा सवाल पूछते हैं: 1, 2 या 3?</div>`; }
function hook(t,d){ const io=(a,b)=>out(seg(t,a,b))*(1-(seg(t,d-.34,d-.06))**2), line=io(0,.22), panel=io(.06,.34), two=io(.55,.85);
  return `<div style="left:72px;top:236px;width:828px;height:290px"><div class="abs khand" style="left:0;top:0;width:400px;height:112px;background:${C.bargad};color:${C.chuna};font-size:82px;line-height:127px;padding-left:40px;white-space:nowrap;clip-path:inset(0 0 ${(1-panel)*100}% 0)">खाद से पहले</div>
  <div class="abs khand" style="left:0;top:112px;width:400px;height:120px;background:${C.khaprail};color:${C.chuna};font-size:92px;line-height:135px;padding-left:40px;white-space:nowrap;clip-path:inset(0 ${(1-two)*100}% 0 0)"><span style="color:${C.dhoop}">3 सवाल!</span></div>
  <div class="abs" style="left:-26px;top:-6px;width:${452*line}px;height:12px;background:${C.dhoop};border-radius:3px"></div></div>`; }
export function frame(t){ let h='';
  if(t<2.9) h+=hook(t+.36,3.26);
  if(t>=26.8&&t<29.25) h+=T.safetyNote(null,t-26.8,2.45);
  if(t>=22.7&&t<26.1) h+=T.titleBadge({name,pillar:'education'},t-22.7,3.4);
  for(const [id,a,d,x,y] of labels) if(t>=a&&t<a+d-.09) h+=`<div style="left:${x}px;top:${y}px;width:1080px;height:1920px">${T.lowerThird({id},t-a,d).replace('<div style="','<div class="abs" style="')}</div>`;
  return h+trait(t)+sub(t)+end(t-END); }
const [a,b,o]=[+process.argv[2],+process.argv[3],process.argv[4]];
await composite({video:'base.mp4',out:o,frame,from:a,to:b,len:900/24,hasAudio:false,w:1080,h:1920,fps:24,workers:3});
console.log('drawn',a,b);

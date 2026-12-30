// Brand graphics for KV-D001-E over the joined shots, in the same style as the approved morning reel.
import fs from 'node:fs';
const K='file:///C:/Software/VideoMaker/SERIES/KrushakVerse/BRAND-KIT/source/';
const T=await import(K+'templates.mjs'), {brand}=await import(K+'env.mjs'), {composite}=await import(K+'render.mjs'), {lockup}=await import(K+'logo.mjs');
const C=Object.fromEntries(Object.entries(brand.colors).map(([k,v])=>[k,v.hex])), name=brand.names['krushak-village'];
const words=JSON.parse(fs.readFileSync('words.json','utf8')), END=40.72;
const cl=v=>Math.max(0,Math.min(1,v)), seg=(t,a,b)=>cl((t-a)/(b-a)), out=v=>1-(1-v)**3, settle=v=>(v>=1?1:1+2.2*(v-1)**3+1.2*(v-1)**2);
const labels=[['CHR-SAGAR',3.08,2.4],['CHR-RAJU',6.9,2.6]];
function sub(t){ const s=words.find(s=>t>=s.a&&t<Math.min(s.b,END)); if(!s) return '';
  let k=0; s.w.forEach((w,i)=>{ if(t>=w[1]-.05) k=i; }); const p=out(seg(t,s.a,s.a+.13));
  const html=s.w.map((w,i)=>`<span style="${i===k?`color:${C.dhoop}`:''}">${w[0]}</span>`).join(' ');
  return `<div style="left:130px;width:820px;bottom:${1920-brand.video.subtitleBottom}px;text-align:center;font-size:66px;font-weight:800;line-height:1.32;text-wrap:balance;color:${C.chuna};-webkit-text-stroke:13px #0B2A1C;paint-order:stroke fill;filter:drop-shadow(0 4px 10px #0009);opacity:${p.toFixed(3)};transform:translateY(${((1-p)*14).toFixed(2)}px)">${html}</div>`; }
function end(t){ if(t<0) return '';
  const k={line:out(seg(t,0,.3)),letters:out(seg(t,.18,.55)),village:settle(seg(t,.4,.85)),sign:settle(seg(t,.55,1)),sun:out(seg(t,.4,1.2))};
  const {body,box}=lockup(name,'dark',{k,bare:true}), w=640,h=w*box.h/box.w,top=330+(660-h)/2, tag=out(seg(t,.8,1.1)),cta=out(seg(t,1,1.3)),next=out(seg(t,1.2,1.5));
  return `<div style="left:0;top:0;width:1080px;height:1030px;overflow:hidden"><div class="abs" style="left:80px;top:${660-420*k.sun-0}px;width:920px;height:920px;border-radius:50%;background:#2C6B49;opacity:${(.55*k.sun).toFixed(3)}"></div></div>
  <svg style="left:${(1080-w)/2}px;top:${top}px;overflow:visible" width="${w}" height="${h}" viewBox="${box.x} ${box.y} ${box.w} ${box.h}">${body}</svg>
  <div class="khand" style="left:0;width:1080px;top:1066px;text-align:center;font-size:66px;color:${C.chuna};opacity:${tag};transform:translateY(${(1-tag)*-24}px)">${brand.tagline}</div>
  <div style="left:0;width:1080px;top:1186px;display:flex;justify-content:center"><div style="background:${C.khaprail};color:${C.chuna};font-size:46px;font-weight:800;line-height:1;padding:28px 40px 32px;border-top:10px solid ${C.dhoop};clip-path:inset(0 0 ${(1-cta)*100}% 0)">${brand.slots.E.cta}</div></div>
  <div style="left:0;width:1080px;top:1330px;text-align:center;font-size:46px;color:${C.chuna};opacity:${next}">कल सुबह: मिलिए राजू से</div>`; }
const L=[14.28,7.95], pts=[[14.59,'मेड़ मज़बूत है?'],[16.59,'पानी बराबर है?'],[18.31,'पत्ती का रंग कैसा है?'],[19.91,'खरपतवार या कीड़ा?']].map(([a,text])=>({at:Math.max(.42,a-L[0]),text}));
export function frame(t){ let h='';
  if(t<3) h+=T.titleBadge({name,pillar:'education'},t+.12,3.12);
  for(const [id,a,d] of labels) if(t>=a&&t<a+d-.09) h+=T.lowerThird({id},t-a,d);
  if(t>=L[0]&&t<L[0]+L[1]) h+=T.checklist({title:'रोज़ देखो चार चीज़ें',points:pts},t-L[0],L[1]);
  if(t>=29.82&&t<33.01) h+=T.safetyNote({},t-29.82,3.28);
  const g=t-531/24; if(g>=0&&g<.75) h+=T.gamchaWipe({},g,.75);
  return h+sub(t)+end(t-END); }
const [a,b,o]=[+process.argv[2],+process.argv[3],process.argv[4]];
await composite({video:'base.mp4',out:o,frame,from:a,to:b,len:44,hasAudio:false,w:1080,h:1920,fps:24,workers:3});
console.log('drawn',a,b);

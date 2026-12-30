import path from 'node:path';
const R='C:/Software/VideoMaker/SERIES/KrushakVerse/', K='file:///'+R+'BRAND-KIT/source/';
const T=await import(K+'templates.mjs'),{brand}=await import(K+'env.mjs'),{run,dataUrl}=await import(K+'render.mjs');
await run([{w:1080,h:1920,out:process.argv[2],html:T.cover({name:brand.names[brand.activeName],photo:dataUrl(R+'PRODUCTION/STORYBOARDS/KV-D009-E/s1a-keyframe.jpg'),hook:['रुको! पहले','3 सवाल'],pillar:'education'})}]);

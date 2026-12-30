import fs from 'node:fs';
import path from 'node:path';
let R=process.cwd().replace(/\\/g,'/'); while(!fs.existsSync(R+'/BRAND-KIT/brand.json')){ const up=path.posix.dirname(R); if(up===R) throw new Error('Run this from a folder inside the project, such as PRODUCTION/WORK/<EPISODE-ID>'); R=up; }
const K='file:///'+encodeURI(R)+'/BRAND-KIT/source/';
const T=await import(K+'templates.mjs'),{brand}=await import(K+'env.mjs'),{run,dataUrl}=await import(K+'render.mjs');
await run([{w:1080,h:1920,out:process.argv[2],html:T.cover({name:brand.names[brand.activeName],photo:dataUrl(R+'/PRODUCTION/STORYBOARDS/KV-D009-E/s1a-keyframe.jpg'),hook:['रुको! पहले','3 सवाल'],pillar:'education'})}]);

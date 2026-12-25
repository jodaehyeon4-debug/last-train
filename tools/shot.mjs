// node tools/shot.mjs out.jpg "x,y,z;tx,ty,tz;fov;ex" ...
import {chromium} from 'playwright-core';import fs from 'fs';
const [,,pre,...v]=process.argv;const b=await chromium.launch({executablePath:fs.existsSync('/opt/pw-browsers/chromium/chrome-linux/chrome')?'/opt/pw-browsers/chromium/chrome-linux/chrome':'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox']});
const p=await b.newPage({viewport:{width:1120,height:630}});p.on('console',m=>{const t=m.text();if(!/GPU stall|GL Driver/.test(t))console.log(t.slice(0,1500))});p.on('pageerror',e=>console.log('ERR',e.stack));
await p.goto('http://localhost:8123/dev.html');console.log(await p.evaluate(()=>go()));
let i=0;for(const s of v){const [a,t,f,e]=s.split(';');const r=await p.evaluate(([a,t,f,e])=>shot(a,t,f,e),[a.split(',').map(Number),t.split(',').map(Number),+(f||72),+(e||1)]);await p.screenshot({path:`${pre}${i++}.jpg`,type:'jpeg',quality:88});console.log(s,r)}
await b.close();

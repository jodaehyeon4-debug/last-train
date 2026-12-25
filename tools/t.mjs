// 브라우저 시험 도우미
import {chromium} from 'playwright-core';import fs from 'fs';
export const B=()=>chromium.launch({executablePath:fs.existsSync('/opt/pw-browsers/chromium/chrome-linux/chrome')?'/opt/pw-browsers/chromium/chrome-linux/chrome':'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox','--disable-features=WebRtcHideLocalIpsWithMdns']});
export async function page(b,q='?nodraw&q=1',vp={width:1120,height:630}){const c=await b.newContext({viewport:vp});const p=await c.newPage();p.on('console',m=>{const t=m.text();if(!/GPU stall|GL Driver|Clipping|404/.test(t))console.log('>',t.slice(0,900))});p.on('pageerror',e=>console.log('ERR',(e.stack||e).slice(0,900)));await p.goto('http://localhost:8123/index.html'+q);await p.waitForFunction('window.ready||document.querySelector("#load .err")',null,{timeout:90000});return p}
export const step=(p,s,dt=.05)=>p.evaluate(([s,dt])=>{const r=app.g.render;app.g.render=()=>{};for(let i=0;i<s/dt;i++)app.frame(dt);app.g.render=r;},[s,dt]);
export const shot=async(p,f)=>{await p.evaluate(()=>app.frame(.016));await p.screenshot({path:f,type:'jpeg',quality:86})};

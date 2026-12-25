import {B,page,step,shot} from './t.mjs';const b=await B(),p=await page(b);await shot(p,'out/s0.jpg');
await p.evaluate(()=>app.solo());await step(p,1);await shot(p,'out/s1.jpg');await p.waitForTimeout(3300);await step(p,1);await p.waitForTimeout(1900);await shot(p,'out/s2.jpg');console.log(await p.evaluate(()=>JSON.stringify([app.pos,app.g.r.info.render,app.mode,app.zn])));
await b.close();

// 고르기 화면에 쓰는 여섯 사람 얼굴 사진: node tools/people/view.mjs m1 뒤에 node tools/people/face.mjs   (dist/people.html, 8123)
import fs from 'fs'; import { createRequire } from 'module'; const { chromium } = createRequire('/')('playwright');
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), H = { m1: 1.62, f1: 1.55, m2: 1.62, f2: 1.55, m3: 1.62, f3: 1.55 };
fs.mkdirSync('static/assets/p/face', { recursive: true });
for (const n of Object.keys(H)) { const p = await b.newPage({ viewport: { width: 240, height: 300 }, deviceScaleFactor: 1.5 }); await p.goto('http://localhost:8123/people.html'); await p.waitForFunction('window.ok', null, { timeout: 90000 }); const [t] = await p.evaluate(n => go([n + ':Idle:1'], [0, 1.6, 12]), n); await p.evaluate(([n, t]) => go([n + ':Idle:1'], [.42, t - .1, 10.75, 0, t - .27, 21]), [n, t]).catch(e => console.log(e)); await p.evaluate(() => new Promise(r => setTimeout(r, 200))); await p.screenshot({ path: `out/face_${n}.png` }); await p.close(); }
await b.close();

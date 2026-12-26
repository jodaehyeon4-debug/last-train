import {B,page} from './t.mjs';import {spawn} from 'child_process';const N=+(process.argv[2]||3),port=9200+Math.floor(Math.random()*400);
const ps=spawn('node',['-e',`require('peer').PeerServer({port:${port},path:'/',host:'127.0.0.1'})`],{cwd:'/root/pt',stdio:'ignore'});await new Promise(r=>setTimeout(r,700));const b=await B(),q=`?dry&q=0&peer=127.0.0.1:${port}`,vp={width:320,height:180};
const T0=Date.now(),L=(...a)=>console.log(((Date.now()-T0)/1000).toFixed(1),...a);
const open=async i=>{const p=await page(b,q,vp);await p.evaluate(i=>{app.pref.n='친구'+i;app.pref.c=i;app.pref.a=i%3},i);return p};
const P=await Promise.all([...Array(N).keys()].map(open));L('열림');const h=P[0];await h.evaluate(()=>app.host());await h.waitForFunction(()=>app.code&&app.mode=='host',null,{timeout:9000});const code=await h.evaluate(()=>app.code);L('방',code);
await Promise.all(P.slice(1).map(p=>p.evaluate(c=>app.join(c),code)));await Promise.all(P.slice(1).map(p=>p.waitForFunction(()=>app.mode=='client',null,{timeout:15000})));L('모두 들어옴');
const st=p=>p.evaluate(()=>{const {el,tab,...s}=app.S;return JSON.stringify([s,Math.round(tab)])});const same=async(ps,m)=>{await new Promise(r=>setTimeout(r,700));const a=await Promise.all(ps.map(st));L(m,a.every(x=>x==a[0])?'같음':'다름');if(a.some(x=>x!=a[0]))a.forEach(x=>console.log('  ',x.slice(0,500)))};
await P[1].evaluate(()=>{app.act({t:'sw',i:2});app.chat('안녕 <b>하이</b>');app.pos.set(3,0,9);app.photo=1});await P[2].evaluate(()=>app.act({t:'sw',i:4}));await same(P,'스위치 뒤');
L('사람 보임',JSON.stringify(await Promise.all(P.map(p=>p.evaluate(()=>[Object.keys(app.others).length,Object.values(app.others).map(o=>o.x.x.toFixed(1)).join('/'),document.querySelector('.log').textContent])))));
// 가방을 든 채 나가기
await h.evaluate(()=>{const g=app.game;g.skip('lights');g.skip('code')});await new Promise(r=>setTimeout(r,500));await P[1].evaluate(()=>app.act({t:'take',k:'bag1'}));await same(P,'가방 들기');L('든 것',await h.evaluate(()=>JSON.stringify(app.S.hold)));
const meb=await Promise.all(P.map(p=>p.evaluate(()=>app.me)));L('번호',meb.join());{const k=meb.map(Number);const r=P.slice(1).sort((a,b)=>k[P.indexOf(a)]-k[P.indexOf(b)]);P.splice(1,9,...r)}await h.context().close();L('방장 나감');
await P[1].waitForFunction(()=>app.mode=='host',null,{timeout:25000}).catch(async()=>L('실패',await Promise.all(P.slice(1).map(p=>p.evaluate(()=>[app.mode,app.rec,app.S.host,app.me,document.querySelector('.say').textContent])))));L('이어받음',await P[1].evaluate(()=>app.code));await Promise.all(P.slice(2).map(p=>p.waitForFunction(()=>app.mode=='client'&&!app.rec&&app.cliN,null,{timeout:40000})));L('다시 들어옴');await same(P.slice(1),'이어받은 뒤');L('번호',(await Promise.all(P.slice(1).map(p=>p.evaluate(()=>app.me)))).join());
await P[2].evaluate(()=>app.act({t:'take',k:'bag2'}));await same(P.slice(1),'다시 만지기');L('든 것',await P[2].evaluate(()=>JSON.stringify([app.S.hold,Object.values(app.S.pl).map(p=>p.n+p.on)])));
await P[2].evaluate(()=>{app.act({t:'take',k:'los1'});app.act({t:'give',i:1})});await same(P.slice(1),'손님 깨우기');L('깬 손님',await P[1].evaluate(()=>JSON.stringify([app.S.pas,app.S.notes,document.querySelector('.say').textContent])));
// 손님이 새로 고침 뒤 다시
await P[2].reload();await P[2].waitForFunction('window.ready');await P[2].evaluate(c=>app.join(c),code);await P[2].waitForFunction(()=>app.mode=='client',null,{timeout:15000});await same(P.slice(1),'새로 고친 손님');L('번호',await P[2].evaluate(()=>app.me));
await b.close();ps.kill();process.exit();

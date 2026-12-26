import {Game,gen,route,levFree,DEST,AXSOL} from '../src/game.js';import fs from 'fs';import zlib from 'zlib';
const b=zlib.gunzipSync(fs.readFileSync('out/world.bin'));const H=JSON.parse(b.subarray(4,4+b.readUInt32LE(0)));const an=H.an;let bad=0,steps={};
export function levPath(P){const s0=[...P.lev0,0,0];const q=[[s0,[]]],seen={[s0]:1};while(q.length){const [l,p]=q.shift();const r=route(l);if(r.ok&&!P.block.some(b=>r.s.includes(b)))return p;for(let i=0;i<5;i++){if(levFree(l,i))continue;const n=[...l];n[i]^=1;if(!seen[n]){seen[n]=1;q.push([n,[...p,i]])}}}}
for(let seed=1;seed<=3000;seed++){const g=new Game(seed,an),P=g.P,S=()=>g.S;g.join('a','a',0,0);const A=(t,o={})=>g.act('a',{t,p:[0,0,0],...o});const T=s=>{for(let i=0;i<s*20;i++)g.tick(.05)};
 const chk=(c,m)=>{if(!c){bad++;if(bad<20)console.log(seed,m,JSON.stringify(g.S).slice(0,400))}};
 for(let i=0;i<6;i++){A('take',{k:'los'+(i?i:6)});A('give',{i:0});if(i==0){chk(!g.S.pas[0]&&g.S.hold.a=='los6','다른 물건');A('take',{k:'los0'})}A('give',{i});chk(g.S.pas[i]&&!g.S.hold.a,'손님'+i);A('take',{k:'los'+i});chk(!g.S.hold.a,'준 물건');}{A('take',{k:'los7'});A('drop',{p:[1,0,2]});chk(g.S.lost[7].p[0]==1,'내려놓기');const o=JSON.parse(JSON.stringify(g.S));delete o.pas;delete o.lost;chk(Game.from(o,an).S.lost.length==8,'옛 저장')}
 chk(g.open()[0]=='lights','o');for(const i of P.lampSol)A('sw',{i});A('main');chk(g.S.power,'power');A('code',{c:P.code});chk(g.S.door,'door');
 for(const i of P.bagSol){A('take',{k:'bag'+i});A('drop',{p:[-39.5,.1,8.5]})}chk(g.S.cage,'cage');
 P.let.forEach((l,i)=>{A('take',{k:'let'+i});A('slot',{i:l[0]})});A('sortbell');chk(g.S.lett,'lett');
 AXSOL.forEach((k,i)=>{A('take',{k:'gear'+k});A('ax',{i})});A('clutch');chk(g.S.run,'run');let d=1433-g.S.time;while(d){const k=Math.sign(d)*Math.min(15,Math.abs(d));A('turn',{d:k});d-=k}A('clutch');chk(g.S.gate,'gate');
 const lp=levPath(P);chk(lp&&lp.length>=2,'lev '+lp);steps[lp?.length]=(steps[lp?.length]||0)+1;for(const i of lp||[])A('lev',{i});A('lev',{i:5});A('lev',{i:6});chk(g.S.sig,'sig');
 for(let i=0;i<4;i++)while(g.S.val[i]!=P.valSol[i])A('val',{i,d:P.valSol[i]-g.S.val[i]});while(g.S.coal<g.need()){A('coal');A('stoke')}A('ignite');chk(g.S.fire,'fire');
 const tgt=a=>{let n=0;const nr=x=>((x+180)%360+360)%360-180;while(n++<4000){const e=nr(a-g.S.tab);if(Math.abs(e)<.6&&Math.abs(g.tw)<.2)break;if(Math.abs(e)>Math.abs(g.tw)*.42+.5)A('push',{d:e});else delete g.push.a;g.tick(.05)}A('tlock')};
 tgt(-60);chk(g.S.lock,'lock');A('drive');T(8);chk(g.S.loco=='table','table');A('tlock');tgt(0);A('drive');T(27);chk(g.S.loco=='plat','plat '+g.S.loco);
 for(const i of P.mel)A('bell',{i});chk(g.S.bellok,'bell');A('take',{k:'crank'});A('fit');while(DEST[g.S.dest]!='그믐')A('dest',{d:1});A('destset');chk(g.S.destok,'dest');A('take',{k:'can'});A('slotmail');chk(g.S.permit,'permit');chk(g.open()[0]=='board','board');A('board');chk(!g.S.end,'voice');T(18);A('board');chk(g.S.end,'end');
 // 건너뛰기만으로도 끝나는지
 if(seed<200){const k=new Game(seed,an);k.join('a','a',0,0);let n=0;while(n++<40){const o=k.open()[0];if(o=='board')break;k.act('a',{t:'solve',q:o});for(let i=0;i<600;i++)k.tick(.05)}k.act('a',{t:'board',p:[0,0,0]});chk(k.S.end,'skip')}}
console.log('bad',bad,'지렛대 최소 수',steps);

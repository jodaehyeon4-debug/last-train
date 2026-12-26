// 놀이 규칙. 그림을 모르는 순수한 계산이라 방장 기기와 시험 봇이 함께 쓴다
export const STN = ['초승', '상현', '보름', '하현', '등대', '포구', '염전', '모래톱', '눈꽃', '온천', '솔고개', '방앗간'];
export const DEST = ['회송', '초승', '등대', '보름', '온천', '염전', '상현', '그믐', '포구', '눈꽃', '솔고개', '삭', '만월', '하현'];
const LET = [ // [받는 역, 겉봉]
  [4, '파란 노선 북쪽 끝.\n밤마다 불빛이 도는 동네로\n보내 주세요.'], [1, '달빛선에서 파란 노선으로\n갈아타는 역.\n역 앞 우산 가게.'], [2, '달빛선에서 초록 노선으로\n갈아타는 역.\n둥근 광장 빵집.'],
  [6, '파란 노선으로 갈아타고\n남쪽으로 딱 한 정거장.\n하얀 창고 앞.'], [10, '초록 노선 남쪽 방향,\n굴을 막 빠져나오면\n보이는 첫 역.'], [5, '등대에서 오는 길,\n긴 다리를 건너기\n바로 전 역.'],
  [9, '초록 노선에서\n눈 오는 종점 바로 옆 역.\n김이 나는 집.'], [11, '보름역에서 초록 노선을 타고\n남쪽으로 두 정거장.\n물레 소리 나는 집.'], [7, '초승역에서 떠나\n한 번만 갈아타고,\n파란 노선 남쪽 끝까지.'], [0, '달빛선이 처음\n떠나는 역.\n역 앞 첫달 여관.'], [8, '초록 노선 북쪽 끝.\n장갑을 꼭 끼고\n배달해 주세요.']];
export const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const shuf = (a, r) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
export const hm = m => String(Math.floor(m / 60) % 24).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0');
export function gen(seed) {
  const r = rng(seed), ri = (a, b) => a + Math.floor(r() * (b - a + 1)), P = { seed };
  // 1 전등: 스위치마다 등 두셋을 뒤집는다. 반드시 풀리는 짝만
  for (; ;) { const w = [0, 1, 2, 3, 4, 5].map(i => { const n = ri(2, 3), s = new Set([i]); while (s.size < n) s.add(ri(0, 5)); return [...s].reduce((a, b) => a | 1 << b, 0); }); const m = [...w]; let rk = 0; for (let b = 0; b < 6; b++) { const k = m.findIndex((x, i) => i >= rk && x >> b & 1); if (k < 0) break;[m[rk], m[k]] = [m[k], m[rk]]; for (let i = 0; i < 6; i++) if (i != rk && m[i] >> b & 1) m[i] ^= m[rk]; rk++; } if (rk < 6) continue; const on = shuf([0, 1, 2, 3, 4, 5], r).slice(0, ri(3, 4)); let l = 63; for (const i of on) l ^= w[i]; if (l == 63 || l == 0) continue; P.wire = w; P.lamp0 = l; P.lampSol = on; break; }
  // 2 출발 안내판
  { const t = [ri(1250, 1258), ri(1265, 1278), ri(1284, 1298), ri(1304, 1318), ri(1324, 1338), ri(1344, 1362), ri(1368, 1385)]; let k = shuf(['특급', '특급', '특급', '완행', '완행', '급행', '급행'], r); const last = k.lastIndexOf('특급'); if (last == 6) [k[6], k[k.indexOf('급행')]] = ['급행', '특급']; const d = shuf([0, 1, 2, 4, 5, 6, 7, 8, 9, 10, 11], r); P.board = t.map((m, i) => [hm(m), k[i], STN[d[i]], String(ri(1, 3)), ri(0, 3) ? '출발함' : '지연']); P.board.push(['23:59', '막차', '???', '1', '발 묶임']); const e = P.board.filter(x => x[1] == '특급').pop(); e[4] = '출발함'; P.code = e[0].replace(':', ''); }
  // 3 짐
  for (; ;) { const w = shuf([5, 6, 7, 8, 9, 11, 12, 13, 14, 16, 17, 18, 19], r).slice(0, 6), c = {}; for (let a = 0; a < 6; a++) for (let b = a + 1; b < 6; b++) for (let d = b + 1; d < 6; d++) { const s = w[a] + w[b] + w[d]; (c[s] ||= []).push([a, b, d]); } const u = Object.entries(c).filter(x => x[1].length == 1); if (u.length < 6) continue; const k = u[ri(2, u.length - 3)]; P.bagW = w; P.bagT = +k[0]; P.bagSol = k[1][0]; break; }
  // 4 편지
  P.let = shuf(LET, r).slice(0, 5);
  // 6 시계 처음 시각
  P.time0 = ri(120, 600);
  // 7 신호소: 막힌 구간
  P.block = [[5], [1, 4], [2]][ri(0, 2)]; P.lev0 = [[1, 0, 1, 1, 1], [0, 1, 1, 0, 1], [0, 1, 0, 1, 0]][P.block[0] == 5 ? 1 : P.block[0] == 1 ? 1 : 0];
  // 8 배관
  P.valSol = [ri(1, 4), ri(1, 4), ri(1, 4), ri(1, 4)]; P.gauge = gauges(P.valSol); do P.val0 = [ri(0, 4), ri(0, 4), ri(0, 4), ri(0, 4)]; while (P.val0.some((v, i) => v == P.valSol[i]));
  P.tab0 = [15, 45, 75, 105][ri(0, 3)] + ri(-6, 6);
  // 10 종: 여섯 번. 바로 앞과 같은 종은 없음
  P.mel = []; while (P.mel.length < 6) { const b = ri(0, 4); if (b != P.mel[P.mel.length - 1]) P.mel.push(b); } if (new Set(P.mel).size < 4) { const q = shuf([0, 1, 2, 3, 4], r); P.mel = [...q, q[ri(0, 3)]]; }
  P.dest0 = [1, 3, 9, 11][ri(0, 3)];
  return P;
}
export const gauges = v => [v[0], v[0] + v[1], v[1] + v[2], v[2] + v[3]];
export const BELLSZ = [1, 0, 3, 2, 4];  // 종마다 크기 순서(0이 가장 작고 소리가 높다)
export const AXSOL = ['L', 'S', 'M'];
export const LTAB = -60, LOUT = 180;
export const BAGH = [.5, .42, .56, .5, .36, .46];
// 선로 그림: 구간 → 지나는 길
export function route(l) { const s = [0]; let ok = false; if (!l[0]) { s.push(1); if (!l[2]) s.push(5); else return { s, ok }; } else { s.push(2); if (!l[1]) { s.push(3); if (l[2]) s.push(5); else return { s, ok }; } else s.push(4); } const viaC = s.includes(4); if (viaC != !!l[3]) return { s, ok }; s.push(6); if (l[4]) { s.push(8); return { s, ok }; } s.push(7); return { s, ok: true }; }
export function levFree(l, i) { if (i < 5 && l[5]) return '6번 잠금쇠가 걸려 있다.'; if (i == 1 && !l[0]) return '2번은 1번을 당겨 두어야 움직인다.'; if (i == 2 && l[1]) return '3번은 2번을 밀어 두어야 움직인다.'; if (i == 3 && !l[4]) return '4번은 5번을 당겨 둔 동안에만 움직인다.'; if (i == 5 && l[6]) return '신호를 올린 뒤에는 풀 수 없다.'; return ''; }
// 잠든 손님 여섯의 자리 [x, y, z, 보는 쪽], 잃어버린 물건 여덟의 처음 자리(뒤의 둘은 임자가 없다)
export const PASP = [[-6.67, 0, 14.72, Math.PI], [8, 0, 14.72, Math.PI], [-14.5, 0, 7.28, 0], [15.83, 0, 7.28, 0], [14.5, 0, -3.28, Math.PI], [-27, 0, -3.28, Math.PI]];
export const LOSTP = [[20.3, 0, 21.9, .5], [-26.05, .885, 13.95, 1.2], [7.5, 5.885, 38.55, .4], [-37.6, 6.075, -31.8, .3], [2.0, .945, -47.3, .4], [9.6, .485, -27.78, 2.9], [38.9, .55, -3.28, .15], [-26.4, .9, .8, .3]];
const d2 = (a, b) => Math.hypot(a[0] - b[0], a[2] - b[2]);
const norm = a => ((a + 180) % 360 + 360) % 360 - 180;
const SC = [-39.5, 8.5];
export class Game {
  constructor(seed, an) { this.an = an; this.P = gen(seed); this.ev = []; const P = this.P; this.S = { v: 1, seed, el: 0, pl: {}, hold: {}, lamp: P.lamp0, sw: [0, 0, 0, 0, 0, 0], power: 0, door: 0, bags: P.bagW.map((w, i) => { const b = an['bag' + i]; return { p: [...b.p], ry: b.ry }; }), cage: 0, let: P.let.map((x, i) => ({ s: -1, i })), lett: 0, gear: { L: { at: 'cage' }, S: { at: 'dead' }, M: { at: 'case' } }, run: 0, time: P.time0, gate: 0, lev: [...P.lev0, 0, 0], val: [...P.val0], coal: 0, fire: 0, tab: P.tab0, lock: 0, loco: 'stall', lt: 0, bell: [], bellok: 0, crank: 0, dest: P.dest0, destok: 0, can: 0, permit: 0, board: {}, end: 0, notes: [], hint: {}, hn: 0, sc: 0, pas: [0, 0, 0, 0, 0, 0], lost: LOSTP.map(() => ({})) }; this.tw = 0; this.push = {}; }
  static from(S, an) { const g = new Game(S.seed, an); g.S = S; if (!S.tut) { S.pas ||= [0, 0, 0, 0, 0, 0]; S.lost ||= LOSTP.map(() => ({})); } return g; }
  e(k, o) { this.ev.push({ k, ...o }); }
  say(pid, m) { this.e('say', { to: pid, m }); }
  note(n, pid) { if (!this.S.notes.includes(n)) { this.S.notes.push(n); this.e('note', { n, by: pid }); } }
  np() { return Math.max(1, Object.values(this.S.pl).filter(p => p.on).length); }
  join(pid, n, c, a) { this.S.pl[pid] = { n, c, a, on: 1 }; }
  leave(pid, pos) { const p = this.S.pl[pid]; if (p) p.on = 0; if (this.S.hold[pid]) this.drop(pid, pos || [0, 0, 8], 0); delete this.S.board[pid]; delete this.push[pid]; if (this.S.permit) this.chkEnd(); }
  held(pid) { return this.S.hold[pid] || ''; }
  isHeld(k) { return Object.values(this.S.hold).includes(k); }
  weigh() { const S = this.S; let w = 0, n = 0; S.bags.forEach((b, i) => { if (!this.isHeld('bag' + i) && b.on) { w += this.P.bagW[i]; n++; } }); return [w, n]; }
  safe(p) { return Array.isArray(p) && p.length == 3 && p.every(x => typeof x == 'number' && Number.isFinite(x) && Math.abs(x) < 130); }
  // 여럿이 할 때 답 보기와 건너뛰기는 절반이 넘게 눌러야 된다
  agree(pid, k, m) { const S = this.S, need = Math.floor(this.np() / 2) + 1; if (need < 2) return true; let v = S.vote; if (!v || v.k != k || S.el - v.t > 90) v = { k, ids: [], t: S.el }; if (v.ids.includes(pid)) return false; v = { ...v, ids: [...v.ids, pid] }; if (v.ids.filter(i => S.pl[i]?.on).length >= need) { S.vote = null; return true; } S.vote = v; this.e('vote', { n: S.pl[pid]?.n, c: S.pl[pid]?.c, q: k.slice(1), s: k[0], need: need - v.ids.length }); return false; }
  drop(pid, p, ry) {
    const S = this.S, k = S.hold[pid]; if (!k) return; delete S.hold[pid]; p = (p || [0, 0, 8]).map(x => Math.round(x * 100) / 100);
    if (k.startsWith('bag')) { const b = S.bags[+k[3]]; b.p = p; b.ry = Math.round((ry || 0) * 100) / 100; b.on = Math.max(Math.abs(p[0] - SC[0]), Math.abs(p[2] - SC[1])) < 1.15 ? 1 : 0; this.e('s', { n: 'thud', p }); this.weighChk(p); }
    else if (k.startsWith('gear')) { S.gear[k[4]] = { at: 'floor', p, ry }; this.e('s', { n: 'clang', p }); }
    else if (k.startsWith('let')) { const l = S.let[+k[3]]; l.s = -1; l.p = p; this.e('s', { n: 'paper', p }); }
    else if (k.startsWith('los')) { S.lost[+k[3]] = { p, ry: Math.round((ry || 0) * 100) / 100 }; this.e('s', { n: 'lift', p }); }
    else if (k == 'crank') { S.crank = { p }; this.e('s', { n: 'clang', p }); } else if (k == 'can') { S.can = { p }; this.e('s', { n: 'clang', p }); }
  }
  weighChk(p) { const S = this.S, [w, n] = this.weigh(); if (!S.cage && n == 3 && w == this.P.bagT) { S.cage = 1; this.e('s', { n: 'cage', p: this.an.cage.p }); this.e('done', { t: 'bags' }); } }
  chkEnd() { const S = this.S, on = Object.entries(S.pl).filter(([, p]) => p.on).map(x => x[0]); if (!S.end && on.length && on.every(i => S.board[i])) { S.end = 1; S.et = S.el; this.e('end', {}); } }
  act(pid, a) {
    const S = this.S, P = this.P, h = this.held(pid), an = this.an, at = n => an[n]?.p; if (S.end || !a || typeof a != 'object') return; if (a.p != null && !this.safe(a.p)) return; for (const k of ['k', 'n', 'q']) if (a[k] != null && typeof a[k] != 'string') return; a.ry = Number.isFinite(a.ry) ? +a.ry : 0;
    switch (a.t) {
      case 'sw': { const i = a.i | 0; if (S.power || i < 0 || i > 5) return; S.sw[i] ^= 1; S.lamp ^= P.wire[i]; this.e('s', { n: 'switch', p: at('sw' + i) }); if (S.lamp == 63) this.say(0, '여섯 등이 모두 희미하게 켜졌다. 이제 아래 빨간 손잡이!'); break; }
      case 'main': if (S.power) return; if (S.lamp != 63) { this.e('s', { n: 'fuse', p: at('main') }); this.say(pid, '퍽! 불꽃만 튄다. 등 여섯 개가 모두 켜져 있어야 한다.'); return; } S.power = 1; S.pt = S.el; this.e('s', { n: 'power', p: at('main') }); this.e('done', { t: 'lights' }); break;
      case 'code': if (S.door || !S.power) return; if (String(a.c) == P.code) { S.door = 1; this.e('s', { n: 'unlock', p: at('door0') }); this.e('done', { t: 'code' }); } else { this.e('s', { n: 'lockno', p: at('door0') }); this.say(pid, '자물쇠가 꿈쩍도 하지 않는다.'); } break;
      case 'take': { const k = a.k; if (h) { this.drop(pid, a.p, a.ry); } if (this.isHeld(k)) return this.say(pid, '다른 사람이 들고 있다.');
        if (/^bag[0-5]$/.test(k)) { if (!S.door) return; S.bags[+k[3]].on = 0; } else if (/^let[0-4]$/.test(k)) { if (!S.door || S.lett) return; S.let[+k[3]].s = -1; this.note('l' + k[3], pid); } else if (/^gear[LSM]$/.test(k)) { const g = S.gear[k[4]]; if (S.run) return; if (g.at == 'cage' && !S.cage || g.at == 'dead' && !S.lett || g.at == 'case' && !S.power) return; if (g.at == 'cage') this.note('w1', 0); if (g.at == 'dead') this.note('w2', 0); g.at = 'hand'; } else if (k == 'crank') { if (!S.bellok || S.crank == 2) return; S.crank = 1; } else if (k == 'can') { if (!S.can || S.permit) return; S.can = 1; this.note('w3', pid); } else if (/^los[0-7]$/.test(k)) { if (!S.lost || S.pas[+k[3]]) return; } else return;
        S.hold[pid] = k; if (k.startsWith('bag')) this.weighChk(); this.e('s', { n: k[0] == 'l' ? 'paper' : k[0] == 'b' ? 'lift' : 'clink', p: a.p }); break; }
      case 'drop': if (h == 'coal') { delete S.hold[pid]; this.e('s', { n: 'coal', p: a.p }); } else if (this.safe(a.p || [])) this.drop(pid, a.p, a.ry); break;
      case 'slot': { const s = a.i | 0; if (!h.startsWith('let') || s < 0 || s > 11) return; const i = +h[3], j = S.let.findIndex(l => l.s == s); delete S.hold[pid]; if (j >= 0) { S.let[j].s = -1; S.hold[pid] = 'let' + j; this.note('l' + j, pid); this.say(pid, '칸에 있던 편지와 바꾸어 들었다.'); } S.let[i].s = s; delete S.let[i].p; this.e('s', { n: 'paper', p: at('slot' + s) }); break; }
      case 'sortbell': { if (S.lett) return; const n = S.let.filter(l => l.s >= 0).length, ok = S.let.filter((l, i) => l.s == P.let[i][0]).length; if (ok == 5) { S.lett = 1; this.e('s', { n: 'ding', p: at('sortbell') }); this.e('s', { n: 'drawer', p: at('sortbell') }); this.e('done', { t: 'letters' }); } else { this.e('s', { n: 'ding', p: at('sortbell') }); this.say(0, n < 5 ? `땡! 아직 ${n}통뿐이다. 다섯 통을 모두 넣고 치자.` : `땡! 다섯 통 가운데 ${ok}통이 제자리다.`); } break; }
      case 'ax': { const i = a.i | 0; if (i < 0 || i > 2 || S.run) return; const cur = 'LSM'.split('').find(g => S.gear[g].at == 'ax' + i); if (h.startsWith('gear')) { if (cur) return this.say(pid, '이미 톱니가 끼워져 있다. 먼저 빼야 한다.'); S.gear[h[4]] = { at: 'ax' + i }; delete S.hold[pid]; this.e('s', { n: 'gear', p: at('ax' + (i + 1)) }); } else if (cur && !h) { S.gear[cur] = { at: 'hand' }; S.hold[pid] = 'gear' + cur; this.e('s', { n: 'clink', p: at('ax' + (i + 1)) }); } break; }
      case 'clutch': { if (S.gate) return; if (!S.run) { const ok = AXSOL.every((g, i) => S.gear[g].at == 'ax' + i); if (!ok) { const n = 'LSM'.split('').filter(g => S.gear[g].at.startsWith('ax')).length; this.e('s', { n: 'grind', p: at('clutch') }); return this.say(pid, n < 3 ? `헛돈다. 빈 축이 ${3 - n}개 있다.` : '끼기긱. 톱니끼리 닿지 않거나 서로 부딪친다. 순서를 바꿔 보자.'); } S.run = 1; this.e('s', { n: 'clockrun', p: at('ax2') }); this.e('done', { t: 'gears' }); return; }
        if (S.time % 720 == 713) { S.time = 1433; S.gate = 1; S.gt = S.el; this.e('s', { n: 'gong', p: at('clock') }); this.e('done', { t: 'time' }); } else { this.e('s', { n: 'clunk', p: at('clutch') }); this.say(pid, `지금 시곗바늘로는 아무 일도 일어나지 않는다.`); } break; }
      case 'turn': if (!S.run || S.gate) return; { const d = Math.max(-15, Math.min(15, a.d | 0)); S.time = ((S.time + d) % 1440 + 1440) % 1440; } break;
      case 'lev': { const i = a.i | 0; if (!S.gate || i < 0 || i > 6 || S.lev[6] && i != 6 || S.sig) return; const L = S.lev, w = levFree(L, i); if (w) { this.e('s', { n: 'clunk', p: at('lev' + i) }); return this.say(pid, w); } if (i == 5 && !L[5] && !route(L).ok) { this.e('s', { n: 'clunk', p: at('lev5') }); return this.say(pid, '길이 1번 승강장까지 이어져야 잠글 수 있다.'); } if (i == 6) { if (!L[5]) { this.e('s', { n: 'clunk', p: at('lev6') }); return this.say(pid, '먼저 6번으로 길을 잠가야 한다.'); } const r = route(L).s; if (P.block.some(b => r.includes(b))) { this.e('s', { n: 'alarm', p: at('lev6') }); return this.say(0, '따르릉! 그 길에는 손수레가 서 있다. 창밖 구간 번호를 확인하자.'); } L[6] = 1; S.sig = 1; this.e('s', { n: 'signal', p: at('lev6') }); this.e('done', { t: 'signal' }); return; } L[i] ^= 1; this.e('s', { n: 'lever', p: at('lev' + i) }); break; }
      case 'val': { const i = a.i | 0, d = a.d < 0 ? -1 : 1; if (!S.gate || S.fire || i < 0 || i > 3) return; const v = S.val[i] + d; if (v < 0 || v > 4) { this.e('s', { n: 'clunk', p: at('valve' + i) }); return; } S.val[i] = v; this.e('s', { n: 'valve', p: at('valve' + i) }); break; }
      case 'give': { const i = a.i | 0; if (!S.pas || i < 0 || i > 5 || S.pas[i] || !h.startsWith('los')) return; this.note('z' + i, 0); if (+h[3] != i) { this.e('s', { n: 'lift', p: a.p }); return this.say(pid, '잠결에 고개를 젓는다. 이 손님 물건이 아닌 모양이다.'); } delete S.hold[pid]; S.pas[i] = 1; this.note('y' + i, 0); this.e('wake', { i, n: S.pas.reduce((x, y) => x + y, 0) }); break; }
      case 'coal': if (!S.gate || S.fire || h == 'coal') return; if (h) this.drop(pid, a.p, a.ry); S.hold[pid] = 'coal'; this.e('s', { n: 'coal', p: at('coal') }); break;
      case 'stoke': if (h != 'coal') return; delete S.hold[pid]; if (S.coal >= this.need()) return this.say(pid, '화실은 이미 가득 찼다.'); S.nc = this.need(); S.coal++; this.e('s', { n: 'coal', p: a.p }); if (S.coal == this.need()) this.say(0, '화실에 석탄이 가득 찼다.'); break;
      case 'ignite': { if (S.fire || !S.gate) return; if (S.coal < this.need()) return this.say(pid, `화실에 석탄이 모자란다. (${S.coal}/${this.need()}삽)`); const g = gauges(S.val); if (g.some((x, i) => x != P.gauge[i])) { this.e('s', { n: 'hissno', p: a.p }); return this.say(pid, '압력이 명판과 달라 불이 꺼진다. 계기판을 맞추자.'); } S.fire = 1; S.ft = S.el; this.e('s', { n: 'fire', p: a.p }); this.e('done', { t: 'steam' }); break; }
      case 'push': this.push[pid] = [a.d < 0 ? -1 : 1, .25]; break;
      case 'tlock': if (!S.fire) return this.say(pid, '기관차가 먼저 살아나야 한다.'); if (S.lm) return; if (S.lock) { S.lock = 0; this.e('s', { n: 'lever', p: a.p }); } else { const r = Math.round(S.tab / 30) * 30; if (Math.abs(norm(S.tab - r)) < 2.5) { S.tab = norm(r); this.tw = 0; S.lock = 1; this.e('s', { n: 'unlock', p: a.p }); } else { this.e('s', { n: 'clunk', p: a.p }); this.say(pid, '선로와 어긋나 있어 잠기지 않는다.'); } } break;
      case 'drive': { if (!S.fire || S.lm) return; const al = x => S.lock && Math.abs(norm(S.tab - x)) < 1; if (S.loco == 'stall') { if (!(al(LTAB) || al(LTAB + 180))) { this.e('s', { n: 'whistle', p: a.p }); return this.say(pid, '전차대 선로가 기관차 앞에 맞춰져 잠겨 있어야 한다.'); } S.loco = 'on'; S.lm = 1; S.lt = S.el; S.tabd = al(LTAB) ? 0 : 180; this.e('s', { n: 'chug', p: a.p }); } else if (S.loco == 'table') { const f = norm(S.tab + (S.tabd ? 0 : 180)); if (!S.lock || Math.abs(norm(f - LOUT)) > 1) { this.e('s', { n: 'whistle', p: a.p }); return this.say(pid, Math.abs(norm(f)) < 1 && S.lock ? '기관차 꽁무니가 문을 보고 있다. 반 바퀴 더 돌리자.' : '기관차 앞머리를 서쪽 큰 문에 맞추고 잠가야 한다.'); } if (!S.sig) { this.e('s', { n: 'whistle', p: a.p }); return this.say(pid, '문밖 신호가 붉다. 신호소에서 길을 열어야 한다.'); } S.loco = 'out'; S.lm = 1; S.lt = S.el; this.e('s', { n: 'chug', p: a.p }); this.e('done', { t: 'table' }); } break; }
      case 'tele': if (!S.gate) return; this.note('tele', pid); this.e('tele', { m: P.mel, p: at('telegraph') }); break;
      case 'bell': { const i = a.i | 0; if (!S.gate || i < 0 || i > 4) return; this.e('s', { n: 'bell' + BELLSZ[i], p: at('bell' + i), b: i }); if (S.bellok) return; S.bell.push(i); const n = S.bell.length; if (S.bell[n - 1] != P.mel[n - 1]) { S.bell = i == P.mel[0] ? [i] : []; this.e('bellno', { a: S.bell.length }); } else if (n == 6) { S.bellok = 1; S.crank = 3; this.e('s', { n: 'ding', p: at('telegraph') }); this.e('done', { t: 'bells' }); } break; }
      case 'fit': if (h != 'crank') return; delete S.hold[pid]; S.crank = 2; this.e('s', { n: 'unlock', p: a.p }); break;
      case 'dest': if (S.crank != 2 || S.destok) return; S.dest = (S.dest + (a.d < 0 ? -1 : 1) + DEST.length) % DEST.length; S.dt = S.el; this.e('s', { n: 'blind', p: a.p }); break;
      case 'destset': if (S.crank != 2 || S.destok) return; if (DEST[S.dest] == '그믐') { S.destok = 1; this.e('s', { n: 'unlock', p: a.p }); this.e('done', { t: 'dest' }); } else { S.crank = { p: [8.6, .95, -11.4] }; this.e('s', { n: 'clang', p: a.p }); this.say(0, '덜컹. 손잡이가 튕겨 나왔다. 이 막차가 가야 할 곳이 아니다.'); } break;
      case 'slotmail': if (h != 'can') return; delete S.hold[pid]; S.can = 2; S.permit = 1; S.mt = S.el; this.e('s', { n: 'mail', p: at('mailslot') }); this.e('done', { t: 'mail' }); break;
      case 'board': if (!this.ready()) return this.say(pid, this.why()); if (S.hold[pid]) this.drop(pid, a.p, 0); S.board[pid] ? delete S.board[pid] : S.board[pid] = 1; this.e('s', { n: 'step', p: a.p }); this.chkEnd(); break;
      case 'note': if (/^([a-z]{1,6}|[a-z]\d)$/.test(a.n || '') && S.notes.length < 60) this.note(a.n, pid); break;
      case 'hint': { const o = this.open(); const q = o.includes(a.q) ? a.q : o[0]; if (!q) return; const n = S.hint[q] || 0; if (n == 2 && !this.agree(pid, 'h' + q)) return; if (n < 3) { S.hint[q] = n + 1; S.hn++; } this.e('hint', { q }); break; }
      case 'solve': { const o = this.open(); if (o.includes(a.q) && a.q != 'board' && this.agree(pid, 's' + a.q)) this.skip(a.q); break; }
    }
  }
  need() { return this.S.nc || Math.min(6, 2 + this.np()); }
  ready() { const S = this.S; return S.loco == 'plat' && S.destok && S.permit && S.el - (S.mt || 0) > 17; }
  why() { const S = this.S; return S.loco != 'plat' ? '기관차가 아직 붙지 않았다.' : !S.destok ? '행선지가 맞지 않는 열차는 떠날 수 없다.' : !S.permit ? '역장의 허가가 아직 없다.' : '역장의 방송이 끝나면 탈 수 있다.'; }
  // 지금 풀 수 있는 문제
  open() { const S = this.S, o = []; if (!S.power) return ['lights']; if (!S.door) return ['code']; if (!S.gate) { if (!S.cage && !S.run) o.push('bags'); if (!S.lett && !S.run) o.push('letters'); if (!S.run) o.push('gears'); else o.push('time'); return o; } if (!S.fire) o.push('steam'); if (!S.sig) o.push('signal'); if (!S.bellok) o.push('bells'); if (S.fire && !['out', 'plat'].includes(S.loco) && !(S.loco == 'table' && !S.sig && S.lock && Math.abs(norm(S.tab + (S.tabd ? 0 : 180) - LOUT)) < 1)) o.push('table'); if (S.bellok && !S.destok) o.push('dest'); if ((S.can || S.loco == 'plat' && S.destok) && !S.permit) o.push('mail'); if (!o.length) o.push('board'); return o; }
  // 막혔을 때 한 문제를 대신 풀어 줌
  skip(q) {
    const S = this.S, P = this.P, rel = f => { for (const k in S.hold) if (f(S.hold[k])) delete S.hold[k]; }; S.hn += 3;
    if (q == 'lights') { S.lamp = 63; S.power = 1; S.pt = S.el; this.e('s', { n: 'power', p: this.an.main.p }); } if (q == 'code') { S.door = 1; this.e('s', { n: 'unlock', p: this.an.door0.p }); } if (q == 'bags') S.cage = 1; if (q == 'letters') { rel(k => k.startsWith('let')); P.let.forEach((l, i) => S.let[i] = { s: l[0], i }); S.lett = 1; }
    if (q == 'gears') { rel(k => k.startsWith('gear')); this.note('w1', 0); this.note('w2', 0); AXSOL.forEach((g, i) => S.gear[g] = { at: 'ax' + i }); S.run = 1; } if (q == 'time') { S.time = 1433; S.gate = 1; S.gt = S.el; this.e('s', { n: 'gong', p: this.an.clock.p }); }
    if (q == 'steam') { rel(k => k == 'coal'); S.val = [...P.valSol]; S.coal = Math.max(S.coal, this.need()); S.fire = 1; S.ft = S.el; } if (q == 'signal') { S.lev = P.block[0] == 5 ? [1, 1, 0, 1, 0, 1, 1] : P.block[0] == 1 ? [1, 0, 1, 0, 0, 1, 1] : [0, 0, 0, 0, 0, 1, 1]; S.sig = 1; } if (q == 'bells') { S.bellok = 1; S.crank = 3; }
    if (q == 'table') { if (S.loco == 'stall' || S.loco == 'on') { S.tabd = 0; } S.lock = 1; S.tab = norm(LOUT - (S.tabd ? 0 : 180)); if (S.sig) { S.loco = 'out'; S.lm = 1; S.lt = S.el; } else { S.loco = 'table'; S.lm = 0; this.say(0, '기관차가 문을 보고 섰다. 신호소에서 길을 열면 운전실에서 몰고 나갈 수 있다.'); return; } } if (q == 'dest') { rel(k => k == 'crank'); S.crank = 2; S.dest = 7; S.destok = 1; this.note('w2', 0); } if (q == 'mail') { rel(k => k == 'can'); S.can = 2; this.note('w3'); S.permit = 1; S.mt = S.el; } this.e('done', { t: q, sk: 1 });
  }
  tick(dt) {
    const S = this.S; if (S.end) { S.el += dt; return; } S.el += dt;
    let p = 0; for (const k in this.push) { const q = this.push[k]; q[1] -= dt; if (q[1] <= 0) delete this.push[k]; else p += q[0]; }
    if (!S.lock && S.gate && !S.lm) { const mx = 9 + 3.5 * Math.min(4, Math.abs(p)); this.tw += p * 10 * dt; if (!p) this.tw *= Math.exp(-dt * 2.6); this.tw = Math.max(-mx, Math.min(mx, this.tw)); if (Math.abs(this.tw) < .15 && !p) { this.tw = 0; const r = Math.round(S.tab / 30) * 30, d = norm(r - S.tab); if (Math.abs(d) < 3 && Math.abs(d) > .02) S.tab = norm(S.tab + d * Math.min(1, dt * 3)); } if (this.tw) S.tab = norm(S.tab + this.tw * dt); } else this.tw = 0;
    if (S.lm && S.loco == 'on' && S.el - S.lt > 7) { S.loco = 'table'; S.lm = 0; S.lock = 1; } if (S.loco == 'out' && S.el - S.lt > 26) { S.loco = 'plat'; S.lm = 0; this.e('s', { n: 'couple', p: [-24, 1, -14] }); }
    // 기관차의 증기가 승강장 배관까지 돌면 걸려 있던 우편 통이 떨어진다
    if (!S.can && S.loco == 'plat' && S.destok) { this.ct = (this.ct || 0) + dt; if (this.ct > 3) { this.ct = 0; S.can = 9; this.e('s', { n: 'mail', p: this.an.mailtube?.p || [17.28, 1.2, -1.5] }); this.say(0, '쿵. 1번 승강장 우편관에 무언가 떨어졌다.'); } }
    // 절반 넘게 탔으면 1분 뒤에 떠난다. 한 사람이 자리를 비워도 멈추지 않게
    const on = Object.keys(S.pl).filter(i => S.pl[i].on), n = on.filter(i => S.board[i]).length; const wait = n * 2 > on.length ? 60 : 180; if (n && n < on.length && n * 2 >= on.length) { if (S.bw != wait || !S.bc) { S.bc = S.el; S.bw = wait; this.say(0, `막차가 ${wait / 60}분 뒤에 떠난다. 아직 타지 않은 사람은 서두르자.`); } else if (S.el - S.bc > wait) { on.forEach(i => S.board[i] = 1); this.chkEnd(); } } else if (S.bc) S.bc = 0;
  }
  flush() { const e = this.ev; this.ev = []; return e; }
}
// 신호소 표시반 그림 자리 (0..1)
export const DIAG = { 0: [[.95, .25], [.82, .25]], 1: [[.82, .25], [.46, .25]], 2: [[.82, .25], [.72, .55]], 3: [[.72, .55], [.56, .55], [.46, .25]], 4: [[.72, .55], [.62, .82], [.38, .82], [.30, .55]], 5: [[.46, .25], [.38, .25], [.30, .55]], 6: [[.30, .55], [.20, .55]], 7: [[.20, .55], [.05, .55]], 8: [[.20, .55], [.12, .82], [.05, .82]] };
export const PTS = [[.82, .25], [.72, .55], [.46, .25], [.30, .55], [.20, .55]];
// 조차장에서 구간 번호판이 선 자리
export const YARD = { 1: [-70, -44.5], 2: [-62, -38.2], 3: [-78, -34], 4: [-68, -24.5], 5: [-90, -30] };

// 튜토리얼: 불 켜진 대합실에서 직접 해 보며 배운다. 본 게임의 문제나 답은 나오지 않는다
import * as T from 'three';
import { Game } from './game.js';
import { mkMat, sampleAmb } from './world.js';
import { simple, sign, paper, put, F } from './signs.js';
import * as A from './audio.js';
const V3 = T.Vector3, PI = Math.PI, NOTE = [16.5, 8.6], BAG = [12.5, 12.6], MARK = [8, 12.6], WHEEL = [4.6, 11.6], LOCK = [-7, 12.4], CODE = '4112';
export const TDOC = {
  t0: { t: '처음 온 역무원에게', k: '벽보', b: '이 역에는 읽을 것이 많습니다.\n한 번 읽은 쪽지는 수첩에 저절로 모이고,\n함께 하는 사람 모두가 봅니다.\n\n그러니 외우지 않아도 됩니다.\n\n다 읽었으면 Esc를 누르거나\n바깥을 눌러 닫으세요.' },
  t1: { t: '잠긴 가방의 꼬리표', k: '분실물 보관소', b: '번호는 네 자리.\n\n잃어버린 우산의 수와\n잃어버린 모자의 수를\n차례로 이어 쓴 것.\n\n(그 수는 동쪽 붉은 벽보에 있다)' },
  t2: { t: '임시 역무원증', k: '하현역', b: '이 사람은 오늘 밤\n하현역 어디든 다녀도 좋다.\n\n모르면 물어보고,\n막히면 수첩을 펴고,\n혼자 다 들지 말 것.' }
};
export class Tut {
  constructor(app) { this.a = app; this.i = -1; this.turn = 0; this.ran = 0; this.w = 0; const g = this.g = new Game(7, app.W.H.an), S = g.S; S.power = 1; S.lamp = 63; S.el = 99; S.pt = 1; S.time = 11 * 60 + 25; S.tut = 1; S.bags[0] = { p: [BAG[0], 0, BAG[1]], ry: .4 }; S.bags[5] = { p: [LOCK[0], 0, LOCK[1]], ry: -.3 }; g.act = (p, x) => this.act(p, x); this.open = 0; }
  // 연습용 규칙: 가방과 시계만 움직인다
  act(p, x) {
    const g = this.g, S = g.S, id = this.st()?.id; if (x.t == 'take' && x.k == 'bag0' && !S.hold[p]) { S.hold[p] = 'bag0'; g.e('s', { n: 'lift', p: x.p }); } else if (x.t == 'drop' && S.hold[p]) { g.drop(p, x.p, x.ry); const b = S.bags[0].p; this.put = Math.hypot(b[0] - MARK[0], b[2] - MARK[1]); if (id == 'carry' && this.put > 1.5) this.a.ui.say('바닥의 노란 동그라미 안에 내려놓아 보자.'); }
    else if (x.t == 'turn') S.time = ((S.time + Math.max(-15, Math.min(15, x.d | 0))) % 1440 + 1440) % 1440; else if (x.t == 'note') { if (!S.notes.includes(x.n)) S.notes.push(x.n); }
  }
  // 화면에 연습 물건 놓기
  build() {
    const a = this.a, pl = a.pl, s = pl.addS, amb = (o, y) => { const p = o.position; sampleAmb(a.W, 'hall', p.x, y, p.z, o.userData.amb.value); return o; }; const M = (m, geo, g, pos, rot) => { geo.setAttribute('c0', new T.BufferAttribute(new Uint8Array(geo.attributes.position.count * 3).fill(255), 3, true)); const mt = mkMat(m, 'dy', 'hall', { amb: g.userData.amb }), o = new T.Mesh(geo, mt); o.position.set(...pos); if (rot) o.rotation.set(...rot); g.add(o); return o; }; const G = () => { const g = new T.Group; g.userData = { zone: 'hall', amb: { value: [0, 1, 2, 3, 4, 5].map(() => new T.Color) } }; return g; };
    { const g = G(); g.position.set(NOTE[0], 0, NOTE[1]); g.rotation.y = -PI / 2; M('iron', new T.CylinderGeometry(.03, .03, 1.1, 12), g, [0, .55, 0]); M('iron', new T.CylinderGeometry(.24, .28, .05, 24), g, [0, .025, 0]); M('oak', new T.BoxGeometry(.66, .84, .05), g, [0, 1.42, 0]); const n = sign(.56, .74, 420, (x, w, h) => { paper(x, w, h); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#8c2f22'; x.font = `.066px ${F.d}`; x.fillText('처음 온 역무원에게', w / 2, .1); x.fillStyle = '#2d2415'; x.font = `700 .036px ${F.s}`; ['이 역에는', '읽을 것이 많습니다.', '', '한 번 읽은 쪽지는', '수첩에 저절로 모이고,', '함께 하는 사람', '모두가 봅니다.'].forEach((t, i) => x.fillText(t, w / 2, .22 + i * .065)); }); n.position.set(0, 1.42, .028); g.add(n); s(g); amb(g, 1.4); sampleAmb(a.W, 'hall', NOTE[0] - .4, 1.4, NOTE[1], n.userData.amb.value); }
    { const g = this.wg = G(); g.position.set(WHEEL[0], 0, WHEEL[1]); M('iron', new T.CylinderGeometry(.045, .07, 1.0, 14), g, [0, .5, 0]); M('iron', new T.CylinderGeometry(.26, .32, .06, 24), g, [0, .03, 0]); const w = this.wh = new T.Group; w.position.set(0, 1.08, -.06); g.add(w); w.userData = g.userData; M('brass', new T.TorusGeometry(.3, .026, 12, 40), w, [0, 0, 0]); M('brass', new T.CylinderGeometry(.055, .055, .08, 18), w, [0, 0, 0], [PI / 2, 0, 0]); for (let i = 0; i < 3; i++) M('brass', new T.CylinderGeometry(.014, .014, .6, 8), w, [0, 0, 0], [0, 0, i * PI / 3]); s(g); amb(g, 1.1); }
    // 길잡이 빛
    const beam = this.beam = new T.Group, mt = (fs, u = {}) => new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, blending: T.AdditiveBlending, uniforms: { t: { value: 0 }, k: { value: 1 }, ...u }, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform float t,k;varying vec2 u;void main(){' + fs + '}' }); const c = new T.Mesh(new T.CylinderGeometry(.62, .62, 3.2, 40, 1, true), mt('float a=pow(1.-u.y,2.2)*.42*(.8+.2*sin(t*2.5))*k;gl_FragColor=vec4(vec3(1.,.74,.3)*a,1.);')); c.position.y = 1.6; const r = new T.Mesh(new T.RingGeometry(.56, .66, 48), mt('gl_FragColor=vec4(vec3(1.,.74,.3)*(.75+.2*sin(t*2.5)),1.);')); r.rotation.x = -PI / 2; r.position.y = .025; beam.add(c, r); a.fx.scene.add(beam); this.arrow = document.createElement('div'); this.arrow.className = 'tag way'; a.ui.tags.append(this.arrow);
    const S = () => this.g.S, held = () => S().hold[a.me]; pl.ints = [
      { id: 'tnote', p: () => [NOTE[0] - .05, 1.42, NOTE[1]], r: .45, d: 3.2, l: () => '벽보 읽기', doc: 't0' },
      { id: 'tbag', p: () => { const b = S().bags[0].p; return [b[0], b[1] + .25, b[2]]; }, r: .42, d: 3.2, on: () => !held() && this.at('carry') >= 0, l: () => '가방 들기', a: { t: 'take', k: 'bag0' } },
      { id: 'turn', p: () => [WHEEL[0], 1.08, WHEEL[1]], r: .42, d: 3.2, on: () => this.st()?.id == 'turn', l: () => '바늘 앞으로 (누르고 있기)', l2: '바늘 뒤로', rep: 'turn' },
      { id: 'tlock', p: () => [LOCK[0], .3, LOCK[1]], r: .5, d: 3.2, on: () => this.at('lock') >= 0 && !this.open, l: () => this.st()?.id == 'code' ? '번호 맞추기' : '잠긴 가방 살펴보기', get doc() { return tut.st()?.id == 'code' ? '' : 't1'; }, ui: () => 'code' }]; const tut = this;
  }
  at(id) { const k = STEPS.findIndex(s => s.id == id); return this.i >= k ? this.i - k : -1; }
  st() { return STEPS[this.i]; }
  code(c) { if (c == CODE) { this.open = 1; A.sfx('unlock'); this.a.ui.close(); this.g.S.notes.push('t2'); this.a.ui.doc('t2'); } else { A.sfx('lockno'); this.a.ui.say('열리지 않는다. 우산 다음에 모자. 수첩의 사진을 다시 보자.'); } }
  next() { this.i++; this.w = 0; this.t0 = this.a.t; const s = this.st(); if (!s) return this.finish(); if (s.in) s.in(this); this.a.ui.coach(this.i, STEPS.length, s.t(this.a), s.d(this.a)); }
  frame(dt) {
    const a = this.a, s = this.st(), S = this.g.S; if (this.i < 0) { if ((this.w += dt) > 1.6) this.next(); return; } if (!s) return;
    this.turn += Math.abs(a.yaw - (this.ly ?? a.yaw)); this.ly = a.yaw; if (a.spd > 4.6) this.ran += a.spd * dt; this.wh.rotation.z = -S.time * .13;
    if (this.ok) { if ((this.w += dt) > .75) { this.ok = 0; this.next(); } } else if (s.ok(this, a)) { this.ok = 1; this.w = 0; A.sfx('note'); a.ui.coachOk(); } else if (!this.slow && a.t - this.t0 > 22 && s.h) { a.ui.coachMore(s.h(a)); this.slow = 1; } if (this.i != this.li) { this.li = this.i; this.slow = 0; }
    const p = s.p?.(this, a), v = !this.ok && p && !a.ui.open; this.beam.visible = !!v && !s.sky; if (v) { this.beam.position.set(p[0], 0, p[2]); const q = Math.min(1, Math.max(0, (Math.hypot(p[0] - a.pos.x, p[2] - a.pos.z) - 1.6) / 3.5)); this.beam.children.forEach(m => { m.material.uniforms.t.value = a.t; m.material.uniforms.k.value = .1 + .9 * q; }); } this.mark(v ? p : null, s.sky);
  }
  // 목표가 화면 밖이면 가장자리에 화살표
  mark(p, sky) { const e = this.arrow; if (!p) { e.style.display = 'none'; return; } const c = this.a.g.cam, v = new V3(p[0], sky ? p[1] : 1.9, p[2]), d = Math.hypot(p[0] - c.position.x, p[2] - c.position.z); v.applyMatrix4(c.matrixWorldInverse); const bh = v.z > 0; v.applyMatrix4(c.projectionMatrix); let x = v.x, y = v.y; if (bh) { x = -x; y = -y; } const o = bh || Math.abs(x) > .93 || Math.abs(y) > .86; if (o) { const k = Math.max(Math.abs(x) / .9, Math.abs(y) / .8, .001); x /= k; y /= k; } e.style.display = ''; e.textContent = (o ? (Math.abs(x) > .85 ? (x < 0 ? '◀ ' : '') : '') : '▼ ') + Math.round(d) + 'm' + (o && x > .85 ? ' ▶' : ''); e.style.transform = `translate(-50%,-50%) translate(${(x + 1) / 2 * innerWidth}px,${(1 - y) / 2 * innerHeight}px)`; }
  finish() { const a = this.a; a.pref.tut = 1; a.savePref(); A.sfx('done'); a.ui.coach(-1); a.ui.tutDone(); }
  end() { this.a.fx.scene.remove(this.beam); this.beam?.traverse(o => { o.geometry?.dispose(); o.material?.dispose(); }); this.arrow?.remove(); this.a.ui.coach(-1); }
}
const near = (a, p, r) => Math.hypot(a.pos.x - p[0], a.pos.z - p[2]) < r, tc = document.documentElement, T_ = a => document.body.classList.contains('tch');
const face = (a, p, ang) => { const c = a.g.cam, d = new V3(0, 0, -1).applyQuaternion(c.quaternion), q = new V3(...p).sub(c.position).normalize(); return d.angleTo(q) < ang; };
const W1 = [-5, 0, 13], W2 = [15, 0, 11], BD = [0, 9.35, 1.57], PO = [18, 2.9, .06];
export const STEPS = [
  { id: 'look', t: () => '둘러보기', d: a => T_() ? '화면 오른쪽을 손가락으로 밀어 역을 둘러보세요.' : '마우스를 움직여 역을 둘러보세요. 화면을 한 번 누르면 마우스가 붙어요.', in: q => q.turn = 0, ok: q => q.turn > 1.6 },
  { id: 'walk', t: () => '걷기', d: () => T_() ? '왼쪽 아래 동그라미를 밀어 노란 빛기둥까지 걸어가세요.' : '[W][A][S][D]로 노란 빛기둥까지 걸어가세요.', p: () => W1, ok: (q, a) => near(a, W1, 1.1) },
  { id: 'run', t: () => '달리기', d: () => T_() ? '오른쪽 달리기 단추를 누르고 다음 빛기둥까지 달려가세요.' : '[Shift]를 누른 채 다음 빛기둥까지 달려가세요. 넓은 역이라 달리면 편해요.', h: () => T_() ? '달리기 단추는 한 번 누르면 켜지고 다시 누르면 꺼져요.' : '걸어서 도착했다면 Shift를 누른 채 조금만 더 달려 보세요.', p: () => W2, in: q => q.ran = 0, ok: (q, a) => near(a, W2, 1.6) && q.ran > 5 || q.ran > 45 },
  { id: 'read', t: () => '읽기', d: () => T_() ? '벽보에 다가가 가운데 점을 맞추고 만지기를 누르세요. 읽은 뒤 닫으면 됩니다.' : '벽보에 다가가 가운데 점을 맞추고 [E]를 누르세요. 읽은 뒤 [Esc]로 닫습니다.', h: () => '만질 수 있는 것은 옅은 노란 점이 보이고, 점을 맞추면 고리로 바뀌어요.', p: () => [NOTE[0] - .9, 0, NOTE[1]], ok: (q, a) => a.S.notes.includes('t0') && !a.ui.open },
  { id: 'carry', t: () => '들고 옮기기', d: () => T_() ? '가방을 만져서 들고, 노란 동그라미 안에서 내려놓기를 누르세요.' : '가방을 [E]로 들고, 노란 동그라미 안에서 [Q]로 내려놓으세요.', h: () => '물건은 어디에 두어도 사라지지 않으니 마음 놓고 내려놓아도 돼요.', p: (q, a) => a.S.hold[a.me] ? [MARK[0], 0, MARK[1]] : [a.S.bags[0].p[0], 0, a.S.bags[0].p[2]], ok: (q, a) => !a.S.hold[a.me] && q.put < 1.5 },
  { id: 'turn', t: () => '돌리기', d: () => T_() ? '황동 바퀴에 점을 맞추고 만지기를 누르고 계세요. 벽의 큰 시계를 12시로 맞추고, 지나치면 거꾸로를 누르세요.' : '황동 바퀴에 점을 맞추고 [E]를 누르고 계세요. 벽의 큰 시계를 12시로 맞추고, 지나치면 [R]로 되돌리세요.', h: () => '길게 누를수록 빨라져요. 12시 가까이에서는 짧게 끊어 누르면 1분씩 움직입니다.', p: () => [WHEEL[0], 0, WHEEL[1]], ok: (q, a) => { const d = ((a.S.time % 720) + 720) % 720, e = Math.min(d, 720 - d); if (e <= 2 && !a.rep) { a.S.time = 720; return true; } return false; } },
  { id: 'lock', t: () => '단서 찾기', d: () => '잠긴 가방의 꼬리표를 읽어 보세요. 답은 대개 다른 곳에 있습니다.', p: () => [LOCK[0], 0, LOCK[1]], ok: (q, a) => a.S.notes.includes('t1') && !a.ui.open },
  { id: 'photo', t: () => '사진 찍기', d: () => T_() ? '동쪽 붉은 벽보 앞에서 위쪽의 사진 단추를 누르세요. 찍은 사진은 방에 있는 모두가 봅니다.' : '동쪽 붉은 벽보 앞에서 [P]로 사진을 찍으세요. 찍은 사진은 방에 있는 모두가 봅니다.', h: () => '벽보의 글자가 보일 만큼 다가가 정면으로 바라보고 찍으세요.', in: q => q.a.photos.length = 0, p: () => [PO[0], 0, 2.6], ok: (q, a) => { if (!a.photos.length) return false; if (Math.hypot(a.pos.x - PO[0], a.pos.z) < 8 && face(a, PO, .5)) return true; a.photos.length = 0; a.ui.say('벽보가 잘 보이게 조금 더 다가가 다시 찍자.'); return false; } },
  { id: 'book', t: () => '수첩', d: () => T_() ? '위쪽의 수첩을 열어 사진 칸을 확인하세요. 쪽지와 힌트도 여기 모입니다.' : '[Tab]으로 수첩을 열어 사진 칸을 확인하세요. 쪽지와 힌트도 여기 모입니다.', ok: (q, a) => { if (a.ui.open && a.ui.mo.book && a.ui.bt == 'ph') q.saw = 1; return q.saw && !a.ui.open; }, h: () => '수첩 위쪽의 사진 칸을 누른 뒤 닫으면 됩니다.' },
  { id: 'code', t: () => '잠긴 가방 열기', d: () => '가방으로 돌아가 네 자리 번호를 맞춰 보세요.', h: () => '우산의 수 두 자리, 모자의 수 두 자리를 이어 쓰세요. 사진은 수첩에서 다시 볼 수 있어요.', p: () => [LOCK[0], 0, LOCK[1]], ok: (q, a) => q.open && !a.ui.open },
  { id: 'ping', t: () => '가리키기', d: () => T_() ? '친구에게 어디인지 알려 줄 때는 가리키기를 씁니다. 북쪽 위 큰 안내판을 바라보고 가리키기를 누르세요.' : '친구에게 어디인지 알려 줄 때는 [G]를 씁니다. 북쪽 위 큰 안내판을 바라보고 누르세요.', sky: 1, p: () => BD, ok: (q, a) => { if (!a.pings.length) return false; return face(a, BD, .42) || (a.pings.forEach(p => p.e?.remove()), a.pings = [], false); } }
];

// 함께하는 사람들의 모습
import * as T from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { clone } from 'three/examples/jsm/utils/SkeletonUtils.js';
import { mkMat, Z, zoneAt, sampleAmb } from './world.js';
import { COL } from './ui.js';
const L = {}; const NM = ['m1', 'm2', 'f1'];
export const loadAv = () => Promise.all(NM.map(async n => { const g = await new GLTFLoader().loadAsync('assets/av/' + n + '.glb'); const b = new T.Box3().setFromObject(g.scene); g.k = 1.72 / (b.max.y - b.min.y); g.y = -b.min.y * g.k; L[n] = g; }));
const HAIR = ['#2a1d14', '#1a1412', '#5a3a22', '#7b5a38', '#26211f', '#8a4a2a', '#3a2a40', '#4a3020'];
const SKIN = ['#e3b08c', '#f0c7a4', '#d79a72', '#eebd98', '#c98a62', '#f2cfb0', '#e6b490', '#f0c4a6'];
export class Avatar {
  constructor(W, a, c, o = {}) {
    this.W = W; const s = L[NM[a] || 'm1']; this.root = new T.Group; const m = this.m = clone(s.scene); m.scale.setScalar(s.k); m.position.y = s.y; m.rotation.y = 0; this.root.add(m); this.amb = [0, 1, 2, 3, 4, 5].map(() => new T.Color(.2, .2, .2)); this.mats = [];
    m.traverse(q => { if (!q.isMesh) return; const f = mt => { const n = mt.name, t = new T.Color; const shirt = /shirt|suit|jacket|top|dress/i.test(n); if (shirt) t.set(o.coat || COL[c]).multiplyScalar(o.coat ? 1 : .8); else if (/hair|brow/i.test(n)) t.set(o.hair || HAIR[c]); else if (/skin/i.test(n)) t.set(o.skin || SKIN[c]); else t.copy(mt.color); const w = mkMat('_' + n, 'dy', 'hall', { amb: { value: this.amb } }); w.uniforms.tint.value.copy(t); w.uniforms.rough.value = /eye/i.test(n) ? .25 : /skin/i.test(n) ? .62 : .85; this.mats.push(w); return w; }; q.material = Array.isArray(q.material) ? q.material.map(f) : f(q.material); q.geometry.attributes.c0 ||= new T.BufferAttribute(new Uint8Array(q.geometry.attributes.position.count * 3).fill(255), 3, true); q.geometry.setAttribute('c0', q.geometry.attributes.c0); q.frustumCulled = false; });
    this.mx = new T.AnimationMixer(m); this.an = {}; for (const c of s.animations) { this.an[c.name] = this.mx.clipAction(c); } this.cur = 'Idle'; this.an.Idle?.play(); this.sp = 0; this.zn = '';
  }
  anim(n) { if (n == this.cur || !this.an[n]) return; this.an[this.cur]?.fadeOut(.2); this.an[n].reset().fadeIn(.2).play(); this.cur = n; }
  // 걷는 빠르기에 맞춰 발을 움직인다
  update(dt, sp, clap) { this.sp += (sp - this.sp) * Math.min(1, dt * 9); const v = this.sp; this.anim(clap ? 'Clapping' : v > 4.4 ? 'Run' : v > .35 ? 'Walk' : 'Idle'); if (this.an.Walk) this.an.Walk.timeScale = v / 1.5; if (this.an.Run) this.an.Run.timeScale = v / 5; this.mx.update(dt); const p = this.root.position, z = zoneAt(p.x, p.y + 1, p.z); if (z != this.zn) { this.zn = z; for (const m of this.mats) for (const k of ['k', 'env', 'fog', 'envL', 'es']) m.uniforms[k] = Z[z][k]; } sampleAmb(this.W, z, p.x, p.y + 1, p.z, this.amb); }
}

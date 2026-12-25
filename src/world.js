// 모형 묶음 읽기와 재질
import * as T from 'three';
import CUBEUV from 'three/src/renderers/shaders/ShaderChunk/cube_uv_reflection_fragment.glsl.js';
import MATS from '../out/mats.json';
export const V3 = T.Vector3;
const ZB = { hall: [[-24, 0, 0], [24, 19, 26]], mail: [[-54, 0, 0], [-24.7, 8, 26]], clock: [[-9, 5, 26.6], [9, 15, 40]], shed: [[-52, -1, -41], [50, 16, -.6]], tower: [[-49, 5.2, -33], [-35.5, 8.9, -22]], round: [[-16, 0, -91], [32, 15, -44]], end: [[-60, -1, 380], [60, 30, 440]] };
export const ZONES = Object.keys(ZB), zoneBox = ZB;
export const envC = { hall: [0, 5, 13], mail: [-39, 3, 12], clock: [0, 8, 35], shed: [0, 4.5, -17], tower: [-41, 7, -27.5], round: [8, 4, -67.5], end: [0, 3, 402] };
export const G = { time: { value: 0 }, lp: { value: [0, 1, 2, 3].map(() => new T.Vector4(0, -99, 0, 1)) }, lc: { value: [0, 1, 2, 3].map(() => new T.Color(0)) }, exposure: 1 };
export const Z = {}; for (const z of ZONES) Z[z] = { k: { value: new T.Vector2(1, 0) }, env: { value: null }, lm0: { value: null }, lm1: { value: null }, b0: { value: new V3(...ZB[z][0]) }, b1: { value: new V3(...ZB[z][1]) }, ec: { value: new V3(...envC[z]) }, fog: { value: new T.Vector4(.02, .03, .05, .006) }, em: { value: 1 }, envL: { value: .15 }, es: { value: 1 } };
const VS = `
uniform vec3 qo,qs;uniform vec2 us;attribute vec2 aL;attribute vec3 c0;attribute vec3 c1;varying vec3 vW;varying vec3 vN;varying vec2 vU;varying vec2 vL;varying vec3 vC;varying vec3 vC1;
#ifdef USE_SKINNING
#include <skinning_pars_vertex>
#endif
void main(){vec4 p=vec4(qo+position*qs,1.);vec3 n=normal;
#ifdef USE_SKINNING
{mat4 a=getBoneMatrix(skinIndex.x),b=getBoneMatrix(skinIndex.y),c=getBoneMatrix(skinIndex.z),d=getBoneMatrix(skinIndex.w);vec4 v=bindMatrix*p;p=bindMatrixInverse*(a*v*skinWeight.x+b*v*skinWeight.y+c*v*skinWeight.z+d*v*skinWeight.w);mat4 m=skinWeight.x*a+skinWeight.y*b+skinWeight.z*c+skinWeight.w*d;n=(bindMatrixInverse*m*bindMatrix*vec4(n,0.)).xyz;}
#endif
#ifdef USE_INSTANCING
p=instanceMatrix*p;n=mat3(instanceMatrix)*n;
#endif
vec4 w=modelMatrix*p;vW=w.xyz;vN=mat3(modelMatrix)*n;vU=uv*us;
#ifdef LM
vL=aL;
#endif
#ifdef VX
vC=c0;
#ifdef TWO
vC1=c1;
#endif
#endif
gl_Position=projectionMatrix*viewMatrix*w;}`;
const FS = `
#define ENVMAP_TYPE_CUBE_UV
#define CUBEUV_TEXEL_WIDTH ${1 / (3 * 7 * 16 * 1 > 3 * 128 ? 3 * 112 : 3 * 128)}
#define CUBEUV_TEXEL_HEIGHT ${1 / 512}
#define CUBEUV_MAX_MIP 7.0
#include <common>
${CUBEUV}
uniform vec3 tint;uniform float rough,metal,nsc;uniform sampler2D map,nmap;uniform vec2 k;uniform sampler2D env,lm0,lm1;uniform vec3 b0,b1,ec;uniform vec4 fog;uniform vec3 emis;uniform float envL,es;uniform vec4 lp[4];uniform vec3 lc[4];uniform vec3 amb[6];uniform float emk;
varying vec3 vW;varying vec3 vN;varying vec2 vU;varying vec2 vL;varying vec3 vC;varying vec3 vC1;
vec3 dec(vec3 c){return c*c*6.;}
void main(){
 vec3 V=cameraPosition-vW;float dist=length(V);V/=dist;vec3 Ng=normalize(vN);if(!gl_FrontFacing)Ng=-Ng;vec3 N=Ng;
 vec3 alb=tint;float ro=rough;
#ifdef CUT
 if(texture2D(map,vU).a<.5)discard;
#endif
#ifdef TEX
 alb*=texture2D(map,vU).rgb;vec3 nr=texture2D(nmap,vU).xyz;ro=clamp(nr.z*rough,.05,1.);
 {vec2 t=(nr.xy*2.-1.)*nsc*NSC;vec3 q0=dFdx(vW),q1=dFdy(vW);vec2 s0=dFdx(vU),s1=dFdy(vU);vec3 q1p=cross(q1,Ng),q0p=cross(Ng,q0);vec3 Tt=q1p*s0.x+q0p*s1.x,B=q1p*s0.y+q0p*s1.y;float d=max(dot(Tt,Tt),dot(B,B));float sc=d==0.?0.:inversesqrt(d);N=normalize(Ng+Tt*(t.x*sc)+B*(t.y*sc));}
#endif
 vec3 E;float ao=1.;
#ifdef LM
 E=dec(texture2D(lm0,vL).rgb)*k.x;
 #ifdef TWO
 E+=dec(texture2D(lm1,vL).rgb)*k.y;
 #endif
#else
 #ifdef VX
 E=dec(vC)*k.x;
 #ifdef TWO
 E+=dec(vC1)*k.y;
 #endif
 #else
 vec3 n2=N*N;E=n2.x*(N.x>0.?amb[0]:amb[1])+n2.y*(N.y>0.?amb[2]:amb[3])+n2.z*(N.z>0.?amb[4]:amb[5]);ao=mix(.25,1.,vC.r);
  #ifdef DY
  E*=ao;
  #endif
 #endif
#endif
#ifndef DY
 {vec3 L=normalize(vec3(.35,.8,.45));E*=clamp(1.+.9*(dot(N,L)-dot(Ng,L)),.3,1.7);}
#endif
 float nv=max(dot(N,V),.02);vec3 F0=mix(vec3(.04),alb,metal);vec3 dif=alb*(1.-metal);
 vec3 R=reflect(-V,N);
#ifdef BOXP
 {vec3 a=(b1-vW)/R,b=(b0-vW)/R;vec3 f=max(a,b);float d=min(min(f.x,f.y),f.z);R=vW+R*max(d,0.)-ec;}
#endif
 vec3 sp=textureCubeUV(env,normalize(R),ro).rgb;
 vec4 r=ro*vec4(-1.,-.0275,-.572,.022)+vec4(1.,.0425,1.04,-.04);float a4=min(r.x*r.x,exp2(-9.28*nv))*r.x+r.y;vec2 AB=vec2(-1.04,1.04)*a4+r.zw;
 float lE=dot(E,vec3(.3,.5,.2));float occ=clamp(lE/max(envL,.004),0.,1.25);occ=mix(occ,1.,.25*(1.-ro));
 vec3 c=dif*E+sp*(F0*AB.x+AB.y)*occ*es;
 for(int i=0;i<NL;i++){vec3 L=lp[i].xyz-vW;float d2=dot(L,L);float rr=lp[i].w;if(d2>rr*rr)continue;float d=sqrt(d2);L/=d;float at=1./(d2+.9);float w=1.-d2/(rr*rr);at*=w*w;float nl=max(dot(N,L),0.);vec3 H=normalize(L+V);float a=ro*ro;float nh=max(dot(N,H),0.);float q=nh*nh*(a*a-1.)+1.;float D=a*a/(3.1416*q*q);c+=lc[i]*at*nl*(dif+min(D,40.)*F0*.25/max(nv,.2));}
 c+=emis;
#ifdef EMAP
 c+=texture2D(map,vU).rgb*emk;
#endif
#ifdef GHOST
 float gh=GHOSTV;
#endif
 float fa=1.-exp(-dist*fog.w);c=mix(c,fog.rgb,fa);
 gl_FragColor=vec4(c,1.);
}`;
const white = new T.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); white.needsUpdate = true;
export const Q = { nl: 4, box: true, aniso: 8 };
const texs = {}; let TL = new T.TextureLoader();
function tex(n, srgb) { if (texs[n]) return texs[n]; const t = texs[n] = TL.load('assets/t/' + n + '.webp'); t.wrapS = t.wrapT = T.RepeatWrapping; t.colorSpace = srgb ? T.SRGBColorSpace : T.NoColorSpace; t.anisotropy = Q.aniso; t.flipY = true; return t; }
export function mkMat(m, kind, zone, over = {}) {
  const M = MATS[m] || { c: [.6, .6, .6], r: .6, m: 0 }, z = Z[zone], d = { NL: Q.nl, NSC: '1.' };
  if (M.t) d.TEX = 1; if (kind == 'lm') d.LM = 1; if (kind == 'vx') d.VX = 1; if (kind == 'dy') { d.VX = 1; delete d.VX; d.DY = 1; d.VXD = 1; } if (zone == 'hall' && kind != 'dy') d.TWO = 1; if (Q.box && kind == 'lm') d.BOXP = 1;
  const u = { tint: { value: new T.Color(...M.c) }, rough: { value: M.r }, metal: { value: M.m }, nsc: { value: M.n || 0 }, map: { value: M.t ? tex(M.t, true) : white }, nmap: { value: M.t ? tex(M.b) : white }, k: z.k, env: z.env, lm0: z.lm0, lm1: z.lm1, b0: z.b0, b1: z.b1, ec: z.ec, fog: z.fog, envL: z.envL, es: z.es, emis: { value: new T.Color(0) }, lp: G.lp, lc: G.lc, amb: { value: [0, 1, 2, 3, 4, 5].map(() => new T.Color(.1, .1, .1)) }, qo: { value: new V3 }, qs: { value: new V3(1, 1, 1) }, us: { value: new T.Vector2(1, 1) }, emk: { value: 0 }, ...over };
  const vs = kind == 'dy' ? VS.replace('#ifdef VX\nvC=c0;', '#ifdef VXD\nvC=c0;') : VS;
  return new T.ShaderMaterial({ uniforms: u, vertexShader: vs, fragmentShader: FS, defines: d });
}
function glMat(m, zone) {
  const z = Z[zone];
  if (m == 'glass' || m == 'vglass') return new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, uniforms: { env: z.env, k: { value: m == 'glass' ? 1 : .35 }, qo: { value: new V3 }, qs: { value: new V3 }, us: { value: new T.Vector2 }, fog: z.fog }, vertexShader: VS, fragmentShader: `#define ENVMAP_TYPE_CUBE_UV
#define CUBEUV_TEXEL_WIDTH ${1 / 384}
#define CUBEUV_TEXEL_HEIGHT ${1 / 512}
#define CUBEUV_MAX_MIP 7.0
#include <common>
${CUBEUV}
uniform sampler2D env;uniform float k;varying vec3 vW;varying vec3 vN;varying vec2 vU;
void main(){vec3 V=normalize(cameraPosition-vW),N=normalize(vN);float f=pow(1.-abs(dot(N,V)),4.);vec3 r=textureCubeUV(env,reflect(-V,N),.05).rgb;float dirt=.5+.5*sin(vW.x*3.1+sin(vW.y*2.3+vW.z*1.7)*2.);vec3 c=r*(.05+.7*f)+vec3(.05,.075,.11)*k*(.28+.14*dirt);gl_FragColor=vec4(c,(.10+.10*dirt)*k+.4*f);}` });
  const c = m == 'frost' ? [1.0, .66, .34] : m == 'winglow' ? [1.5, .92, .46] : [1, .70, .38];
  const mt = new T.ShaderMaterial({ transparent: m == 'winglow', depthWrite: m != 'winglow', uniforms: { c: { value: new T.Color(...c) }, k: m == 'lampglass' || m == 'frost' ? z.em : { value: 1 }, g: { value: m == 'frost' ? .5 : m == 'winglow' ? .55 : 9 }, qo: { value: new V3 }, qs: { value: new V3 }, us: { value: new T.Vector2 } }, vertexShader: VS, fragmentShader: `uniform vec3 c;uniform float k,g;varying vec2 vU;varying vec3 vN;varying vec3 vW;void main(){float f=1.;${m == 'frost' ? 'f=.55+.45*smoothstep(1.,.0,length(vU-vec2(.5,.45)));' : ''}gl_FragColor=vec4(c*g*k*f+vec3(.02,.022,.026),${m == 'winglow' ? '.45*k' : '1.'});}` });
  mt.userData.k = mt.uniforms.k; return mt;
}
export async function loadWorld(onp) {
  const get = async (u) => { const r = await fetch(u); if (!r.ok) throw Error(u); return r; };
  let ab; { const r = await get('assets/world.bin'); const raw = new Uint8Array(await r.arrayBuffer()); ab = raw[0] == 0x1f && raw[1] == 0x8b ? await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer() : raw.buffer; }
  onp?.(.3); const n = new DataView(ab).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(ab, 4, n))); let b = 4 + n; b += (4 - b % 4) % 4;
  const W = { H, zone: {}, dyn: {}, scene: new T.Scene(), dscene: new T.Scene(), glass: [], lampMat: {} }; for (const z of ZONES) { W.zone[z] = new T.Group(); W.zone[z].name = z; W.scene.add(W.zone[z]); }
  const mats = {};
  const geo = e => { const g = new T.BufferGeometry(), A = (n, C, o, s, k, nm) => g.setAttribute(n, new T.BufferAttribute(new C(ab, b + o, e.n * s), s, nm)); A('position', Uint16Array, e.p, 4, 0, true); A('uv', Uint16Array, e.u, 2, 0, true); A('normal', Int8Array, e.nr, 4, 0, true); if (e.l != null) A('aL', Uint16Array, e.l, 2, 0, true); if (e.c) e.c.forEach((o, i) => A('c' + i, Uint8Array, o, 4, 0, true)); g.setIndex(new T.BufferAttribute(new (e.iw == 4 ? Uint32Array : Uint16Array)(ab, b + e.i, e.ni), 1)); const lo = new V3(...e.lo), hi = new V3(...e.lo).add(new V3(...e.ps)); g.boundingBox = new T.Box3(lo, hi); g.boundingSphere = g.boundingBox.getBoundingSphere(new T.Sphere); return g; };
  const q = (m, e) => { const c = m.clone(); for (const k in m.uniforms) c.uniforms[k] = m.uniforms[k]; c.uniforms.qo = { value: new V3(...e.lo) }; c.uniforms.qs = { value: new V3(...e.ps) }; c.uniforms.us = { value: new T.Vector2(...e.us) }; return c; };
  for (const [n, o] of Object.entries(H.dyn)) { const g = new T.Group(); g.name = n; g.position.set(o[0], o[1], o[2]); g.rotation.y = o[3]; g.userData = { org: o, zone: H.dz[n], amb: { value: [0, 1, 2, 3, 4, 5].map(() => new T.Color(.2, .2, .2)) }, zu: null, emis: { value: new T.Color(0) }, ek: { value: 1 } }; W.dyn[n] = g; W.dscene.add(g); }
  for (const e of H.ch) {
    const g = geo(e); let m;
    if (e.k == 'dy') { const D = W.dyn[e.d]; if (['lampglass', 'glass', 'vglass', 'winglow', 'frost'].includes(e.m)) { m = q(glMat(e.m, e.z), e); if (m.uniforms.k && e.m != 'glass' && e.m != 'vglass') m.uniforms.k = D.userData.ek; } else m = q(mkMat(e.m, 'dy', e.z, { amb: D.userData.amb, emis: D.userData.emis }), e); const o = new T.Mesh(g, m); o.renderOrder = m.transparent ? 2 : 0; D.add(o); continue; }
    if (e.k == 'gl') m = q(mats['g' + e.m + e.z] ||= glMat(e.m, e.z), e); else m = q(mats[e.k + e.m + e.z] ||= mkMat(e.m, e.k, e.z), e);
    const o = new T.Mesh(g, m); o.matrixAutoUpdate = false; if (e.k == 'gl' && m.transparent) o.renderOrder = 5; W.zone[e.z].add(o);
  }
  // 라이트맵
  const L = new T.TextureLoader(), lt = (n) => new Promise((ok, no) => L.load('assets/lm/' + n + '.webp', t => { t.colorSpace = T.NoColorSpace; t.generateMipmaps = true; t.minFilter = T.LinearMipmapLinearFilter; t.anisotropy = 4; ok(t); }, null, no));
  await Promise.all(ZONES.map(async z => { Z[z].lm0.value = await lt(z + (z == 'hall' ? '_moon' : '_rest')); if (z == 'hall') Z[z].lm1.value = await lt('hall_hlamp'); onp?.(.5); }));
  W.probe = {}; for (const [z, p] of Object.entries(H.pr)) W.probe[z] = { ...p, d: p.d.map(o => { const a = new Uint8Array(ab, b + o, p.dim[0] * p.dim[1] * p.dim[2] * 18), f = new Float32Array(a.length); for (let i = 0; i < a.length; i++) { const x = a[i] / 255; f[i] = x * x * 6; } return f; }) };
  W.texReady = () => Promise.all(Object.values(texs).map(t => t.image?.complete ? 0 : new Promise(r => { const i = setInterval(() => { if (t.image?.width) { clearInterval(i); r(); } }, 60); })));
  return W;
}
export function zoneAt(x, y, z) { if (z > 200) return 'end'; if (y > 4.6 && x < -35.4 && z < -21.9 && z > -33.1) return 'tower'; if (z > 26.3) return 'clock'; if (z < -42.5) return 'round'; if (z < -.3) return 'shed'; return x < -24.35 ? 'mail' : 'hall'; }
const tmp = new Float32Array(18);
export function sampleAmb(W, zone, x, y, z, out) {   // 빛 격자에서 여섯 방향 빛을 읽는다
  const p = W.probe[zone], [nx, ny, nz] = p.dim, r = p.r; const f = (v, a, b, n) => { const t = n > 1 ? Math.min(n - 1.001, Math.max(0, (v - a) / (b - a) * (n - 1))) : 0; return [Math.floor(t), t - Math.floor(t)]; };
  const [ix, fx] = f(x, r[0], r[2], nx), [iz, fz] = f(z, r[1], r[3], nz); let iy = 0; while (iy < ny - 2 && y > p.ys[iy + 1]) iy++; const fy = ny > 1 ? Math.min(1, Math.max(0, (y - p.ys[iy]) / (p.ys[iy + 1] - p.ys[iy]))) : 0; tmp.fill(0);
  const k = Z[zone].k.value, ks = [k.x, k.y];
  for (let a = 0; a < 8; a++) { const X = a & 1, Y = a >> 1 & 1, ZZ = a >> 2 & 1, w = (X ? fx : 1 - fx) * (Y ? fy : 1 - fy) * (ZZ ? fz : 1 - fz); if (w < 1e-4) continue; const i = ((Math.min(ny - 1, iy + Y) * nz + Math.min(nz - 1, iz + ZZ)) * nx + Math.min(nx - 1, ix + X)) * 18; p.d.forEach((d, s) => { const q = w * ks[s]; if (q) for (let j = 0; j < 18; j++) tmp[j] += d[i + j] * q; }); }
  for (let j = 0; j < 6; j++) out[j].setRGB(tmp[j * 3], tmp[j * 3 + 1], tmp[j * 3 + 2]);
}

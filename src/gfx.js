// 그리기: 하늘, 반사 지도, 번짐, 색 보정
import * as T from 'three';
import { Z, ZONES, envC, G, Q, zoneAt, sampleAmb } from './world.js';
const V3 = T.Vector3;
export const MOON = new V3(.70, .62, -.16).normalize();
const FSV = 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
export class Gfx {
  constructor(cv, q) {
    this.q = q; const r = this.r = new T.WebGLRenderer({ canvas: cv, antialias: false, powerPreference: 'high-performance', stencil: false, depth: false }); r.autoClear = false; r.outputColorSpace = T.LinearSRGBColorSpace; r.toneMapping = T.NoToneMapping; r.info.autoReset = false;
    this.cam = new T.PerspectiveCamera(72, 1, .06, 420); this.scale = q == 0 ? .7 : q == 1 ? .9 : 1; this.quad = new T.Mesh(new T.PlaneGeometry(2, 2)); this.quad.frustumCulled = false; this.qs = new T.Scene(); this.qs.add(this.quad); this.qc = new T.Camera();
    const M = (fs, u) => new T.ShaderMaterial({ vertexShader: FSV, fragmentShader: fs, uniforms: u, depthTest: false, depthWrite: false });
    this.mDown = M(`uniform sampler2D t;uniform vec2 px;uniform float th;varying vec2 v;vec3 s(vec2 o){vec3 c=texture2D(t,v+o*px).rgb;c=min(c,vec3(30.));if(th>0.){float l=max(c.r,max(c.g,c.b));c*=smoothstep(th*.6,th*1.8,l);c/=1.+l*.06;}return c;}void main(){vec3 c=s(vec2(0.))*4.+s(vec2(-1.,-1.))+s(vec2(1.,-1.))+s(vec2(-1.,1.))+s(vec2(1.,1.));gl_FragColor=vec4(c/8.,1.);}`, { t: { value: null }, px: { value: new T.Vector2 }, th: { value: 0 } });
    this.mUp = M(`uniform sampler2D t,b;uniform vec2 px;uniform float k;varying vec2 v;vec3 s(vec2 o){return texture2D(t,v+o*px).rgb;}void main(){vec3 c=(s(vec2(-1.,0.))+s(vec2(1.,0.))+s(vec2(0.,-1.))+s(vec2(0.,1.)))*2.+s(vec2(-1.,-1.))+s(vec2(1.,-1.))+s(vec2(-1.,1.))+s(vec2(1.,1.));gl_FragColor=vec4(texture2D(b,v).rgb+c/12.*k,1.);}`, { t: { value: null }, b: { value: null }, px: { value: new T.Vector2 }, k: { value: .85 } });
    this.mOut = M(`uniform sampler2D t,b;uniform float ex,time,fade,bk,warm;uniform vec2 px;varying vec2 v;
vec3 aces(vec3 x){const mat3 a=mat3(.59719,.076,.0284,.35458,.90834,.13383,.04823,.01566,.83777),b=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602);x=a*x;x=(x*(x+.0245786)-.000090537)/(x*(.983729*x+.4329510)+.238081);return clamp(b*x,0.,1.);}
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+time)*43758.5453);}
void main(){vec3 c=texture2D(t,v).rgb;c=min(c,vec3(40.));
#ifdef SHARP
vec3 n=(texture2D(t,v+vec2(px.x,0.)).rgb+texture2D(t,v-vec2(px.x,0.)).rgb+texture2D(t,v+vec2(0.,px.y)).rgb+texture2D(t,v-vec2(0.,px.y)).rgb)*.25;c=max(c+clamp((c-n)*.28,-.12*c,.12*c),0.);
#endif
c+=texture2D(b,v).rgb*bk;c*=ex;vec2 q=v-.5;c*=1.-dot(q,q)*.75;c=aces(c*1.65);float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.10);c=mix(c*vec3(.93,.985,1.08),c*vec3(1.03,1.,.95),smoothstep(0.,.55,l));
c=pow(max(c,0.),vec3(1./2.2));c+=(h(v*913.)-.5)*.018;c*=fade;gl_FragColor=vec4(c,1.);}`, { t: { value: null }, b: { value: null }, ex: { value: 1 }, time: G.time, fade: { value: 1 }, bk: { value: .16 }, warm: { value: 0 }, px: { value: new T.Vector2 } });
    this.mOut.defines = q ? { SHARP: 1 } : {};
    this.sky(); this.resize();
  }
  resize() {
    const w = innerWidth, h = innerHeight, dpr = Math.min(devicePixelRatio || 1, this.q == 2 ? 1.5 : 1.25) * this.scale; this.r.setPixelRatio(1); const W = Math.max(320, Math.round(w * dpr)), H = Math.max(180, Math.round(h * dpr)); if (this.W == W && this.H == H) return; this.W = W; this.H = H; this.r.setSize(W, H, false); this.cam.aspect = w / h; this.cam.updateProjectionMatrix();
    this.rt?.dispose(); (this.bl || []).forEach(x => { x[0].dispose(); x[1].dispose(); }); const o = { type: T.HalfFloatType, minFilter: T.LinearFilter, magFilter: T.LinearFilter, depthBuffer: false }; this.rt = new T.WebGLRenderTarget(W, H, { ...o, depthBuffer: true, samples: this.q == 0 ? 0 : 4 }); this.bl = []; let a = W, b = H; for (let i = 0; i < (this.q ? 6 : 4); i++) { a = Math.max(2, a >> 1); b = Math.max(2, b >> 1); this.bl.push([new T.WebGLRenderTarget(a, b, o), new T.WebGLRenderTarget(a, b, o)]); }
  }
  sky() {
    const s = this.skyScene = new T.Scene(); const m = new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, uniforms: { moon: { value: MOON }, time: G.time }, vertexShader: 'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=p.xyww;}', fragmentShader: `uniform vec3 moon;uniform float time;varying vec3 d;
float h(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}float n(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}
void main(){vec3 v=normalize(d);float y=max(v.y,0.);vec3 c=mix(vec3(.030,.048,.085),vec3(.006,.011,.028),pow(y,.45));float md=dot(v,moon);c+=vec3(.05,.07,.11)*pow(max(md,0.),6.)+vec3(.18,.2,.24)*pow(max(md,0.),300.);
vec3 r=normalize(cross(moon,vec3(0,1,0))),u=cross(r,moon);vec2 q=vec2(dot(v,r),dot(v,u))/.052;float R=length(q);if(md>0.&&R<1.){float zz=sqrt(1.-R*R);vec3 nn=vec3(q,zz);float lit=smoothstep(-.02,.14,dot(nn,normalize(vec3(1.,.12,.06))));float cr=.72+.38*n(vec3(q*2.3,3.))-.25*n(vec3(q*5.,7.));c=mix(c,vec3(4.6,4.3,3.7)*cr*lit+vec3(.03,.04,.06),smoothstep(1.,.96,R));}
else{vec3 p=v*190.;vec3 ip=floor(p);float s=h(ip);float tw=.7+.3*sin(time*2.+s*90.);vec3 fp=fract(p)-.5;c+=vec3(.85,.92,1.1)*step(.9925,s)*smoothstep(.42,.0,length(fp))*(.35+1.6*fract(s*733.))*tw*smoothstep(.02,.25,v.y);}
float cl=n(v*vec3(3.,9.,3.)+vec3(time*.004,0.,0.))*.6+n(v*vec3(7.,21.,7.))*.4;cl=smoothstep(.52,.85,cl)*smoothstep(-.05,.2,v.y);c=mix(c,vec3(.035,.05,.075)*(1.+3.*pow(max(md,0.),8.)),cl*.65);
float a=atan(v.z,v.x);float hl=.045+.03*sin(a*3.+1.)+.018*sin(a*7.+2.)+.008*sin(a*17.)+.004*sin(a*53.);c=mix(vec3(.010,.016,.026),c,smoothstep(hl-.002,hl+.003,v.y));gl_FragColor=vec4(c,1.);}` }); const o = new T.Mesh(new T.IcosahedronGeometry(50, 3), m); o.frustumCulled = false; s.add(o);
  }
  // 구역마다 반사 지도를 게임 안에서 한 번 찍는다
  capture(W, zones = ZONES) {
    const r = this.r; const pm = this.pm ||= new T.PMREMGenerator(r); const n = 128, crt = new T.WebGLCubeRenderTarget(n, { type: T.HalfFloatType, generateMipmaps: false }), cc = new T.CubeCamera(.1, 300, crt); const vis = ZONES.map(z => W.zone[z].visible); const none = this.black ||= (() => { const s = new T.Scene(); s.background = new T.Color(0); const c = new T.WebGLCubeRenderTarget(16, { type: T.HalfFloatType }), k = new T.CubeCamera(.1, 9, c); r.autoClear = true; k.update(r, s); r.autoClear = false; return pm.fromCubemap(c.texture).texture; })();
    for (const z of ZONES) Z[z].env.value ||= none;
    for (const z of zones) {
      ZONES.forEach(y => W.zone[y].visible = y == z || (z == 'tower' && y == 'shed') || (z == 'shed' && y == 'hall')); cc.position.set(...envC[z]); const old = Z[z].env.value; Z[z].env.value = none; const sc = W.scene, sk = this.skyScene.children[0]; sc.add(sk); const fg = Z[z].fog.value.w; Z[z].fog.value.w = 0; r.autoClear = true; W.capHide?.(true); cc.update(r, sc); W.capHide?.(false); r.autoClear = false; Z[z].fog.value.w = fg; this.skyScene.add(sk);
      if (old && old != none) old.dispose(); Z[z].env.value = pm.fromCubemap(crt.texture).texture;
      const c = [0, 1, 2, 3, 4, 5].map(() => new T.Color); sampleAmb(W, z, ...envC[z], c); let l = 0; for (const x of c) l += x.r * .3 + x.g * .5 + x.b * .2; Z[z].envL.value = Math.max(.02, l / 6);
    }
    ZONES.forEach((y, i) => W.zone[y].visible = vis[i]); crt.dispose(); r.setRenderTarget(null);
  }
  pass(m, rt) { this.quad.material = m; this.r.setRenderTarget(rt); this.r.render(this.qs, this.qc); }
  render(W, extra) {
    const r = this.r, c = this.cam; r.info.reset(); r.setRenderTarget(this.rt); r.clear(true, true, false); r.render(this.skyScene, c); r.render(W.scene, c); r.render(W.dscene, c); if (extra) r.render(extra, c);
    let src = this.rt.texture, w = this.W, h = this.H; this.bl.forEach(([a], i) => { this.mDown.uniforms.t.value = src; this.mDown.uniforms.px.value.set(1 / w, 1 / h); this.mDown.uniforms.th.value = i ? 0 : .8; this.pass(this.mDown, a); src = a.texture; w = a.width; h = a.height; });
    for (let i = this.bl.length - 2; i >= 0; i--) { const lo = i == this.bl.length - 2 ? this.bl[i + 1][0] : this.bl[i + 1][1]; this.mUp.uniforms.t.value = lo.texture; this.mUp.uniforms.b.value = this.bl[i][0].texture; this.mUp.uniforms.px.value.set(1 / lo.width, 1 / lo.height); this.pass(this.mUp, this.bl[i][1]); }
    const u = this.mOut.uniforms; u.t.value = this.rt.texture; u.b.value = this.bl[0][1].texture; u.px.value.set(1 / this.W, 1 / this.H); this.pass(this.mOut, null);
  }
}

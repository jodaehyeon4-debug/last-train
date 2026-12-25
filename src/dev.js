import * as T from 'three';import { loadWorld, Z, ZONES, sampleAmb, zoneAt } from './world.js';import { Gfx } from './gfx.js';
window.T=T;window.go=async()=>{const g=window.g=new Gfx(document.querySelector('canvas'),1);const W=window.W=await loadWorld();Z.hall.k.value.set(1,1);Z.hall.em.value=1;await W.texReady();
 for(const n in W.dyn){const d=W.dyn[n],o=d.userData.org;sampleAmb(W,d.userData.zone,o[0],o[1]+.5,o[2],d.userData.amb.value)}
 g.capture(W);g.capture(W);return 'ok'};
window.shot=(p,t,fov=72,ex=1)=>{const c=g.cam;c.fov=fov;c.updateProjectionMatrix();c.position.set(...p);c.lookAt(...t);c.updateMatrixWorld();g.mOut.uniforms.ex.value=ex;g.render(W);return g.r.info.render.calls+' '+g.r.info.render.triangles};

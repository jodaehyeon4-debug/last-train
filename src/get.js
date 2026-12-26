// 내려받기가 한 번 어긋나도 게임이 멈추지 않게, 잠깐 쉬었다가 다시 받는다
import * as T from 'three';
const nap = i => new Promise(r => setTimeout(r, 400 * 2 ** i + Math.random() * 300));
export async function get(u, n = 4) {
  for (let i = 0; ; i++) {
    try { const r = await fetch(u); if (r.ok) return r; throw Object.assign(Error(u + ' ' + r.status), { gone: r.status == 404 }); }
    catch (e) { if (i >= n || e.gone) throw e; await nap(i); }
  }
}
const load = T.ImageLoader.prototype.load;
T.ImageLoader.prototype.load = function (u, ok, pr, no) {
  let i = 0; const go = () => load.call(this, i ? u + '?r=' + i : u, ok, pr, e => i < 4 ? nap(i++).then(go) : no?.(e)); return go();
};

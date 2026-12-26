// 방 번호로 이어 주기. 방장 기기가 계산하고 나머지는 결과를 받는다(PeerJS, WebRTC)
import { Peer } from 'peerjs';
const PRE = 'hahyeon-last-train-', qs = new URLSearchParams(location.search);
const opt = () => { const h = qs.get('peer'); return h ? { host: h.split(':')[0], port: +h.split(':')[1], path: '/', secure: false, config: { iceServers: [] } } : {}; };
export const canNet = () => typeof RTCPeerConnection != 'undefined' && !window.claude;
export const newCode = () => String(1000 + Math.floor(Math.random() * 9000));
const CH = 12000; let mid = 0;
function tx(c, o) { if (!c?.open) return; const s = typeof o == 'string' ? o : JSON.stringify(o); if (s.length < CH) return c.send(s); const n = Math.ceil(s.length / CH), id = ++mid; for (let i = 0; i < n; i++) c.send(JSON.stringify({ t: '~', id, i, n, d: s.slice(i * CH, i * CH + CH) })); }
function rx(c, f) { const P = {}; c.on('data', d => { let o; try { o = JSON.parse(d); } catch { return; } if (o?.t == '~') { if (o.n > 200) return; const p = P[o.id] ||= []; p[o.i] = o.d; if (p.filter(x => x != null).length < o.n) return; delete P[o.id]; try { o = JSON.parse(p.join('')); } catch { return; } } if (o && typeof o == 'object') f(o); }); }
// 자리 소식은 늦으면 버려도 되는 빠른 길로 보낸다
function fast(c, f) { try { const d = c.peerConnection.createDataChannel('u', { negotiated: true, id: 77, ordered: false, maxRetransmits: 0 }); d.onmessage = e => { try { f(JSON.parse(e.data)); } catch { } }; c.fast = d; } catch { } }
const sendFast = (c, s) => { const d = c.fast; if (d?.readyState == 'open') { if (d.bufferedAmount < 60000) d.send(s); } else tx(c, s); };
export class Host {
  constructor(code, cb, once) { this.cb = cb; this.cs = []; this.code = code; this.once = once; this.open(); this.iv = setInterval(() => { const t = Date.now(); for (const k of [...this.cs]) { tx(k.c, { t: 'k' }); if (t - k.seen > 14000) { try { k.c.close(); } catch { } this.drop(k); } } }, 3000); }
  open() {
    const p = this.peer = new Peer(PRE + this.code, opt()); p.on('open', () => { if (!this.ready) { this.ready = 1; this.cb.ready(this.code); } });
    p.on('error', e => { if (this.dead) return; if (e.type == 'unavailable-id' && this.ready) { if (!this.cs.length) { this.close(); this.cb.stolen?.(); } } else if (e.type == 'unavailable-id') { p.destroy(); if (this.once) { this.close(); this.cb.taken(); } else { this.code = newCode(); this.open(); } } else if (e.type != 'peer-unavailable' && !this.ready) { this.close(); this.cb.error(e.type); } });
    p.on('disconnected', () => setTimeout(() => { if (!p.destroyed && !this.dead) try { p.reconnect(); } catch { } }, 1500));
    p.on('connection', c => { let on = 0; c.on('open', () => { if (on) return; on = 1; const k = { c, id: null, seen: Date.now() }; this.cs.push(k); fast(c, o => { k.seen = Date.now(); this.cb.fast(k, o); }); rx(c, o => { k.seen = Date.now(); if (o.t != 'k') this.cb.msg(k, o); }); c.on('close', () => this.drop(k)); c.on('error', () => this.drop(k)); c.on('iceStateChanged', s => { if (s == 'failed' || s == 'closed') this.drop(k); }); }); });
  }
  drop(k) { const i = this.cs.indexOf(k); if (i < 0) return; this.cs.splice(i, 1); this.cb.left(k); }
  to(k, o) { tx(k.c, o); }
  all(o, but) { const s = JSON.stringify(o); for (const k of this.cs) if (k.id && k != but) tx(k.c, s); }
  fast(o) { const s = JSON.stringify(o); for (const k of this.cs) if (k.id) sendFast(k.c, s); }
  close() { this.dead = 1; clearInterval(this.iv); const p = this.peer; setTimeout(() => p?.destroy(), 200); }
}
export class Client {
  constructor(code, cb, ms = 16000) {
    this.cb = cb; let ok = 0; const p = this.peer = new Peer(opt()), end = (m, why) => { if (this.dead) return; this.dead = 1; clearTimeout(to); clearInterval(this.iv); try { p.destroy(); } catch { } ok ? cb.lost() : cb.error(m, why); }; this.end = end;
    const to = setTimeout(() => { if (!ok) end('연결이 되지 않아요. 방 번호와 인터넷을 확인해 주세요.', 'timeout'); }, ms);
    p.on('open', () => { if (p.did) return; p.did = 1; const c = this.c = p.connect(PRE + code, { reliable: true, serialization: 'raw' }); c.on('open', () => { if (ok) return; ok = 1; clearTimeout(to); this.at = Date.now(); fast(c, o => { this.at = Date.now(); cb.fast(o); }); cb.open(); this.iv = setInterval(() => { if (Date.now() - this.at > 11000) end(); }, 2000); }); rx(c, o => { this.at = Date.now(); if (o.t == 'k') tx(c, o); else cb.msg(o); }); c.on('close', () => end()); c.on('iceStateChanged', s => { if (s == 'failed' || s == 'closed') end('이 인터넷에서는 기기끼리 바로 연결할 수 없어요.', 'ice'); }); });
    p.on('error', e => { if (!ok) end(e.type == 'peer-unavailable' ? '그 번호의 방이 없어요.' : '연결이 되지 않아요. (' + e.type + ')', e.type); });
  }
  send(o) { tx(this.c, o); }
  fast(o) { if (this.c?.open) sendFast(this.c, JSON.stringify(o)); }
  close() { this.dead = 1; clearInterval(this.iv); try { this.peer.destroy(); } catch { } }
}

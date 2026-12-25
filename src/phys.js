// 부딪힘: 상자·기둥·비탈만으로 계산한다. 사람끼리는 부딪히지 않는다
export const R = .3, EYE = 1.62, STEP = .42, HH = 1.75;
export class Phys {
  constructor(col) { const S = [[0, 2.5, 24, 2.5], [-15.65, 8.5, 8.35, 3.5], [0, 8.5, 5.5, 3.5], [15.65, 8.5, 8.35, 3.5], [0, 9.75, 7.4, 2.25]].map(([x, y, a, b]) => ({ t: 'b', c: [x, y, 26.3], h: [a, b, .3], ry: 0 })); // 2층 시계실 문 두 개를 뚫는다
    col = [...col.filter(c => !(c.t == 'b' && c.h[0] == 24 && Math.abs(c.c[2] - 26.3) < .01)), ...S, ...[[-24.35, 0, 6.5, .7, 2.2], [-40, 0, -.3, 1.6, .7]].map(([x, y, z, a, b]) => ({ t: 'b', c: [x, y - .1, z], h: [a, .1, b], ry: 0 }))]; this.st = col.map(c => this.prep({ ...c })); this.dy = {}; this.grid = {}; this.st.forEach((c, i) => { const [a, b, d, e] = this.bb(c); for (let x = Math.floor(a / 4); x <= Math.floor(d / 4); x++) for (let z = Math.floor(b / 4); z <= Math.floor(e / 4); z++) (this.grid[x + ',' + z] ||= []).push(i); }); }
  prep(c) { if (c.t == 'b') { c.cs = Math.cos(c.ry || 0); c.sn = Math.sin(c.ry || 0); c.y0 = c.c[1] - c.h[1]; c.y1 = c.c[1] + c.h[1]; } return c; }
  bb(c) { if (c.t == 'b') { const e = Math.abs(c.cs) * c.h[0] + Math.abs(c.sn) * c.h[2], f = Math.abs(c.sn) * c.h[0] + Math.abs(c.cs) * c.h[2]; return [c.c[0] - e - .5, c.c[2] - f - .5, c.c[0] + e + .5, c.c[2] + f + .5]; } if (c.t == 'c') return [c.x - c.r - .5, c.z - c.r - .5, c.x + c.r + .5, c.z + c.r + .5]; return [c.x0 - .5, c.z0 - .5, c.x1 + .5, c.z1 + .5]; }
  set(n, c) { if (c) this.dy[n] = this.prep({ t: 'b', ry: 0, ...c }); else delete this.dy[n]; }
  near(x, z) { return [...(this.grid[Math.floor(x / 4) + ',' + Math.floor(z / 4)] || []).map(i => this.st[i]), ...Object.values(this.dy)]; }
  ry(c, x, z) { const t = c.ax == 'x' ? (x - c.x0) / (c.x1 - c.x0) : (z - c.z0) / (c.z1 - c.z0); return c.ax == 'x' ? c.ya + (c.yb - c.ya) * Math.min(1, Math.max(0, t)) : c.ya + (c.yb - c.ya) * Math.min(1, Math.max(0, c.fl ? 1 - t : t)); }
  loc(c, x, z) { const dx = x - c.c[0], dz = z - c.c[2]; return [dx * c.cs - dz * c.sn, dx * c.sn + dz * c.cs]; }
  ground(x, z, y) { let g = -9; for (const c of this.near(x, z)) { if (c.k == 'edge') continue; let h = -99; if (c.t == 'b') { const [a, b] = this.loc(c, x, z); if (Math.abs(a) < c.h[0] + .12 && Math.abs(b) < c.h[2] + .12) h = c.y1; } else if (c.t == 'c') { if (Math.hypot(x - c.x, z - c.z) < c.r + .1) h = c.y1; } else if (x > c.x0 && x < c.x1 && z > c.z0 - .1 && z < c.z1 + .1) h = this.ry(c, x, z); if (h <= y + STEP && h > g) g = h; } return g; }
  // 발 높이 y, 새 자리 (x,z)에서 밀어내기
  push(x, z, y) {
    for (let k = 0; k < 4; k++) { let hit = 0; for (const c of this.near(x, z)) {
      if (c.t == 'b') { if (c.y1 <= y + STEP || c.y0 >= y + HH) continue; const [a, b] = this.loc(c, x, z), qx = Math.max(-c.h[0], Math.min(c.h[0], a)), qz = Math.max(-c.h[2], Math.min(c.h[2], b)); let ox = a - qx, oz = b - qz, d = Math.hypot(ox, oz); if (d >= R) continue; let nx, nz; if (d > 1e-5) { nx = qx + ox / d * R; nz = qz + oz / d * R; } else { const e = c.h[0] - Math.abs(a), f = c.h[2] - Math.abs(b); nx = a; nz = b; if (e < f) nx = Math.sign(a || 1) * (c.h[0] + R); else nz = Math.sign(b || 1) * (c.h[2] + R); } x = c.c[0] + nx * c.cs + nz * c.sn; z = c.c[2] - nx * c.sn + nz * c.cs; hit = 1; }
      else if (c.t == 'c') { if (c.y1 <= y + STEP || c.y0 >= y + HH) continue; const dx = x - c.x, dz = z - c.z, d = Math.hypot(dx, dz) || 1e-4, r = c.r + R; if (d < r) { x = c.x + dx / d * r; z = c.z + dz / d * r; hit = 1; } }
      else { const ex = Math.max(c.x0, Math.min(c.x1, x)), ez = Math.max(c.z0, Math.min(c.z1, z)), h = this.ry(c, ex, ez); if (h <= y + STEP + .1) continue; const dx = x - ex, dz = z - ez, d = Math.hypot(dx, dz); if (d >= R) continue; if (h - y > HH + .5 && c.op) continue; if (d > 1e-5) { x = ex + dx / d * R; z = ez + dz / d * R; } else { const s = [[x - c.x0, -1, 0], [c.x1 - x, 1, 0], [z - c.z0, 0, -1], [c.z1 - z, 0, 1]].sort((a, b) => a[0] - b[0])[0]; x += s[1] * (s[0] + R); z += s[2] * (s[0] + R); } hit = 1; }
    } if (!hit) break; } return [x, z];
  }
  // 물건을 가리는 벽이 있는지
  blocked(p, q, pad = .7) { const dx = q[0] - p[0], dy = q[1] - p[1], dz = q[2] - p[2], L = Math.hypot(dx, dy, dz), n = Math.ceil((L - pad) / .22); for (let i = 1; i < n; i++) { const t = i * .22 / L, x = p[0] + dx * t, y = p[1] + dy * t, z = p[2] + dz * t; for (const c of this.near(x, z)) { if (c.t != 'b' || c.k == 'edge' || y < c.y0 || y > c.y1) continue; const [a, b] = this.loc(c, x, z); if (Math.abs(a) < c.h[0] && Math.abs(b) < c.h[2]) return true; } } return false; }
}

// But vẽ giấy cắt: mọi hình vẽ 2 lượt – lượt 1 tạo viền giấy trắng quanh hình, lượt 2 tô màu + nét mực.
export const hx = (s) => { if (Array.isArray(s)) return s; s = s.replace('#', ''); if (s.length === 3) s = [...s].map(c => c + c).join(''); return [0, 2, 4].map(i => parseInt(s.slice(i, i + 2), 16)); };
export const mau = (c, a = 1) => { const [r, g, b] = hx(c); return `rgba(${r | 0},${g | 0},${b | 0},${a})`; };
export const toi = (c, k = .8) => '#' + hx(c).map(x => Math.round(x * k).toString(16).padStart(2, '0')).join('');
export const sang = (c, k = .3) => '#' + hx(c).map(x => Math.round(x + (255 - x) * k).toString(16).padStart(2, '0')).join('');
export const kep = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const em = (x) => { x = kep(x); return x * x * (3 - 2 * x); };
export const nay = (x) => { x = kep(x); return 1 + 2.4 * (x - 1) ** 3 + 1.4 * (x - 1) ** 2; };
export const tron = (a, b, k) => a + (b - a) * k;
const PI = Math.PI, MUC = '#2a1c1a';
export class But {
  constructor(c, vien = 13) { this.c = c; this.b = vien; this.luot = 2; this.t = 0; }
  ve(fn, t = 0) {                      // fn(b): vẽ trong hệ toạ độ đã đặt sẵn
    this.t = t; const c = this.c; c.lineJoin = c.lineCap = 'round';
    if (this.b) { this.luot = 1; c.save(); fn(this); c.restore(); }
    this.luot = 2; c.save(); fn(this); c.restore();
  }
  to(fill, vien = 4.5, line = MUC, a = 1) {
    const c = this.c;
    if (this.luot === 1) { if (a < .5) return; c.fillStyle = c.strokeStyle = '#fbf7ee'; c.lineWidth = (vien || 0) + this.b * 2; if (fill) c.fill(); c.stroke(); return; }
    if (fill) { c.fillStyle = mau(fill, a); c.fill(); }
    if (vien) { c.strokeStyle = mau(line, a); c.lineWidth = vien; c.stroke(); }
  }
  gay(pts, fill, vien = 4.5, line = MUC, kin = true, a = 1) { const c = this.c; c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(...p) : c.moveTo(...p)); if (kin) c.closePath(); this.to(fill, vien, line, a); }
  cong(pts, fill, vien = 4.5, line = MUC, kin = true, a = 1) {
    const c = this.c, n = pts.length, g = kin ? i => pts[(i + n) % n] : i => pts[kep(i, 0, n - 1)]; c.beginPath(); c.moveTo(...pts[0]);
    for (let i = 0; i < (kin ? n : n - 1); i++) { const [p0, p1, p2, p3] = [g(i - 1), g(i), g(i + 1), g(i + 2)]; c.bezierCurveTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]); }
    if (kin) c.closePath(); this.to(fill, vien, line, a);
  }
  bd(x, y, rx, ry, fill, vien = 4.5, goc = 0, line = MUC, a = 1) { const c = this.c; c.beginPath(); c.ellipse(x, y, rx, ry, goc, 0, 2 * PI); this.to(fill, vien, line, a); }
  tr(x, y, r, fill, vien = 4.5, line = MUC, a = 1) { this.bd(x, y, r, r, fill, vien, 0, line, a); }
  cn(x, y, w, h, fill, vien = 4.5, r = 0, line = MUC, a = 1) { const c = this.c; c.beginPath(); c.roundRect(x, y, w, h, r); this.to(fill, vien, line, a); }
  net(pts, line = MUC, w = 5, cong = false, a = 1) { if (this.luot === 1) { const c = this.c; c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(...p) : c.moveTo(...p)); c.strokeStyle = '#fbf7ee'; c.lineWidth = w + this.b * 2; c.stroke(); return; } (cong ? this.cong : this.gay).call(this, pts, null, w, line, false, a); }
  trong(fn) { if (this.luot === 2) fn(); }                     // chỉ tô ở lượt 2 (chi tiết bên trong, không nở viền)
  chi(x0, y0, x1, y1, r0, r1, fill, vien = 4.5) { const a = Math.atan2(y1 - y0, x1 - x0), c = this.c; c.beginPath(); c.arc(x0, y0, r0, a + PI / 2, a - PI / 2); c.arc(x1, y1, r1, a - PI / 2, a + PI / 2); c.closePath(); this.to(fill, vien); }
  tai(x, y, kx, fn, goc = 0, ky) { const c = this.c; c.save(); c.translate(x, y); c.rotate(goc); c.scale(kx || 1e-3, (ky ?? Math.abs(kx)) || 1e-3); fn(); c.restore(); }
  chu(s, x, y, size, col = MUC, dam = 800, can = 'center') { if (this.luot === 1) return; const c = this.c; c.font = `${dam} ${size}px BVP`; c.textAlign = can; c.textBaseline = 'middle'; c.fillStyle = mau(col); c.fillText(s, x, y); }
}

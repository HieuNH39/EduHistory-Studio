// Phụ đề từng cụm 2–4 từ, từ đang đọc sáng lên. Logo do ghep.py đặt; trong phim không có dòng chú thích (ghi chú nằm ở trang web).
import { nay, em, kep } from './but.js';
const MAUNOI = ['#ffd52e', '#7fe3ff', '#ffb3d1'];
export class PhuDe {
  constructor(L, W, H) {
    this.L = L; this.W = W; this.H = H; const G = this.G = [];
    const ng = [...new Set(L.tu.map(x => x.g))].filter(x => x !== 'kc'); this.mauNg = Object.fromEntries(ng.map((x, i) => [x, MAUNOI[1 + i % 2]]));
    const dai = a => a.reduce((s, x) => s + x.w.length + 1, -1), D = []; let d = null;
    for (const [i, x] of L.tu.entries()) { const p = L.tu[i - 1]; if (!d || x.k !== p.k || /[.,!?…:]$/.test(p.w) || L.canh.some(c => c > p.a + .02 && c <= x.a + .02) || !!x.n !== !!p.n) D.push(d = { tu: [], n: !!x.n, moi: !p || x.k !== p.k || /[.!?…:]$/.test(p.w) || L.canh.some(c => c > p.a + .02 && c <= x.a + .02) }); d.tu.push(x); }
    // đoạn quá ngắn nhập vào đoạn sau/trước cùng câu
    for (let i = 0; i < D.length; i++) { const a = D[i], b = D[i + 1]; if (b && !b.moi && dai(a.tu) + dai(b.tu) + 1 <= 18 && (dai(a.tu) <= 9 || dai(b.tu) <= 9)) { a.tu.push(...b.tu); a.n = a.n && b.n; D.splice(i + 1, 1); i--; } }
    for (const e of D) { const T = dai(e.tu), n = Math.max(1, Math.ceil(T / 18)), moc = T / n; let c = [], da = 0; for (const [i, x] of e.tu.entries()) { c.push(x); da += x.w.length + 1; const con = e.tu.length - i - 1; if (con && da + (e.tu[i + 1].w.length + 1) / 2 > moc * ((D.dem ?? 0) + 1)) { G.push({ t: c[0].a, tu: c, ng: c[0].g }); c = []; D.dem = (D.dem ?? 0) + 1; } } if (c.length) G.push({ t: c[0].a, tu: c, ng: c[0].g }); D.dem = 0; }
    G.forEach((q, i) => { const e = q.tu.at(-1).b, n = G[i + 1]?.t ?? 1e9; q.het = Math.min(n, e + .4); });
  }
  // khung hình + nhịp khựng (tối viền, đẩy sát lại, ba chấm theo nhịp tim) + màn "CÒN TIẾP…"
  nen(c, cv, t) {
    const { W, H, L } = this, k = W / 1080; let z = 1, toi = 0; const h = (L.hen || []).find(([a, b]) => t >= a && t < b);
    if (h) { const u = (t - h[0]) / (h[1] - h[0]); toi = em(Math.min(1, u * 3.2)) * .8; z = 1 + .085 * em(u) + .012 * Math.exp(-(((t - h[0] - .06) % .56) * 9)); }
    let lx = 0, ly = 0, loa = 0; if (L.mo) { const e = Math.exp(-t * 7.5), v = L.vong ? em(kep(1 - (L.dai - t) / .3)) : 0; z = 1 + .2 * Math.max(e, v); lx = 26 * e * Math.sin(t * 62); ly = 20 * e * Math.cos(t * 51); loa = Math.max(.32 * Math.exp(-t * 15), .32 * v ** 3); }   // cú mở đầu: hình giật phóng, rung, loé
    if (L.nhu) { const v = t - L.ngat; toi = v < 0 ? .3 : 1; z = v < 0 ? 1.02 + .05 * t / L.ngat : 1.07 + .05 * Math.exp(-v * 7); }
    c.save(); if (z !== 1) { c.translate(W / 2 + lx * k, H * .46 + ly * k); c.scale(z, z); c.translate(-W / 2, -H * .46); } c.drawImage(cv, 0, 0, W, H); c.restore(); if (loa > .01) { c.fillStyle = `rgba(255,246,220,${loa})`; c.fillRect(0, 0, W, H); }
    if (toi) { const g = c.createRadialGradient(W / 2, H * .46, W * .2, W / 2, H * .46, H * .62); g.addColorStop(0, `rgba(8,4,14,${.12 * toi})`); g.addColorStop(.55, `rgba(8,4,14,${.62 * toi})`); g.addColorStop(1, `rgba(8,4,14,${.93 * toi})`); c.fillStyle = g; c.fillRect(0, 0, W, H); }
    c.save(); c.scale(k, k); c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
    if (h) for (let i = 0; i < 3; i++) { const q = nay((t - h[0] - .08 - i * .27) / .2); if (q > .02) { c.save(); c.translate(540 + (i - 1) * 104, 1330); c.scale(q, q); c.beginPath(); c.arc(0, 0, 32, 0, 7); c.fillStyle = '#ffd52e'; c.strokeStyle = '#120c0a'; c.lineWidth = 17; c.stroke(); c.fill(); c.restore(); } }
    if (L.nhu) { const v = t - L.ngat; if (v < 0 && L.lien) {} else if (v < 0) { const q = nay((t - .05) / .3); c.save(); c.translate(540, 330); c.rotate(-.03); c.scale(q, q); c.fillStyle = '#fbf7ee'; c.beginPath(); c.roundRect(-236, -70, 472, 140, 34); c.fill(); c.fillStyle = '#e3213a'; c.beginPath(); c.roundRect(-222, -56, 444, 112, 26); c.fill(); c.font = '900 78px BVP'; c.fillStyle = '#fff'; c.fillText('TẬP SAU', 0, 5); c.restore(); }
      else { c.fillStyle = `rgba(6,3,12,${.5 * Math.min(1, v * 6)})`; c.fillRect(0, 0, 1080, 1920); const q = 1 + .9 * Math.exp(-v * 16); c.save(); c.translate(540, 900); c.rotate(-.045); c.scale(q, q); c.font = '900 158px BVP'; c.strokeStyle = '#120c0a'; c.lineWidth = 40; c.strokeText('CÒN TIẾP', 0, 0); c.fillStyle = '#ffd52e'; c.fillText('CÒN TIẾP', 0, 0); for (let i = 0; i < 3; i++) { const p = nay((v - .3 - i * .2) / .18); if (p > .02) { c.beginPath(); c.arc((i - 1) * 86, 150, 25 * p, 0, 7); c.lineWidth = 16; c.stroke(); c.fill(); } } c.restore(); } }
    c.restore();
  }
  ve(c, t) {
    if (this.L.nhu && t >= this.L.ngat) return;
    const { W, H, L } = this, k = W / 1080; c.save(); c.scale(k, k); c.lineJoin = 'round'; c.textBaseline = 'alphabetic';
    const g = this.G.find(q => t >= q.t - .03 && t < q.het - .03); if (g) {
      const size = 88, max = 900; let dong; c.textAlign = 'center'; const O = g.tu.map(x => { const s = x.n ? size * 1.16 : size; c.font = `900 ${s}px BVP`; return { x, s, w: c.measureText(x.w).width, sp: s * (x.n ? .34 : .29) }; });
      const R = L => L.reduce((a, o) => a + o.w + o.sp, 0) - (L.at(-1)?.sp || 0); if (R(O) > max && O.length > 1) { let bi = 1, bm = 1e9; for (let i = 1; i < O.length; i++) { const m = Math.max(R(O.slice(0, i)), R(O.slice(i))); if (m < bm) { bm = m; bi = i; } } dong = [O.slice(0, bi), O.slice(bi)]; } else dong = [O]; const thu = Math.min(1, max / Math.max(...dong.map(R)));
      const q = nay((t - g.t + .03) / .17), cao = 112, y0 = 1346 - (dong.length - 1) * cao / 2; c.translate(540, 1320); c.scale((.86 + .14 * q) * thu, (.86 + .14 * q) * thu); c.translate(-540, -1320);
      for (const luot of [0, 1]) dong.forEach((d, j) => { let x = 540 - (d.reduce((a, o) => a + o.w + o.sp, 0) - d.at(-1).sp) / 2; for (const o of d) { const nx = g.tu.indexOf(o.x), sau = g.tu[nx + 1]?.a ?? 1e9, dangDoc = t >= o.x.a - .02 && t < sau - .02, daDoc = t >= o.x.a - .02; const p = dangDoc ? 1 + .1 * Math.exp(-(t - o.x.a) * 9) : 1; c.save(); c.translate(x + o.w / 2, y0 + j * cao); c.scale(p, p); c.font = `900 ${o.s}px BVP`;
        if (!luot) { c.strokeStyle = '#120c0a'; c.lineWidth = 24; c.shadowColor = 'rgba(0,0,0,.55)'; c.shadowBlur = 18; c.shadowOffsetY = 7; c.strokeText(o.x.w, 0, 0); }
        else { c.fillStyle = o.x.n && daDoc ? '#ff9d2e' : dangDoc ? (this.mauNg[g.ng] || '#ffd52e') : g.ng === 'kc' ? '#ffffff' : '#e9f8ff'; c.fillText(o.x.w, 0, 0); } c.restore(); x += o.w + o.sp; } });
    }
    c.restore();
  }
}

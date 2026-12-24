// Phụ đề từng cụm 2–4 từ, từ đang đọc sáng lên; dấu kênh; dòng ghi chú cuối phim.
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
  ve(c, t) {
    const { W, H, L } = this, k = W / 1080; c.save(); c.scale(k, k); c.lineJoin = 'round'; c.textBaseline = 'alphabetic';
    // dấu kênh
    c.textAlign = 'left'; c.globalAlpha = .86; c.font = '800 34px BVP'; c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 10; c.fillStyle = '#fff'; c.fillText('EduHistory', 60, 172); const w0 = c.measureText('EduHistory').width; c.fillStyle = '#ffd52e'; c.fillText('.', 60 + w0, 172); c.globalAlpha = 1; c.shadowBlur = 0;
    const cuoi = L.canh.at(-1); if (L.ghi && t > cuoi + .3) { c.globalAlpha = .92 * em((t - cuoi - .3) / .3); this.doan(c, L.ghi, 540, 1500, 860, 24, 32); c.globalAlpha = 1; }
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
  doan(c, s, x, y, w, size, lh) { c.font = `600 ${size}px BVP`; c.textAlign = 'center'; let d = ''; const D = []; for (const t of s.split(' ')) { if (c.measureText(d + t).width > w) { D.push(d); d = ''; } d += t + ' '; } D.push(d); c.lineJoin = 'round'; D.forEach((l, i) => { c.strokeStyle = 'rgba(15,10,8,.75)'; c.lineWidth = 7; c.strokeText(l, x, y + i * lh); c.fillStyle = '#fff'; c.fillText(l, x, y + i * lh); }); }
}

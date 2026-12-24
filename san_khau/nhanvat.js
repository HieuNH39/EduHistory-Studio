// Nhân vật giấy: vẽ lại từng khung hình trên canvas (khớp tay chân, nét mặt, khẩu hình).
import { But, mau, toi, sang, kep, em } from './but.js';
const PI = Math.PI, M = '#2a1c1a', sin = Math.sin, cos = Math.cos;
// Hệ toạ độ: chân ở (0,0), đầu hướng lên (y âm); người lớn cao ~ 470
export const NV = {
  ao: '#3f6fa8', ao2: '#f0d9a8', da: '#f4cfa6', kieu: 'dai', toc: 'bui', mautoc: '#2b2023', mu: null, maumu: null, rau: null, quan: '#4a3a34', nho: 1, sau: false,
  tt: [14, 8], tp: [14, 8], nhin: 0, ngang: 0, mieng: 0, mat: 'mo', di: null, nghieng: 0, dau: 0, cam: null, camT: null, ma: .35, moHoi: 0, nuocMat: 0 };
export function nguoi(b, p) {
  p = { ...NV, ...p }; const c = b.c, t = b.t, n = p.nho, w = n > .9 ? 1 : .86, tho = 2.2 * sin(t * 2.1 + (p.pha || 0)), dai = ['dai', 'dam', 'hoang'].includes(p.kieu), th = 270 * n, vai = -th + tho, hong = -th * .46;
  c.save(); c.rotate(p.nghieng); let bc = 0; if (p.di != null) { bc = sin(p.di); c.translate(0, -Math.abs(cos(p.di)) * 9); c.rotate(.035 * sin(p.di)); }
  const giay = p.kieu === 'phi' ? '#ececf0' : p.giay || '#2f2624';
  for (const s of [-1, 1]) { const x = s * 27 * w + (p.di != null ? s * bc * 34 : 0); if (!dai) b.chi(s * 24 * w, hong + 8, x, -18, 26 * w, 19, p.quan); b.bd(x + 7 * p.nhin, -10, 31, 14, giay, 4); }
  const khop = (s, g) => { const a = g[0] * PI / 180, e = g[1] * PI / 180, sx = s * 52 * w, sy = vai + 36 * n, L = 64 * n, ex = sx + s * sin(a) * L, ey = sy + cos(a) * L, hx = ex + s * sin(a + e) * L, hy = ey + cos(a + e) * L; return [sx, sy, ex, ey, hx, hy, a + e]; };
  const rong = dai, tay = (s, g, vat, truocVat) => {
    const [sx, sy, ex, ey, hx, hy, q] = khop(s, g), dt = rong ? 31 : 21, tx = hx + s * sin(q) * dt, ty = hy + cos(q) * dt, col = p.kieu === 'tran' ? p.da : p.tayAo || p.ao;
    if (vat && !truocVat) { c.save(); c.translate(tx, ty); vat(b, s); c.restore(); }
    b.tr(tx, ty, 21, p.kieu === 'phi' ? '#f3f3f5' : p.da, 4); b.tr(tx - 15 * cos(q), ty + s * 15 * sin(q), 9, p.kieu === 'phi' ? '#f3f3f5' : p.da, 3.6); b.chi(sx, sy, ex, ey, 27 * w, 23, col); b.chi(ex, ey, hx, hy, 23, rong ? 32 : 20, col); b.trong(() => { b.chi(sx, sy, ex, ey, 24.6 * w, 20.6, col, 0); });
    b.trong(() => { if (rong) b.net([[hx - 25 * cos(q), hy + s * 25 * sin(q)], [hx + 25 * cos(q), hy - s * 25 * sin(q)]], p.ao2, 10); else if (['tay', 'vest'].includes(p.kieu)) b.net([[hx - 17 * cos(q), hy + s * 17 * sin(q)], [hx + 17 * cos(q), hy - s * 17 * sin(q)]], p.ao2, 9); });
    if (vat && truocVat) { c.save(); c.translate(tx, ty); vat(b, s); c.restore(); }
  };
  if (p.tt[0] < 60) tay(-1, p.tt, p.camT, true); if (p.tp[0] < 0) tay(1, p.tp, p.cam, true);
  const vw = 60 * w, dw = ({ dai: 94, hoang: 110, dam: 124 }[p.kieu] || 68) * w, day = dai ? -16 : hong + 46 * n, V = p.kieu === 'tran' ? p.da : p.ao;
  b.cong([[-vw * .5, vai], [-vw, vai + 27 * n], [-vw * .92, hong * 1.12], [-dw - bc * 6, day], [-dw * .45, day + 9], [0, day + 5], [dw * .45, day + 9], [dw - bc * 6, day], [vw * .92, hong * 1.12], [vw, vai + 27 * n], [vw * .5, vai]], V, 5);
  b.trong(() => {
    c.save(); c.beginPath(); c.rect(20 * w, vai, 200, 460); c.clip(); b.cong([[-vw * .5, vai], [-vw, vai + 27 * n], [-vw * .92, hong * 1.12], [-dw, day], [0, day + 5], [dw, day], [vw * .92, hong * 1.12], [vw, vai + 27 * n], [vw * .5, vai]], '#000', 0, M, true, .1); c.restore(); const k = p.kieu, a2 = p.ao2;
    if (k === 'dai') { b.gay([[-16, vai - 2], [30, vai + 78 * n], [20, vai + 86 * n], [-24, vai + 4]], a2, 0); b.gay([[20, vai - 4], [-26, vai + 70 * n], [-16, vai + 78 * n], [30, vai + 2]], a2, 0); b.cn(-vw * .96, hong * 1.14, vw * 1.92, 21 * n, a2, 3.4, 5); }
    else if (k === 'hoang') { b.cn(-vw * .97, hong * 1.16, vw * 1.94, 24 * n, '#b5392b', 3.4, 5); b.tr(0, hong * 1.12 + 6, 16, '#f6e3a6', 3.4); b.net([[-22, vai], [0, vai + 34], [22, vai]], a2, 11); b.tr(0, vai + 84 * n, 33, null, 4.5, a2); b.net([[-18, vai + 90 * n], [-5, vai + 70 * n], [6, vai + 94 * n], [19, vai + 76 * n]], a2, 6, true); b.net([[-dw * .92, day - 14], [-dw * .4, day - 2], [0, day - 8], [dw * .4, day - 2], [dw * .92, day - 14]], a2, 10, true); }
    else if (k === 'dam') { b.net([[-26, vai], [0, vai + 28], [26, vai]], a2, 11); b.cn(-vw * .92, hong * 1.2, vw * 1.84, 26 * n, a2, 3.4, 5); b.net([[-dw * .93, day - 12], [0, day - 4], [dw * .93, day - 12]], a2, 11, true); }
    else if (k === 'ngan') { b.net([[-16, vai], [4, vai + 56 * n], [4, day]], a2, 7); b.cn(-vw * .96, hong * 1.06, vw * 1.92, 18 * n, a2, 3.4, 5); }
    else if (k === 'giap') { for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) b.cn(-vw * .8 + i * vw * .41, vai + (48 + j * 29) * n, vw * .37, 25 * n, a2, 3, 6); b.cn(-vw * .98, hong * 1.05, vw * 1.96, 20, '#5b3a26', 3.4, 5); }
    else if (k === 'tay') { b.net([[0, vai + 14], [0, day - 4]], toi(p.ao, .7), 4); for (let i = 0; i < 4; i++) b.tr(11, vai + 46 + i * 33, 5.5, a2, 2.4); b.cn(-vw * .97, hong * 1.08, vw * 1.94, 20, '#6b4a2e', 3.4, 4); for (const s of [-1, 1]) b.cn(s * 36 - 18, vai + 60, 36, 32, sang(p.ao, .1), 3.4, 5); }
    else if (k === 'vest') { b.gay([[-22, vai], [0, vai + 82], [22, vai]], '#f7f3ea', 3.4); b.gay([[-8, vai + 10], [8, vai + 10], [10, vai + 60], [0, vai + 74], [-10, vai + 60]], a2, 3); for (let i = 0; i < 2; i++) b.tr(0, vai + 104 + i * 32, 5.5, toi(p.ao, .5), 0); }
    else if (k === 'phi') { b.cn(-36, vai + 40, 72, 60, '#f4f4f6', 4, 9); b.tr(-15, vai + 70, 10, '#d33a2c', 3); b.tr(15, vai + 70, 10, '#3e7bc0', 3); b.cn(-vw * .96, hong * 1.05, vw * 1.92, 21, '#f4f4f6', 4, 5); }
    else if (k === 'tran') { b.net([[-24, vai + 66 * n], [0, vai + 73 * n], [24, vai + 66 * n]], toi(p.da, .8), 4, true); }
  });
  if (p.kieu === 'tran') b.cong([[-63 * w, hong * 1.02], [63 * w, hong * 1.02], [57 * w, hong + 64], [0, hong + 88], [-57 * w, hong + 64]], p.ao, 5);
  if (p.kieu === 'giap') for (const s of [-1, 1]) b.bd(s * vw * .92, vai + 26 * n, 31, 26, toi(p.ao, .85), 4.5);
  if (p.tp[0] >= 0) tay(1, p.tp, p.cam, true); if (p.tt[0] >= 60) tay(-1, p.tt, p.camT, true);
  // ---- đầu
  c.translate(p.nhin * 6, vai - 66 + 2 * sin(t * 1.7 + (p.pha || 0))); c.rotate(p.dau + .02 * sin(t * 1.6 + (p.pha || 0)) + (p.mieng > .15 ? .03 * sin(t * 9) : 0)); dau(b, p); c.restore();
}
export function dau(b, p) {
  const c = b.c, t = b.t, R = 80, tc = p.mautoc, nx = p.nhin * 20, ny = p.ngang * 14;
  if (p.kieu === 'phi') b.tr(0, -4, 106, '#fbfbfd', 5);
  if (p.toc === 'dai') for (const s of [-1, 1]) b.cong([[s * (R - 26), -40], [s * (R + 7), -10], [s * (R + 13), 50], [s * (R + 2), 116], [s * 56, 118], [s * 58, 50]], tc, 4);
  if (p.toc === 'nu') { const y = 66; b.cong([[-R - 9, -26], [-R - 11, 46], [-56, y], [56, y], [R + 11, 46], [R + 9, -26], [0, -R - 12]], tc, 4); }
  if (p.toc === 'bui' && !p.mu) { b.tr(0, -R - 18, 28, tc, 4); b.cn(-20, -R - 6, 40, 12, p.ao2, 3, 5); } if (p.toc === 'nu' && !p.mu) b.bd(-6, -R - 20, 36, 30, tc, 4);
  if (p.toc === 'dao') for (const s of [-1, 1]) { b.tr(s * 40, -R + 2, 24, tc, 4); b.trong(() => b.cn(s * 40 - 14, -R + 16, 28, 9, '#d9483b', 2.6, 4)); }
  if (!p.sau) for (const s of [-1, 1]) b.tr(s * (R - 1), 10, 16, p.da, 4); b.bd(0, 0, R, R * .96, p.sau ? tc : p.da, 5);
  if (!p.sau) b.trong(() => {
    c.save(); c.beginPath(); c.ellipse(0, 0, R - 2, R * .96 - 2, 0, 0, 7); c.clip(); b.tr(R * .62, 22, R * 1.02, '#a04020', 0, M, .07);
    if (p.toc && p.toc !== 'troc') b.cong([[-R - 8, 2], [-R * .82, -26], [-26, -44], [22, -40], [R * .84, -24], [R + 8, 2], [R, -R - 16], [-R, -R - 16]], tc, 0); c.restore();
    const chop = ((t * .29 + Math.abs(sin((p.pha || 0) * 3.7 + 1)) * 3) % 1) < .03, m = p.mat;
    for (const s of [-1, 1]) {
      const ex = nx + s * 29, ey = 8 + ny; b.bd(nx * .7 + s * 48, 33 + ny * .5, 15, 9, '#e0563a', 0, 0, M, p.ma);
      if (m === 'nham' || (chop && m !== 'vui')) b.net([[ex - 12, ey], [ex, ey + 7], [ex + 12, ey]], M, 5.4, true);
      else if (m === 'vui') b.net([[ex - 13, ey + 5], [ex, ey - 7], [ex + 13, ey + 5]], M, 6, true);
      else if (m === 'to') { b.tr(ex, ey, 21, '#ffffff', 4); b.tr(ex + p.nhin * 6, ey + p.ngang * 6, 7.5, M, 0); }
      else if (m === 'lem') { b.bd(ex, ey, 17, 14, '#ffffff', 4); b.tr(ex + p.nhin * 8, ey + 3, 7.5, M, 0); b.gay([[ex - 20, ey - 16], [ex + 20, ey - 16], [ex + 20, ey - 3], [ex - 20, ey - 3]], p.da, 0); b.net([[ex - 18, ey - 3], [ex + 18, ey - 3]], M, 5); }
      else { b.bd(ex, ey, 8.6, 11, M, 0); b.tr(ex + 3.4, ey - 4, 3.2, '#ffffff', 0); }
      const by = ey - 27 - (m === 'to' ? 9 : 0), g = m === 'gian' ? 11 : m === 'buon' ? -9 : -2; b.net([[ex - s * 15, by + g], [ex + s * 15, by - g * .6]], p.rauTrang ? '#d8d2c8' : tc, 6.4);
    }
    const my = 44 + ny * .8, h = p.mieng;
    if (h > .08) { b.bd(nx, my, 12 + 6 * h, 4 + 15 * h, '#7a2020', 4); if (h > .4) { c.save(); c.beginPath(); c.ellipse(nx, my, 11 + 6 * h, 3 + 14 * h, 0, 0, 7); c.clip(); b.bd(nx, my + 13 * h, 11, 7, '#e0705f', 0); c.restore(); } }
    else if (m === 'gian' || m === 'buon') b.net([[nx - 15, my + 5], [nx, my - 3], [nx + 15, my + 5]], M, 5, true); else if (m === 'to') b.bd(nx, my + 3, 8, 10, '#7a2020', 4); else if (m === 'lem') b.net([[nx - 14, my], [nx + 15, my - 3]], M, 5);
    else if (m === 'vui') b.cong([[nx - 18, my - 6], [nx + 18, my - 6], [nx + 9, my + 9], [nx - 9, my + 9]], '#7a2020', 4); else b.net([[nx - 16, my - 4], [nx, my + 4], [nx + 16, my - 4]], M, 5, true);
    const rc = p.rauTrang ? '#d8d2c8' : tc;
    if (p.rau === 'dai') { b.cong([[nx - 30, my + 8], [nx - 11, my + 15], [nx + 11, my + 15], [nx + 30, my + 8], [nx + 19, my + 56], [nx, my + 84], [nx - 19, my + 56]], rc, 3.4); b.net([[nx - 30, my - 9], [nx - 10, my - 15], [nx + 10, my - 15], [nx + 30, my - 9]], rc, 7, true); }
    else if (p.rau === 'ria') b.net([[nx - 32, my - 6], [nx - 12, my - 16], [nx, my - 13], [nx + 12, my - 16], [nx + 32, my - 6]], rc, 8, true); else if (p.rau === 'ngan') { b.net([[nx - 24, my - 11], [nx, my - 16], [nx + 24, my - 11]], rc, 7, true); b.bd(nx, my + 25, 10, 14, rc, 0); }
    if (p.moHoi) for (let i = 0; i < 3; i++) { const f = (t * .7 + i / 3) % 1; b.cong([[-R + 14 - i * 5, -30 + 60 * f], [-R + 21 - i * 5, -16 + 60 * f], [-R + 7 - i * 5, -16 + 60 * f]], '#9fd8ee', 2.6, M, true, 1 - f); }
  });
  if (p.mu) mu(b, p.mu, p.maumu || p.ao, p.ao2, R, p);
}
export function mu(b, ten, m, m2, R, p = {}) {
  const c = b.c, D = '#2b2430', V = '#e8b84a';
  const MU = {
    chuon() { for (const s of [-1, 1]) b.cong([[s * 54, -52], [s * 112, -70], [s * 164, -58], [s * 164, -42], [s * 112, -44]], D, 4); b.cong([[-R - 3, -24], [-R + 2, -68], [-42, -92], [-34, -136], [34, -136], [42, -92], [R - 2, -68], [R + 3, -24], [0, -40]], D, 5); b.trong(() => { b.tr(0, -64, 11, V, 3); b.net([[-34, -100], [0, -94], [34, -100]], toi(D, .6), 5, true); }); },
    vua() { b.cong([[-R - 4, -24], [-R, -78], [-38, -106], [0, -144], [38, -106], [R, -78], [R + 4, -24], [0, -40]], V, 5); b.trong(() => { b.tr(0, -74, 15, '#c6362b', 4); for (const s of [-1, 1]) b.tr(s * 40, -66, 8, '#3e8c78', 3); b.cn(-R + 2, -42, 2 * R - 4, 15, '#c6362b', 3.4, 5); b.net([[-30, -108], [0, -122], [30, -108]], toi(V, .75), 5, true); }); },
    khan() { b.cong([[-R - 6, -16], [-R, -56], [0, -92], [R, -56], [R + 6, -16], [0, -38]], m, 5); b.trong(() => b.net([[-R + 4, -38], [0, -62], [R - 4, -38]], toi(m, .72), 5, true)); },
    buoc() { b.cn(-R - 1, -48, 2 * R + 2, 24, m, 4, 8); b.gay([[R - 4, -44], [R + 40, -64], [R + 34, -36], [R + 46, -12], [R - 4, -28]], m, 4); },
    nonla() { b.gay([[-128, -26], [0, -138], [128, -26], [0, -10]], '#e9d49b', 5); b.trong(() => { for (const [a, y, h] of [[86, -56, 12], [48, -92, 9]]) b.net([[-a, y], [0, y + h], [a, y]], '#c9ab68', 4, true); }); },
    tru() { b.net([[0, -106], [0, -146]], m2, 9); b.cong([[0, -142], [32, -160], [54, -136], [26, -128]], '#c6362b', 4); b.cong([[-R - 9, 10], [-R - 4, -42], [-50, -92], [0, -110], [50, -92], [R + 4, -42], [R + 9, 10], [R - 14, -26], [0, -36], [-R + 14, -26]], m, 5); b.trong(() => b.cn(-R - 1, -44, 2 * R + 2, 17, m2, 3.4, 6)); },
    mongco() { b.tr(0, -122, 14, '#c6362b', 4); b.cong([[-R - 7, -18], [-R + 5, -70], [0, -114], [R - 5, -70], [R + 7, -18], [0, -32]], m, 5); b.cn(-R - 10, -46, 2 * R + 20, 32, '#7b5638', 4, 14); },
    coianh() { b.cn(-72, -98, 144, 58, m, 5, 24); b.cn(-R - 3, -56, 2 * R + 6, 22, toi(m, .8), 4, 7); b.cong([[-54, -38], [0, -26], [64, -38], [50, -18], [-38, -18]], toi(m, .68), 4); },
    vanh() { b.cong([[-134, -34], [-96, -58], [0, -66], [96, -58], [134, -38], [90, -26], [0, -22], [-90, -24]], m, 5); b.cong([[-66, -46], [-60, -106], [-28, -128], [0, -118], [28, -128], [60, -106], [66, -46], [0, -38]], m, 5); b.trong(() => { b.cong([[-66, -62], [0, -52], [66, -62], [66, -46], [0, -36], [-66, -46]], m2, 0); b.net([[-14, -120], [0, -100], [14, -120]], toi(m, .7), 5, true); }); },
    sat() { b.cong([[-R - 5, 12], [-R - 1, -50], [-44, -92], [0, -104], [44, -92], [R + 1, -50], [R + 5, 12], [R - 13, -18], [0, -32], [-R + 13, -18]], m, 5); b.trong(() => { b.cn(-R - 2, -46, 2 * R + 4, 15, toi(m, .72), 3.6, 6); b.net([[0, -102], [0, -46]], toi(m, .72), 7); for (const x of [-56, -28, 28, 56]) b.tr(x, -38, 4, '#c9a24b', 0); }); b.cn(-7, -40, 14, 50, toi(m, .85), 4, 6); },
    duc() { b.gay([[-9, -104], [9, -104], [0, -142]], '#c9a24b', 4); b.cong([[-R - 6, -22], [-R + 5, -80], [0, -106], [R - 5, -80], [R + 6, -22], [0, -38]], m, 5); b.trong(() => b.tr(0, -64, 13, '#c9a24b', 3)); },
    tamgiac() { b.cong([[-116, -42], [-60, -90], [0, -104], [60, -90], [116, -42], [42, -50], [0, -32], [-42, -50]], m, 5); b.trong(() => b.net([[-108, -44], [-42, -54], [0, -37], [42, -54], [108, -44]], m2, 6, true)); },
    tocgia() { b.cong([[-R - 5, 2], [-R - 2, -54], [0, -106], [R + 2, -54], [R + 5, 2], [R - 15, -24], [0, -40], [-R + 15, -24]], '#f0ebe0', 5); for (const s of [-1, 1]) for (let i = 0; i < 3; i++) b.bd(s * (R + 5), 6 + i * 28, 19, 15, '#f0ebe0', 4); },
    vuatay() { b.gay([[-50, -88], [-58, -138], [-28, -114], [0, -152], [28, -114], [58, -138], [50, -88]], V, 5); MU.tocgia(); },
    trum() { b.cong([[-R - 11, 26], [-R - 6, -50], [0, -100], [R + 6, -50], [R + 11, 26], [R - 8, 56], [R - 18, -16], [0, -44], [-R + 18, -16], [-R + 8, 56]], m, 5); b.trong(() => { for (const [x, y] of [[-50, -46], [0, -74], [50, -46], [-84, 2], [84, 2]]) b.tr(x, y, 6.5, m2, 0); }); },
    congchua() { const d = 4 * sin(b.t * 3); b.cong([[-R - 3, -24], [-70, -104], [-50, -184], [0, -212], [50, -184], [70, -104], [R + 3, -24], [0, -42]], '#d9483b', 5); b.trong(() => { b.cn(-R + 1, -50, 2 * R - 2, 20, V, 4, 7); for (const [x, y] of [[0, -98], [-32, -126], [32, -126], [0, -166]]) b.tr(x, y, 11, '#f4d27a', 3); }); for (const s of [-1, 1]) { b.net([[s * 74, -44], [s * (96 + d), 6], [s * (90 + d), 42]], V, 5, true); b.tr(s * (90 + d), 50, 9, '#3e8c78', 3); } },
    phi() { b.tr(0, -4, 106, null, 12, '#fbfbfd'); b.trong(() => { b.tr(0, -4, 112, null, 5); b.tr(0, -2, 95, '#bfe3f5', 4.5, M, .16); b.cong([[-64, -44], [-34, -72], [-24, -64], [-54, -34]], '#ffffff', 0, M, true, .75); }); },
  }; MU[ten]?.();
}
// ---- thú
export function voi(b, p) {
  p = { col: '#8f939e', voi: 0, di: null, mat: 'mo', ...p }; const t = b.t, d = p.di, col = p.col, h = d != null ? 6 * Math.abs(sin(d)) : 2 * sin(t * 1.6), g = p.voi, c = b.c;
  [[-122, .82], [96, .82], [-160, 1], [52, 1]].forEach(([x, m], i) => { const f = d != null ? sin(d + [0, PI, PI, 0][i]) * 26 : 0; b.chi(x, -168, x + f, -28, 50, 43, toi(col, .92 * m)); b.cn(x + f - 44, -34, 88, 36, toi(col, .92 * m), 4.5, 14); b.trong(() => { for (let j = 0; j < 3; j++) b.tr(x + f - 24 + j * 24, -8, 9, '#e9e2d4', 2.4); }); });
  b.net([[-232, -272], [-266, -210], [-258 + 14 * sin(t * 2.4), -140]], toi(col, .7), 12, true); b.cong([[-230, -232], [-208, -354], [-80, -400 - h], [70, -376 - h], [150, -300], [138, -178], [40, -128], [-120, -132], [-208, -164]], col, 5);
  if (p.banh) { c.save(); c.translate(-34, -392 - h); p.banh(b); c.restore(); }
  const hy = -326 - h, tr = [[240, hy + 24], [294 + 24 * g, hy + 74 - 40 * g], [304 + 70 * g, hy + 160 - 170 * g], [288 + 104 * g, hy + 236 - 330 * g], [264 + 90 * g + 8 * sin(t * 2), hy + 262 - 390 * g]];
  const diem = q => { q *= tr.length - 1; const j = Math.min(q | 0, tr.length - 2), f = q - j, P = i => tr[kep(i, 0, tr.length - 1)], [a, e, h2, k] = [P(j - 1), P(j), P(j + 1), P(j + 2)]; return [0, 1].map(i => .5 * (2 * e[i] + (h2[i] - a[i]) * f + (2 * a[i] - 5 * e[i] + 4 * h2[i] - k[i]) * f * f + (3 * e[i] - a[i] - 3 * h2[i] + k[i]) * f ** 3)); };
  const N = 26, Pq = [...Array(N)].map((_, i) => [diem(i / (N - 1)), 35 - 17 * i / N]);
  if (b.luot === 1) Pq.forEach(([q, r]) => b.tr(q[0], q[1], r, col, 5)); else { Pq.forEach(([q, r]) => b.tr(q[0], q[1], r + 2.5, M, 0)); Pq.forEach(([q, r]) => b.tr(q[0], q[1], r - 2.5, col, 0)); for (let i = 5; i < N - 2; i += 3) { const [q, r] = Pq[i]; b.net([[q[0] - r * .7, q[1]], [q[0] + r * .5, q[1] + 5]], toi(col, .78), 3.4); } }
  b.cong([[212, hy + 66], [264, hy + 114], [334, hy + 104], [272, hy + 138], [204, hy + 102]], '#fbf4e2', 4); b.bd(182, hy, 88, 94, col, 5);
  b.trong(() => { if (p.mat === 'to') { b.tr(216, hy - 14, 19, '#fff', 4); b.tr(220, hy - 14, 7, M, 0); } else if (p.mat === 'vui') b.net([[202, hy - 10], [216, hy - 22], [230, hy - 10]], M, 6, true); else { b.tr(216, hy - 14, 10, M, 0); b.tr(220, hy - 18, 3.4, '#fff', 0); } b.net([[200, hy - 38], [228, hy - 36]], toi(col, .55), 5); });
  b.tai(120, hy - 14, 1, () => { b.cong([[20, -80], [-56, -88], [-90, -10], [-58, 82], [2, 96], [36, 20]], toi(col, .9), 5); b.trong(() => b.cong([[8, -52], [-38, -54], [-60, -4], [-38, 52], [0, 60], [18, 14]], '#d9a6a0', 0, M, true, .55)); }, .13 * sin(t * 2.2));
}
export function ngua(b, p) {
  p = { col: '#8a5535', bom: '#3a2620', di: 0, ...p }; const d = p.di, col = p.col, c = b.c; c.translate(0, -16 * Math.abs(sin(d)));
  [-104, 92, -84, 112].forEach((lx, i) => { const f = sin(d + [0, .9, .5, 1.4][i]) * .62, kx = lx + sin(f) * 78, ky = -118 + cos(f) * 78, fx = kx + sin(f - .55 * (f < 0 ? 1 : .2)) * 74, fy = ky + cos(f - .5) * 70, cc = i < 2 ? toi(col, .75) : col; b.chi(lx, -130, kx, ky, 27, 15, cc); b.chi(kx, ky, fx, fy, 15, 11, cc); b.bd(fx, fy, 14, 10, M, 0); });
  b.cong([[-140, -190], [-190, -190 + 10 * sin(d)], [-240, -130], [-208, -108], [-172, -150]], p.bom, 4); b.cong([[-146, -176], [-120, -230], [0, -214], [104, -234], [142, -180], [110, -110], [0, -98], [-120, -108]], col, 5);
  b.gay([[164, -336], [168, -376], [188, -340]], col, 4); b.cong([[84, -206], [126, -300], [152, -334], [198, -350], [266, -288], [262, -262], [228, -256], [190, -268], [150, -164]], col, 5); b.trong(() => { b.tr(206, -314, 7, M, 0); b.tr(208.5, -316.5, 2.4, '#fff', 0); b.tr(250, -278, 4.5, M, 0); });
  b.cong([[150, -354], [116, -322], [82, -250], [64, -208], [92, -214], [126, -274], [164, -328]], p.bom, 4); b.cn(-52, -236, 96, 34, '#b5392b', 4, 11); if (p.cuoi) { c.save(); c.translate(-6, -222); p.cuoi(b); c.restore(); }
}
export function cuu(b, p = {}) {
  const t = b.t, to = p.to || 0; for (const x of [-46, -20, 24, 48]) b.chi(x, -50, x, -8, 12, 10, '#4a3a34'); for (const [x, y, r] of [[-64, -88, 40], [64, -88, 38], [-36, -126, 42], [32, -128, 42], [-42, -62, 36], [44, -62, 36], [0, -76, 62]]) b.tr(x, y, r, '#fbf8f0', 4.5); b.trong(() => { b.bd(0, -90, 78, 48, '#fbf8f0', 0); for (const [x, y] of [[-40, -70], [30, -64], [-10, -48]]) b.net([[x - 10, y], [x, y + 7], [x + 10, y]], '#d8d0bf', 4, true); });
  b.c.translate((p.nhin || 0) * 14, 4 * sin(t * 2.2)); for (const s of [-1, 1]) b.bd(s * 52, -150, 24, 12, '#5b4840', 4.5, s * .4); b.bd(0, -140, 43, 52, '#5b4840', 5); for (const x of [-28, 0, 28]) b.tr(x, -192 + Math.abs(x) * .2, 23, '#fbf8f0', 4);
  b.trong(() => { for (const s of [-1, 1]) { b.tr(s * 18, -148, 13 + 4 * to, '#fff', 3.6); b.tr(s * 18 + 4 * (p.nhin || 0), -147, 5.6, '#222', 0); } b.bd(0, -113, 8, 6, '#2b1e1a', 0); if (p.mieng > .1) b.bd(0, -100, 9, 4 + 7 * p.mieng, '#7a2020', 3); else b.net([[-11, -102], [0, -96], [11, -102]], '#2b1e1a', 4, true); });
}
export function vit(b, p = {}) {
  const t = b.t, to = p.to || 0, f = 9 * sin(t * 9) * to; b.net([[-6, -14], [-6, 0], [9, 0]], '#e88a2c', 7); b.net([[14, -14], [14, 0], [29, 0]], '#e88a2c', 7); b.cong([[-74, -64], [-54, -26], [0, -10], [50, -24], [58, -64], [30, -80], [-20, -74], [-62, -88]], '#e9e2ce', 5); b.cong([[-42, -64 - f], [6, -66], [24, -42], [-14, -28], [-46, -42 - f]], '#cfc4a6', 4.4); b.cn(30, -112, 28, 46, '#e9e2ce', 0); b.tr(46, -126, 31, '#3e7f5c', 5); b.trong(() => b.cn(27, -98, 40, 11, '#fff', 3)); b.cong([[70, -132], [110, -125 - 6 * to], [108, -110], [70, -110]], '#f0a63c', 4.4); b.trong(() => { b.tr(54, -133, 10 + 3 * to, '#fff', 3); b.tr(57, -133, 4.2, '#222', 0); });
}
export function ga(b, p = {}) {
  const to = p.to || 0; b.net([[-4, -34], [-6, 0], [9, 0]], '#e8b23c', 7); b.net([[16, -34], [16, 0], [31, 0]], '#e8b23c', 7); ['#2f5f6b', '#3e7f5c', '#7a3240'].forEach((c, i) => b.cong([[-40, -70], [-86 - i * 8, -114 - i * 20], [-108 + i * 16, -66 - i * 40], [-64, -58]], c, 4.4)); b.cong([[-54, -78], [-34, -36], [12, -26], [46, -48], [44, -112], [26, -144], [8, -100], [-24, -94]], '#c9692c', 5); b.trong(() => b.cong([[-30, -76], [8, -80], [16, -56], [-14, -46]], '#a34b20', 4)); b.cong([[12, -166], [12, -196], [28, -180], [36, -204], [47, -182], [62, -192], [56, -160]], '#c6362b', 4.4); b.tr(34, -150, 29, '#e0853c', 5); b.gay([[58, -156], [90, -146], [58, -136]], '#f0c75a', 4.4); b.bd(54, -124, 10, 16, '#c6362b', 3.6); b.trong(() => { b.tr(42, -154, 9.5 + 3 * to, '#fff', 3); b.tr(45, -154, 4, '#222', 0); });
}
export function lacda(b, p = {}) {
  const c = '#c99a5e', d = p.di || 0; [-92, 74, -70, 98].forEach((x, i) => { const f = sin(d + [0, 3.1, 3.1, 0][i]) * 24, cc = i < 2 ? toi(c, .82) : c; b.chi(x, -150, x + f * .4, -78, 21, 13, cc); b.chi(x + f * .4, -78, x + f, -12, 13, 11, cc); b.bd(x + f + 4, -8, 18, 10, toi(c, .7), 3.6); }); b.net([[-138, -180], [-162, -130], [-154, -98]], toi(c, .7), 8, true);
  b.cong([[-142, -170], [-116, -226], [-80, -290], [-44, -228], [-4, -228], [34, -292], [70, -228], [96, -214], [150, -200], [172, -270], [166, -350], [206, -374], [264, -348], [258, -322], [212, -308], [208, -270], [184, -168], [122, -146], [60, -126], [-80, -124]], c, 5); b.trong(() => { b.tr(206, -348, 6.5, M, 0); b.net([[240, -330], [256, -328]], M, 4); }); b.cn(-46, -264, 42, 80, '#b5392b', 4.4, 9); b.cn(-62, -242, 72, 58, '#4f6e8e', 4.4, 9); b.trong(() => b.net([[-62, -214], [10, -214]], '#f0c75a', 5));
}
// ---- thú đợt 2
export function huou(b, p = {}) {   // hươu cao cổ, đầu quay phải, cao ~ 760
  const t = b.t, d = p.di, col = '#eeb95a', dom = '#b5702c', la = p.la ?? .05 * sin(t * 1.4); [[-86, .84], [74, .84], [-112, 1], [48, 1]].forEach(([x, m], i) => { const f = d != null ? sin(d + [0, 3.1, 3.1, 0][i]) * 26 : 0; b.chi(x, -250, x + f * .5, -130, 24, 16, toi(col, m)); b.chi(x + f * .5, -130, x + f, -14, 15, 12, toi(col, m)); b.bd(x + f + 3, -8, 19, 11, '#5b3a26', 4); });
  b.net([[-138, -300], [-162, -240], [-156 + 10 * sin(t * 3), -186]], toi(col, .75), 8, true); b.bd(-158 + 10 * sin(t * 3), -176, 9, 18, '#5b3a26', 3.6); b.cong([[-142, -300], [-110, -350], [0, -372], [92, -384], [108, -300], [70, -232], [-30, -222], [-120, -234]], col, 5);
  b.c.save(); b.c.translate(74, -330); b.c.rotate(la); b.cong([[-40, 40], [-22, -60], [6, -240], [22, -330], [72, -330], [62, -220], [46, -60], [40, 50]], col, 5); b.trong(() => { for (const [x, y, r] of [[-6, -20, 17], [16, -78, 16], [12, -140, 14], [30, -184, 13], [28, -250, 12], [48, -290, 10], [28, 14, 13], [36, -118, 10]]) b.gay([[x - r, y - r * .5], [x, y - r], [x + r, y - r * .3], [x + r * .7, y + r], [x - r * .7, y + r * .8]], dom, 0); });
  for (const x of [30, 58]) { b.net([[x, -372], [x - 4, -414]], '#8a5a2c', 9); b.tr(x - 4, -418, 10, '#5b3a26', 3.6); } b.bd(8, -366, 30, 13, col, 4.4, -.4); b.cong([[14, -392], [60, -404], [104, -372], [150, -344], [148, -316], [104, -308], [52, -318], [18, -340]], col, 5); b.trong(() => { b.cong([[106, -354], [150, -344], [148, -316], [108, -308]], '#f7dfae', 3.6); const m = p.mat; if (m === 'vui') b.net([[58, -364], [68, -374], [78, -364]], M, 6, true); else { b.tr(68, -364, 12, '#fff', 3.6); b.tr(71, -363, 6, '#222', 0); } b.tr(136, -334, 4, '#5b3a26', 0); b.net([[112, -318], [130, -316 + (p.nhai ? 3 * sin(t * 9) : 0)], [146, -322]], M, 4, true); b.bd(84, -336, 9, 6, '#e87a5a', 0, 0, M, .5); }); b.c.restore();
  b.trong(() => { for (const [x, y, r] of [[-96, -308, 20], [-46, -330, 22], [8, -338, 20], [-64, -276, 17], [-10, -288, 21], [44, -290, 18], [66, -344, 15], [-110, -262, 11], [30, -250, 12]]) b.gay([[x - r, y - r * .5], [x, y - r], [x + r, y - r * .3], [x + r * .7, y + r], [x - r * .7, y + r * .8]], dom, 0); });
}
export function emu(b, p = {}) {   // đà điểu ê-mu, cao ~ 430
  const t = b.t, d = p.di, to = p.to || 0, y0 = d != null ? -8 * Math.abs(sin(d)) : 0; b.c.translate(0, y0); for (const s of [0, 1]) { const f = d != null ? sin(d + s * PI) * .9 : (s ? .12 : -.08), kx = -6 + s * 22 + sin(f) * 66, ky = -150 + cos(f) * 62, fx = kx + sin(f - .35) * 74, fy = ky + cos(f - .35) * 78; b.chi(-6 + s * 22, -160, kx, ky, 20, 10, '#7a6048'); b.net([[kx, ky], [fx, fy]], '#8a7a6a', 11); b.net([[fx + 30, fy + 5], [fx, fy], [fx + 26, fy - 7]], '#8a7a6a', 8); }
  b.cong([[-128, -168], [-108, -236], [-40, -272], [44, -262], [84, -216], [66, -156], [0, -124], [-80, -122]], '#6b4f38', 5); b.trong(() => { for (let i = 0; i < 9; i++) b.net([[-104 + i * 20, -224 + (i % 3) * 12], [-118 + i * 20, -176 + (i % 2) * 12]], '#543c2a', 5, true); }); b.cong([[-128, -190], [-160, -150], [-140, -120], [-100, -140]], '#543c2a', 4.4);
  const k = d != null ? .1 * sin(d * 2) : .05 * sin(t * 2.2); b.c.save(); b.c.translate(62, -218); b.c.rotate(k + (p.cui || 0)); b.cong([[-26, 20], [-12, -50], [6, -120], [28, -120], [26, -50], [26, 26]], '#5f7f94', 4.6); b.trong(() => { for (let i = 0; i < 4; i++) b.net([[-8 + i * 4, -20 - i * 24], [20, -14 - i * 24]], '#4a6678', 3.4); }); b.cong([[-8, -118], [-14, -156], [16, -178], [46, -162], [50, -134], [28, -112]], '#4b3a30', 4.8); b.cong([[42, -152], [96, -140 - 5 * to], [94, -128], [42, -126]], '#3a2f2a', 4.4); if (to) b.gay([[48, -128], [90, -120 + 6 * to], [46, -114]], '#3a2f2a', 4); for (const [x, y] of [[4, -182], [16, -190], [28, -184]]) b.net([[x, y + 14], [x - 6, y - 12]], '#4b3a30', 5); b.trong(() => { if (p.mat === 'gian') { b.bd(26, -148, 14, 11, '#ffd23f', 3.6); b.tr(30, -146, 5.5, '#222', 0); b.net([[10, -164], [42, -154]], M, 6); } else { b.tr(26, -148, 13 + 3 * to, '#fff', 3.6); b.tr(30, -147, 5.5, '#222', 0); } }); b.c.restore();
}
export function ho(b, p = {}) {   // hổ, đầu quay phải
  const t = b.t, d = p.di, c = '#f0a040', v = '#3a2620'; b.net([[-150, -170], [-214, -200], [-236, -270 + 12 * sin(t * 3)], [-206, -306 + 12 * sin(t * 3)]], c, 24, true); b.trong(() => b.net([[-222, -286], [-206, -306 + 12 * sin(t * 3)]], v, 24)); [-112, 84, -84, 112].forEach((x, i) => { const f = d != null ? sin(d + [0, 3.1, 3.1, 0][i]) * 30 : 0, cc = i < 2 ? toi(c, .84) : c; b.chi(x, -110, x + f, -22, 32, 24, cc); b.bd(x + f + 8, -13, 32, 17, '#fff1d8', 4.4); }); b.cong([[-160, -150], [-140, -206], [-40, -226], [70, -222], [140, -170], [120, -104], [0, -86], [-130, -96]], c, 5); b.trong(() => { for (let i = 0; i < 6; i++) b.gay([[-128 + i * 40, -216 + (i % 2) * 5], [-108 + i * 40, -216 + (i % 2) * 5], [-122 + i * 40, -152]], v, 0); b.cong([[-110, -104], [0, -96], [100, -112], [20, -126], [-80, -122]], '#fff1d8', 0); });
  b.c.translate(140, -206 + 3 * sin(t * 2.4)); for (const s of [-1, 1]) { b.tr(s * 56, -62, 25, c, 5); b.trong(() => b.tr(s * 56, -62, 12, '#fff1d8', 0)); } b.bd(0, -10, 82, 74, c, 5); b.trong(() => { b.bd(0, 24, 46, 32, '#fff1d8', 0); for (const s of [-1, 1]) { b.gay([[s * 78, -26], [s * 48, -18], [s * 78, -10]], v, 0); b.gay([[s * 78, 6], [s * 52, 8], [s * 76, 20]], v, 0); const m = p.mat || 'gian'; if (m === 'so') { b.tr(s * 30, -16, 18, '#fff', 4); b.tr(s * 30, -14, 6, M, 0); b.net([[s * 46, -46], [s * 16, -40]], v, 7); } else { b.bd(s * 30, -14, 13, 14, '#ffe07a', 4); b.tr(s * 30, -12, 6, M, 0); b.net([[s * 48, -30], [s * 14, -40 + 22]], v, 8); } } b.gay([[-9, -72], [9, -72], [0, -44]], v, 0); b.net([[-22, -66], [-14, -46]], v, 7); b.net([[22, -66], [14, -46]], v, 7); b.cong([[-13, 8], [13, 8], [0, 22]], '#7a3a2c', 3); if (p.mieng > .1) { b.cong([[-26, 32], [26, 32], [18, 34 + 30 * p.mieng], [-18, 34 + 30 * p.mieng]], '#7a2020', 4); b.gay([[-20, 33], [-10, 33], [-15, 47]], '#fff', 0); b.gay([[20, 33], [10, 33], [15, 47]], '#fff', 0); } else { b.net([[-20, 34], [0, 28], [20, 34]], M, 5, true); } for (const s of [-1, 1]) for (const y of [22, 32]) b.net([[s * 36, y], [s * 84, y - 6]], '#fff', 3); });
}
export function trau(b, p = {}) {
  const t = b.t, d = p.di, c = '#5b5560'; [-118, 84, -90, 112].forEach((x, i) => { const f = d != null ? sin(d + [0, 3.1, 3.1, 0][i]) * 24 : 0; b.chi(x, -110, x + f, -24, 30, 22, toi(c, i < 2 ? .8 : 1)); b.cn(x + f - 24, -24, 48, 24, '#2f2a30', 4, 7); }); b.net([[-158, -180], [-184, -120], [-174 + 12 * sin(t * 3), -70]], toi(c, .8), 9, true); b.cong([[-164, -170], [-130, -226], [0, -232], [110, -240], [150, -180], [120, -104], [0, -84], [-140, -98]], c, 5);
  b.c.translate(168, -206); b.c.rotate(p.cui || 0); b.cong([[-30, -40], [-90, -84], [-104, -130], [-70, -112], [-20, -72], [20, -72], [56, -108], [92, -122], [76, -78], [28, -40]], '#d8ccb4', 5); b.cong([[-46, -46], [0, -62], [46, -40], [58, 20], [40, 66], [4, 72], [-28, 40]], c, 5); b.bd(-58, -34, 28, 13, c, 4.4, .3); b.trong(() => { b.cong([[0, 34], [44, 24], [44, 62], [6, 70]], '#857c86', 3.6); b.tr(16, 48, 5, M, 0); b.tr(34, 44, 5, M, 0); if (p.mat === 'to') { b.tr(16, -8, 14, '#fff', 4); b.tr(19, -7, 5, M, 0); } else { b.tr(18, -8, 8, M, 0); b.tr(20, -11, 2.6, '#fff', 0); } });
}
export function lon(b, p = {}) { const t = b.t, c = '#f2a7a0'; for (const x of [-62, -30, 36, 64]) b.chi(x, -50, x, -10, 17, 14, toi(c, .9)); b.net([[-98, -96], [-122, -112], [-112, -130], [-130, -136]], toi(c, .85), 7, true); b.cong([[-102, -90], [-70, -146], [20, -154], [88, -120], [84, -56], [0, -34], [-84, -44]], c, 5); b.c.translate(88, -110 + 3 * sin(t * 3)); for (const s of [-1, 1]) b.gay([[s * 14 - 10, -42], [s * 34 - 4, -72], [s * 40, -34]], toi(c, .85), 4.4); b.bd(6, 0, 48, 44, c, 5); b.bd(40, 10, 24, 20, toi(c, .9), 4.4); b.trong(() => { b.bd(34, 10, 4, 7, '#7a3a3a', 0); b.bd(48, 10, 4, 7, '#7a3a3a', 0); b.tr(14, -12, 6, M, 0); if (p.nhai) b.net([[14, 28], [28, 34 + 4 * sin(t * 12)], [40, 32]], M, 4, true); }); }

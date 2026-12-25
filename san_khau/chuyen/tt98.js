// TT-98 · Câu nói oan của hoàng hậu
import { phim, TR, DO } from '../phim.js';
const HH = { ...TR.hoanghau }, RX = { ...TR.quytoc, ao: '#6a4a3a' }, BB_ = { ...TR.batay }, DAN = [{ ...TR.dan, kieu: 'ngan', ao: '#9a7a5a', mu: 'khan', maumu: '#7a3a2a', da: '#f7dcc0' }, TR.batay, TR.betay2 || TR.betay];
const gato = b => { b.cn(-90, 20, 180, 70, '#f7d9c0', 6, 8); b.cn(-64, -40, 128, 62, '#fbe8d8', 6, 8); b.trong(() => { for (let i = 0; i < 6; i++) b.tr(-76 + i * 30, 24, 14, '#e8506a', 0); for (let i = 0; i < 5; i++) b.tr(-52 + i * 26, -36, 12, '#e8506a', 0); }); b.tr(0, -58, 18, '#d9402f', 5); }, GB = { box: [-110, -90, 110, 110], net: 1.7 };
const trich = (gia) => b => { b.cn(-230, -130, 460, 260, '#fff8e6', 7, 16); b.trong(() => { b.chu('“Cho họ ăn', 0, -56, 58, '#3a3040', 800); b.chu('bánh ngọt!”', 0, 12, 58, '#3a3040', 800); b.net([[20, 76], [190, 76]], '#b8a88a', 5); }); if (gia) { const q = Math.min(1, Math.max(0, (b.t - gia) / .16)); if (q > 0) { b.c.save(); b.c.rotate(-.18); b.c.scale(2 - q, 2 - q); b.cn(-190, -56, 380, 112, null, 13, 12, '#e3213a'); b.chu('TIN GIẢ', 0, 6, 92, '#e3213a', 900); b.c.restore(); } } }, TB = { box: [-250, -160, 250, 160], net: 1.7 };
const sachRx = b => { b.gay([[-190, -120], [0, -96], [190, -120], [190, 110], [0, 134], [-190, 110]], '#fbf3dc', 6); b.trong(() => { b.net([[0, -96], [0, 134]], '#a89a80', 5); for (let i = 0; i < 6; i++) { b.net([[-170, -74 + i * 30], [-24, -58 + i * 30]], '#b8ac94', 5); if (i !== 2 && i !== 3) b.net([[24, -58 + i * 30], [170, -74 + i * 30]], '#b8ac94', 5); } b.cn(22, 4, 150, 46, '#ffe07a', 0, 4); b.chu('một bà chúa…', 97, 26, 24, '#5a3a1a', 800); }); };
const banhmi = b => { b.cong([[-110, 30], [-120, -10], [-60, -46], [60, -46], [120, -10], [110, 30]], '#c9803a', 6); b.trong(() => { for (const x of [-60, 0, 60]) b.net([[x - 14, -34], [x + 14, 6]], '#f0c080', 9); }); };
export const canh = phim([
  ['pho', { d: [[DAN, 5, 'giu', 'buon', { cot: 5, dx: .7, z: .2 }]], c: [1.4, 3, 2.7] }],
  ['cung', { p: [[HH, -.2, .3, 'nghi', 'vui', { net: 1.9 }]], v: [[gato, .75, 1.35, .4, .9, 'nay', GB]], c: [1.5, 2.8, 2.4] }],
  ['mau:den', { v: [[trich(.55), 0, 1.5, .3, 1, '', TB]], fx: [['lac', '@sai', .08]], c: [1.5, 2.7, 2.3] }],
  ['cung:xanh', { p: [[HH, 0, .3, 'nay', 'mo', { net: 2 }]], b: [['MA-RI ĂNG-TOA-NÉT', '@ding', { co: 84, k: .86, nen: '#2f4a8a' }]], c: [1.55, 2.8, 2.4] }],
  ['cung:xanh', { p: [[HH, .55, .2, 'nay', 'mo', { net: 1.7 }], ['vuatay', -.6, .2, 'nghi', 'vui', { net: 1.7 }]], c: [1.5, 2.9, 2.6] }],
  ['phong', { p: [[RX, -.75, .3, 'lam', 'mo', { net: 1.7, cam: 'but' }]], v: [[sachRx, .45, 1.2, .4, .72, '', { box: [-210, -140, 210, 150], net: 1.7 }]], b: [['RÚT-XÔ', 'Rút-xô', { co: 120, k: .8, y: 3.1, nen: '#5a3a5a' }]], c: [1.5, 2.9, 2.6] }],
  ['phong', { v: [[sachRx, 0, 1.4, .4, 1.15, '', { box: [-210, -140, 210, 150], net: 1.8 }]], fx: [['hoi', '@vach', .8, 2.6]], c: [1.45, 2.6, 2.1] }],
  ['nui', { p: [[{ ...TR.betay, kieu: 'dam', toc: 'dai', mautoc: '#d9a83a', ao: '#d98aa8', mu: null }, 0, .4, 'nhay', 'vui', { net: 1.9 }]], b: [['ÁO, LÚC CÒN BÉ', '@bop', { co: 96, k: .82, nen: '#2f7a5a' }]], fx: [['hoa', '#ff9ab8']], c: [1.45, 2.8, 2.5] }],
  ['pho', { d: [[DAN, 5, 'nghi', 'lem', { cot: 5, dx: .7, z: .2 }]], fx: [['hoi', 'sao', -.6, 2.6, .8], ['hoi', 'tin', .6, 2.8, .8]], c: [1.45, 3, 2.7] }],
  ['cung', { d: [[['quytoc', 'hoanghau', 'quytoc2'], 5, 'nhay', 'vui', { cot: 5, dx: .72, z: 0 }]], fx: [['not', 0, 2.4, 0], ['hoa', '#ffe07a']], c: [1.5, 3.1, 2.8] }],
  ['pho', { p: [[BB_, -.4, .4, '', 'gian', { n: 'Bà bán bánh', net: 2 }]], v: [[banhmi, .7, 1.3, .5, .85, 'nay', { box: [-140, -70, 140, 50], net: 1.7 }], ['xu', .7, 2, .5, .7, 'nay']], c: [1.45, 2.6, 2.3] }],
  ['pho:dem', { d: [[DAN, 9, 'reo', 'gian', { cot: 5, dx: .66, z: .1, cam: 'gay_' }]], fx: [['lua', -1.2, .1, -1.2, .9], ['lua', 1.2, .1, -1.4, .9], ['co', 0, 2.7, -.8, '#c6281e', 1], ['lac', '@lua', .06]], b: [['1789', '1789', { co: 140, k: .5 }]], c: [1.5, 3.2, 2.9] }],
  ['phong', { v: [[trich(.1), 0, 1.6, .2, .95, '', TB], ['kinhlup', .6, 1.1, .6, 1.2, 'troi']], c: [1.5, 2.8, 2.5] }],
  ['phong', { p: [['hs2', -.35, .4, 'giu', 'lem', { net: 1.8, camT: 'dienthoai' }]], fx: [['hoi', 'nào', .6, 2.7]], c: [1.45, 2.7, 2.4] }],
]);

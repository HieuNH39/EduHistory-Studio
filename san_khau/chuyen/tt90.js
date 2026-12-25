// TT-90 · Se A-mi (phần 1)
import { phim, TR, DO, bocau } from '../phim.js';
export const MY = { ...TR.linhtay2, ao: '#7a7550', maumu: '#6a6a48' }, TTA = { ...TR.linhtay, ao: '#7a7550', maumu: '#7a7550', rau: 'ria' };
export const chim = (o = {}) => b => { bocau(b, '#8f9ab0', o); if (o.thu !== 0) { b.cn(-14, 44, 28, 20, '#c9953a', 4, 5); } }, CB = { box: [-160, -140, 140, 90], net: 1.6 };
export const ranh = S => { S.hop(0, 0, 1.2, 7, .55, .45, '#6a5640'); S.hop(0, 0, -.8, 7, .42, .5, '#6a5640'); };
export const NEN_ = 'chien';
const caythua = S => { for (const [x, z, h, i] of [[-2.4, -2.2, 3.4, 2], [2.4, -2.6, 3.8, 3], [-1, -4.4, 3.8, 4], [1.2, -5, 4, 5]]) S.cayTro(x, z, { h, hat: i }); };
const vongvay = b => { b.tr(0, 0, 200, '#6f9a5a', 7); b.trong(() => { for (let i = 0; i < 40; i++) b.tr(170 * Math.cos(i * 2.4) * Math.sqrt(i / 40), 170 * Math.sin(i * 2.4) * Math.sqrt(i / 40), 13, i % 2 ? '#5a8a4a' : '#4a7a3a', 0); b.tr(0, 0, 40, '#e8d29a', 5); b.chu('500', 0, 3, 36, '#5a3a1a', 900); const q = .5 + .5 * Math.sin(b.t * 5); for (let i = 0; i < 8; i++) { const a = i * .785, r = 118 - 18 * q; b.c.save(); b.c.rotate(a); b.c.translate(r, 0); b.gay([[30, -20], [-16, 0], [30, 20]], '#e3213a', 4); b.c.restore(); } }); }, VB = { box: [-220, -220, 220, 220], net: 1.6 };
export const canh = phim([
  ['mau:la', { v: [[vongvay, 0, 1.5, .2, 1.15, '', VB]], fx: [['lac', '@trong', .06]], c: [1.5, 2.8, 2.4] }],
  ['chien', { v: [[chim(), 0, 1.7, .4, 1.1, 'nay', CB]], fx: [['tia', 0, 1.7, '@truot', 1.4]], c: [1.5, 2.7, 2.3] }],
  ['chien', { f: caythua, b: [['10 – 1918', '1918', { co: 116, k: .72, y: 3.4 }], ['RỪNG ÁC-GON', 'Ác-gon', { co: 100, k: .74, y: 2.7, nen: '#3a4a3a' }]], c: [1.9, 4.2, 3.8] }],
  ['chien', { f: ranh, d: [[[MY], 4, 'giu', 'buon', { cot: 4, dx: .75, z: .2 }]], v: [['bat', -.5, .75, .95, .5], [b => { b.cn(-40, -26, 80, 60, '#3a3a44', 5, 6); b.net([[-52, -40], [52, -40]], '#3a3a44', 18, true); b.net([[-60, -60], [60, 60]], '#e3213a', 14); b.net([[60, -60], [-60, 60]], '#e3213a', 14); }, .55, 2.35, .3, .75, 'troi']], c: [1.35, 3, 2.7] }],
  ['chien', { f: ranh, d: [[[MY], 4, 'giat', 'to', { cot: 4, dx: .75, z: .2, t: '@phao' }]], fx: [['no', .8, .7, -1.6, '@phao'], ['no', -.9, .6, -1.9, 1.1], ['lac', '@phao', .14, .7], ['khoi', .8, .2, -1.7, 1.2, '#5a5450']], c: [1.35, 3, 2.8] }],
  ['chien', { f: ranh, p: [[TTA, -.3, .2, 'chilen', 'mo', { net: 1.7 }]], v: [[chim(), .35, 2.05, .3, .75, 'bay:.35', { ...CB, huong: 1 }]], c: [1.5, 2.9, 2.6] }],
  ['chien', { v: [[chim(), -.6, 2.3, .1, .8, 'mat', { ...CB, t: '@bich' }], [b => { b.cong([[-10, 0], [6, -26], [24, -6], [6, 14]], '#dfe5ee', 3); }, -.3, 1.5, .2, 1, 'troi']], fx: [['no', -.5, 2.2, -.3, '@bich']], c: [1.6, 3, 2.8] }],
  ['chien', { v: [[chim({}), .5, 2.4, .1, .8, 'mat', { ...CB, t: '@da' }], [b => { b.cong([[-10, 0], [6, -26], [24, -6], [6, 14]], '#dfe5ee', 3); }, .4, 1.4, .2, 1, 'troi']], fx: [['no', .5, 2.3, -.3, '@da']], c: [1.6, 3, 2.8] }],
  ['chien', { f: ranh, p: [[TTA, -.25, .3, '', 'buon', { n: 'Thiếu tá', net: 2 }]], v: [[chim({ dau: 1 }), .55, 1.35, .6, .75, 'nay', CB]], c: [1.45, 2.5, 2.2] }],
  ['chien', { v: [[chim(), -.3, 1.3, .3, 1.05, 'bay:.5', { ...CB, huong: 1 }], ...[0, 1, 2, 3].map(i => [b => b.net([[-40, 0], [40, -10]], '#ffd23f', 7), -1.4, 1 + i * .5, .2, .8, 'bay:4', { t: .2 + i * .22, box: [-60, -30, 60, 20] }])], c: [1.6, 3.1, 2.9] }],
  ['chien', { f: ranh, d: [[[MY, TTA], 4, 'nghi', 'to', { cot: 4, dx: .72, z: .25 }]], c: [1.35, 2.8, 2.5] }],
  ['chien', { v: [[chim(), 0, 2, .3, 1.1, 'rung', CB]], fx: [['no', .15, 2, 0, '@boom'], ['lac', '@boom', .16]], c: [1.7, 2.8, 2.6] }],
  ['chien', { f: S => { const g = S.vat(-160, -140, 140, 90, chim({ dau: 1 }), 0, .3, { y: 2.6, k: .95, net: 1.6, dong: true }); S.moiKhung(t => { const u = Math.min(1, t / 1.1); g.o.position.y = 2.6 - 2.25 * u * u; g.k.rotation.z = 4 * u; }); for (let i = 0; i < 5; i++) { const l = S.vat(-20, -40, 40, 30, b => b.cong([[-10, 0], [6, -26], [24, -6], [6, 14]], '#dfe5ee', 3), -.4 + i * .2, .2, { y: 2.4 - i * .2, k: .8, net: 1.5, dong: true }); S.moiKhung(t => { l.o.position.y = 2.4 - i * .2 - .5 * t; l.o.position.x = -.4 + i * .2 + .1 * Math.sin(t * 3 + i); }); } }, fx: [['bui', 0, 1.05, .8]], c: [1.4, 3, 2.7] }],
]);

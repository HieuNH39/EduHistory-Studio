// TT-81 · Người giật kíp nổ (phần 2)
import { phim, TR, DO } from '../phim.js'; import { BD, CH, P, doi, DB, goi } from './tt80.js';
const NVB = { ...TR.bodoi, mu: 'coianh', ao: '#6a8450' }, dh = b => { b.tr(0, 0, 130, '#f7f2e2', 9, '#3a3a44'); b.trong(() => { for (let i = 0; i < 12; i++) { const a = i * .5236; b.net([[108 * Math.sin(a), -108 * Math.cos(a)], [92 * Math.sin(a), -92 * Math.cos(a)]], '#3a3a44', 7); } const g = (8.5) * Math.PI / 6; b.net([[0, 0], [58 * Math.sin(g), -58 * Math.cos(g)]], '#2a2430', 12); b.net([[0, 0], [0, 88]], '#2a2430', 8); const q = b.t * 6.2; b.net([[0, 0], [90 * Math.sin(q), -90 * Math.cos(q)]], '#c6281e', 4); b.tr(0, 0, 10, '#2a2430', 0); }); }, HB = { box: [-150, -150, 150, 150], net: 1.8 };
const hao = S => { S.hop(0, 0, 1.15, 7, .62, .5, '#7a5f42'); S.hop(0, 0, -.9, 7, .5, .5, '#7a5f42'); };
const co = b => { b.net([[0, 200], [0, -330]], '#6b4326', 12); const w = 14 * Math.sin(b.t * 5); b.cong([[6, -326], [150, -310 + w], [300, -330 - w], [296, -140 - w], [150, -122 + w], [6, -140]], '#d42a1c', 6); b.trong(() => { const c = [150, -224]; b.c.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 22 : 54; b.c[i ? 'lineTo' : 'moveTo'](c[0] + r * Math.cos(a), c[1] + r * Math.sin(a)); } b.c.closePath(); b.c.fillStyle = '#ffd92e'; b.c.fill(); }); }, OB = { box: [-30, -360, 330, 220], net: 1.5 };
export const canh = phim([
  ['hang', { f: goi(8), fx: [['duoc', 1.1, 1.8, -.7, .4]], c: [1.05, 2.5, 2.1] }],
  ['mau:den', { v: [[doi({ n: 1, thuoc: 1 }), 0, 1.3, -.6, 1, '', DB]], fx: [['lac', '@boom', .08], ['tia', .25, .9, '@boom', .9]], c: [1.35, 3.4, 2.6, .1] }],
  ['nui:dem', { p: [[NVB, 0, .5, '', 'gian', { n: 'Anh Bạch', net: 2.1, tp: [150, 8] }], [BD, -.95, -.2, 'nghi', 'to', { net: 1.4 }], [CH, .95, -.2, 'nghi', 'to', { net: 1.4 }]], c: [1.5, 2.7, 2.2] }],
  ['nui:dem', { p: [[NVB, 0, .4, 'nay', 'mo', { net: 2 }]], b: [['NGUYỄN VĂN BẠCH', '@ding', { co: 88, k: .86, nen: '#2f5a3a' }]], fx: [['tia', 0, 1.6, '@ding', 1.4]], c: [1.5, 2.7, 2.3] }],
  ['hang', { p: [[NVB, -.5, .4, 'di:.3', 'gian', { net: 1.7, camT: 'den', tt: [80, 20] }]], f: S => S.nang({ mau: '#ffb870', manh: 1.7, tu: [-2, 4, 5], nen: .35 }), c: [1.3, 2.8, 2.5] }],
  ['nui:dem', { f: hao, d: [[[BD, CH], 5, 'cui', 'nham', { cot: 5, dx: .62, z: .2, y: -.12 }]], c: [1.25, 2.9, 2.6] }],
  ['mau:den', { v: [[dh, 0, 1.55, .3, 1.25, '', HB]], c: [1.55, 2.7, 2.1] }],
  ['nui:dem', { v: [[doi({ n: 1, locot: 0 }), 0, 1.1, -1.4, 1, 'rung', DB]], fx: [['no', .15, 1.7, -1, '@ram'], ['no', .5, 2.2, -1.2, .25], ['no', -.3, 1.9, -1.1, .4], ['lac', '@ram', .2, 1.2]], c: [1.6, 3.8, 3.4] }],
  ['nui:dem', { v: [[doi({ n: 0, locot: 0 }), 0, 1.1, -1.4, 1, 'rung', DB]], fx: [['khoi', .1, 1.4, -1, 2.4, '#5a4a40'], ['khoi', .5, 1.8, -1.2, 2, '#7a6a5a'], ['lua', .1, 1.8, -1.1, 1], ['lac', 0, .1, 1.4]], c: [1.6, 3.7, 3.5] }],
  ['nui:dem', { p: [[CH, 0, .4, 'chilen', 'gian', { net: 1.9 }]], b: [['TỔNG CÔNG KÍCH!', '@trong', { co: 98, k: .86 }]], fx: [['tia', 0, 1.7, '@trong', 1.6], ['lac', '@trong', .06]], c: [1.5, 2.7, 2.3] }],
  ['chien:dem', { d: [[[BD, CH, NVB], 9, 'chay:1', 'gian', { cam: 'sung', cot: 4, dx: .8, x: -.8, z: .2 }]], fx: [['no', 1.1, .9, -2.6, .3], ['no', -.9, 1.1, -2.8, 1], ['lua', 1.2, .1, -1.6, .8]], c: [1.45, 3.3, 3.1] }],
  ['nui:chieu', { v: [[doi({ n: 0, locot: 0 }), 0, 1.0, -1.4, 1, '', DB]], d: [[[BD, CH], 4, 'reo', 'vui', { cot: 4, dx: .72, z: .3 }]], fx: [['khoi', .6, 1.4, -1.2, 1, '#8a7a6a']], c: [1.6, 3.5, 3.2] }],
  ['nui:chieu', { v: [[co, -.3, 1.6, -.2, 1, '', OB]], d: [[[BD, CH], 6, 'reo', 'vui', { cot: 5, dx: .66, z: .3 }]], fx: [['tia', .3, 2.2, '@reo', 1.7], ['hoa', '#ffd23f']], c: [1.6, 3.3, 2.9] }],
  ['nui', { v: [[b => { b.bd(0, 0, 330, 90, '#6a4a30', 6); b.trong(() => { b.bd(0, 26, 260, 64, '#4a3220', 0); b.bd(0, 46, 170, 40, '#33221a', 0); }); }, 0, .28, -.7, 1, '', { box: [-350, -110, 350, 110], net: 1.3, quay: 0, dong: false }]], p: [['hs2', -.6, .5, 'nghi', 'to', { net: 1.6 }], ['hs', .6, .5, 'chitrai', 'to', { net: 1.6 }]], fx: [['hoi', 'chưa', 0, 2.7]], c: [1.35, 3, 2.7] }],
]);

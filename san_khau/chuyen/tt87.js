// TT-87 · Cái tay bơm (phần 2)
import { phim, TR, DO } from '../phim.js'; import { XN, QC, BC, THO, bom, PB, bando, MB, xuongbia } from './tt86.js';
const CON = { ...TR.ong, ao: '#5a6a4a', mautoc: '#8a5a2a', mu: null }, coc = b => { b.cong([[-50, -70], [-38, 70], [38, 70], [50, -70]], '#dff2fa', 6); b.trong(() => b.cong([[-46, -30], [-38, 70], [38, 70], [46, -30]], '#7ac0dc', 0)); }, CB = { box: [-70, -90, 70, 90], net: 1.8 };
const taybom = b => { b.net([[-90, 20], [20, -30], [60, 90]], '#8a5a34', 24, true); b.tr(62, 104, 22, '#6b4326', 6); b.tr(-92, 22, 20, '#4a4a50', 6); }, TB = { box: [-130, -60, 100, 140], net: 1.8 };
const catdat = b => { b.cn(-560, -60, 1120, 420, '#8a5f3a', 6); b.trong(() => { for (let i = 0; i < 50; i++) b.bd(-540 + (i * 173) % 1080, -20 + (i * 71) % 360, 12, 7, i % 2 ? '#7a5230' : '#9a6f48', 0); b.cn(120, -60, 90, 330, '#5a6a70', 6, 0); b.cn(126, 120, 78, 150, '#7ac0dc', 0); b.cn(-230, 20, 200, 150, '#4a3a2a', 7, 8); b.cn(-222, 70, 184, 94, '#7a8a3a', 0); for (let i = 0; i < 5; i++) { const q = (b.t * .5 + i * .2) % 1; b.tr(-30 + q * 156, 120 + 14 * Math.sin(i * 2 + q * 6), 10, '#7a8a3a', 0); } }); b.cn(-560, -84, 1120, 32, '#8f8a80', 5); b.c.save(); b.c.translate(165, -210); b.c.scale(.8, .8); bom({})(b); b.c.restore(); }, DB = { box: [-580, -460, 580, 380], net: 1.2, quay: 0 };
const cong_ = b => { b.tr(0, 0, 230, '#a85a44', 8); b.trong(() => { for (let i = 0; i < 20; i++) b.net([[190 * Math.cos(i * .314), 190 * Math.sin(i * .314)], [228 * Math.cos(i * .314), 228 * Math.sin(i * .314)]], '#8a4434', 5); b.tr(0, 0, 184, '#2a2430', 0); b.cong([[-190, 60], [-90, 50 + 8 * Math.sin(b.t * 4)], [0, 62], [90, 50 + 8 * Math.sin(b.t * 4 + 1)], [190, 60], [150, 190], [-150, 190]], '#4a8aa8', 0); }); }, GB = { box: [-250, -250, 250, 250], net: 1.5 };
export const canh = phim([
  ['phong', { p: [[CON, 0, .4, '', 'buon', { n: 'Con trai bà', net: 2, camT: coc, tt: [70, 60] }]], c: [1.5, 2.5, 2.2] }],
  ['phong', { p: [[CON, -.7, .3, '', 'mo', { n: 'Con trai bà', net: 1.7 }], [XN, .75, .3, 'giat', 'to', { net: 1.7, t: '@boom' }]], fx: [['tia', .75, 1.7, '@boom', 1.2], ['lac', '@boom', .06]], c: [1.45, 2.8, 2.4] }],
  ['mau:xanh', { v: [[bando({ n: 60, bom: 1, xa: 1 }), 0, 1.5, .1, 1, '', MB], [coc, .8, 2.45, .5, .6, 'nay', CB]], c: [1.5, 2.9, 2.5] }],
  ['pho19', { f: xuongbia, d: [[[THO], 3, 'nghi', 'vui', { cot: 3, dx: .8, z: .3 }]], fx: [['hoi', 'bia', .7, 2.8]], c: [1.5, 3.1, 2.8] }],
  ['pho19', { f: xuongbia, p: [[THO, -.55, .4, 'nay', 'vui', { net: 1.7, camT: 'coc' }]], v: [[bom(), .75, .75, .2, .9, '', PB], [b => { b.net([[-90, -90], [90, 90]], '#e3213a', 30); b.net([[90, -90], [-90, 90]], '#e3213a', 30); }, .75, 1, .6, .85, 'hien', { t: '@sai', box: [-120, -120, 120, 120] }]], c: [1.4, 2.9, 2.6] }],
  ['pho19', { p: [[XN, 0, .4, '', 'gian', { n: 'Bác sĩ Xnâu', net: 2.1, tp: [100, 6] }]], c: [1.5, 2.4, 2.1] }],
  ['pho19', { v: [[bom({ mat: 1 }), -.3, .85, .2, 1, '', PB], [taybom, .55, 1.6, .5, 1, 'roi', { ...TB, t: '@go' }]], fx: [['tia', .4, 1.5, '@go', 1], ['lac', '@go', .06]], c: [1.35, 2.7, 2.4] }],
  ['pho19', { d: [[['ong', 'ba', 'co', 'be', 'ong2', 'nay2'], 9, 'reo', 'vui', { cot: 5, dx: .66, z: .1 }]], fx: [['hoa', '#ffd23f'], ['tia', 0, 2, '@reo', 1.6]], c: [1.45, 3.1, 2.8] }],
  ['phong:dem', { p: [[XN, -.3, .3, 'nghi', 'mo', { net: 1.8, camT: 'kinhlup' }]], v: [['sach', .7, 1.2, .3, 1]], c: [1.45, 2.7, 2.4] }],
  ['mau:cam', { v: [[catdat, 0, 1.45, -.5, .95, '', DB]], fx: [['than', '@bich', -.3, 2.9]], c: [1.5, 3.3, 2.7] }],
  ['mau:xanh', { v: [[cong_, 0, 1.45, .1, 1.05, '', GB]], c: [1.5, 2.9, 2.4] }],
  ['pho19', { d: [[['hs', 'nay2', 'nay', 'co', 'be', 'hs2'], 8, 'nay', 'vui', { cot: 4, dx: .75, z: .1, camT: coc }]], fx: [['sang']], c: [1.45, 3.1, 2.8] }],
  ['phong', { p: [['hs', -.4, .4, 'chilen', 'vui', { net: 1.7 }]], v: [[b => { for (let i = 0; i < 9; i++) b.tr(-60 + (i * 47) % 130, -40 + (i * 31) % 90 + 5 * Math.sin(b.t * 4 + i), 14 + i % 3 * 6, '#eaf6fb', 4); b.cn(-50, 40, 100, 60, '#f7b8c8', 5, 16); }, .6, 1.2, .4, 1, 'troi', { box: [-100, -80, 110, 120], net: 1.7 }]], fx: [['hoi', 'tay', .1, 2.7]], c: [1.45, 2.8, 2.5] }],
]);

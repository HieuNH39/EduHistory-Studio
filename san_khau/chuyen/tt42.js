// TT-42 · Xe đạp thồ
import { phim } from '../phim.js';
const xe = (x, y, z, k, an = '', o = {}) => ['xetho', x, y, z, k, an, { box: [-190, -290, 180, 80], quay: 0, net: 1.3, ...o }];
const doan = (S, n, v = .55) => { for (let i = 0; i < n; i++) { const z = -.2 - i * .9, x = 1.1 - i * .95; const g = S.vat(-190, -290, 180, 80, b => { b.lan = 5; xeTho(b); }, x, z, { y: .24, k: .86, dong: true, quay: 0 }), p = S.nguoi({ ...DC[i % 3], nghieng: .16, tp: [84, 6], tt: [70, 10], mat: 'gian' }, x - .78, z + .06, { net: 1.1, k: .92 }); S.moiKhung(t => { g.o.position.x = x + v * t; p.o.position.x = x - .78 + v * t; p.p.di = t * 8 + i; g.o.position.y = .24 + .02 * Math.abs(Math.sin(t * 9 + i)); }); } };
import { TR, DO } from '../phim.js'; const xeTho = DO.xetho, DC = [TR.dancong, TR.dancongnu, TR.dancong];
export const canh = phim([
  ['nui', { v: [['xedap', 0, .5, .4, 1.25, 'nay']], c: [1.15, 2.6, 2.3] }],
  ['nui', { v: [xe(0, .34, .4, 1.3, '')], b: [['HƠN 300 KG', '@boom', { co: 110 }]], fx: [['lac', '@boom', .1], ['bui', 0, '@boom', 1.4]], c: [1.3, 2.9, 2.6] }],
  ['nui', { p: [['dancong', -.5, .2, 'khoanh', 'vui'], ['dancongnu', .55, .1, 'gat', 'vui']], fx: [['hoi', 'tin', .05, 2.6]] }],
  ['chien', { d: [[['linhphap'], 6, '', 'mo', { cam: 'sung', cot: 3, dx: .9 }]], b: [['1954', 'năm', { co: 130 }]], fx: [['co', 1.1, 2.7, -1.6, '#3a5a9a', .9]] }],
  ['chien', { p: [['linhphap', 0, .4, '', 'vui', { n: 'Sĩ quan Pháp', net: 2, k: 1 }]], c: [1.55, 2.2, 1.85] }],
  ['nui', { v: [xe(0, .34, .4, 1.25, 'hien', { t: .02 })], fx: [['tia', 0, 1.2, '@chuong_xe', 1.2]], b: [['XE ĐẠP!', '@chuong_xe', { co: 120 }]] }],
  ['nui', { f: S => doan(S, 5), b: [['HƠN 20 000 CHIẾC', 'vạn', { co: 88, k: .84 }]], c: [1.4, 3.4, 3.1] }],
  ['rung', { v: [xe(.25, .34, .3, 1.15, 'rung')], p: [['dancong', -1, .5, 'chi', 'mo', { net: 1.6 }]], b: [['TAY LÁI TRE', 'tre', { co: 88, k: .7, nen: '#4a7a34' }]] }],
  ['rung', { v: [xe(.45, .34, .2, 1.1)], p: [['dancongnu', -.75, .3, 'chi', 'gian', { net: 1.6, o: { nghieng: .14 } }]], c: [1.3, 2.8, 2.4] }],
  ['rung', { p: [['dancong', .85, .2, 'lam', 'mo', { huong: -1, net: 1.5 }]], v: [[b => { b.tr(0, 0, 110, null, 30, '#2f3a4a'); b.trong(() => { for (let i = 0; i < 16; i++) { const a = i * .393, on = i < b.t * 11; if (on) b.net([[92 * Math.cos(a), 92 * Math.sin(a)], [128 * Math.cos(a + .12), 128 * Math.sin(a + .12)]], '#d9c08a', 17); } for (let i = 0; i < 8; i++) b.net([[0, 0], [92 * Math.cos(i * .785), 92 * Math.sin(i * .785)]], '#8a94a4', 4); }); }, -.35, 1.05, .4, 1.15, '', { box: [-150, -150, 150, 150] }]], c: [1.2, 2.6, 2.2] }],
  ['nui:dem', { f: S => doan(S, 5, .5), fx: [['duoc', -1.4, 1.7, -2, .5]], c: [1.35, 3.2, 2.8] }],
  ['song', { f: S => doan(S, 3, .6), fx: [['toe', .4, .3, .8], ['toe', -.6, .9, .7]], c: [1.35, 3.1, 2.9] }],
  ['mau:cam', { v: [xe(-.62, .55, .3, .78, '')], f: S => { for (let i = 0; i < 12; i++) S.nguoi({ ...DC[i % 3], mat: 'to', tt: [40, 120], tp: [40, 120] }, .42 + (i % 4) * .28, -.1 - Math.floor(i / 4) * .55, { k: .62, net: .9, y: Math.floor(i / 4) * .32 }); }, b: [['=', '@bich', { co: 150, k: .5, y: 2.5 }]], fx: [['lac', '@bich', .07]], c: [1.35, 2.9, 2.6] }],
  ['nui', { d: [[['bodoi', 'bodoi2', 'dancong'], 9, 'reo', 'vui', { cot: 3, dx: .85, t: '@reo' }]], fx: [['hoa', '#ffd23f'], ['co', -.2, 2.9, -.3, '#c6281e', 1.2]], c: [1.6, 3.2, 2.9] }],
  ['lang', { v: [['xedap', 0, .5, .3, 1.15, 'nay']], p: [['hs', -.35, .45, 'nay', 'vui', { y: .55, k: .8, tt: [60, 60] }]], fx: [['hoi', 'mấy', .8, 2.5]], c: [1.35, 2.7, 2.4] }],
]);

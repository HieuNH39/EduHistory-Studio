// TT-60 · Hai Bà Trưng
import { phim, TR, DO, NV } from '../phim.js';
const T1 = { ...TR.nutuong, ao: '#d9a62f', ao2: '#b5392b', mu: 'trum', maumu: '#e8b02e' }, T2 = { ...TR.nutuong, ao: '#3f8a5a', ao2: '#f3cf6b', mu: 'trum', maumu: '#7ab86a' }, NT = { ...TR.nutuong }, HAN = [{ ...TR.minh, ao: '#4a4a5a', maumu: '#2f2f3a' }, { ...TR.minh2, ao: '#5a4a4a' }], TD = { ...TR.sughia, ao: '#5a5a6a', rau: 'dai' }, vua1 = { ...TR.vua, ao: '#e0ae34', toc: 'dai', rau: null, da: '#f8dcc4' };
const voi = (S, x, z, P, { k = .62, v = .3, lat = 0, sau = 0 } = {}) => { const a = S.thu('voi', { di: 0, voi: .5, mat: 'mo' }, x, z, { k, net: 1.2, lat: !!lat }), r = S.nguoi({ ...P, mat: 'gian', cam: DO.guom, tp: [140, 10], tt: [40, 60] }, x - (lat ? -.1 : .1), z - .02, { k: .72, net: 1.3, rong: 300, y: 1.42 * k / .62 * .62 }); const Y = 390 / 270 * k - .28; S.moiKhung(t => { const X = x + v * t; a.o.position.x = X; a.p.di = t * 4; a.p.voi = .4 + .4 * Math.sin(t * 2); r.o.position.set(X - .12, Y + .03 * Math.abs(Math.sin(t * 4)), z - .02); }); };
export const canh = phim([
  ['dong', { f: S => { voi(S, -.75, .1, T1, { k: .66 }); voi(S, .55, -1.2, T2, { k: .62 }); }, fx: [['lac', .1, .03, .8]], c: [1.45, 3.2, 3] }],
  ['nui:chieu', { p: [[TD, -.6, .3, 'chay:.8', 'to', { net: 1.6 }]], d: [[HAN, 4, 'chay:.8', 'to', { cot: 4, dx: .7, x: -1.3, z: -.6 }]], c: [1.4, 3.1, 2.9] }],
  ['nui:chieu', { p: [[{ ...TD, rau: null }, -1, .3, 'chay:1.1', 'to', { net: 1.7 }]], v: [[b => { b.cong([[-30, -10], [-11, -2], [11, -2], [30, -10], [19, 38], [0, 66], [-19, 38]], '#2b2023', 4); }, -.2, .9, .6, 1.1, 'roi', { t: '@truot' }]], fx: [['bui', -1.4, .1, .7]], c: [1.4, 2.9, 2.8] }],
  ['lang:chieu', { b: [['NĂM 40', 'xuân', { co: 130, k: .66 }]], d: [[['dan', 'ba2', 'dan3', 'ba'], 4, 'cui', 'buon', { cot: 4, dx: .8, z: -.3 }]], c: [1.4, 3.2, 2.9] }],
  ['trieu:tim', { p: [[TD, 0, .3, 'giu', 'lem', { net: 1.8 }]], v: [['mamvang', -.95, 1, .4, .7], ['hom', .95, .4, .4, .9]], c: [1.45, 2.8, 2.4] }],
  ['song', { p: [[T1, 0, .4, '', 'gian', { n: 'Trưng Trắc', net: 2, camT: 'guom', tt: [146, 8] }]], fx: [['co', 1.05, 2.8, -.8, '#e8b02e', 1]], c: [1.55, 2.4, 2] }],
  ['song', { p: [['chieng', 0, .4, 'danh', 'gian', { net: 1.6, cam: b => b.net([[0, 30], [0, -80]], '#7a5230', 14) }]], v: [['trong', .55, .55, .7, 1.15, 'rung']], fx: [['tia', .55, .8, '@trong', .9], ['lac', '@trong', .05]], b: [['HÁT MÔN', '@trong', { co: 112, k: .74 }]], c: [1.4, 2.9, 2.6] }],
  ['song', { d: [[[NT, T2, { ...NT, ao: '#7a4a9a' }, 'dan', { ...NT, ao: '#2f6fa8' }], 10, 'nay', 'gian', { cam: 'giao', cot: 5, dx: .7 }]], b: [['NỮ TƯỚNG', '@ding', { co: 112, k: .74, nen: '#b03a6a' }]], c: [1.5, 3.3, 3] }],
  ['dong', { f: S => { S.congThanh(0, -4, { k: 1.05 }); voi(S, -.9, .3, T1, { k: .6, v: .45 }); }, fx: [['no', .3, 1.2, -3, '@phao'], ['lac', '@phao', .08]], b: [['CỔ LOA', 'Loa', { co: 110, k: .56, y: 3.3 }]], c: [1.6, 3.9, 3.6] }],
  ['nui', { p: [[T1, -.5, .3, 'reo', 'vui', { net: 1.6 }], [T2, .5, .3, 'reo', 'vui', { net: 1.6 }]], b: [['65 THÀNH', 'lăm', { co: 140, k: .8 }]], fx: [['co', -1.35, 2.5, -.6, '#e8b02e', .9], ['co', 1.1, 2.5, -.8, '#c6281e', .9], ['tia', 0, 1.5, 'lăm', 1.4]], c: [1.5, 3.1, 2.8] }],
  ['trieu', { p: [[vua1, 0, .2, 'nay', 'vui', { net: 1.8, t: 0 }]], d: [[['quan', 'dan', NT], 4, 'cui', 'vui', { cot: 4, dx: .85, z: -.7 }]], b: [['TRƯNG NỮ VƯƠNG', '@reo', { co: 94, k: .84, nen: '#c98f1f' }]], fx: [['tia', 0, 1.7, '@reo', 1.3], ['hoa', '#ffd23f']], c: [1.5, 3, 2.5] }],
  ['mau:do', { p: [[vua1, 0, .2, 'khoanh', 'mo', { net: 2 }]], b: [['NGƯỜI PHỤ NỮ ĐẦU TIÊN', 'đầu', { co: 76, k: .86, nen: '#c98f1f' }]], fx: [['sang']], c: [1.55, 2.5, 2] }],
  ['song:chieu', { v: [['guom', 0, 1.1, .3, 1.4, '', { goc: Math.PI }], ['hoa', -.4, .5, .5, .8], ['hoa', .4, .45, .5, .7]], c: [1.35, 2.8, 2.4] }],
  ['nui', { d: [[[NT, 'linh', T2, 'linh2', 'dan'], 10, 'reo', 'vui', { cot: 5, dx: .7, t: .2 }]], fx: [['co', -.1, 3, -.6, '#c6281e', 1.2], ['tia', 0, 1.6, 'được', 1.4]], c: [1.6, 3.4, 3.1] }],
  ['lang', { p: [['hs2', -.45, .3, 'nghi', 'vui', { net: 1.6 }], ['hs', .55, .2, 'gat', 'vui', { net: 1.5 }]], fx: [['hoi', 'nào', .05, 2.6]], c: [1.4, 2.8, 2.5] }],
]);

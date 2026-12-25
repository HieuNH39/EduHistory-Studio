// TT-48 · Vụ án hoá hổ hồ Dâm Đàm
import { phim, TR, DO, NEN } from '../phim.js';
const LT = { ...TR.quan2, ao: '#4a5a8a' }, CA = { ...TR.dan2, ao: '#5a6a5a' };
NEN.suong = (S, k) => { S.troi(['#9aa8b0', '#c4ccd0', '#dfe2de'], '#c2cacc', 4, 17); S.nang({ mau: '#f4f0e0', manh: 2.6, tu: [-3, 7, 6], nen: .95, r: 8 }); S.nuoc({ y: 0, song: .05, v: .8, m: '#5f8a94' }); for (let i = 0; i < 5; i++) S.khoi(-3 + i * 1.5, .1, -1.2 - (i % 2) * 1.4, { m: '#eef2f2', k: 2.4, cao: .5, v: .1, o: .5 }); };
const thuyenHo = (S, x, z, v, o = {}) => { const a = S.vat(-280, -60, 280, 70, b => { b.cong([[-260, -44], [-190, 40], [190, 40], [260, -44], [160, -6], [-160, -6]], '#8b5a34', 5); b.trong(() => b.net([[-206, 14], [206, 14]], '#6b4326', 5)); }, x, z, { y: .28, k: .95, net: 1.3, quay: 0 }), h = S.thu('ho', { mat: 'gian', mieng: .8, ...o }, x, z - .05, { y: .4, k: .95, net: 1.5 }); S.moiKhung(t => { const X = x + v * t; a.o.position.x = X; h.o.position.x = X + .1; a.o.position.y = .28 + .04 * Math.sin(t * 5); h.o.position.y = .42 + .05 * Math.sin(t * 5); a.k.rotation.z = .03 * Math.sin(t * 4); }); return h; };
export const canh = phim([
  ['suong', { c: [1.2, 3.2, 2.7] }],
  ['suong', { f: S => { const a = S.vat(-280, -60, 280, 70, b => b.cong([[-260, -44], [-190, 40], [190, 40], [260, -44], [160, -6], [-160, -6]], '#4a4a4a', 5), 0, 0, { y: .28, k: .9 }), h = S.vat(-120, -190, 120, 20, b => b.cong([[-90, 10], [-80, -110], [-50, -160], [-24, -130], [24, -130], [50, -160], [80, -110], [90, 10]], '#3a3a3e', 5), 0, -.05, { y: .4, k: .9 }); S.moiKhung(t => { a.o.position.set(-1.2 + .8 * t, .28, -1.6 + .9 * t); h.o.position.set(-1.1 + .8 * t, .42, -1.65 + .9 * t); }); }, c: [1.1, 3, 2.6] }],
  ['suong', { f: S => thuyenHo(S, -.1, .4, .1), fx: [['than', '@boom', .55, 2.45], ['lac', '@boom', .1]], c: [1.15, 2.7, 2.2] }],
  ['song', { f: S => { S.nuoc({ y: .1, song: .05, z: 2, rong: 22 }); S.thuyen({ x: 0, z: -.3, dai: 4.4, rong: 1.2, cao: .6, m: '#a84a2c', son: '#e8b84a' }); }, p: [['vua', 0, -.5, 'nay', 'vui', { y: .3, k: .88 }], ['quan', .85, -.6, 'nay', 'vui', { y: .3, k: .82 }]], b: [['1096', '1096', { co: 130 }]], c: [1.6, 3.3, 3] }],
  ['suong', { p: [['vua', 0, .3, 'run', 'to', { net: 1.6 }], ['quan', -.95, 0, 'run', 'to'], ['quan3', .95, 0, 'run', 'to']] }],
  ['suong', { p: [[CA, 0, .4, '', 'gian', { n: 'Ông đánh cá', net: 2 }]], c: [1.5, 2.2, 1.9] }],
  ['suong', { f: S => thuyenHo(S, .3, 0, 0), v: [['luoi', .3, 1.1, .5, 1.35, 'roi', { t: '@vut', box: [-170, -130, 170, 110] }]], p: [[CA, -1.05, .5, 'chi', 'gian', { net: 1.5 }]], fx: [['toe', .4, '@vut', 1.2, .15, .6]], c: [1.2, 3, 2.7] }],
  ['suong', { v: [['luoi', 0, 1.25, .4, 1.5, 'rung', { box: [-170, -130, 170, 110] }], [b => b.bd(0, 0, 70, 90, '#4a4038', 5), 0, 1.1, .2, 1, 'rung']], fx: [['hoi', .15, 0, 2.7]], c: [1.35, 2.5, 2.2] }],
  ['suong', { p: [[LT, 0, .3, 'giat', 'to', { net: 1.9, t: '@truot' }]], v: [['luoi', 0, 1.2, .1, 1.3, 'mat', { t: '@truot', box: [-170, -130, 170, 110] }]], b: [['LÊ VĂN THỊNH', '@truot', { co: 100, k: .8 }]], fx: [['hoi', '@truot', .9, 2.35]], c: [1.5, 2.7, 2.3] }],
  ['trieu', { p: [[LT, -.6, .2, 'chi', 'vui', { net: 1.6, camT: 'sach', tt: [50, 90] }], ['vuatre', .7, .2, 'gat', 'vui', { net: 1.5 }]], b: [['NGƯỜI ĐỖ ĐẦU', 'đỗ', { co: 98, k: .82, nen: '#2f5a8a' }]] }],
  ['nui:chieu', { p: [[{ ...LT, mu: null, ao: '#8a8274' }, 0, .3, 'di:.35', 'buon', { huong: -1, net: 1.6 }], ['linh', 1, -.1, 'di:.35', 'gian', { cam: 'giao', huong: -1 }]], c: [1.4, 3, 2.7] }],
  ['mau:den', { f: S => { S.thu('ho', { mat: 'gian' }, -.7, 0, { net: 1.4, k: .8, y: .3 }); }, p: [[LT, .75, .1, 'lac', 'buon', { net: 1.5 }]], b: [['≠', .5, { co: 170, k: .5, y: 2.55 }]], c: [1.35, 2.9, 2.6] }],
  ['phong', { p: [['nhabac', .3, .2, 'chi', 'mo', { net: 1.7, nhin: -.5 }]], v: [['sach', -.65, 1.35, .5, 1.15]], b: [['BỊ OAN?', '@vach', { co: 120, k: .7 }]], c: [1.45, 2.7, 2.3] }],
  ['lang', { v: [['rongda', 0, 1.15, .4, 1.2, 'hien', { t: '@da', box: [-190, -150, 190, 140], net: 1.7 }]], fx: [['bui', 0, '@da', 1.3, '#a8a49a']], b: [['BẮC NINH', 'Bắc', { co: 108, k: .74 }]], c: [1.4, 2.8, 2.4] }],
  ['mau:den', { v: [['rongda', .1, 1.4, .4, 1.6, 'rung', { box: [-190, -150, 190, 140], net: 2 }]], c: [1.45, 2.2, 1.6, .3] }],
  ['suong', { f: S => thuyenHo(S, .3, -1.4, .12, { mat: 'mo' }), p: [['hs2', -.7, .4, 'nghi', 'to', { net: 1.6 }]], fx: [['hoi', 'chuyện', .4, 2.6]], c: [1.35, 3, 2.7] }],
]);

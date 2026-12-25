// TT-43 · Trần Khánh Dư bán than
import { phim, TR, DO } from '../phim.js';
const than = b => { b.cong([[-90, 40], [-70, -10], [70, -10], [90, 40]], '#8a6a3a', 5); for (const [x, y, r] of [[-46, -16, 26], [0, -26, 30], [44, -14, 25], [-20, -46, 20], [24, -48, 19]]) b.tr(x, y, r, '#2f2b30', 4.5); };
const du = { ...TR.dan2, ao: '#4f4a48', da: '#c99a70', rau: 'ria', mautoc: '#241c1c' }, duT = { ...TR.tuong2, rau: 'ria' };
const thuyen = (S, x, z, k = 1, m = '#8b5a34') => S.thuyen({ x, z, dai: 3.6 * k, rong: 1 * k, cao: .5 * k, m });
export const canh = phim([
  ['song', { p: [['vua', 0, -.6, 'nay', 'mo', { y: .35, k: .9 }], ['quan', .95, -.8, 'nay', 'mo', { y: .35, k: .82 }]], f: S => { S.thuyen({ x: .2, z: -.4, dai: 4.4, rong: 1.2, cao: .6, m: '#a84a2c', son: '#e8b84a' }); S.nuoc({ y: .12, song: .05, z: 2, rong: 20 }); } , c: [1.7, 3.3, 3] }],
  ['song', { p: [[du, 0, .3, 'giat', 'to', { net: 2, t: '@truot' }]], v: [[than, .75, .4, .5, .9]], fx: [['than', '@truot', -.7, 2.4]], c: [1.4, 2.4, 2] }],
  ['song', { p: [['vua', -.1, .3, '', 'to', { n: 'Vua Trần', net: 2 }], ['quan2', 1, -.5, 'nghi', 'mo']], c: [1.5, 2.3, 1.95] }],
  ['song', { p: [[du, 0, .3, 'lac', 'buon', { net: 2, ngang: .3 }]], v: [[than, -.8, .3, .6, .8]], c: [1.35, 2.3, 1.8] }],
  ['mau:do', { p: [[du, -.62, .1, '', 'mo', { net: 1.6 }], [duT, .62, .1, 'moc', 'gian', { t: '@ding', cam: 'guom', tp: [40, 60], net: 1.6 }]], b: [['TRẦN KHÁNH DƯ', '@ding', { co: 92, k: .82 }]], fx: [['tia', .6, 1.4, '@ding', .9]] }],
  ['trieu', { p: [[du, 0, .4, 'cui', 'buon', { net: 1.6 }], ['quan', -1, -.5, 'lac', 'gian'], ['quan3', 1, -.5, 'lac', 'gian']], b: [['CÁCH CHỨC', 'cách', { co: 104, k: .72 }]] }],
  ['nui', { d: [[['giac', 'giac2'], 10, 'buoc:.4', 'gian', { cam: 'giao', cot: 4, dx: .82 }]], b: [['1282', '1282', { co: 130 }]], fx: [['bui', 0, .1, 2.2]], c: [1.5, 3.4, 3] }],
  ['san', { p: [['vua', -.62, .1, 'giu', 'vui', { cam: null, net: 1.5 }], [du, .75, .2, 'cui', 'mo', { huong: -1, net: 1.5 }]], v: [['aobao', .05, 1.5, .5, .62, 'troi']], c: [1.45, 2.8, 2.4] }],
  ['bien', { f: S => { S.thuyenChien(.2, -2, { k: 1.1, co: '#c6281e' }); S.thuyenChien(-3, -5, { k: .9 }); S.thuyenChien(3.2, -6, { k: .9 }); }, b: [['VÂN ĐỒN', '@trong', { co: 110, y: 4, z: -1, k: 1.1 }]], c: [2, 5, 4.4] }],
  ['bien', { f: S => { for (const [x, z, k] of [[0, -1.6, 1.15], [-2.9, -4, 1], [2.8, -4.6, 1]]) S.thuyenGiac(x, z, { k }); }, v: [[b => { for (const x of [-60, 0, 60]) b.cong([[x - 34, 30], [x - 30, -30], [x + 30, -30], [x + 34, 30]], '#d9c08a', 5); b.cong([[-64, -24], [-56, -74], [0, -74], [6, -24]], '#e2ca96', 5); b.cong([[4, -24], [12, -74], [64, -74], [70, -24]], '#cfb47c', 5); }, 0, .85, -.7, .9, 'troi']], c: [1.7, 4.4, 4] }],
  ['song', { p: [[duT, 0, .4, 'chi', 'gian', { n: 'Trần Khánh Dư', net: 2, camT: 'guom', tt: [140, 10] }]], fx: [['co', 1, 2.7, -.8, '#c6281e', .9]], c: [1.5, 2.3, 1.95] }],
  ['bien:chieu', { f: S => { S.thuyenGiac(.2, -1.8, { k: 1.1 }); S.thuyenGiac(2.6, -4.4, { k: .9 }); S.lua(.3, .7, -1.5, { k: 1.4 }); S.lua(-.5, .5, -1.4, { k: .9 }); }, fx: [['no', 0, .7, -1.2, '@um'], ['toe', -.7, '@um', 1.8, .2, -.8], ['khoi', .3, 1.4, -1.6, 1.8, '#5a5050']], c: [1.7, 4.2, 3.8] }],
  ['nui:chieu', { d: [[['giac', 'giac2'], 6, 'di:.35', 'buon', { huong: -1, cot: 3, dx: .85, o: { nghieng: -.1, dau: .2 } }]], v: [['bat', .1, 2.6, .8, .7, 'troi']], c: [1.5, 3, 2.7] }],
  ['bien', { f: S => { for (let i = 0; i < 9; i++) S.tru(-2.6 + i * .66, -.4, -.4 - (i % 3) * .7, .08, 1.5 + (i % 2) * .4, '#6b4326', { nghieng: 1 }); const g = S.thuyenGiac(.2, -2.4, { k: 1.1 }); S.lac(.2, .06); }, fx: [['toe', .3, .3, 1.8, .1, -.9], ['toe', -.8, .7, 1.4, .1, -.7]], b: [['BẠCH ĐẰNG', 'Bạch', { co: 112, y: 3.5, z: -.6, k: 1 }]], c: [1.8, 4.2, 3.8] }],
  ['mau:do', { p: [[du, -.62, .1, 'lac', 'buon', { net: 1.6 }], [duT, .62, .1, 'moc', 'vui', { t: 'chuyện', cam: 'guom', tp: [140, 10], net: 1.6 }]], fx: [['tia', .6, 1.4, 'chuyện', .9]] }],
  ['song', { p: [[duT, -.15, .3, 'gat', 'vui', { net: 1.8 }]], v: [[than, .85, .35, .3, .8], ['aobao', -1, 1.5, -.4, .55, 'troi']], fx: [['hoi', 'cơ', .75, 2.5]], c: [1.45, 2.7, 2.4] }],
]);

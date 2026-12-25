// TT-46 · Tô Hiến Thành
import { phim, TR } from '../phim.js';
const T = { ...TR.quangia, ao: '#2f5a7a' }, TH = TR.nuquy, VT = { ...TR.quan3, rau: null }, TT = { ...TR.quan, rau: 'ria' };
const giuong = b => { b.cn(-230, 0, 460, 70, '#7a4a2a', 5, 8); b.cn(-230, -70, 40, 140, '#8a5a34', 5, 6); b.cong([[-180, 4], [-150, -40], [120, -36], [216, -10], [216, 16]], '#3f6a9a', 5); };
export const canh = phim([
  ['nha', { v: [['mamvang', 0, 1.35, .5, 1.25, 'len']], fx: [['tia', 0, 1.45, '@ding', 1.2], ['sang']], c: [1.4, 2.5, 2.1] }],
  ['nha', { p: [[T, .1, .1, 'lac', 'nham', { net: 1.9 }]], v: [['mamvang', -.95, 1.1, .5, .75]], c: [1.45, 2.4, 1.9] }],
  ['trieu', { p: [['vuatre', 0, .3, 'nay', 'buon', { k: .72, net: 1.7 }], ['quan', -.95, -.3, 'cui', 'buon'], ['quan3', .95, -.3, 'cui', 'buon', { huong: -1 }]], c: [1.3, 2.8, 2.3] }],
  ['trieu', { p: [[T, .5, .2, 'cui', 'mo', { huong: -1, net: 1.6 }], ['vuatre', -.6, .3, 'chi', 'vui', { k: .72, net: 1.6 }]], b: [['TÔ HIẾN THÀNH', '@trong', { co: 98, k: .82 }]] }],
  ['trieu:tim', { p: [[TH, -.45, .3, 'chi', 'lem', { net: 1.8 }], [TR.begai && { ...TR.vuatre, mu: 'buoc', maumu: '#c6502f', ao: '#8a5a9a', nho: .9 }, .75, 0, 'khoanh', 'vui', { net: 1.4 }]], c: [1.45, 2.7, 2.3] }],
  ['nha:dem', { p: [['quan3', .35, .1, 'giu', 'lem', { net: 1.6 }]], v: [['mamvang', .35, 1.2, .5, .72], ['hom', -.9, .35, .3, 1.1]], fx: [['sang'], ['duoc', -1.4, 1.8, -.8, .5]], c: [1.4, 2.8, 2.4] }],
  ['nha:dem', { p: [[T, 0, .3, '', 'gian', { n: 'Tô Hiến Thành', net: 2.1 }]], c: [1.55, 2.3, 1.95] }],
  ['trieu', { p: [[T, .45, .2, '', 'mo', { n: 'Tô Hiến Thành', net: 1.7, nhin: -.5 }], ['vuatre', -.75, .3, 'nay', 'vui', { k: .7, net: 1.5 }]], c: [1.45, 2.6, 2.2] }],
  ['nha', { v: [[giuong, .1, .5, .2, 1, '', { box: [-250, -90, 250, 90] }]], p: [[{ ...T, mu: null, toc: 'bui' }, -.95, .3, 'nam', 'nham', { y: .72, huong: 1, k: .78, net: 1.4 }], [VT, 1.2, .1, 'lam', 'buon', { cam: 'bat', huong: -1 }]], c: [1.25, 3.4, 3.1] }],
  ['nha', { p: [[TH, 0, .3, 'nghi', 'mo', { net: 1.9 }]], fx: [['hoi', 'ai', .75, 2.55]], c: [1.5, 2.5, 2.1] }],
  ['trieu', { p: [[VT, 0, .3, 'khoanh', 'vui', { net: 1.7 }], ['quan', -1, -.4, 'chi', 'mo'], ['quan2', 1, -.4, 'chitrai', 'mo']], fx: [['tia', 0, 1.8, 'người', .9]] }],
  ['trieu', { p: [[TT, 0, .3, 'giu', 'to', { net: 1.8, cam: 'sach', tp: [44, 96], camT: 'thu', tt: [60, 90] }]], b: [['TRẦN TRUNG TÁ', '@boom', { co: 98, k: .8 }]], fx: [['tia', 0, 1.6, '@boom', 1.1], ['lac', '@boom', .07]], c: [1.5, 2.7, 2.3] }],
  ['nha', { p: [[{ ...T, mu: null, toc: 'bui' }, 0, .3, '', 'mo', { n: 'Tô Hiến Thành', net: 2 }]], c: [1.5, 2.3, 1.85] }],
  ['mau:xanh', { p: [['hs', -.7, .2, 'reo', 'vui', { net: 1.5, t: 'bạn#0' }], ['hs2', 0, .4, 'nghi', 'mo', { net: 1.6 }], [{ ...TR.hs, mu: null, toc: 'ngan', kieu: 'vest', ao: '#2f5f9a', ao2: '#f4d27a' }, .75, .2, 'giu', 'mo', { net: 1.5, cam: 'sach', tp: [44, 96] }]], fx: [['hoi', 'chọn', 0, 2.6]], c: [1.35, 2.8, 2.5] }],
]);

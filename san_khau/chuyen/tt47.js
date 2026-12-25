// TT-47 · Lê Phụng Hiểu ném đao
import { phim, TR, DO } from '../phim.js';
const H = { ...TR.thoxua, ao: '#8a3a2a', ao2: '#e8b84a', mu: 'buoc', maumu: '#e8b84a', da: '#d99c6c', rau: 'ngan' }, HT = { ...TR.tuong, rau: 'ngan', da: '#e0aa7c' }, dao = (x, y, z, k, an, o = {}) => ['dao', x, y, z, k, an, { box: [-60, -230, 60, 70], quay: 0, ...o }];
const goc = b => { b.cong([[-46, 60], [-30, -60], [30, -60], [46, 60]], '#7a5236', 5); for (const [x, y] of [[-76, 96], [-36, 110], [8, 116], [50, 104], [84, 90]]) b.net([[x * .4, 56], [x, y]], '#6b4326', 11, true); for (const [x, y, r] of [[-56, -100, 52], [50, -104, 54], [0, -140, 62]]) b.tr(x, y, r, '#5f8f45', 5); };
export const canh = phim([
  ['nui', { p: [[HT, 0, .4, 'khoanh', 'vui', { net: 1.8 }]], fx: [['tia', 0, 1.5, .1, 1.2]], c: [1.45, 2.5, 2.2] }],
  ['nui', { p: [[HT, -.7, .3, 'chi', 'gian', { net: 1.6 }]], v: [dao(-.1, 1.9, .5, 1.1, 'xoay:-14')], fx: [['lac', '@vut', .06]], f: (S, P, O) => S.moiKhung(t => { O[0].o.position.x = -.2 + 1.6 * t; O[0].o.position.y = 2 + .5 * t; }), c: [1.6, 3, 2.8] }],
  ['dong', { v: [dao(0, 1.05, .3, 1.15, 'roi', { goc: Math.PI, t: .1 })], fx: [['bui', 0, .4, 1.3], ['lac', .42, .09]], b: [['ĐẤT CỦA TÔI!', 'của', { co: 100, k: .8 }]], c: [1.35, 2.9, 2.5] }],
  ['trieu', { p: [[HT, 0, .3, '', 'mo', { net: 1.8, cam: 'dao', tp: [40, 60] }]], b: [['LÊ PHỤNG HIỂU', '@trong', { co: 98, k: .82 }]] }],
  ['lang', { p: [[H, -.35, .3, 'giu', 'gian', { net: 1.7, sua: (p, t) => { p.tt = p.tp = [120, 20]; } }]], v: [[goc, -.35, 2.35, .4, .82, 'rung', { box: [-130, -220, 130, 130] }]], fx: [['bui', -.3, '@bich', 1.4], ['lac', '@bich', .1]], c: [1.6, 3.1, 2.7] }],
  ['san:dem', { p: [[HT, 0, .5, 'danh', 'gian', { cam: 'dao', net: 1.7 }], ['vua', -1.1, -.3, 'run', 'to', { k: .85 }]], d: [[['linh', 'linh3'], 4, 'lac', 'gian', { cam: 'giao', cot: 2, x: 1.2, dx: .7, z: -.5 }]], fx: [['duoc', 1.5, 1.7, -1.5, .5]], c: [1.45, 3.1, 2.8] }],
  ['nui', { p: [[HT, -.2, .5, 'chay:.4', 'gian', { cam: 'dao', tp: [120, 10], net: 1.6 }]], d: [[['linh', 'linh2'], 6, 'chay:.35', 'gian', { cam: 'giao', cot: 3, dx: .9 }]], fx: [['bui', 0, .1, 1.6], ['co', 1, 2.8, -1, '#c6281e', 1]] }],
  ['trieu', { p: [['vua', 0, .3, '', 'vui', { n: 'Vua Lý', net: 2 }]], c: [1.55, 2.3, 1.95] }],
  ['trieu', { p: [[HT, 0, .3, '', 'vui', { n: 'Lê Phụng Hiểu', net: 2 }]], v: [dao(.95, 1.5, .4, .8, 'troi')], c: [1.5, 2.4, 2] }],
  ['nui', { p: [[HT, 0, .3, 'danh', 'gian', { cam: 'dao', net: 1.7, sua: (p, t) => { p.tp = t < 1.6 ? [150, 20] : [70, 6]; } }]], fx: [['bui', -.2, .3, .9], ['lac', '@vut', .06]], b: [['VÙ!', '@vut', { co: 170, k: .6, x: .5, y: 2.7 }]], c: [1.5, 2.9, 2.6] }],
  ['nui', { f: (S, P, O) => S.moiKhung(t => { O[0].o.position.set(-1.7 + 1.5 * t, 1.9 + .7 * Math.sin(Math.min(1, t / 2.2) * Math.PI), 0); }), v: [dao(-1.6, 2, 0, .85, 'xoay:-16')], b: [['HƠN 10 DẶM', '@gio', { co: 104, y: 3.35 }]], c: [1.8, 3.6, 3.4] }],
  ['dong', { p: [['vua', -.55, .2, 'chi', 'vui', { net: 1.5 }], [HT, .7, .1, 'reo', 'vui', { net: 1.5, t: .2 }]], v: [dao(1.45, .85, -.6, .75, '', { goc: Math.PI })], b: [['MIỄN THUẾ', 'miễn', { co: 104, k: .74, nen: '#2f7a4a' }]], c: [1.45, 3, 2.7] }],
  ['dong', { f: S => { S.lua_(320, { x: 0, z: -2.6, rx: 5, rz: 2, h: .6 }); }, v: [dao(0, 1.05, .2, 1.1, '', { goc: Math.PI })], b: [['RUỘNG NÉM ĐAO', '@ding', { co: 98, k: .84, nen: '#8a5a1c' }]], fx: [['tia', 0, 1.1, '@ding', 1.1]], c: [1.4, 3, 2.6] }],
  ['lang', { p: [['hs', -.35, .3, 'chilen', 'vui', { net: 1.6 }], ['hs2', .55, .1, 'nghi', 'mo', { net: 1.5 }]], v: [['sach', .3, 2.35, .3, .7, 'xoay:3']], fx: [['hoi', 'gì', 1, 2.5]], c: [1.4, 2.8, 2.5] }],
]);

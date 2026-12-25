// TT-52 · Nguyễn Thị Duệ
import { phim, TR, DO } from '../phim.js';
const D = { ...TR.co, ao: '#c9568a' }, G = { ...TR.nho, ao: '#4a7a9a', da: '#f8dcc4' }, M = { ...TR.vua, ao: '#c98a2a' }, TH = TR.nhogia, GQ = { ...TR.quan, da: '#f8dcc4' };
const ban = (S, x = 0) => { S.hop(x, .72, .55, 1.5, .07, .6, '#8a4a2a'); for (const a of [-.65, .65]) S.hop(x + a, 0, .55, .08, .72, .5, '#7a3f24'); };
export const canh = phim([
  ['trieu', { p: [[M, -.55, .1, 'chi', 'vui', { net: 1.5 }], [GQ, .7, .1, 'cui', 'mo', { huong: -1, net: 1.5 }]], f: S => { ban(S, 0); S.qua(-.3, .8, .55, .6); S.qua(.3, .8, .55, .6); }, c: [1.45, 2.9, 2.5] }],
  ['trieu', { p: [[GQ, 0, .3, 'nay', 'nham', { net: 2.2, ngang: .4 }]], fx: [['hoi', 'ủa', .5, 2.4]], c: [1.75, 1.9, 1.35] }],
  ['trieu', { p: [[M, 0, .3, 'giat', 'to', { net: 1.9, t: .05 }]], fx: [['than', .1, .7, 2.4], ['lac', .1, .06]], c: [1.5, 2.4, 2] }],
  ['lang', { p: [[D, .5, .2, 'nay', 'buon', { net: 1.5 }], [TH, -.8, 0, 'khoanh', 'gian', { net: 1.4 }]], v: [[b => { b.cn(-120, -60, 240, 120, '#b3261e', 5, 10); b.trong(() => b.chu('CẤM', 0, 0, 84, '#fff6e3', 900)); }, 0, 2.3, .3, .8, 'roi', { t: '@go', box: [-150, -90, 150, 90] }]], c: [1.45, 2.9, 2.6] }],
  ['nha:dem', { p: [[D, 0, .2, 'giu', 'vui', { net: 1.9, cam: 'sach', tp: [44, 100] }]], b: [['NGUYỄN THỊ DUỆ', '@ding', { co: 96, k: .82 }]], fx: [['duoc', -1.2, 1.7, -.6, .5]], c: [1.45, 2.7, 2.2] }],
  ['nui:chieu', { d: [[['dan', 'ba', 'dan3'], 3, 'di:.4', 'buon', { cot: 3, dx: .85, z: -.4 }]], p: [[D, .2, .5, 'di:.4', 'mo', { net: 1.4, cam: 'tui', tp: [40, 20] }]], b: [['CAO BẰNG', 'Cao', { co: 112, k: .78 }]], c: [1.4, 3.1, 2.8] }],
  ['nha', { p: [[D, 0, .2, 'nay', 'mo', { net: 1.7 }], [G, 0, .21, 'moc', 'vui', { net: 1.7, t: '@bop' }]], f: (S, P) => { const t1 = S.tieng('bop') ?? 1.4; S.moiKhung(t => { P[0].o.visible = t < t1; P[1].o.visible = t >= t1; P[1].o.position.y = 0; }); }, fx: [['bui', 0, '@bop', 1.2, '#f4e8d0'], ['tia', 0, 1.5, '@bop', 1]], c: [1.4, 2.6, 2.2] }],
  ['san', { p: [[G, 0, .4, 'reo', 'vui', { net: 1.7, t: '@trong' }]], d: [[['nho'], 6, 'nay', 'to', { cot: 3, dx: .95 }]], b: [['NHẤT', '@trong', { co: 140, k: .58, nen: '#c98f1f' }]], fx: [['hoa', '#ffd23f']], c: [1.45, 2.9, 2.6] }],
  ['san', { p: [[TH, .05, .3, 'giat', 'to', { net: 1.9, t: '@truot' }]], b: [['NHÌ', '@truot', { co: 140, k: .48, nen: '#5a6a7a' }]], c: [1.45, 2.5, 2.2] }],
  ['trieu', { p: [[M, 0, .3, '', 'lem', { n: 'Vua Mạc', net: 2 }]], c: [1.55, 2.3, 1.95] }],
  ['trieu', { p: [[D, 0, .3, '', 'mo', { n: 'Nguyễn Thị Duệ', net: 2 }]], v: [[b => DO && b.cong([[-46, 0], [-40, -36], [0, -50], [40, -36], [46, 0], [0, -10]], '#2b2430', 5), .75, .25, .5, .9, 'roi', { t: .4 }]], c: [1.5, 2.3, 1.95] }],
  ['trieu', { p: [['quan', -.9, 0, 'run', 'to'], ['quan2', 0, -.1, 'run', 'to'], ['quan3', .9, 0, 'run', 'to']], c: [1.45, 2.8, 2.5] }],
  ['trieu', { p: [[M, -.6, .2, 'reo', 'vui', { net: 1.6, t: '@reo' }], [D, .65, .2, 'cui', 'vui', { net: 1.6, huong: -1, t: 1.2 }]], fx: [['hoa', '#ff8aa8'], ['tia', 0, 1.6, '@reo', 1.3]], c: [1.45, 2.8, 2.5] }],
  ['lang', { p: [[{ ...D, ao: '#7a4a8a' }, -.6, .2, 'chi', 'vui', { net: 1.5 }]], d: [[['be', 'begai'], 3, 'reo', 'vui', { cot: 3, dx: .55, x: .65, z: .2, k: .9 }]], c: [1.3, 2.9, 2.6] }],
  ['mau:tim', { p: [[{ ...D, ao: '#8a4a9a' }, 0, .2, 'giu', 'vui', { net: 1.8, cam: 'sach', tp: [44, 100] }]], b: [['NỮ TIẾN SĨ ĐẦU TIÊN', '@ding', { co: 84, k: .86, nen: '#c98f1f' }]], fx: [['tia', 0, 1.6, '@ding', 1.2], ['sang']], c: [1.5, 2.8, 2.3] }],
  ['lang', { p: [['hs2', -.35, .3, 'nghi', 'mo', { net: 1.6 }], ['hs', .6, .1, 'nay', 'vui', { net: 1.5 }]], fx: [['hoi', 'dám', .1, 2.6]], c: [1.35, 2.7, 2.4] }],
]);

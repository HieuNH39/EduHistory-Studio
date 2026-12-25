// TT-62 · Chu Văn An
import { phim, TR, DO } from '../phim.js';
const CVA = { ...TR.thoxua, kieu: 'dam', ao: '#4a6a8a', ao2: '#f0ead8', mu: 'khan', maumu: '#2b2430', rau: 'dai', rauTrang: true }, NT = ['quan', 'quan2', 'quan3'];
const so = b => { b.cn(-90, -120, 180, 240, '#fff6e3', 5, 4); b.trong(() => { b.cn(-70, -100, 140, 200, null, 4, 2); for (let i = 0; i < 5; i++) b.net([[50 - i * 26, -80], [50 - i * 26, 20 + (i * 37) % 60]], '#3a3040', 8); b.cn(-66, 54, 40, 40, '#c6281e', 0, 4); }); }, SB = { box: [-110, -140, 110, 140] };
const muao = b => { b.bd(0, -40, 60, 34, '#2b2430', 5); b.cn(-120, -46, 70, 16, '#2b2430', 4, 7); b.cn(50, -46, 70, 16, '#2b2430', 4, 7); b.cong([[-90, 0], [90, 0], [80, 60], [-80, 60]], '#2f7a5a', 5); b.trong(() => b.net([[-84, 26], [84, 26]], '#e8c25a', 9)); };
const thong = S => { for (const [x, z, h] of [[-2.2, -2.6, 3.4], [2.3, -3, 3.8], [-3.6, -5, 4], [3.8, -5.6, 4.2], [-.9, -5.4, 3.6], [1, -6.4, 4]]) S.thong(x, z, { h }); };
export const canh = phim([
  ['trieu', { p: [[CVA, -.65, .4, 'toi', 'mo', { net: 1.7, camT: 'thu' }], ['vuatre', .75, 0, 'nay', 'mo', { net: 1.6 }]], c: [1.4, 2.8, 2.5] }],
  ['trieu', { d: [[NT, 7, 'giat', 'to', { cot: 4, dx: .66, z: 0, t: '@boom' }]], fx: [['lac', '@boom', .1]], c: [1.5, 3.1, 2.8] }],
  ['trieu', { p: [['vuatre', 0, .3, 'nghi', 'to', { net: 1.9 }]], fx: [['hoi', 0, .6, 2.5]], c: [1.5, 2.5, 2.2] }],
  ['phong', { p: [[CVA, -.55, .3, 'gat', 'vui', { net: 1.8, camT: 'sach' }], [{ ...TR.co, kieu: 'dai', toc: 'bui', ao: '#e3b341' }, .7, .2, 'nay', 'vui', { net: 1.6, k: .85 }]], b: [['CHU VĂN AN', '@ding', { co: 116, k: .82, nen: '#2f5a8a' }]], c: [1.5, 2.9, 2.6] }],
  ['trieu:tim', { p: [['vua', 0, .2, 'nay', 'vui', { net: 1.7, camT: 'coc' }], ['co', -.95, -.2, 'nhay', 'vui'], [{ ...TR.co, ao: '#5aa0c8' }, .95, -.2, 'nhay', 'vui']], fx: [['not', 0, 2.2, 0], ['hoa', '#ff9ab8']], c: [1.45, 3, 2.7] }],
  ['trieu:tim', { p: [['quan', -.8, .3, 'giu', 'vui', { net: 1.6 }], ['quan3', .8, .2, 'giu', 'vui', { net: 1.6 }]], v: [['hom', 0, .4, .6, 1], ['vang', 0, .85, .55, .9, 'nay'], ['xu', -.4, 1.9, .3, .5, 'roi', { t: '@xu' }], ['xu', .3, 1.7, .4, .5, 'roi', { t: '@xu' }]], c: [1.4, 2.9, 2.6] }],
  ['trieu', { p: [[CVA, -.2, .4, '', 'gian', { n: 'Chu Văn An', net: 2, tp: [110, 6] }]], v: [[so, .75, 1.75, .3, .75, 'troi', SB]], c: [1.55, 2.6, 2.2] }],
  ['trieu', { d: [[NT, 8, 'khoanh', 'to', { cot: 4, dx: .7, z: -.2 }]], c: [1.5, 3.1, 2.95] }],
  ['trieu', { p: [['vuatre', 0, .3, 'giu', 'to', { net: 1.9 }]], v: [[so, .05, 1.15, .75, .7, '', SB]], c: [1.45, 2.5, 2.2] }],
  ['trieu', { p: [['vuatre', .2, .2, 'nghi', 'nham', { net: 1.8, nhin: 1 }]], v: [[so, -.75, .3, .8, .7, 'roi', { ...SB, t: '@truot', goc: 1.4 }]], c: [1.35, 2.7, 2.4] }],
  ['trieu', { v: [[muao, 0, .95, .5, 1.1, 'len', { box: [-140, -90, 140, 80], net: 1.7 }]], f: S => S.hop(0, 0, .4, 1.3, .7, .6, '#8a3a2a'), p: [[CVA, -1, -.3, 'cui', 'mo', { net: 1.5 }]], fx: [['tia', 0, 1.2, '@lap', 1]], c: [1.4, 2.8, 2.5] }],
  ['nui', { f: thong, p: [[CVA, -.75, .4, '', 'vui', { net: 1.6, camT: 'sach', tt: [60, 60] }], ['begai', .3, .2, 'nay', 'vui'], ['be', 1, .3, 'nay', 'vui']], c: [1.5, 3.2, 2.9] }],
  ['mau:do', { v: [[so, 0, 1.55, .2, 1.5, 'hien', SB]], b: [['THẤT TRẢM SỚ', 'Thất', { co: 106, k: .84, nen: '#2b2430' }]], fx: [['tia', 0, 1.6, .2, 1.4]], c: [1.6, 2.9, 2.5] }],
  ['nui:chieu', { f: thong, p: [[CVA, 0, .4, '', 'mo', { net: 2, tp: [22, 100], tt: [22, 100] }]], fx: [['tia', 0, 1.7, '@ding', 1.4], ['sang']], c: [1.5, 2.8, 2.3] }],
  ['san', { p: [['hs2', -.5, .3, 'nghi', 'lem', { net: 1.6 }], ['hs', .5, .3, 'giu', 'to', { net: 1.6 }]], v: [['but', .02, 2, .4, .8, 'troi']], fx: [['hoi', 'không', .75, 2.6]], c: [1.45, 2.8, 2.5] }],
]);

// TT-85 · Súng lệnh không nổ (phần 2)
import { phim, TR, DO } from '../phim.js'; import { DTV, DTD, KS, TCV, TP, thuyen_ } from './tt84.js';
const P = 'linhphap', KE = { ...TR.dan3, ao: '#2b2a30', mu: 'trum', maumu: '#2b2a30' };
export const canh = phim([
  ['song:dem', { f: S => thuyen_(S), p: [[DTD, -.1, .05, 'nghi', 'to', { net: 1.6, y: .22, k: .85 }], [TCV, .85, 0, 'lac', 'buon', { net: 1.4, y: .22, k: .85 }]], fx: [['hoi', '@truot', -.6, 2.7]], c: [1.35, 2.9, 2.6] }],
  ['phong:dem', { p: [[KE, -.65, .4, 'chi', 'nham', { net: 1.8 }], [KS, .7, .1, 'gat', 'gian', { net: 1.6 }]], fx: [['lac', '@boom', .08], ['than', '@boom', 0, 2.7]], c: [1.45, 2.8, 2.5] }],
  ['san:dem', { f: S => { S.congThanh(0, -3.4, { k: .95, m: '#7a7484' }); for (const x of [-.45, .45]) S.hop(x, 0, -3.1, .88, 1.7, .1, '#5b3a26'); }, d: [[[P], 4, 'nghi', 'gian', { cam: 'sung', cot: 4, dx: .8, z: .1 }]], fx: [['lac', '@go', .06]], c: [1.5, 3.3, 3] }],
  ['nui:dem', { v: [['co', -.2, .45, .4, 1, '', { goc: 1.45 }], ['giao', .5, .35, .5, .8, '', { goc: 1.7 }]], fx: [['khoi', .3, .1, -.4, .9, '#5a5a6a']], c: [1.1, 2.9, 2.6] }],
  ['nui', { p: [[DTD, 0, .3, 'khoanh', 'mo', { net: 1.8 }], [P, -.95, -.1, 'nghi', 'gian', { net: 1.5, cam: 'sung' }], [P, .95, -.1, 'nghi', 'gian', { net: 1.5, cam: 'sung' }]], fx: [['lac', '@da', .06]], c: [1.45, 2.9, 2.6] }],
  ['phong', { p: [[KS, 0, .4, '', 'nham', { n: 'Khâm sứ Pháp', net: 2.1, tp: [60, 70] }]], c: [1.5, 2.4, 2.1] }],
  ['phong', { p: [[DTD, 0, .4, '', 'mo', { n: 'Vua Duy Tân', net: 2.2 }]], fx: [['tia', 0, 1.7, 'Không', 1.4]], c: [1.6, 2.2, 1.8] }],
  ['phong', { p: [[KS, -.85, .2, 'chi', 'vui', { net: 1.6 }], [DTD, .8, .2, '', 'mo', { net: 1.6 }]], v: [[b => { b.cong([[-90, 60], [-100, -10], [-50, -40], [0, -80], [50, -40], [100, -10], [90, 60]], '#f0b92e', 6); b.trong(() => { b.tr(0, 6, 18, '#c6281e', 0); for (const x of [-54, 54]) b.tr(x, 14, 12, '#2f7a4a', 0); b.net([[-90, 46], [90, 46]], '#c6281e', 11); }); }, 0, 1.45, .5, .8, 'troi', { box: [-120, -100, 120, 80], net: 1.7 }]], c: [1.45, 2.9, 2.6] }],
  ['phong', { p: [[DTD, 0, .4, 'lac', 'gian', { net: 2, tp: [94, 0], tt: [40, 60] }]], v: [[b => { b.net([[-80, -80], [80, 80]], '#e3213a', 30); b.net([[80, -80], [-80, 80]], '#e3213a', 30); }, .8, 2, .4, .7, 'hien', { t: '@sai', box: [-110, -110, 110, 110] }]], c: [1.55, 2.5, 2.2] }],
  ['bien:chieu', { f: S => { S.thuyenChien(-.4, -2.4, { k: 1, co: '#2f5fae' }); S.nui(-26, 3, 1.6, '#7a6a6a', { hat: 9, buoc: 5, rong: 18, x: 5 }); }, p: [[{ ...DTD, sau: true }, .1, -1.5, '', 'buon', { y: .95, k: .72, net: 1.4 }]], c: [1.7, 4.2, 3.9] }],
  ['song:chieu', { f: S => { S.dinh(0, -4.4, { k: .95, mai: '#c98f1f' }); }, b: [['1987 – VỀ HUẾ', '1987', { co: 104, k: .82 }]], v: [['hoa', -.6, .45, .5, .9], ['hoa', 0, .5, .6, 1], ['hoa', .6, .45, .5, .9]], fx: [['sang']], c: [1.6, 3.4, 3.1] }],
  ['san', { p: [['hs2', -.5, .4, 'nghi', 'mo', { net: 1.7 }], ['hs', .5, .4, 'giu', 'mo', { net: 1.7 }]], fx: [['hoi', 'gì', 0, 2.7]], c: [1.45, 2.8, 2.5] }],
]);

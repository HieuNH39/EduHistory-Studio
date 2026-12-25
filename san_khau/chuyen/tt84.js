// TT-84 · Vua Duy Tân (phần 1)
import { phim, TR, DO } from '../phim.js';
export const DTV = { ...TR.vuatre, da: '#f6d6b0', nho: .92 }, DTD = { ...TR.dan, ao: '#3a3a44', mu: 'khan', maumu: '#2b2430', nho: .92, da: '#f6d6b0' }, KS = { ...TR.linhphap, mu: 'coianh', maumu: '#f4eee0', ao: '#f4eee0', ao2: '#c9953a', rau: 'dai' }, TCV = { ...TR.dan3, ao: '#4a3a5a', rau: 'dai' }, TP = { ...TR.dan3, ao: '#2f4a4a', rau: 'ria' };
export const thuyen_ = (S, o = {}) => { S.nuoc({ y: .08, z: 3.4, rong: 14, song: .05, m: '#24486a' }); S.thuyen({ x: o.x ?? 0, z: o.z ?? .1, dai: 3, rong: .8, cao: .4, y: .05 }); };
const cathoc = b => { b.cong([[-70, 60], [-60, -30], [-20, -50], [30, -46], [60, -10], [64, 60]], '#f6d6b0', 5); for (let i = 0; i < 4; i++) b.net([[-44 + i * 30, -40], [-50 + i * 32, -100 + (i % 2) * 10]], '#f6d6b0', 24, true); b.trong(() => { for (let i = 0; i < 22; i++) b.tr(-50 + (i * 37) % 104, -90 + (i * 29) % 140, 4, '#c9a060', 0); }); }, HB = { box: [-90, -130, 90, 80], net: 1.8 };
const chau = b => { b.cong([[-130, -20], [-100, 60], [100, 60], [130, -20]], '#c9953a', 6); b.bd(0, -20, 130, 32, '#e8c070', 5); b.trong(() => b.bd(0, -18, 108, 22, '#7ab8d0', 0)); };
export const dh = (h) => b => { b.tr(0, 0, 150, '#f7f2e2', 10, '#8a5a2c'); b.trong(() => { for (let i = 0; i < 12; i++) { const a = i * .5236; b.net([[128 * Math.sin(a), -128 * Math.cos(a)], [108 * Math.sin(a), -108 * Math.cos(a)]], '#3a3a44', 8); } const g = h * Math.PI / 6; b.net([[0, 0], [70 * Math.sin(g), -70 * Math.cos(g)]], '#2a2430', 14); b.net([[0, 0], [0, -108]], '#2a2430', 9); const q = Math.floor(b.t * 2) * .1047 * 5; b.net([[0, 0], [112 * Math.sin(q), -112 * Math.cos(q)]], '#c6281e', 4); b.tr(0, 0, 12, '#2a2430', 0); }); }, DB = { box: [-170, -170, 170, 170], net: 1.8 };
const suthan = b => { b.net([[-150, 40], [90, -50]], '#3f4550', 46); b.tr(-70, 60, 44, null, 13, '#6b4326'); b.tr(-150, 40, 26, '#3f4550', 5); }, SB = { box: [-200, -110, 150, 120] };
export const canh = phim([
  ['trieu:dem', { p: [[DTV, 0, .3, 'nghi', 'mo', { net: 1.9 }]], c: [1.5, 2.8, 2.4] }],
  ['phong:dem', { p: [[DTD, .1, .3, 'nay', 'mo', { net: 1.8 }]], v: [['aobao', -.9, .9, .1, .62, '', {}]], c: [1.4, 2.8, 2.5] }],
  ['san:dem', { f: S => S.congThanh(0, -4, { k: .95, m: '#7a7484' }), p: [[DTD, -.7, .4, 'chay:1', 'nham', { net: 1.6 }], [TCV, -1.5, .1, 'chay:1', 'mo', { net: 1.4 }]], c: [1.45, 3.2, 3] }],
  ['trieu', { p: [[DTV, 0, .3, 'khoanh', 'mo', { net: 2 }]], b: [['VUA DUY TÂN', '@trong', { co: 112, k: .72, nen: '#c98f1f' }]], c: [1.55, 2.7, 2.3] }],
  ['trieu', { p: [[{ ...DTV, nho: .66 }, 0, .3, 'nay', 'mo', { net: 1.8 }], [KS, .85, -.1, 'cui', 'nham', { net: 1.5, huong: -1 }], [{ ...KS, rau: 'ria' }, -.9, -.2, 'khoanh', 'nham', { net: 1.4 }]], b: [['7 TUỔI', 'bảy', { co: 120, k: .52, nen: '#2f5a8a' }]], c: [1.5, 3, 2.7] }],
  ['mau:cam', { v: [[cathoc, 0, 1.3, .3, 1.4, '', HB]], c: [1.4, 2.6, 2.3] }],
  ['trieu', { p: [['quan', -.7, .3, 'cui', 'mo', { net: 1.6 }], [DTV, .65, .2, '', 'mo', { net: 1.7 }]], v: [[chau, -.05, .75, .6, .7, '', { box: [-150, -60, 150, 80] }]], c: [1.4, 2.8, 2.5] }],
  ['trieu', { p: [[DTV, 0, .4, '', 'mo', { n: 'Vua Duy Tân', net: 2.1, tp: [110, 20] }]], c: [1.55, 2.4, 2.1] }],
  ['mau:do', { p: [[DTV, 0, .4, '', 'gian', { n: 'Vua Duy Tân', net: 2.2, tp: [130, 10], tt: [130, 10] }]], fx: [['lac', '@boom', .1], ['tia', 0, 1.7, '@boom', 1.6]], c: [1.6, 2.3, 1.8] }],
  ['nha:dem', { p: [[DTD, 0, -.1, 'gat', 'mo', { net: 1.6 }], [TCV, -.9, .3, 'nghi', 'mo', { net: 1.6 }], [TP, .9, .3, 'chitrai', 'gian', { net: 1.6 }]], b: [['5 – 1916', '1916', { co: 116, k: .66 }]], v: [['den', 0, .45, .7, .7]], c: [1.45, 2.9, 2.6] }],
  ['nui:dem', { v: [[suthan, -.3, .7, .3, 1, '', SB]], fx: [['no', .35, 1.1, .1, '@phao'], ['lac', '@phao', .1]], d: [[['dan', 'linh2', 'dan3'], 4, 'reo', 'gian', { cot: 4, dx: .75, z: -1 }]], c: [1.4, 3.1, 2.8] }],
  ['song:dem', { f: S => thuyen_(S), p: [[DTD, -.1, .05, 'nghi', 'mo', { net: 1.6, y: .22, k: .85 }], [TCV, .85, 0, 'nghi', 'mo', { net: 1.4, y: .22, k: .85 }]], c: [1.35, 3, 2.7] }],
  ['song:dem', { v: [[dh(0), 0, 1.6, .2, 1.05, '', DB]], c: [1.55, 2.7, 2.4] }],
  ['song:dem', { v: [[dh(1), 0, 1.6, .2, 1.05, '', DB]], fx: [['hoi', 'giờ', .75, 2.9]], c: [1.55, 2.5, 2.1] }],
]);

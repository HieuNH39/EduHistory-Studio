// TT-65 · Vua Hàm Nghi cầm cọ vẽ
import { phim, TR, DO } from '../phim.js';
const HN = { ...TR.thoxua, kieu: 'dai', ao: '#3a4a7a', ao2: '#f0d9a8', toc: 'bui', da: '#f4d0a4' }, VT = { ...TR.vuatre, da: '#f4d0a4' };
const co_ = b => { b.net([[0, 40], [0, -90]], '#a8743f', 11); b.cn(-9, -112, 18, 26, '#c9ccd2', 4, 3); b.cong([[-11, -112], [0, -150], [11, -112]], '#e8703a', 3); };
const gia = (ve, k = 1) => b => { b.net([[-120, 210], [-60, -200]], '#8a6038', 13); b.net([[120, 210], [60, -200]], '#8a6038', 13); b.net([[-150, 96], [150, 96]], '#8a6038', 13); b.cn(-160, -160, 320, 244, '#fffaf0', 6, 4); b.trong(() => ve(b)); }, GB = { box: [-190, -230, 190, 230], net: 1.6 };
const chieu = b => { const n = Math.min(1, b.t / 1.1); b.c.save(); b.c.beginPath(); b.c.rect(-152, -152, 304 * n, 228); b.c.clip(); b.cn(-152, -152, 304, 228, '#f4b070', 0); b.cn(-152, -152, 304, 70, '#e88a6a', 0); b.tr(70, -20, 30, '#ffe6a0', 0); b.cn(-152, 24, 304, 54, '#6a5a7a', 0); b.net([[-50, 44], [-54, -10], [-40, -60]], '#3a2a34', 10, true); for (const [x, y, r] of [[-44, -84, 36], [-72, -58, 24], [-14, -62, 24]]) b.tr(x, y, r, '#4a5a4a', 0); b.c.restore(); };
const tuong = b => { b.cn(-80, 120, 160, 40, '#6b4a34', 5, 4); b.cong([[-60, 120], [-50, 60], [-24, 44], [-20, 20], [20, 20], [24, 44], [50, 60], [60, 120]], '#d8d0c4', 5); b.bd(0, -30, 46, 58, '#d8d0c4', 5); b.trong(() => { b.net([[-22, -40], [-8, -40]], '#8a8478', 5); b.net([[8, -40], [22, -40]], '#8a8478', 5); b.net([[0, -34], [-6, -14], [4, -12]], '#8a8478', 4); b.net([[-14, 4], [14, 4]], '#8a8478', 5); }); };
export const canh = phim([
  ['phong', { v: [[gia(chieu), .55, 1.15, .1, .95, '', GB]], p: [[HN, -.65, .4, 'lam', 'mo', { net: 1.7, cam: co_, sau: true }]], c: [1.4, 2.8, 2.5] }],
  ['trieu', { p: [[VT, 0, .3, 'nay', 'mo', { net: 2 }]], fx: [['tia', 0, 1.6, '@ding', 1.4], ['sang']], c: [1.5, 2.6, 2.1] }],
  ['trieu', { p: [[{ ...VT, nho: .74 }, 0, .1, 'nay', 'mo', { net: 1.7, y: .3 }]], d: [[['quan', 'quan2', 'quan3'], 4, 'cui', 'mo', { cot: 4, dx: .85, z: .5 }]], b: [['VUA HÀM NGHI', '@trong', { co: 108, k: .84 }], ['13 TUỔI', 'ba', { co: 100, k: .5, y: 2.2, x: .55, nen: '#2f5a8a' }]], c: [1.6, 3.4, 3.1] }],
  ['nui:chieu', { p: [[VT, 0, .3, '', 'gian', { net: 1.8, camT: 'thu', tt: [120, 10] }]], d: [[['linh', 'dan', 'linh2', 'quan'], 8, 'reo', 'gian', { cot: 4, dx: .8, z: -.6 }]], b: [['CẦN VƯƠNG', 'Cần', { co: 120, k: .78 }]], fx: [['co', -1.25, 2.6, -.5, '#e8b02e', .9]], c: [1.55, 3.2, 2.9] }],
  ['rung:dem', { p: [[VT, -.5, .3, 'nghi', 'mo', { net: 1.6 }], ['linh3', .75, .2, 'nam', 'nham', { net: 1.4 }]], fx: [['lua', .15, .05, .5, .7]], v: [['noi', .15, .62, .5, .6]], c: [1.3, 2.9, 2.6] }],
  ['rung:dem', { p: [['dan3', -.85, .4, 'chi', 'nham', { net: 1.7 }], ['linhphap', .25, .1, 'di:.2', 'gian', { net: 1.5, cam: 'sung', huong: 1 }], ['linhphap', 1, -.4, 'di:.2', 'gian', { cam: 'sung' }]], fx: [['duoc', .7, 1.7, -.6, .5], ['lac', '@da', .06]], c: [1.4, 3, 2.7] }],
  ['nui', { p: [['linhphap', .1, .4, '', 'mo', { n: 'Sĩ quan Pháp', net: 2, huong: -1 }]], c: [1.5, 2.4, 2.1] }],
  ['nui', { p: [[VT, 0, .3, 'khoanh', 'nham', { net: 2, nhin: 1 }]], v: [[b => { b.bd(0, 0, 90, 54, '#fffdf4', 5); b.trong(() => { for (const x of [-40, 0, 40]) b.tr(x, 0, 9, '#3a3040', 0); }); }, .72, 2.35, .3, .7, 'hien', { t: '@truot' }]], c: [1.55, 2.6, 2.3] }],
  ['bien:chieu', { f: S => S.thuyenChien(.1, -2, { k: 1.1, co: '#2f5fae' }), p: [[{ ...VT, sau: true }, .75, -1, '', 'buon', { y: .95, k: .78, net: 1.5 }]], b: [['AN-GIÊ-RI', '@um', { co: 116, k: .7, y: 3.5, nen: '#3a4a5a' }]], c: [1.8, 4.4, 4.1] }],
  ['samac:chieu', { f: S => { S.co_dua(-1.9, -2.6, 3.4); S.hop(2, 0, -4, 2.2, 1.8, 1.6, '#f4ead8'); }, p: [[HN, -.1, .3, 'nghi', 'buon', { net: 1.8 }]], c: [1.45, 2.9, 2.6] }],
  ['phong', { v: [[tuong, .5, 1, .2, .95, 'nay', { box: [-110, -110, 110, 180], net: 1.6 }]], p: [[HN, -.7, .4, 'lam', 'vui', { net: 1.7, cam: 'bua' }]], c: [1.4, 2.8, 2.5] }],
  ['phong', { v: [[tuong, 0, .9, .3, .8, '', { box: [-110, -110, 110, 180], net: 1.6 }]], p: [[HN, -.85, .2, 'gat', 'vui', { net: 1.6 }], [{ ...TR.ong, mu: null, rau: 'dai', mautoc: '#c9c0b0', ao: '#5a5048' }, .85, .2, 'chitrai', 'vui', { net: 1.6 }]], b: [['RÔ-ĐANH', '@chuong', { co: 110, k: .66, nen: '#6b4a34' }]], c: [1.45, 2.9, 2.6] }],
  ['phong', { p: [[HN, 0, .4, 'giu', 'mo', { net: 2.1 }]], fx: [['tia', 0, 1.75, 'búi', 1.1]], c: [1.6, 2.4, 2] }],
  ['mau:den', { v: [[gia(chieu), 0, 1.35, .2, 1.45, '', GB]], fx: [['sang']], c: [1.6, 2.8, 2.2] }],
  ['song:chieu', { p: [['hs2', -.45, .3, 'nghi', 'buon', { net: 1.6 }]], v: [['hom', .55, .4, .4, 1]], fx: [['hoi', 'gì', .4, 2.6]], c: [1.4, 2.8, 2.5] }],
]);

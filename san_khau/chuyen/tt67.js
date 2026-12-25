// TT-67 · Nguyễn Công Trứ cưỡi bò
import { phim, TR, DO, NV } from '../phim.js';
const CU = { ...TR.dan3, kieu: 'dai', ao: '#6a3a5a', ao2: '#f0d9a8', mu: 'khan', maumu: '#2b2430', rau: 'dai', rauTrang: true, mautoc: '#e4dfd4' };
const mo = b => { b.cong([[-6, -30], [30, -60], [70, -30], [84, 40], [40, 110], [-20, 90], [-40, 20]], '#d9b478', 5); b.trong(() => { for (let i = 0; i < 5; i++) b.net([[-26 + i * 20, -24 + (i % 2) * 8], [-16 + i * 18, 90 - i * 6]], '#b88a4a', 4); }); };
const cuoi = (S, x, z, k = .95, v = .3, moCau = 1) => { const a = S.thu('trau', { m: '#d09a5a', di: 0 }, x, z, { k, net: 1.5 }), r = S.nguoi({ ...CU, mat: 'vui', tp: [70, 30], tt: [40, 60] }, x, z - .03, { k: .8, net: 1.6, y: 1 }); const m = moCau ? S.vat(-60, -80, 100, 130, mo, x - .66 * k, z + .05, { y: .42 * k, k: .5 * k / .95, net: 1.8, dong: true }) : null; const Y = 205 / 270 * k - .3; S.moiKhung(t => { const X = x + v * t; a.o.position.x = X; a.p.di = v ? t * 5 : null; r.o.position.set(X - .08, Y + .02 * Math.abs(Math.sin(t * 5)), z - .02); if (m) { m.o.position.x = X - .68 * k; m.k.rotation.z = .16 * Math.sin(t * 5); } }); return a; };
const lua3 = S => S.lua_(420, { x: 0, z: -3.2, rx: 7, rz: 3, h: .7 });
export const canh = phim([
  ['lang', { f: S => cuoi(S, -.35, .1, 1, .25), fx: [['than', '@bo_', .8, 2.9]], c: [1.35, 3, 2.8] }],
  ['lang', { f: S => cuoi(S, .75, .1, 1.5, .1), fx: [['tia', -.2, .8, '@bop', .7]], c: [.95, 2.2, 1.9] }],
  ['lang', { p: [['dan2', -.35, .3, '', 'to', { n: 'Người dân', net: 1.8, tp: [100, 6] }], ['bacu', .75, .1, 'nghi', 'lem', { net: 1.5 }]], c: [1.45, 2.6, 2.3] }],
  ['lang', { p: [[CU, 0, .3, '', 'vui', { n: 'Cụ Trứ', net: 2, tt: [100, 60] }]], v: [[mo, -.78, 1.2, .5, .75, 'nay', { box: [-60, -80, 100, 130], net: 1.7 }]], c: [1.5, 2.4, 2] }],
  ['mau:la', { p: [[CU, 0, .3, 'nghi', 'vui', { net: 1.9 }]], b: [['NGUYỄN CÔNG TRỨ', '@ding', { co: 92, k: .86 }]], c: [1.5, 2.8, 2.4] }],
  ['lang', { p: [['quan3', -.85, .2, 'chi', 'nham', { net: 1.6 }], ['quan2', .85, .1, 'chitrai', 'nham', { net: 1.6 }], [CU, 0, -.3, 'nghi', 'mo', { net: 1.5 }]], v: [[b => { b.bd(0, 0, 90, 50, '#fffdf4', 5); b.trong(() => b.chu('!?#', 0, 4, 54, '#c6281e', 900)); }, -.75, 2.35, .3, .7, 'rung'], [b => { b.bd(0, 0, 90, 50, '#fffdf4', 5); b.trong(() => b.chu('…!', 0, 0, 54, '#c6281e', 900)); }, .75, 2.4, .2, .7, 'rung']], c: [1.5, 3, 2.7] }],
  ['nui', { p: [[{ ...TR.tuong, rau: 'dai', rauTrang: true, mautoc: '#e4dfd4' }, 0, .3, 'chilen', 'gian', { net: 1.8, camT: 'guom', tt: [140, 10] }]], d: [[['linh', 'linh2'], 6, 'reo', 'gian', { cot: 4, dx: .8, z: -.7 }]], fx: [['lac', '@trong', .05]], c: [1.55, 3, 2.6] }],
  ['nui', { p: [[{ ...TR.linh2, rau: 'dai', rauTrang: true, mautoc: '#e4dfd4' }, 0, .3, '', 'mo', { net: 1.8, cam: 'giao' }]], b: [['LÍNH THƯỜNG', '@bich', { co: 108, k: .76, nen: '#3a4a5a' }]], fx: [['lac', '@bich', .07], ['bui', 0, '@bich', 1.3]], c: [1.5, 2.8, 2.5] }],
  ['nui', { p: [[{ ...TR.linh2, rau: 'dai', rauTrang: true, mautoc: '#e4dfd4' }, 0, .4, 'nay', 'vui', { net: 2.1, cam: 'giao' }]], c: [1.55, 2.3, 1.95] }],
  ['song', { p: [[CU, 0, .3, 'chi', 'gian', { net: 1.9 }]], c: [1.5, 2.7, 2.4] }],
  ['song', { d: [[['dan', 'dan2', 'ba2', 'dan3'], 6, 'lam', 'gian', { cam: 'cuoc', cot: 3, dx: .95, z: .2 }]], fx: [['bui', -.4, '@xoet', 1.2, '#7a5a3c'], ['toe', .6, '@xoet', .9, .1, .4, '#8a7a5a']], c: [1.45, 3.2, 2.9] }],
  ['dong', { f: lua3, d: [[['dan', 'ba', 'dan2', 'be'], 5, 'reo', 'vui', { cot: 5, dx: .72, z: .1 }]], b: [['TIỀN HẢI', '@reo', { co: 104, k: .62, y: 3.4 }], ['KIM SƠN', 'Kim', { co: 104, k: .62, y: 2.75, nen: '#2f7a5a' }]], c: [1.65, 3.4, 3.1] }],
  ['song', { f: S => { for (let i = 0; i < 12; i++) S.tru(-2.4 + i * .44, 0, -.4 + (i % 3) * .5, .03, .5 + (i % 4) * .12, '#5a4a34', { r2: .01, canh: 6 }); const b = S.dat({ mau: '#5f4a34', y: .012 }); b.scale.set(.2, .05, 1); b.position.set(0, .03, .4); S.nuoc({ y: .04, z: 5.6, rong: 9, m: '#6a6a54', song: .02 }); }, c: [1.3, 3.4, 3.1] }],
  ['dong', { f: S => { S.lua_(760, { x: 0, z: -1.6, rx: 7, rz: 4.4, h: .62 }); for (const [x, y, z] of [[-1, 2.5, -2], [.4, 2.9, -3], [1.3, 2.3, -2.4]]) { const g = S.vat(-120, -80, 130, 70, b => DO.bocau(b, '#f7f7f4'), x, z, { y, k: .45, net: 1.4 }); S.moiKhung(t => { g.o.position.x = x + .3 * t; }); } }, c: [1.55, 3.6, 3.2] }],
  ['lang', { p: [['hs', -.5, .4, 'nghi', 'lem', { net: 1.7 }]], v: [[mo, .4, 1.15, .4, .85, 'troi', { box: [-60, -80, 100, 130], net: 1.7 }]], fx: [['hoi', 'hay', 0, 2.7]], c: [1.4, 2.7, 2.4] }],
]);

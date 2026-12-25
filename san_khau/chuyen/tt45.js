// TT-45 · Kiến viết chữ (Nguyễn Trãi)
import { phim, TR, DO } from '../phim.js';
const NT = { ...TR.nho, ao: '#2f5f6a', rau: 'dai' }, la = (s, x, y, z, k, an, o = {}) => [b => DO.la(b, s), x, y, z, k, an, { box: [-150, -80, 160, 80], ...o }];
const laGan = (muc, kien) => b => { b.c.save(); b.c.scale(1.9, 1.9); DO.la(b, ''); b.c.restore(); b.trong(() => { b.c.font = '900 120px BVP'; b.c.textAlign = 'center'; b.c.textBaseline = 'middle'; b.c.lineWidth = 5; const q = Math.min(1, b.t / 1.2); b.c.fillStyle = muc === 'mo' ? `rgba(255,244,190,${.9 * q})` : '#3a2410'; b.c.fillText('LÊ LỢI', 8, 4); }); if (kien) for (let i = 0; i < 7; i++) { b.c.save(); b.c.translate(-170 + i * 56 + 8 * Math.sin(b.t * 5 + i), (i % 2 ? 44 : -40) + 6 * Math.sin(b.t * 7 + i)); b.c.rotate(i * 1.1); b.c.scale(.62, .62); DO.kien(b); b.c.restore(); } };
const suoi = S => S.nuoc({ y: .1, song: .04, z: 1.4, rong: 20, m: '#3f9aa8' });
export const canh = phim([
  ['rung', { f: suoi, v: [la('', -1.1, .42, .4, .5, 'bay:.5'), la('', -.2, .4, .9, .55, 'bay:.45'), la('', .7, .42, .2, .5, 'bay:.5'), la('', -1.8, .4, .7, .5, 'bay:.5')], c: [.9, 2.8, 2.5] }],
  ['rung', { f: suoi, v: [la('LÊ LỢI', 0, 1.15, .8, 1, 'len')], fx: [['than', '@truot', .45, 2.25]], c: [1.1, 2.2, 1.8] }],
  ['rung', { p: [['dan2', -.6, .1, 'nghi', 'to'], ['dan', .6, .1, 'nghi', 'to']], fx: [['hoi', .1, 0, 2.5]] }],
  ['rung', { p: [['dan2', .1, .3, '', 'to', { n: 'Bác nông dân', net: 2, camT: b => DO.la(b, ''), tt: [70, 30] }]], c: [1.5, 2.3, 1.95] }],
  ['lang', { d: [[['dan', 'ba', 'dan2', 'ba2'], 8, 'nay', 'to', { cot: 4, dx: .78, o: { mieng: .5 } }]], fx: [['tia', 0, 1.9, '@lua', 1]], c: [1.4, 3.1, 2.8] }],
  ['nui', { d: [[['dan', 'linh2', 'dan2', 'linh3'], 12, 'di:.6', 'gian', { cam: 'giao', cot: 4, dx: .84 }]], b: [['LAM SƠN', 'Lam', { co: 112 }]], fx: [['co', -.9, 2.9, -.8, '#e8b02e', 1]], c: [1.45, 3.3, 3] }],
  ['nha:dem', { p: [[NT, 0, .3, 'nghi', 'vui', { net: 1.9 }]], b: [['NGUYỄN TRÃI', '@ding', { co: 100, k: .8 }]], fx: [['duoc', -1.2, 1.7, -.6, .5]], c: [1.5, 2.6, 2.1] }],
  ['nha:dem', { p: [[NT, .6, 0, 'lam', 'mo', { cam: 'but', huong: -1, net: 1.5 }]], v: [[laGan('mo'), -.35, 1.25, .6, .55, '', { box: [-290, -150, 300, 150], net: 1.6 }]], c: [1.35, 2.6, 2.2] }],
  ['mau:la', { v: [[laGan('mo', 1), 0, 1.5, .3, .92, '', { box: [-290, -150, 300, 150], net: 1.9 }]], c: [1.5, 2.6, 2] }],
  ['rung', { f: suoi, v: [[laGan('den'), 0, 1.3, .6, .8, 'hien', { t: .1, box: [-290, -150, 300, 150], net: 1.8 }]], fx: [['tia', 0, 1.3, .2, 1.2], ['sang']], c: [1.35, 2.7, 2.3] }],
  ['nha', { p: [[NT, 0, .2, 'gat', 'mo', { net: 1.8 }]], fx: [['hoi', 'thật', .75, 2.5]], c: [1.45, 2.6, 2.2] }],
  ['trieu', { p: [[NT, -.65, .2, 'chi', 'vui', { net: 1.6 }], ['tuong', .75, .1, 'gat', 'mo', { net: 1.5 }]], v: [[b => { const k = 1 + .07 * Math.sin(b.t * 7); b.c.scale(k, k); b.cong([[0, 80], [-92, -4], [-74, -72], [-22, -72], [0, -34], [22, -72], [74, -72], [92, -4]], '#d9402f', 5); }, .05, 2.55, .3, .62, '', { box: [-120, -100, 120, 110] }]], c: [1.6, 2.9, 2.6] }],
  ['dong', { f: S => S.congThanh(0, -4.4, { k: 1.05 }), p: [['minh', -.55, .1, 'reo', 'vui', { t: 'tự' }], ['minh2', .6, 0, 'cui', 'buon', { huong: -1 }]], v: [['thu', 0, 2.4, .5, .9, 'troi']], c: [1.55, 3.4, 3] }],
  ['nui', { p: [['tuong', 0, .4, 'reo', 'vui', { net: 1.5, t: .05 }]], d: [[['linh', 'linh2', 'dan'], 8, 'reo', 'vui', { cot: 4, dx: .82, t: '@reo' }]], fx: [['hoa', '#ffd23f'], ['co', -1.2, 2.8, -.8, '#e8b02e', 1]], c: [1.55, 3.2, 2.9] }],
  ['mau:tim', { v: [['but', -.6, 1.5, .3, 1.7, 'nay'], ['guom', .6, 1.3, .3, 1.5, 'nay']], fx: [['hoi', .2, 0, 2.75]], c: [1.5, 2.7, 2.4] }],
]);

// TT-49 · Lê Hoàn cày tịch điền
import { phim, TR, DO, NV } from '../phim.js';
const LH = { ...TR.vua, da: '#e6b488' }, LC = { ...TR.vua, kieu: 'ngan', ao: '#dda92f', ao2: '#b5392b', da: '#e6b488', quan: '#e9dcc0' }, TG = { ...TR.tuong, da: '#e6b488' };
const cay = (S, P, { v = .35, x = 0, k = 1 } = {}) => { const t0 = S.thu('trau', { di: 0 }, x + .95, 0, { k: .92 * k, net: 1.3 }), c = S.vat(-170, -130, 90, 60, b => DO.cay_(b), x - .15, .1, { y: .2, k: .95 * k }), n = S.nguoi({ ...P, tp: [58, 26], tt: [44, 30], nghieng: .1 }, x - 1, .15, { k: .95 * k, net: 1.5 }); S.moiKhung(t => { const d = v * t; t0.o.position.x = x + .95 + d; t0.p.di = t * 5; c.o.position.x = x - .15 + d; c.k.rotation.z = .03 * Math.sin(t * 9); n.o.position.x = x - 1 + d; n.p.di = t * 6; }); S.bui(x - .2 + v, .05, .4, .1, { n: 20, k: .8, m: '#8a6a44', het: 2 }); return n; };
const ruong = S => { for (let i = 0; i < 9; i++) S.hop(0, .01, 1.6 - i * .55, 14, .07, .2, i % 2 ? '#7a5a3a' : '#8a6844'); };
const huB = b => { DO.hu(b); b.trong(() => { for (const [x, y] of [[-18, -62], [4, -68], [22, -60]]) b.tr(x, y, 13, '#dfe6ee', 3); }); };
export const canh = phim([
  ['dong', { p: [['dan2', -.75, .5, '', 'to', { n: 'Bác nông dân', net: 1.8 }]], f: S => { ruong(S); cay(S, LC, { x: .9, k: .62, v: .15 }); }, c: [1.4, 2.9, 2.6] }],
  ['dong', { p: [[LC, 0, .3, 'chilen', 'vui', { net: 1.9 }]], f: ruong, fx: [['tia', 0, 1.6, .1, 1.2]], c: [1.45, 2.5, 2.1] }],
  ['dong', { p: [[LH, 0, .2, 'khoanh', 'mo', { net: 1.8 }]], b: [['VUA LÊ HOÀN', '@trong', { co: 100, k: .82 }], ['987', '987', { co: 100, k: .36, x: -.95, y: 2.1, nen: '#2f5a8a' }]], f: ruong }],
  ['nui', { f: S => { ruong(S); cay(S, LC, { x: -.2, v: .3 }); }, b: [['NÚI ĐỌI, HÀ NAM', 'Đọi', { co: 92, k: .84, nen: '#2f7a4a' }]], c: [1.4, 3.4, 3.1] }],
  ['nui', { p: [[TG, 0, .5, 'danh', 'gian', { cam: 'guom', net: 1.7 }]], d: [[['linh', 'linh2'], 6, 'chay:.4', 'gian', { cam: 'giao', cot: 3, dx: .9 }]], fx: [['bui', 0, '@dao', 1.8], ['lac', '@dao', .06], ['co', -1, 2.8, -1, '#c6281e', 1]] }],
  ['dong', { f: S => { ruong(S); cay(S, LC, { x: -.1, v: .3 }); }, c: [1.25, 3, 2.7] }],
  ['dong', { f: ruong, v: [['cay_', .1, .75, .5, 1.5, 'rung', { box: [-190, -140, 110, 80] }]], fx: [['than', '@nghien', .8, 2.1], ['lac', '@nghien', .09], ['bui', .1, '@nghien', 1]], c: [1.15, 2.5, 2] }],
  ['dong', { f: ruong, v: [['hu', 0, .85, .6, 1.35, 'len', { t: 0 }]], fx: [['tia', 0, 1.1, '@chuong', 1.1], ['sang'], ['lac', '@chuong', .05]], b: [['VÀNG!', '@chuong', { co: 150, k: .6, nen: '#c98f1f' }]], c: [1.35, 2.7, 2.2] }],
  ['nui', { f: ruong, p: [[LC, -.7, .2, 'giat', 'vui', { net: 1.5, t: .8 }]], v: [[huB, .45, .85, .5, 1.25, 'hien', { t: .9 }]], fx: [['tia', .45, 1.1, 'bạc', .9]], b: [['HŨ BẠC', 'bạc', { co: 120, k: .62, nen: '#5a6a7a' }]] }],
  ['dong', { f: S => { ruong(S); S.lua_(260, { x: 0, z: -2.4, rx: 5, rz: 1.8, h: .6 }); }, v: [['hu', -.55, .6, .4, .85], [huB, .55, .6, .4, .85]], b: [['RUỘNG KIM NGÂN', '@lap', { co: 98, k: .86, nen: '#8a5a1c' }]], fx: [['sang']], c: [1.35, 2.9, 2.5] }],
  ['dong', { p: [[LC, .1, .3, '', 'vui', { n: 'Vua Lê', net: 2 }]], f: S => { S.lua_(300, { x: 0, z: -1.8, rx: 5, rz: 1.6, h: .7 }); }, c: [1.5, 2.4, 2] }],
  ['dong', { f: S => { ruong(S); cay(S, LC, { x: -.1, v: .25, k: .8 }); }, d: [[['dan', 'ba2', 'dan2'], 5, 'reo', 'vui', { cot: 5, dx: .72, z: -2.4, t: .2 }]], b: [['LỄ TỊCH ĐIỀN', 'Tịch', { co: 104, k: .86 }]], c: [1.5, 3.5, 3.2] }],
  ['lang', { d: [[['nay', 'nay2', 'hs', 'hs2'], 8, 'reo', 'vui', { cot: 4, dx: .8, z: -.2 }]], fx: [['hoa', '#ff6a4a'], ['co', -1.3, 2.9, -1, '#c6281e', 1], ['co', 1.2, 3, -1.4, '#e8b02e', 1]], v: [['trong', 0, .55, .7, 1, 'nay']], c: [1.5, 3.2, 2.9] }],
  ['dong', { f: ruong, p: [['hs', -.5, .2, 'lam', 'to', { net: 1.6, moHoi: 1 }]], v: [['cay_', .35, .45, .4, 1.1, 'rung', { box: [-190, -140, 110, 80] }]], fx: [['hoi', 'cầm', .8, 2.4]], c: [1.3, 2.7, 2.4] }],
]);

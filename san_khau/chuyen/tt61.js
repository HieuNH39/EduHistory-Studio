// TT-61 · Bà Triệu
import { phim, TR, DO, NV } from '../phim.js';
const B = { ...TR.nutuong, ao: '#e0ae34', ao2: '#b5392b', mu: 'khan', maumu: '#c6281e' }, B0 = { ...TR.co, ao: '#b5392b', ao2: '#f3cf6b' }, NG = [{ ...TR.minh, ao: '#4a5a4a', maumu: '#2f3f34' }, { ...TR.minh2, ao: '#5a6a5a', maumu: '#34463c' }], AT = { ...TR.dan3, ao: '#4a6a8a' };
const ho = b => NV.ho(b, { di: b.t * 3 }), HB = { box: [-270, -330, 260, 20], net: 1.5 };
const caKinh = b => { const w = 12 * Math.sin(b.t * 5); b.cong([[-190, 0], [-130, -70], [20, -96], [150, -40], [180, 10], [110, 50], [-60, 56], [-150, 34]], '#3f5f7a', 5); b.trong(() => { b.cong([[-60, 60], [60, 30], [180, 14], [140, 60], [0, 80]], '#dfe8ee', 0); b.tr(118, -20, 9, '#1a1a20', 0); b.net([[180, 14], [120, 26], [90, 20]], '#1f2f40', 6); }); b.cong([[-180, 0], [-250, -66 + w], [-216, 2], [-256, 60 + w], [-176, 22]], '#3f5f7a', 5); b.cong([[-10, -92], [10, -150], [54, -84]], '#34506a', 5); };
const voiTrang = (S, x, z, k = .7, v = .25) => { const a = S.thu('voi', { col: '#eceae6', di: 0, voi: .6, mat: 'mo' }, x, z, { k, net: 1.3 }), r = S.nguoi({ ...B, mat: 'gian', cam: DO.guom, tp: [146, 10], tt: [40, 60] }, x + .1, z - .02, { k: .78, net: 1.4, rong: 300, y: 1 }); const Y = 390 / 270 * k - .28; S.moiKhung(t => { const X = x + v * t; a.o.position.x = X; a.p.di = t * 4; a.p.voi = .5 + .4 * Math.sin(t * 2); r.o.position.set(X - .12, Y + .03 * Math.abs(Math.sin(t * 4)), z - .02); }); };
export const canh = phim([
  ['rung', { v: [[ho, .55, 0, .2, .85, 'rung', HB]], p: [[NG[0], -.75, .4, 'danh', 'gian', { cam: 'giao', net: 1.5 }]], c: [1.3, 2.9, 2.6] }],
  ['mau:do', { p: [[B, 0, .3, 'khoanh', 'gian', { net: 2 }]], fx: [['lac', '@boom', .1], ['co', -1.05, 2.4, -.6, '#e8b02e', .9]], c: [1.55, 2.6, 2.1] }],
  ['song', { p: [[NG[0], -.75, .3, 'run', 'to', { net: 1.6 }], [NG[1], .7, .2, 'run', 'to', { net: 1.6 }]], b: [['BÀ TRIỆU', '@ding', { co: 130, k: .76, nen: '#c98f1f' }]], c: [1.5, 3, 2.7] }],
  ['nui', { p: [[B, 0, .3, 'nay', 'vui', { net: 1.9, cam: 'guom', tp: [140, 10] }]], c: [1.5, 2.7, 2.3] }],
  ['nha', { p: [[AT, -.6, .3, '', 'buon', { n: 'Anh trai', net: 1.8 }], [B0, .75, .1, 'khoanh', 'nham', { net: 1.6 }]], v: [['aobao', .1, 2.2, -.8, .42, 'troi']], c: [1.45, 2.8, 2.5] }],
  ['nui', { p: [[B0, 0, .3, '', 'mo', { n: 'Bà Triệu', net: 2, tp: [110, 6], tt: [110, 6] }]], f: S => S.hat(90, { y: 1.6, r: [2.6, 2, 2], m: '#ffffff', co: .03, v: [3.4, .1, 0], o: .7 }), c: [1.55, 2.5, 2.2] }],
  ['bien', { f: S => S.nuoc({ y: .22, z: 2.3, rong: 30, song: .16, v: 2 }), p: [[B0, 0, .2, '', 'gian', { n: 'Bà Triệu', net: 1.9, y: .12, sua: (p, t) => { p.di = t * 10; } }]], fx: [['toe', -.5, .1, 1.1, .2, .4], ['toe', .5, .45, 1.1, .2, .4]], c: [1.6, 2.8, 2.5] }],
  ['bien', { v: [[caKinh, .3, 1.35, .1, 1.05, 'nay', { box: [-270, -170, 200, 100], net: 1.6 }]], p: [[B, -1, .5, 'danh', 'gian', { cam: 'guom', net: 1.7, y: .1, n: 'Bà Triệu' }]], fx: [['toe', .4, .2, 1.5, .3, .3]], c: [1.55, 3, 2.7] }],
  ['nui:chieu', { p: [[B, 0, .4, 'reo', 'vui', { net: 1.7 }]], d: [[['dan', 'linh2', 'dan2', 'linh3', 'ba'], 8, 'reo', 'gian', { cot: 4, dx: .8, z: -.6 }]], b: [['NĂM 248', '248', { co: 120, k: .66 }]], fx: [['co', -1.25, 2.6, -.4, '#e8b02e', .9]], c: [1.55, 3.2, 2.9] }],
  ['nui', { f: S => voiTrang(S, -.35, .1, .86, .2), fx: [['bui', 0, .2, 1.6], ['tia', -.2, 2.2, '@voi', 1.3]], c: [1.75, 3.7, 3.4] }],
  ['dong', { f: S => S.congThanh(0, -4, { k: 1.05 }), d: [[NG, 4, 'chay:1.1', 'to', { cot: 4, dx: .75, x: -.8, z: .1 }]], fx: [['no', -.4, 1.6, -3.2, '@phao'], ['lac', '@phao', .08]], c: [1.6, 3.7, 3.4] }],
  ['trieu:xanh', { p: [['hoangde', 0, .3, 'giat', 'to', { t: .2, net: 1.9 }]], b: [['+ 8 000 QUÂN', 'tám', { co: 110, k: .8, nen: '#3a4a5a' }]], c: [1.55, 2.8, 2.4] }],
  ['nui:chieu', { fx: [['co', -.1, 2.1, .2, '#e8b02e', 1.1], ['khoi', .9, .3, -1, 1, '#8a7a70']], v: [['guom', .5, .7, .4, 1.1, '', { goc: Math.PI }]], c: [1.4, 2.9, 2.6] }],
  ['nui', { p: [[B0, 0, .3, 'nay', 'vui', { net: 1.9, tp: [120, 6] }]], fx: [['tia', 0, 1.6, '@reo', 1.4], ['sang'], ['hoa', '#ffd23f']], c: [1.5, 2.8, 2.3] }],
  ['lang', { p: [['hs2', -.5, .3, 'chilen', 'vui', { net: 1.6 }], ['hs', .5, .3, 'nghi', 'mo', { net: 1.6 }]], fx: [['hoi', 'gì', 0, 2.7]], c: [1.45, 2.8, 2.5] }],
]);

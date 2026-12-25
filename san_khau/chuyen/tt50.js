// TT-50 · Dương Vân Nga trao áo long bào
import { phim, TR, DO } from '../phim.js';
const N = { ...TR.nuquy, ao: '#8a2a4a' }, VN = { ...TR.vuatre, nho: .72 }, LH = { ...TR.tuong, da: '#e6b488' }, LV = { ...TR.vua, da: '#e6b488' }, TONG = [{ ...TR.minh, ao: '#4a5a6a', maumu: '#3a4a5a' }, { ...TR.minh2, ao: '#6a4a4a' }];
export const canh = phim([
  ['trieu', { p: [[VN, 0, .3, 'nay', 'mo', { net: 1.9, k: .9 }]], b: [['6 TUỔI', '@ding', { co: 140, k: .66, nen: '#c98f1f' }]], c: [1.25, 2.5, 2.1] }],
  ['nui:chieu', { d: [[TONG, 12, 'buoc:.5', 'gian', { cam: 'giao', cot: 4, dx: .84 }]], fx: [['bui', 0, .05, 2.4, '#c9ac88'], ['co', 1.1, 3, -2, '#5a4a7a', 1]], c: [1.45, 3.3, 2.9] }],
  ['trieu', { p: [[VN, -.75, .2, 'nay', 'buon', { net: 1.5, k: .85 }], [N, 0, .3, 'lac', 'nham', { net: 1.8 }]], v: [['codosao' && 'co', 1, 1.5, 0, .9, 'troi', { box: [-60, -340, 240, 200] }]], fx: [['hoi', 'con', 0, 2.75]], c: [1.5, 2.9, 2.5] }],
  ['trieu:tim', { v: [['guom', 0, 1.6, .4, 1.5, 'roi', { goc: Math.PI, t: .3 }]], b: [['979', '979', { co: 140, k: .6 }]], fx: [['lac', .6, .07]], c: [1.4, 2.8, 2.5] }],
  ['trieu', { p: [[VN, -.55, .3, 'nay', 'mo', { net: 1.6, k: .88 }], [N, .4, .2, 'chitrai', 'mo', { net: 1.7 }]], b: [['DƯƠNG VÂN NGA', '@trong', { co: 98, k: .84 }]], c: [1.4, 2.8, 2.4] }],
  ['san', { p: [['linh2', 0, .4, '', 'to', { n: 'Lính báo tin', net: 1.9, o: { moHoi: 1 } }]], fx: [['bui', 0, 0, .9]], c: [1.4, 2.3, 2] }],
  ['san', { d: [[['linh', 'linh2', 'linh3'], 9, 'nay', 'gian', { cam: 'giao', cot: 3, dx: .92 }]], fx: [['co', -1.3, 2.9, -1.2, '#c6281e', 1]], c: [1.5, 3.1, 2.8] }],
  ['san', { p: [['linh', -.5, .3, 'lac', 'buon', { net: 1.6 }], ['linh3', .6, .1, 'gat', 'buon', { net: 1.5 }]], v: [[b => { b.cong([[-120, -60], [0, -100], [130, -60], [140, 20], [20, 70], [-30, 60], [-60, 100], [-64, 52], [-130, 20]], '#ffffff', 5); b.trong(() => { b.tr(0, -6, 34, '#f4d0a4', 4); b.cong([[-36, -18], [-24, -58], [0, -46], [24, -58], [36, -18]], '#e8b84a', 4); b.net([[-12, -6], [-8, -6]], '#2a1c1a', 6); b.net([[8, -6], [12, -6]], '#2a1c1a', 6); }); }, .1, 2.55, .2, .8, 'hien', { box: [-160, -120, 170, 120] }]], c: [1.6, 2.9, 2.6] }],
  ['san', { p: [['linh2', 0, .3, 'nghi', 'buon', { net: 1.8 }]], fx: [['hoi', 'ai', .8, 2.5]], c: [1.45, 2.5, 2.2] }],
  ['san', { p: [[LH, 0, .1, 'khoanh', 'mo', { net: 1.6 }]], d: [[['linh', 'linh2', 'linh3'], 8, 'reo', 'vui', { cam: null, cot: 4, dx: .85, z: -.9, t: '@reo' }]], b: [['LÊ HOÀN', '@reo', { co: 120, k: .74 }]], fx: [['tia', 0, 1.5, '@reo', 1.2]], c: [1.55, 3, 2.7] }],
  ['trieu', { p: [[N, 0, .2, 'giu', 'nham', { net: 1.8 }]], v: [['aobao', 0, 1.1, .6, .78, 'troi']], c: [1.45, 2.4, 2] }],
  ['trieu', { p: [[N, -.75, .2, 'chi', 'mo', { net: 1.7 }], [LV, .55, .2, 'moc', 'mo', { net: 1.7, t: '@boom' }], [LH, .55, .15, '', 'mo', { net: 1.7, sua: (p, t, g) => { g.o.visible = t < 1; } }]], v: [['aobao', .55, 1.25, .5, .8, 'roi', { t: .25 }]], f: (S, P, O) => { const t1 = S.tieng('boom') ?? 1; S.moiKhung(t => { P[2].o.visible = t < t1; P[1].o.position.y = 0; P[1].o.visible = t >= t1; O[0].o.visible = t > .25 && t < t1; }); }, fx: [['tia', .55, 1.5, '@boom', 1.1], ['sang']], c: [1.45, 2.8, 2.3] }],
  ['nui', { p: [[LV, 0, .5, 'danh', 'gian', { cam: 'guom', net: 1.7 }]], d: [[['linh', 'linh2'], 6, 'chay:.4', 'gian', { cam: 'giao', cot: 3, dx: .92 }]], b: [['981', '981', { co: 140, k: .6 }]], fx: [['no', 1, .6, -1.6, '@phao'], ['co', -1.1, 2.8, -1, '#c6281e', 1]], c: [1.5, 3.1, 2.8] }],
  ['lang', { p: [[N, -.4, .2, 'gat', 'vui', { net: 1.6 }], [VN, .45, .3, 'nay', 'vui', { net: 1.5, k: .85 }]], d: [[['dan', 'ba', 'dan2'], 5, 'nay', 'vui', { cot: 5, dx: .75, z: -1.8 }]], c: [1.4, 3, 2.7] }],
  ['trieu', { p: [['hs2', -.65, .2, 'nghi', 'mo', { net: 1.6 }]], v: [['aobao', .5, 1.55, .3, .85, 'troi']], fx: [['hoi', 'dám', .5, 2.75]], c: [1.5, 2.8, 2.5] }],
]);

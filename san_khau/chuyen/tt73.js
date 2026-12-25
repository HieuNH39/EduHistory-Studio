// TT-73 · Gấu Vôi-tếch (phần 2)
import { phim, TR, DO } from '../phim.js'; import { BL, BL2, gau, GB, gaucon, taucau, leu } from './tt72.js';
const GT = { ...TR.canhsat, mu: 'coianh', ao: '#2f3f5a', maumu: '#2f3f5a' }, thung = b => { b.cn(-90, -60, 180, 116, '#6f7a4a', 5, 5); b.trong(() => { b.net([[-90, -24], [90, -24]], '#4f5a34', 6); b.chu('ĐẠN', 0, 20, 48, '#f4e6c0', 900); }); }, TB = { box: [-110, -80, 110, 80] };
const the = b => { b.cn(-170, -120, 340, 240, '#f7efd8', 6, 14); b.trong(() => { b.cn(-148, -96, 120, 140, '#c9d8c0', 4, 6); b.c.save(); b.c.translate(-88, 36); b.c.scale(.24, .24); gau({ mu: 1 })(b); b.c.restore(); const n = b.t; ['VÔI-TẾCH', 'BINH NHÌ', 'SỐ 253'].forEach((s, i) => { if (n > .15 + i * .55) b.chu(s, 68, -62 + i * 62, i ? 32 : 33, i ? '#5b5040' : '#2a2430', 900); }); b.tr(-104, 78, 28, null, 6, '#c6281e'); }); }, CB = { box: [-190, -140, 190, 140], net: 1.8 };
const phuhieu = b => { b.tr(0, 0, 190, '#f4e6c0', 8); b.trong(() => { b.tr(0, 0, 166, null, 7, '#8a3a2a'); b.c.save(); b.c.translate(-10, 128); b.c.scale(.46, .46); gau({ m: '#6b4326', tt: 40, tp: 104, cam: q => { q.cong([[-34, 90], [-34, -50], [0, -120], [34, -50], [34, 90]], '#8a929c', 6); q.net([[-34, 50], [34, 50]], '#c9953a', 10); } })(b); b.c.restore(); }); }, PB = { box: [-210, -210, 210, 210], net: 1.7 };
export const canh = phim([
  ['song', { f: taucau, p: [[GT, .7, .2, 'chitrai', 'gian', { net: 1.6 }]], v: [[gau({ mu: 1, tt: 20, tp: 20 }), -.6, 0, .1, .9, '', GB]], fx: [['than', 'không', .1, 2.8]], c: [1.4, 3, 2.7] }],
  ['song', { v: [[gau({ mu: 1, mat: 'vui', tp: 168, tt: 12 }), 0, 0, .2, 1, '', GB]], fx: [['tia', 0, 1.5, '@boom', 1.6], ['lac', '@boom', .08]], c: [1.4, 2.8, 2.4] }],
  ['song', { f: taucau, p: [[BL, -.65, .4, '', 'mo', { n: 'Lính Ba Lan', net: 1.8, tp: [160, 6] }]], v: [[gau({ mu: 1, tp: 168, tt: 12 }), .65, 0, .1, .88, '', GB]], c: [1.4, 2.9, 2.6] }],
  ['phong', { p: [[BL2, -.7, .2, 'lam', 'mo', { net: 1.6, cam: 'but' }]], v: [[the, .4, 1.3, .4, .8, '', CB]], c: [1.4, 2.8, 2.5] }],
  ['mau:la', { v: [[the, 0, 1.45, .3, 1.15, '', CB]], fx: [['tia', 0, 1.45, '@ding', 1.4]], c: [1.45, 2.7, 2.4] }],
  ['song', { f: taucau, p: [[GT, -.8, .3, 'nghi', 'lem', { net: 1.6 }]], v: [[gau({ mu: 1, di: 1, mat: 'vui', tt: 40, tp: 40 }), 0, 0, .1, .92, 'di:.4', GB]], c: [1.4, 3, 2.8] }],
  ['chien', { fx: [['no', -.8, .6, -2, '@phao'], ['no', .8, .8, -2.6, 1.2], ['khoi', .9, .3, -1.6, 1.4, '#6a6460'], ['lua', -1.1, .1, -1.4, .8]], b: [['MÔN-TÊ CÁT-XI-NÔ', 'Môn-tê', { co: 88, k: .86 }]], d: [[[BL, BL2], 3, 'chay:.6', 'gian', { cot: 3, dx: .8, x: -.4, z: .2 }]], c: [1.5, 3.2, 3] }],
  ['chien', { p: [[BL, -.75, .4, 'di:.3', 'gian', { net: 1.6, tt: [70, 60], tp: [70, 60] }]], v: [[thung, -.55, .72, .6, .85, 'di:.3', TB], [gau({ tt: 20, tp: 20 }), 1.05, 0, -.5, .72, '', GB]], fx: [['khoi', -1, .3, -1.8, 1.2, '#6a6460']], c: [1.35, 3, 2.7] }],
  ['chien', { v: [[gau({ mu: 1, di: 1, tt: 74, tp: 74 }), -.1, 0, .1, 1, 'di:.25', GB], [thung, -.1, 1.05, .45, 1.15, 'di:.25', TB]], d: [[[BL, BL2], 2, 'reo', 'vui', { cot: 2, dx: 1.9, x: 0, z: -.6 }]], fx: [['tia', 0, 1.6, '@trong', 1.6], ['lac', '@trong', .06]], c: [1.45, 3.1, 2.7] }],
  ['song', { v: [[gau({ mu: 1, mat: 'vui', tp: 168, tt: 12 }), 0, 0, .1, .95, '', GB]], d: [[[BL, BL2], 2, 'chilen', 'vui', { cot: 2, dx: 1.9, z: 0 }]], b: [['HẠ SĨ', 'hạ', { co: 130, k: .56 }]], c: [1.5, 3, 2.7] }],
  ['mau:do', { v: [[phuhieu, 0, 1.5, .2, 1.2, 'hien', { ...PB, t: '@tay' }]], fx: [['tia', 0, 1.5, '@tay', 1.6], ['sang']], c: [1.5, 2.8, 2.4] }],
  ['rung', { f: S => { for (let i = 0; i < 9; i++) S.tru(-2 + i * .5, 0, .75, .03, 1.1, '#5f6a76'); S.hop(0, 1.1, .75, 4.6, .06, .06, '#5f6a76'); }, v: [[gau({ tt: 24, tp: 24 }), 0, 0, -.3, .95, '', GB]], c: [1.35, 3, 2.7] }],
  ['rung', { p: [[{ ...TR.ong, mu: 'coianh', rauTrang: true, mautoc: '#c9c0b0' }, -.75, .5, 'chilen', 'vui', { net: 1.7 }]], v: [[gau({ tt: 24, tp: 24, ngh: -.08 }), .6, 0, -.3, .9, '', GB]], c: [1.4, 2.9, 2.6] }],
  ['rung', { v: [[gau({ mat: 'vui', tt: 14, tp: t => 160 + 14 * Math.sin(t * 7) }), 0, 0, 0, 1.05, '', GB]], fx: [['tia', 0, 1.8, '@lap', 1.5], ['sang']], c: [1.5, 2.8, 2.3] }],
  ['song:chieu', { p: [['hs2', -.65, .4, 'chilen', 'vui', { net: 1.6 }]], v: [[gaucon({ mat: 'vui', tp: 160 }), .5, 0, .2, .68, 'nay', GB]], fx: [['hoi', 'không', 0, 2.7]], c: [1.4, 2.8, 2.5] }],
]);

// TT-72 · Gấu Vôi-tếch (phần 1)
import { phim, TR, DO } from '../phim.js';
export const BL = { ...TR.linhtay, ao: '#7a7550', maumu: '#7a7550' }, BL2 = { ...TR.linhtay, ao: '#8a7a58', maumu: '#8a7a58', rau: 'ria', da: '#f0cfae' };
// gấu nâu đứng hai chân, gốc ở bàn chân; p: tay trái/phải (độ), mat, mu, di, cam
export const gau = (p = {}) => b => { const t = b.t, c = p.m || '#8a5a34', c2 = '#c99a66', d = p.di ? t * 9 : null, h = d != null ? 7 * Math.abs(Math.sin(d)) : 3 * Math.sin(t * 2); const T = k => (typeof p[k] === 'function' ? p[k](t) : p[k]) ?? 24;
  for (const s of [-1, 1]) { const f = d != null ? s * 16 * Math.sin(d) : 0; b.chi(s * 54, -110 - h, s * 58 + f, -22, 74, 66, c); b.bd(s * 60 + f, -14, 46, 20, '#6b4326', 5); }
  b.cong([[-104, -90 - h], [-116, -220 - h], [-84, -318 - h], [0, -346 - h], [84, -318 - h], [116, -220 - h], [104, -90 - h], [0, -66 - h]], c, 6); b.trong(() => b.bd(0, -180 - h, 66, 92, c2, 0));
  for (const [s, k] of [[-1, 'tt'], [1, 'tp']]) { const a = T(k) * Math.PI / 180, x = s * 92, y = -296 - h, x2 = x + s * 132 * Math.sin(a), y2 = y + 132 * Math.cos(a); b.chi(x, y, x2, y2, 56, 48, c); b.tr(x2, y2, 30, c, 5); if (s > 0 && p.cam) { b.c.save(); b.c.translate(x2, y2); p.cam(b); b.c.restore(); } }
  b.c.save(); b.c.translate(0, -400 - h); b.c.rotate(p.ngh || .04 * Math.sin(t * 2)); for (const s of [-1, 1]) { b.tr(s * 74, -58, 33, c, 6); b.trong(() => b.tr(s * 74, -58, 17, c2, 0)); } b.bd(0, 0, 104, 90, c, 6); b.trong(() => { b.bd(0, 32, 48, 36, c2, 0); b.bd(0, 14, 19, 13, '#2a1c18', 0); if (p.mat === 'vui') { for (const s of [-1, 1]) b.net([[s * 44 - 14, -10], [s * 44, -24], [s * 44 + 14, -10]], '#2a1c18', 7, true); } else for (const s of [-1, 1]) { b.tr(s * 42, -16, 10, '#2a1c18', 0); b.tr(s * 42 + 3, -20, 3.5, '#fff', 0); } if (p.ha) b.bd(0, 48, 20, 13 + 5 * Math.sin(t * 12), '#7a2a24', 0); else b.net([[-18, 42], [0, 52], [18, 42]], '#2a1c18', 6, true); });
  if (p.mu) { b.cong([[-76, -62], [-60, -116], [40, -122], [82, -70], [0, -84]], '#7a7550', 6); b.trong(() => b.tr(14, -92, 10, '#e8b84a', 0)); } b.c.restore(); };
export const GB = { box: [-270, -590, 300, 20], net: 1.4 };
export const gaucon = (p = {}) => b => { b.c.save(); b.c.scale(1, 1); gau({ mat: 'mo', tt: 30, tp: 30, m: '#a06a3e', ...p })(b); b.c.restore(); };
const lon = b => { b.cn(-46, -50, 92, 100, '#c9ccd2', 5, 8); b.trong(() => { b.cn(-46, -26, 92, 50, '#c6502f', 0); b.chu('THỊT', 0, 0, 30, '#fff', 900); }); }, chai = b => { b.cong([[-24, 70], [-24, -10], [-10, -44], [-10, -76], [10, -76], [10, -44], [24, -10], [24, 70]], '#f4f0e0', 5); b.cn(-12, -96, 24, 22, '#c6281e', 4, 5); };
const balo = b => { b.cn(-34, -20, 68, 96, '#6a6a44', 5, 16); b.trong(() => { b.net([[-34, 14], [34, 14]], '#4f5034', 6); b.cn(-14, 30, 28, 30, '#7d7d54', 4, 5); }); b.net([[-16, -20], [0, -40], [16, -20]], '#4f5034', 7, true); };
const leu = (S, x, z, k = 1) => { const g = S.vat(-260, -260, 260, 20, b => { b.gay([[-250, 0], [0, -240], [250, 0]], '#b8a878', 6); b.trong(() => { b.gay([[-60, 0], [0, -150], [60, 0]], '#5a4a30', 5); }); }, x, z, { y: 0, k, net: 1.1, dong: false }); return g; };
const taucau = S => { S.hop(0, 0, -3, 9, 2.6, 1.2, '#5f6f80'); S.hop(0, 2.6, -3, 9, .14, 1.4, '#3f4a58'); for (let i = 0; i < 6; i++) S.tru(-2.6 + i * 1.05, 1.4, -2.36, .17, .06, '#24303c').rotation.x = Math.PI / 2; const c = S.hop(.5, .5, -1.6, 1, .1, 2.2, '#a8743f'); c.rotation.x = -.45; };
export { leu, taucau, chai };
export const canh = phim([
  ['samac', { d: [[[BL, BL2], 3, 'gat', 'mo', { cot: 3, dx: .85, z: -.2, x: -.6 }]], v: [[gau({ mu: 1 }), .95, 0, .2, .8, '', GB]], c: [1.3, 3, 2.8] }],
  ['samac', { v: [[gau({ mu: 1 }), .1, 0, .3, 1, '', GB]], c: [.95, 1.9, 1.6] }],
  ['samac', { v: [[gau({ mu: 1, mat: 'vui', tt: 150, tp: t => 150 + 14 * Math.sin(t * 9) }), 0, 0, .3, 1, 'nay', GB]], fx: [['lac', '@boom', .1], ['tia', 0, 1.5, '@boom', 1.6]], c: [1.35, 2.9, 2.5] }],
  ['samac', { p: [[{ ...TR.be, kieu: 'dai', ao: '#e8d9b0', mu: 'khan', maumu: '#c6502f' }, -.35, .3, 'giu', 'buon', { net: 1.6 }]], v: [[gaucon({}), .35, 0, .5, .42, 'nay', GB]], b: [['I-RAN 1942', '1942', { co: 108, k: .74 }]], c: [1.35, 2.8, 2.5] }],
  ['samac', { p: [[BL, -.85, .3, 'chi', 'vui', { net: 1.6, camT: lon }], [{ ...TR.be, kieu: 'dai', ao: '#e8d9b0', mu: 'khan', maumu: '#c6502f' }, .95, .2, 'nay', 'vui', { net: 1.5 }]], v: [[gaucon({ tt: 150, tp: 150, mat: 'vui' }), .05, 0, .5, .45, 'nay', GB]], fx: [['tia', .05, .8, '@bop', .8]], c: [1.3, 2.8, 2.5] }],
  ['samac', { v: [[gaucon({ mat: 'vui' }), 0, 0, .4, .8, 'nay', GB]], b: [['VÔI-TẾCH', '@ding', { co: 130, k: .74, nen: '#8a5a34' }]], fx: [['sang']], c: [1.3, 2.7, 2.4] }],
  ['samac:dem', { f: S => leu(S, .3, -1.4, 1.3), v: [[gaucon({ mat: 'vui', tp: 118, cam: b => { b.c.rotate(-1.5); chai(b); } }), -.1, 0, .3, .62, '', GB]], p: [[BL, .95, .1, 'nam', 'nham', { net: 1.4 }]], c: [1.25, 2.9, 2.6] }],
  ['samac', { v: [[gau({ tt: 80, tp: t => 96 + 20 * Math.sin(t * 10), ha: 1 }), .5, 0, .2, .9, 'rung', GB]], p: [[BL, -.6, .3, 'danh', 'vui', { net: 1.6 }]], fx: [['bui', 0, '@bich', 1.3, '#e8d29a'], ['lac', '@bich', .06]], c: [1.35, 3, 2.7] }],
  ['samac', { v: [[gau({ mu: 1, mat: 'vui', tp: t => 168 + 4 * Math.sin(t * 8), tt: 12 }), .55, 0, .2, .9, '', GB]], d: [[[BL, BL2], 2, 'chilen', 'vui', { cot: 2, dx: .75, x: -.7, z: .2 }]], c: [1.4, 3, 2.7] }],
  ['samac:dem', { f: S => { leu(S, 1.2, -2.4, 1.2); leu(S, -1.6, -3, 1.2); }, p: [[{ ...TR.dan3, kieu: 'tay', ao: '#2b2a30', mu: 'trum', maumu: '#2b2a30' }, -.5, .3, 'di:.35', 'nham', { net: 1.6, camT: 'tui' }]], c: [1.35, 2.9, 2.6] }],
  ['nha:dem', { f: S => { const c = S.hop(-1.1, 0, .1, .1, 2.2, 1, '#6b4326'); c.rotation.y = .5; }, v: [[gau({ tt: 140, tp: 140, ha: 1 }), .45, 0, -.1, 1, 'hien', { ...GB, t: '@gau' }]], p: [[{ ...TR.dan3, kieu: 'tay', ao: '#2b2a30', mu: 'trum', maumu: '#2b2a30' }, -.75, .6, 'giat', 'to', { net: 1.6, t: '@gau' }]], fx: [['lac', '@gau', .12], ['than', '@gau', -.7, 2.9]], c: [1.45, 3, 2.7] }],
  ['samac', { p: [[BL, -.65, .3, '', 'vui', { n: 'Lính Ba Lan', net: 1.8 }]], v: [[gau({ mat: 'vui', tp: 120, tt: 30, cam: b => { b.c.rotate(-1.2); chai(b); } }), .65, 0, .1, .85, 'nay', GB]], c: [1.4, 2.9, 2.6] }],
  ['bien', { f: S => { taucau(S); S.dat({ mau: '#8a7a68', y: .12 }).scale.set(.2, .03, 1); }, b: [['NĂM 1944', '1944', { co: 116, k: .68, y: 3.8 }]], c: [1.9, 4.6, 4.3] }],
  ['song', { f: taucau, d: [[[BL, BL2], 4, 'di:.3', 'mo', { cot: 4, dx: .7, x: -.4, z: .2, cam: balo }]], c: [1.5, 3.3, 3] }],
  ['song', { f: taucau, v: [[gau({ mu: 1, di: 1, tt: 40, tp: 40 }), -.3, 0, .2, .95, 'di:.25', GB]], p: [[BL, -1.15, .1, 'di:.25', 'vui', { net: 1.4 }]], c: [1.4, 3, 2.6] }],
]);

// The children's town. 0 line-up, 1-11 bodies, 12+ locations, 20 props.
import { idle, mixIn } from '../short/poses.js';
export const DURATION = 24, MODEL = 'kidtown', LAMP = null, captions = [], shots = [], FAR = 160, LAMPS = 4;
export const CAST = ['Robin', 'Walter', 'Dot', 'Juno', 'Milo', 'Bea', 'Ned', 'Fay', 'Sly', 'Kit', 'Lola'];
export const ROOMS = { Bank: [7, -6, 10], Station: [7, -6, 10], Kitchen: [7, -6, 10], Council: [7, -6, 10], Den: [6, -6, 10], Court: [8, -7, 12] };
export const SIZE = { Robin: .76, Walter: 1.05, Dot: .68, Juno: .76, Milo: .64, Bea: .7, Ned: 1.02, Fay: 1, Sly: 1.03, Kit: .74, Lola: .74 };
const face = { smile: .5, width: .11, brow: { y: .15, tilt: 0 } }, body = (n, x = 0, ry = 0) => ({ ...mixIn(idle(0)), at: [x, 0, 0], ry, s: SIZE[n], face: { ...face, ...(['Dot', 'Juno', 'Bea', 'Fay', 'Lola'].includes(n) ? { lashes: true, blush: '#ff8f8f' } : n === 'Robin' ? { freckles: '#d98a5a' } : {}) } });
const cap = { DotCap: { in: 'Dot_Head', at: [0, .96, 0], rx: -4 } };
const sets = [['Main', [0, 5, 16], [0, 6, -20], 50], ['Bank', [0, 5.4, 9], [0, 4.6, -4], 54], ['Station', [1.4, 5.6, 9], [1.2, 4, -4], 54], ['Kitchen', [0, 5.2, 9], [0, 4.2, -4], 54], ['Council', [0, 5.4, 9], [0, 4.6, -4], 54], ['Den', [3.5, 5.4, 7], [-3, 3, -1], 54], ['Court', [0, 6.4, 13], [0, 5, -6], 50], ['Court', [0, 6, -2], [0, 4, 14], 50]];
const P = ['Slip', 'Law', 'Badge', 'Hammer', 'Box', 'Cone', 'Plate', 'Fork', 'Mug', 'Juice', 'Pig', 'Coins', 'Stamp', 'Paddle', 'Teddy', 'Sandwich'];
export function frame(t) {
  const i = Math.floor(t);
  if (!i) return { set: 'x', cam: { pos: [0, 4, 46], look: [0, 3.2, 0], fov: 25, focus: 46, lens: .01 }, cast: Object.fromEntries(CAST.map((n, k) => [n, body(n, (k - 5) * 3.5)])), props: cap };
  if (i < 12) { const n = CAST[i - 1], k = SIZE[n]; return { set: 'x', cam: { pos: [2.2, 4.0 * k, 11 * k], look: [0, 3 * k, 0], fov: 34, focus: 11 * k, lens: .01 }, cast: { [n]: body(n) }, props: n === 'Dot' ? cap : {} }; }
  if (i < 20) { const [set, pos, look, fov] = sets[i - 12]; return { set, cam: { pos, look, fov, focus: 14, lens: .008 }, cast: {}, props: {} }; }
  if (i === 20) return { set: 'x', cam: { pos: [0, 5, 22], look: [0, 4.4, 0], fov: 32, focus: 22, lens: .005 }, cast: {}, props: Object.fromEntries(P.map((n, k) => [n, { at: [(k % 4 - 1.5) * 2.7, 8.2 - 2.9 * Math.floor(k / 4), 0], ry: 12 }])) };
  return { set: 'Main', cam: { pos: [7, 6, 13], look: [0, 2.4, 0], fov: 50, focus: 14, lens: .005 }, cast: {}, props: { Car: { at: [-1.6, 0, 1], ry: 25 }, Pedal: { at: [3, 0, 5], ry: 20 }, SirenR: { in: 'Prop_Pedal', at: [0, 0, 0] }, Statue: { at: [2.4, 0, -6] }, Throne: { at: [-5, 0, -5] }, Hole: { at: [0, .04, 7.5] }, Patch: { at: [-2.8, .04, 8] } } };
}

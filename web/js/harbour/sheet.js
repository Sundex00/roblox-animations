// The harbour town. 0 line-up, 1-8 bodies, 9-16 places, 17 props.
import { idle, mixIn } from '../short/poses.js';
export const DURATION = 20, MODEL = 'harbour', LAMP = null, captions = [], shots = [], FAR = 200, LAMPS = 4;
export const CAST = ['Theo', 'Pip', 'Mara', 'Noor', 'Amos', 'Hal', 'Bree', 'Dov'];
export const ROOMS = { Home: [7, -6, 9.5] };
export const SIZE = { Theo: .9, Pip: .62, Mara: 1, Noor: .88, Amos: 1.02, Hal: 1.05, Bree: .98, Dov: 1 };
export const LOOK = { Theo: { freckles: '#a8683c' }, Pip: { blush: '#e88060', freckles: '#a8683c' }, Mara: { lashes: true, blush: '#e88a70' }, Noor: { lashes: true, blush: '#ff9a9a' }, Amos: {}, Hal: {}, Bree: { lashes: true }, Dov: {} };
const body = (n, x = 0, ry = 0) => ({ ...mixIn(idle(0)), at: [x, 0, 0], ry, s: SIZE[n], face: { smile: .5, width: .11, brow: { y: .15, tilt: 0 }, ...LOOK[n] } });
const clock = { HandM: { at: [0, .1, 0], ry: 40 }, HandH: { at: [0, .28, 0], ry: -70 }, Hub: { at: [0, .1, 0] } };
/** The long end of the scarf: links hanging down the back. bend: degrees per link, or a function of the link. */
export const scarf = (bend = 4, n = 5, side = 0, who = 'Pip', from = [0, 1.9, -.62]) => Object.fromEntries([...Array(n + 1)].map((_, i) => { const b = typeof bend === 'function' ? bend(i) : bend, last = i === n; return [last ? 'ScarfEnd' : `Scarf:${i + 1}`, { in: i ? `Prop_Scarf:${i}` : `${who}_Torso`, at: i ? [0, -.72, 0] : from, rx: last ? 0 : b, rz: last ? 0 : side }]; }));
const sets = [['Town', [0, 9, 44], [0, 4, 0], 50], ['Town', [0, 7, 15], [0, 4, -20], 54], ['Town', [0, 5, 14], [0, 5, 60], 54], ['Town', [0, 30, .1], [0, 0, 0], 50], ['Town', [3, 4, 36], [-7, 4, 26], 50], ['Home', [1, 5, 9], [0, 4, -5], 56], ['Home', [-5, 5.4, 4], [6, 3.6, -4], 54], ['Home', [3, 4, -4], [-2, 4, 9], 54]];
const P = ['Staff', 'Cake', 'Boat', 'Camera', 'Barrel', 'FlowerPot', 'WaterCan', 'Chair', 'Bowl', 'Mug', 'PartyHat', 'Armchair', 'Duster'];
export function frame(t) {
  const i = Math.floor(t);
  if (!i) return { set: 'x', cam: { pos: [0, 4, 40], look: [0, 3.2, 0], fov: 25, focus: 40, lens: .01 }, cast: Object.fromEntries(CAST.map((n, k) => [n, body(n, (k - 3.5) * 2.9)])), props: scarf() };
  if (i < 9) { const n = CAST[i - 1], k = SIZE[n]; return { set: 'x', cam: { pos: [(t % 1 > .4 ? -6 : 2.2) * k, 4.2 * k, (t % 1 > .4 ? -9 : 10) * k], look: [0, 2.9 * k, 0], fov: 34, focus: 11 * k, lens: .01 }, cast: { [n]: body(n) }, props: n === 'Pip' ? scarf() : n === 'Amos' ? { Staff: { in: 'Amos_RightArm', at: [-.1, -1.3, .6], rx: 8 } } : {} }; }
  if (i < 17) { const [set, pos, look, fov] = sets[i - 9]; return { set, cam: { pos, look, fov, focus: 18, lens: .005 }, cast: {}, props: set === 'Town' ? clock : {} }; }
  return { set: 'x', cam: { pos: [0, 5, 26], look: [0, 4.4, 0], fov: 34, focus: 26, lens: .005 }, cast: {}, props: Object.fromEntries(P.map((n, k) => [n, { at: [(k % 4 - 1.5) * 2.9, 9.5 - 3.9 * Math.floor(k / 4), 0], ry: 14, s: .85 }])) };
}

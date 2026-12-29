// Reusable acting for R6 characters. Every pose is { at, ry, joints..., face }; angles are degrees.
// Arms: -x swings forward and up; Left +z / Right -z lifts sideways.
const { sin, cos, PI, min, max, exp, atan2, abs } = Math;
export const clamp = (x, a = 0, b = 1) => min(b, max(a, x)), lerp = (a, b, k) => a + (b - a) * k, L3 = (a, b, k) => a.map((v, i) => lerp(v, b[i], k));
export const ease = x => (x = clamp(x), x * x * (3 - 2 * x)), out = x => 1 - (1 - clamp(x)) ** 3;
export const snap = (t, t0 = 0, d = .22) => { const u = (t - t0) / d; return u <= 0 ? 0 : 1 - exp(-4.6 * u) * cos(u * 3.4); };
export const toward = (a, b) => atan2(b[0] - a[0], b[2] - a[2]) * 180 / PI;
export const shake = (t, k, f = 11) => [k * sin(t * f * 5.1), k * sin(t * f * 6.7 + 1)];
const add = (a = [0, 0, 0], b = [0, 0, 0]) => a.map((v, i) => v + b[i]);
/** Layer poses: joints add up, everything else is replaced. */
export const mixIn = (...ps) => ps.reduce((o, p) => { const r = { ...o, ...p }; for (const j of ['Torso', 'Head', 'LeftArm', 'RightArm', 'LeftLeg', 'RightLeg']) if (o[j] && p[j]) r[j] = add(o[j], p[j]); return r; }, {});
export const idle = (t, seed = 0) => ({ Torso: [1.2 * sin(t * 2.1 + seed), 0, 1.4 * sin(t * 1.4 + seed)], Head: [2 * sin(t * 1.7 + seed * 2), 5 * sin(t * .9 + seed), 2 * sin(t * 1.2 + seed)], LeftArm: [3 * sin(t * 1.9 + seed), 0, 5], RightArm: [-3 * sin(t * 1.9 + seed), 0, -5], LeftLeg: [0, 0, 1], RightLeg: [0, 0, -1] });
/** How far the hips sink so that a leg swung by this angle still touches the floor. */
export const plant = deg => { const a = abs(deg) * PI / 180; return 2 * cos(a) + .5 * sin(a) - 2; };
export const walk = (t, rate = 1.9, amp = 34, seed = 0) => { const a = t * rate * PI + seed, s = sin(a); return { bob: plant(amp * s) + .04 * abs(cos(a)), Torso: [4, 5 * s, 0], Head: [-3, -4 * s, 2 * s], LeftArm: [amp * s, 0, 4], RightArm: [-amp * s, 0, -4], LeftLeg: [-amp * s, 0, 0], RightLeg: [amp * s, 0, 0] }; };
export const run = (t, seed = 0, amp = 46) => { const a = t * 3.2 * PI + seed, p = walk(t, 3.2, amp, seed); return { ...p, bob: plant(amp * sin(a)) + .16 * abs(cos(a)), Torso: [14, 0, 0], Head: [-9, 0, 0] }; };
/** Steps driven by distance covered, so the feet never slide. power 1 = run, 0 = standing. */
export const stride = (dist, power = 1, seed = 0) => { const a = dist / 2.5 * PI + seed, s = sin(a), amp = 46 * power; return { bob: plant(amp * s) + .16 * power * abs(cos(a)), Torso: [14 * power, 0, 0], Head: [-9 * power, 0, 0], LeftArm: [amp * s, 0, 5], RightArm: [-amp * s, 0, -5], LeftLeg: [-amp * s, 0, 0], RightLeg: [amp * s, 0, 0] }; };
/** Down on both knees (k 0 to 1); legs fold back and the hips follow the floor. */
export const kneel = (k = 1) => ({ bob: plant(88 * k), LeftLeg: [88 * k, 0, 0], RightLeg: [88 * k, 0, 0] });
export const laugh = (t, seed = 0) => { const h = sin(t * 26 + seed); return { bob: .06 * max(0, h), Torso: [-7 + 4 * h, 0, 3 * sin(t * 3 + seed)], Head: [-10 + 5 * h, 6 * sin(t * 2 + seed), 4 * sin(t * 3 + seed)], LeftArm: [-38 + 5 * h, 0, -12], RightArm: [-38 - 5 * h, 0, 12], LeftLeg: [0, 0, 1], RightLeg: [0, 0, -1] }; };
export const sit = { LeftLeg: [-88, -4, 0], RightLeg: [-88, 4, 0], LeftArm: [-32, 0, 3], RightArm: [-32, 0, -3], Torso: [0, 0, 0], Head: [0, 0, 0] };
export const pray = { LeftArm: [-78, 0, -24], RightArm: [-78, 0, 24], Torso: [5, 0, 0], Head: [10, 0, 0] };
export const FACES = {
  calm: { smile: .5 }, happy: { open: .5, width: .13, brow: { y: .17, tilt: -.03 } }, laugh: { eyes: 0, closed: 'arc', open: .85, width: .14 }, worried: { frown: true, smile: -.6, width: .09, brow: { y: .16, tilt: -.07 } },
  scared: { eyes: 1.18, open: .5, frown: true, smile: -.7, width: .1, brow: { y: .19, tilt: -.08 } }, angry: { open: .5, frown: true, width: .13, brow: { y: .13, tilt: .1 } }, stern: { eyes: .85, smile: -.5, width: .09, brow: { y: .13, tilt: .06 } }, smug: { eyes: .85, smile: .8, width: .11, brow: { y: .15, tilt: .04 } },
};

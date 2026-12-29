// "Hi Hungry, I'm Dad" - a 4 second, 3 shot short. This file is the whole performance:
// shots (camera), captions and poses, all as functions of time in seconds.
export const DURATION = 4;
const { sin, PI, min, max, exp, cos } = Math;
const clamp = x => min(1, max(0, x)), ease = x => (x = clamp(x), x * x * (3 - 2 * x)), lerp = (a, b, k) => a + (b - a) * k;
/** Snappy move with a small overshoot that settles. */
const snap = (t, t0, d = .22) => { const u = (t - t0) / d; return u <= 0 ? 0 : 1 - exp(-4.6 * u) * cos(u * 3.4); };
const L3 = (a, b, k) => a.map((v, i) => lerp(v, b[i], k));
const blink = (t, ...at) => at.some(a => t >= a && t < a + .1) ? 0 : 1;
/** Mouth flaps: talk(t, [[start, end], ...]) opens once per syllable. */
const talk = (t, syl) => { for (const [a, b] of syl) if (t >= a && t < b) return .35 + .65 * sin(PI * (t - a) / (b - a)); return 0; };

export const shots = [
  { // over the kid's shoulder
    from: 0, to: 1.35, camera(t) {
      const k = ease(t / 1.35);
      return { pos: L3([.45, 5.15, 12.4], [.5, 5.05, 11.5], k), look: L3([1.05, 3.55, -2], [1.05, 3.6, -2], k), fov: 49, focus: 13.8, lens: .035 };
    } },
  { // Dad, close
    from: 1.35, to: 2.8, camera(t) {
      const k = ease((t - 1.35) / 1.45), hit = snap(t, 2.02, .2);
      return { hide: ['Kid'], pos: L3([-1.0, 4.35, 3.1], [-1.15, 4.3, 2.4], k * .5 + hit * .5), look: [-1.9, 4.05, -4.2], fov: 39 - hit, roll: 2.2 * hit, focus: 6.8, lens: .03 };
    } },
  { // Mom is done, Dad still laughing behind her
    from: 2.8, to: 4, camera(t) {
      const k = ease((t - 2.8) / 1.2);
      return { hide: ['Kid', 'Chair'], pos: L3([3.75, 4.35, 5.3], [3.6, 4.35, 4.6], k), look: L3([1.0, 3.95, -1.7], [1.12, 3.95, -1.7], k), fov: 45, focus: 7, lens: .04 };
    } },
];
export const captions = [
  [0, .42, 'Dad,'], [.42, 1.35, "I'm hungry"], [1.35, 2.02, 'Hi Hungry,'], [2.02, 2.8, "I'm Dad!"],
  [2.8, 3.12, 'every'], [3.12, 3.46, 'single'], [3.46, 4, 'time'],
];

/** Joint angles are degrees [x, y, z]. Arms: -x swings forward and up; Left +z / Right -z lifts sideways. */
export function perform(t) {
  // --- Kid: steps into the line with a shrug, then waits
  const kt = talk(t, [[.06, .3], [.42, .58], [.58, .8], [.8, 1.0]]), shrug = snap(t, .4, .26) - snap(t, 1.02, .3), beat = snap(t, .04, .2) - snap(t, .34, .24);
  const kid = {
    y: .03 * sin(t * 5), torso: [3 * beat + 2 * shrug, -4 * shrug, 2.5 * sin(t * 2.4)], head: [-5 * beat + 7 * shrug + 3 * kt, 9 - 5 * shrug, -5 * shrug + 2.5 * beat],
    LeftArm: [-6 - 10 * shrug - 8 * beat, 0, 3 + 12 * shrug], RightArm: [-8 - 40 * shrug, 0, -4 - 30 * shrug],
    LeftLeg: [2, 0, 0], RightLeg: [-2, 0, 0], face: { open: kt, eyes: 1 },
  };
  // --- Dad: listens, lights up, delivers, cracks himself up
  const spark = snap(t, .98, .24), line = snap(t, 1.38, .24), me = snap(t, 2.0, .2), laugh = ease((t - 2.45) / .2);
  const ha = sin((t - 2.45) * 2 * PI * 4.2) * laugh, dt = talk(t, [[1.4, 1.62], [1.64, 1.82], [1.82, 2.0], [2.04, 2.2], [2.2, 2.52]]);
  const closeUp = t >= 1.35;
  const dad = {
    sit: -.2, y: .045 * max(0, ha), z: 0,
    torso: [-3 - 3 * spark + 9 * line - 15 * me - 3 * laugh + 2.6 * ha, 7 - 4 * me, 1.2 * sin(t * 2) + 3 * line - 5 * me],
    head: [2 + 4 * line - 7 * me - 2 * laugh + 3.5 * ha + 4 * dt, 15 - 3 * line - 5 * me, -3 * spark + 8 * line - 13 * me + 2 * ha],
    LeftArm: [-24 - 12 * line - 6 * me + 5 * ha, 0, 5 + 13 * line + 34 * me], RightArm: [-24 - 14 * line - 4 * me + 5 * ha, 0, -5 - 9 * line - 40 * me],
    LeftLeg: [-87 - 2 * ha, -5, 0], RightLeg: [-87 + 2 * ha, 5, 0],
    face: t < .98 ? { eyes: blink(t, .55), smile: .7, look: [.03, 0] }
      : !closeUp ? { eyes: 1.08, open: .55, width: .13, look: [.03, 0], brow: { y: .175, tilt: -.02 } }
        : t < 2.0 ? { eyes: 1, open: dt, smile: 1, width: .125, brow: { y: .17, tilt: -.03 }, look: [.02, 0] }
          : { eyes: 0, closed: 'arc', open: max(dt, .72 + .2 * ha), width: .14 },
  };
  // --- Mom: smiling along, then the slow turn to camera
  const nod = snap(t, .5, .3), turn = snap(t, 3.0, .26), sigh = snap(t, 3.46, .3);
  const mt = t >= 2.8;
  const mom = {
    sit: -.27, y: mt ? -.05 * sigh : .02 * sin(t * 4),
    torso: [mt ? -1 + 5 * sigh : 1.5 * sin(t * 3), mt ? 8 * turn : 6, 1.5 * sin(t * 2.2)],
    head: mt ? [2 + 2 * turn + 7 * sigh, -34 + 58 * turn, 5 - 9 * turn - 2 * sigh] : [-2 + 4 * nod, 6 + 14 * nod, 4 * nod],
    LeftArm: [-30 + 4 * sigh, 0, 7 - 2 * sigh], RightArm: [-30 + 4 * sigh, 0, -7 + 2 * sigh], LeftLeg: [-87, -3, 0], RightLeg: [-87, 3, 0],
    face: !mt ? { eyes: blink(t, .85), open: .62, width: .11 }
      : t < 3.04 ? { eyes: 1, smile: .05, width: .1, look: [-.03, 0] }
        : { eyes: blink(t, 3.05, 3.7), smile: -1, width: .1, brow: { y: .165, tilt: .05 } },
  };
  return { Kid: kid, Dad: dad, Mom: mom };
}

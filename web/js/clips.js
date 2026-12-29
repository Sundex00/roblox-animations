// The animation library. Add an entry here and it shows up in the viewer and the renderer.
//
// pose(t) returns, all optional:
//   joints { BoneName: [x, y, z] }  degrees. Arms: -x swings forward/up. Left arm +z lifts it sideways, right arm -z.
//   hips   [x, y, z]                offset from standing, in studs. Lower the hips and the knees bend by themselves.
//   feet   { Left|Right: { pos: [x, y, z], pitch, yaw } }  offset from standing; stays planted unless you move it.
//   blink, mouth                    0 to 1
// `speed` (studs per second) scrolls the floor for travelling clips.
import { kf } from './rig.js';

const TAU = Math.PI * 2, sin = Math.sin, cos = Math.cos;
const blinkAt = (t, ...at) => Math.max(0, ...at.map(a => 1 - Math.abs(t - a) / .09));

const WALK = { T: .96, stride: .72, duty: .6 };

export const clips = [
  {
    name: 'Idle', duration: 4, pose(t) {
      const a = t / 4 * TAU, breath = sin(a * 2);
      return {
        hips: [.05 * sin(a), -.07 + .02 * breath, 0],
        joints: {
          UpperTorso: [1.5 + 1.2 * breath, 2 * sin(a), 0], Head: [-1.5 - breath, 9 * sin(a), 2 * sin(a)],
          LeftUpperArm: [2 * breath, 0, 4 + 1.5 * breath], RightUpperArm: [2 * breath, 0, -4 - 1.5 * breath],
          LeftLowerArm: [-10 - 2 * breath], RightLowerArm: [-10 - 2 * breath],
        },
        blink: blinkAt(t, 1.1, 3.2),
      };
    },
  },
  {
    name: 'Walk', duration: WALK.T, speed: 2 * WALK.stride / (WALK.duty * WALK.T), pose(t) {
      const { T, stride, duty } = WALK, a = t / T * TAU;
      const foot = p => {
        p = (p + 1) % 1;
        if (p < duty) return { pos: [0, 0, stride * (1 - 2 * p / duty)] };   // planted, moving with the floor
        const u = (p - duty) / (1 - duty), e = u * u * (3 - 2 * u);
        return { pos: [0, .42 * sin(Math.PI * u) ** 1.2, stride * (2 * e - 1)], pitch: 26 * sin(TAU * u * .9) * (1 - u) - 10 * sin(Math.PI * u) * u };
      };
      const swing = cos(a);
      return {
        hips: [0, -.21 - .045 * cos(2 * a), 0],
        feet: { Left: foot(t / T), Right: foot(t / T + .5) },
        joints: {
          UpperTorso: [4, -9 * swing, 1.5 * sin(a)], Head: [-3, 7 * swing, 0],
          LeftUpperArm: [34 * swing, 0, 4], RightUpperArm: [-34 * swing, 0, -4],
          LeftLowerArm: [-24 + 12 * swing], RightLowerArm: [-24 - 12 * swing],
        },
        blink: blinkAt(t, .5),
      };
    },
  },
  {
    name: 'Wave', duration: 3, pose(t) {
      const up = kf(t, [[0, 0], [.2, -.08], [.65, 1], [2.3, 1], [2.85, 0]]);
      const on = kf(t, [[.5, 0], [.75, 1], [2.1, 1], [2.4, 0]]), w = on * sin((t - .55) * TAU * 1.9);
      const breath = sin(t / 3 * TAU * 2);
      return {
        hips: [.12 * up, -.07 + .015 * breath, 0],
        joints: {
          UpperTorso: [1, 6 * up, -5 * up], Head: [-2 * up, -4 * up, 9 * up + 2 * w],
          RightUpperArm: [-12 * up, 0, -4 - 114 * up - 5 * w], RightLowerArm: [-10 * (1 - up), 0, -6 * up - 24 * w],
          RightHand: [0, 0, -12 * w],
          LeftUpperArm: [2 * breath, 0, 4 + 5 * up], LeftLowerArm: [-10 - 8 * up],
        },
        mouth: kf(t, [[.4, 0], [.7, 1], [2.1, 1], [2.5, 0]]), blink: blinkAt(t, .3, 2.55),
      };
    },
  },
  {
    name: 'Jump', duration: 1.9, pose(t) {
      const T0 = .5, T1 = 1.14, u = Math.min(1, Math.max(0, (t - T0) / (T1 - T0)));
      const air = 1.75 * 4 * u * (1 - u), tuck = sin(Math.PI * u) ** 2;
      const crouch = kf(t, [[0, -.05], [.34, -.68], [T0, -.02], [T1, -.06], [1.29, -.6], [1.7, -.05]]);
      const reach = kf(t, [[0, 0], [.34, -.4], [.6, 1], [1.05, .75], [1.3, -.1], [1.7, 0]]);
      const foot = { pos: [0, air + .45 * tuck, -.12 * tuck], pitch: 28 * sin(Math.PI * u) };
      const lean = kf(t, [[0, 1], [.34, 24], [.6, -5], [1.1, 4], [1.29, 20], [1.7, 1]]);
      return {
        hips: [0, crouch + air, lean * -.006],
        feet: { Left: foot, Right: foot },
        joints: {
          UpperTorso: [lean], Head: [-lean * .7],
          LeftUpperArm: [-150 * reach, 0, 5 + 14 * Math.max(0, reach)], RightUpperArm: [-150 * reach, 0, -5 - 14 * Math.max(0, reach)],
          LeftLowerArm: [-14 - 14 * tuck], RightLowerArm: [-14 - 14 * tuck],
        },
        mouth: kf(t, [[.4, 0], [.6, 1], [1.1, 1], [1.35, 0]]), blink: blinkAt(t, .3, 1.3),
      };
    },
  },
];

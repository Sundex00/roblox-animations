// Character sheet: one still per whole second. 0 line-up, 1-6 full body, 7+ close-ups.
export const DURATION = 9, MODEL = 'cast', LAMP = null, CAST = ['Holt', 'Bram', 'Remy', 'Ivy', 'Pia', 'Agent'];
const X = n => (CAST.indexOf(n) - 2.5) * 4.1, only = (...n) => CAST.filter(c => !n.includes(c));
const body = n => ({ hide: only(n), pos: [X(n) + 1.6, 4.1, 13.5], look: [X(n), 2.75, 0], fov: 32, focus: 13.4, lens: .02 });
const close = n => ({ hide: only(n), pos: [X(n) + .7, 4.75, 5.2], look: [X(n), 4.35, 0], fov: 36, focus: 4.7, lens: .02 });
const cams = [{ pos: [0, 4.4, 27], look: [0, 2.85, 0], fov: 23, focus: 27, lens: .02 }, ...['Remy', 'Ivy', 'Bram', 'Holt', 'Pia', 'Agent'].map(body), close('Ivy'), close('Remy')];
export const shots = cams.map((c, i) => ({ from: i, to: i + 1, camera: () => c }));
export const captions = [];
const still = { torso: [0, 0, 0], head: [0, 0, 0], LeftArm: [0, 0, 3], RightArm: [0, 0, -3], LeftLeg: [0, 0, 0], RightLeg: [0, 0, 0] };
export function perform(t) {
  const end = t >= 8;
  return {
    Remy: { ...still, torso: [0, 6, 0], head: end ? [0, 4, 0] : [-6, 4, 5], LeftArm: [4, 0, 8], RightArm: end ? [0, 0, -4] : [-160, 0, -14], LeftLeg: [-6, 0, 0], RightLeg: [6, 0, 0],
      face: end ? { smile: .9, width: .16, charm: '#ff4f9a' } : { smile: .7, open: .4, width: .12, brow: { y: .17, tilt: -.05 } } },
    Ivy: { ...still, torso: [0, 10, 0], head: [2, 6, -6], LeftArm: [14, 0, 5], RightArm: [14, 0, -5], face: { eyes: .92, smile: .75, width: .12, lashes: true, blush: '#ff7a9a', look: [.02, 0], brow: { y: .16, tilt: .0 } } },
    Bram: { ...still, torso: [0, -4, 0], head: [-4, 6, 0], LeftArm: [-10, 0, 14], RightArm: [-82, 0, 12], LeftLeg: [-5, 0, 3], RightLeg: [5, 0, -3], face: { smile: .8, width: .15, brow: { y: .15, tilt: .07 } } },
    Holt: { ...still, torso: [0, 8, 0], head: [6, -4, 0], LeftArm: [-48, 0, -8], RightArm: [0, 0, -4], face: { eyes: .8, smile: -.4, width: .07 } },
    Pia: { ...still, head: [0, -8, 8], LeftArm: [-140, 0, 26], RightArm: [-6, 0, -8], face: { open: .6, width: .13, freckles: '#a05c34', lashes: true, brow: { y: .17, tilt: -.03 } } },
    Agent: { ...still, torso: [0, -10, 0], head: [2, -4, 0], LeftArm: [-14, 0, 8], RightArm: [-14, 0, -8], LeftLeg: [0, 0, 4], RightLeg: [0, 0, -4], face: { none: true } },
  };
}

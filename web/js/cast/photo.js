// The hero's school ID photo. Rendered once, then turned grey and printed on the file: npm run school:photo
export const DURATION = 1, MODEL = 'school', LAMP = null, CAST = ['Holt', 'Bram', 'Remy', 'Ivy', 'Pia', 'Agent'], captions = [], shots = [], cuts = [0];
export const frame = () => ({
  set: 'None', light: { bg: '#c9ccd0', sun: '#fff6ea', sunI: 2.3, from: [5, 10, 12], soft: 4, sky: '#ffffff', skyI: 1.5, hemi: ['#ffffff', '#b8b8bc', .9], vig: 0 },
  cam: { pos: [-.3, 4.6, 13], look: [-.42, 4.3, 0], fov: 18, focus: 12.4, lens: .001 },
  cast: { Remy: { at: [0, 0, 0], ry: 5, Torso: [0, 0, 0], Head: [0, 4, -6], LeftArm: [0, 0, 3], RightArm: [-106, 14, 0], LeftLeg: [0, 0, 0], RightLeg: [0, 0, 0], face: { eyes: 1, wink: 1, closed: 'arc', smile: 1, width: .15, brow: { y: .17, tilt: -.03 } } } },
  props: { Peace: { in: 'Remy_RightArm', at: [0, -1.0, .5], rx: 100, rz: 6 } },
});

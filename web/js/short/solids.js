// Simplified shapes of the school sets for scripts/check-film.mjs: [name, centre, half size]. Keep in step with blender/build_school.py.
const box = (n, x0, x1, y0, y1, z0, z1) => [n, [(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2], [(x1 - x0) / 2, (y1 - y0) / 2, (z1 - z0) / 2]];
const grid = (xs, zs, f) => xs.flatMap(x => zs.flatMap(z => f(x, z)));
export const SOLIDS = {
  Yard: [box('school', -20, 20, 0, 14, -20, -14), box('porch', -4.5, 4.5, 6.05, 6.65, -14.5, -11.5), ...[-3.7, 3.7].map(x => box('column', x - .4, x + .4, 0, 6, -12.4, -11.6)), box('bench back', -6.7, -3.1, 2, 3, -3.7, -3.5), box('bench', -6.7, -3.1, 1.35, 1.55, -3.65, -2.35)],
  Exam: [box('wall', -6.5, 6.5, 0, 9.5, -6.5, -5.8), box('desk top', -2.6, 2.6, 2.33, 2.57, -1.1, 1.1), box('desk front', -2.4, 2.4, .1, 2.4, .65, .85), box('chair back', -1.25, 1.25, 1, 5.4, -2.95, -2.55)],
  Hall: [box('lockers', 3.82, 4.6, 0, 6, -20, 12), box('lockers', -4.6, -3.82, 0, 6, -20, 12)],
  Class: [...grid([-4.2, 0, 4.2], [-3.6, .2, 4], (x, z) => [box('desk', x - 1.3, x + 1.3, 2.68, 2.84, z - .75, z + .75), box('chair', x - .85, x + .85, 1.42, 1.58, z - 2.25, z - .75), box('chair back', x - .85, x + .85, 2.15, 3.25, z - 2.32, z - 2.18)]), box('wall', -8, -7.4, 0, 9.5, -7, 26), box('wall', 7.4, 8, 0, 9.5, -7, 26)],
  Cafe: [box('table', -2.7, 2.7, 2.65, 2.85, -1, 1), box('bench', -2.6, 2.6, 1.3, 1.5, -2.2, -1.27), box('bench', -2.6, 2.6, 1.3, 1.5, 1.27, 2.2), box('counter', -4.5, 4.5, 0, 3, -7.4, -5.8)],
  Roof: [box('hut wall', -6, -5.6, 0, 8, -7, -4.95), box('hut wall', -6, -5.6, 0, 8, -.05, 2), box('door lintel', -6, -5.6, 6.1, 8, -4.95, -.05), box('hut side', -11.6, -6, 0, 8, -7, -5.05), box('hut side', -11.6, -6, 0, 8, .05, 2), box('fence', -13, 13, 0, 5.1, -8.95, -8.25)],
};

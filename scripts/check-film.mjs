// Finds body parts that pass through each other, through furniture and walls, or through the floor.
// npm run check:film -- --film cast/sheet [--fps 10] [--tolerance .14] [--from 0 --to 20]
import { createRequire } from 'node:module'; import { parseArgs } from 'node:util'; import { serve } from './serve.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');
const { values: o } = parseArgs({ options: { film: { type: 'string' }, fps: { type: 'string', default: '10' }, tolerance: { type: 'string', default: '.14' }, from: { type: 'string', default: '0' }, to: { type: 'string' } } });
const server = await serve(), browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
try {
  const p = await browser.newPage(); p.on('pageerror', e => { console.error('page error:', e.message); process.exit(1); });
  await p.goto(`http://127.0.0.1:${server.address().port}/short.html?w=54&h=96&film=${o.film}`); await p.waitForFunction('window.duration', null, { timeout: 90000 });
  const rows = await p.evaluate(async ({ fps, tol, from, to, path }) => {
    const { SOLIDS } = await import('./js/short/solids.js'), { cuts } = await import(path), T = await import('three');
    // box centre and half size of each part, in its joint's own space
    const PARTS = { Torso: [[0, 1, 0], [1, 1, .5]], Head: [[0, .6, 0], [.55, .6, .55]], LeftArm: [[0, -.5, 0], [.5, 1, .5]], RightArm: [[0, -.5, 0], [.5, 1, .5]], LeftLeg: [[0, -1, 0], [.5, 1, .5]], RightLeg: [[0, -1, 0], [.5, 1, .5]] };
    const box = (c, h, m) => { const e = m.elements, ax = [0, 1, 2].map(i => new T.Vector3(e[i * 4], e[i * 4 + 1], e[i * 4 + 2])), s = ax.map(a => a.length()); ax.forEach((a, i) => a.divideScalar(s[i])); return { c: new T.Vector3(...c).applyMatrix4(m), ax, h: h.map((v, i) => v * s[i]) }; };
    const ID = new T.Matrix4(), depth = (A, B) => {                         // separating axes; returns overlap depth, 0 when apart
      const d = B.c.clone().sub(A.c), axes = [...A.ax, ...B.ax]; for (const a of A.ax) for (const b of B.ax) { const x = a.clone().cross(b); if (x.lengthSq() > 1e-4) axes.push(x.normalize()); }
      let best = 9; for (const x of axes) { const r = q => q.ax.reduce((s, a, i) => s + Math.abs(a.dot(x)) * q.h[i], 0), g = r(A) + r(B) - Math.abs(d.dot(x)); if (g <= 0) return 0; best = Math.min(best, g); } return best; };
    const hits = new Map(), v = new T.Vector3();
    for (let i = Math.round(from * fps); i < Math.round((to ?? duration) * fps); i++) {
      const t = i / fps + .001, f = film.poseOnly(t), shot = cuts.findLastIndex(c => c <= t), parts = [];
      for (const n of Object.keys(f.cast)) for (const [j, [c, h]] of Object.entries(PARTS)) { const b = box(c, h, film.nodes[`${n}_${j}`].matrixWorld); v.copy(b.c).project(film.camera); b.seen = v.z < 1 && Math.abs(v.x) < 1.1 && Math.abs(v.y) < 1.1; b.who = n; b.j = j; parts.push(b); }
      const note = (k, d) => { const key = shot + '|' + k, h = hits.get(key) ?? { shot, cut: cuts[shot], k, d: 0, n: 0, at: t }; h.n++; if (d > h.d) { h.d = d; h.at = t; } hits.set(key, h); };
      for (let a = 0; a < parts.length; a++) {
        const A = parts[a]; if (!A.seen) continue;
        for (let b = 0; b < parts.length; b++) { const B = parts[b]; if (A.who === B.who || (B.seen && b < a) || A.c.distanceTo(B.c) > 3) continue; const d = depth(A, B); if (d > tol) note(`${A.who}.${A.j} x ${B.who}.${B.j}`, d); }
        for (const [n, c, h] of SOLIDS[f.set] ?? []) { const d = depth(A, box(c, h, ID)); if (d > tol) note(`${A.who}.${A.j} x ${n}`, d); }
        const low = A.c.y - A.ax.reduce((s, x, i) => s + Math.abs(x.y) * A.h[i], 0); if (low < -tol) note(`${A.who}.${A.j} x floor`, -low);
      }
      // someone standing with both feet clear of the ground
      for (const n of Object.keys(f.cast)) { const L = parts.filter(q => q.who === n && /Leg/.test(q.j)); if (!L.some(q => q.seen)) continue; const low = Math.min(...L.map(q => q.c.y - q.ax.reduce((s, x, i) => s + Math.abs(x.y) * q.h[i], 0))); const seated = L.some(q => Math.abs(q.ax[1].y) < .3); if (low > .3 && !seated) note(`${n} off the ground`, low); }
    }
    return [...hits.values()].sort((a, b) => a.shot - b.shot || b.d - a.d);
  }, { fps: +o.fps, tol: +o.tolerance, from: +o.from, to: o.to && +o.to, path: o.film.startsWith('private/') ? `./${o.film}.js` : `./js/${o.film}.js` });
  let s = -1; for (const r of rows) { if (r.shot !== s) console.log(`#${s = r.shot} from ${r.cut}s`); console.log(`   ${r.k}  depth ${r.d.toFixed(2)} at ${r.at.toFixed(1)}s, ${r.n} frames`); }
  console.log(rows.length ? `${rows.length} overlaps` : 'no overlaps');
} finally { await browser.close(); server.close(); }

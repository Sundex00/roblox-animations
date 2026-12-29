// Checks every clip: seamless loop, soles never under the floor, planted feet don't slide. Also exercises the viewer.
import { createRequire } from 'node:module'; import path from 'node:path'; import { serve } from './serve.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');
const server = await serve(), base = `http://127.0.0.1:${server.address().port}`;
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
let bad = 0; const fail = m => { bad++; console.log('FAIL', m); };
const viewer = async (name, width, height) => {
  const p = await browser.newPage({ viewport: { width, height } });
  p.on('pageerror', e => fail(`${name}: ${e.message}`));
  await p.goto(base + '/#wave'); await p.waitForSelector('#clip-wave[aria-pressed=true]', { timeout: 30000 });
  await p.click('#clip-jump'); await p.click('#play');
  await p.locator('#seek').fill('0.42'); await p.waitForTimeout(400);
  if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth)) fail(name + ': sideways scroll');
  if (!(await p.textContent('#time')).startsWith('0.8')) fail(name + ': timeline did not seek');
  await p.screenshot({ path: path.resolve(import.meta.dirname, `../out/viewer-${name}.png`) });
};
const motion = async () => {
  const p = await browser.newPage(); await p.goto(base + '/render.html'); await p.waitForFunction('window.clips');
  const res = await p.evaluate(() => stage.clips.map(c => {
    const { THREE, model } = stage, v = new THREE.Vector3(), bones = {}; model.traverse(o => { if (o.isBone) bones[o.name] = o; });
    const soles = () => ['Left', 'Right'].map(s => { let min = 9; const f = bones[s + 'Foot'];
      for (const x of [-.49, .49]) for (const z of [-.51, .65]) min = Math.min(min, f.localToWorld(v.set(x, -.32, z)).y);
      return { min, z: f.getWorldPosition(v).z }; });
    const snap = t => { stage.play(c.name, 0); stage.seek(t); model.updateMatrixWorld(true);
      return Object.values(bones).flatMap(b => b.localToWorld(v.set(.5, .5, .5)).toArray()); };
    const a = snap(0), b = snap(c.duration - 1e-5), seam = Math.max(...a.map((x, i) => Math.abs(x - b[i])));
    let low = 9, slide = 0, prev, dt = 1 / 60;
    for (let t = 0; t < c.duration; t += dt) { snap(t); const s = soles();
      s.forEach((f, i) => { low = Math.min(low, f.min);
        if (prev && Math.abs(f.min) < .002 && Math.abs(prev[i].min) < .002) slide = Math.max(slide, Math.abs(f.z - prev[i].z + (c.speed ?? 0) * dt)); });
      prev = s; }
    return { clip: c.name, seam, low, slide };
  }));
  for (const r of res) { console.log(`${r.clip}: seam ${r.seam.toFixed(4)}, lowest sole ${r.low.toFixed(4)}, max foot slide/frame ${r.slide.toFixed(4)} studs`);
    if (r.seam > .02) fail(r.clip + ' loop seam'); if (r.low < -.02) fail(r.clip + ' foot under floor'); if (r.slide > .015) fail(r.clip + ' foot slide'); }
};
try { await Promise.all([viewer('desktop', 1280, 800), viewer('phone', 390, 844), motion()]); } finally { await browser.close(); server.close(); }
console.log(bad ? `${bad} problem(s)` : 'All checks passed'); process.exitCode = bad ? 1 : 0;

// Renders clips to MP4.  npm run render -- Walk Wave [--size 1280x720] [--fps 30] [--angle 28] [--seconds 4]
// --sheet writes one contact-sheet JPG per clip instead, for a quick look at the poses.
import { createRequire } from 'node:module'; import { mkdtemp, writeFile, rm, mkdir } from 'node:fs/promises';
import { execFile } from 'node:child_process'; import { promisify, parseArgs } from 'node:util'; import os from 'node:os'; import path from 'node:path';
import { serve } from './serve.mjs';
const { chromium } = createRequire(import.meta.url)('playwright'), run = promisify(execFile);
const { values: o, positionals } = parseArgs({ allowPositionals: true, options: {
  size: { type: 'string', default: '1280x720' }, fps: { type: 'string', default: '30' }, angle: { type: 'string', default: '28' },
  seconds: { type: 'string', default: '4' }, sheet: { type: 'boolean', default: false }, workers: { type: 'string', default: '3' } } });
const [W, H] = o.sheet ? [400, 400] : o.size.split('x').map(Number), fps = +o.fps, OUT = path.resolve(import.meta.dirname, '../out');
await mkdir(OUT, { recursive: true });
const server = await serve(), url = `http://127.0.0.1:${server.address().port}/render.html`;
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const tmp = await mkdtemp(path.join(os.tmpdir(), 'frames-'));
try {
  const pages = await Promise.all(Array.from({ length: +o.workers }, async () => {
    const p = await browser.newPage({ viewport: { width: W, height: H } });
    p.on('pageerror', e => console.error('page error:', e.message));
    await p.goto(url); await p.waitForFunction('window.clips', null, { timeout: 60000 }); return p;
  }));
  const all = await pages[0].evaluate('clips');
  const want = positionals.length ? positionals.map(n => all.find(c => c.name.toLowerCase() === n.toLowerCase()) ?? (() => { throw Error(`No clip "${n}". Have: ${all.map(c => c.name).join(', ')}`); })()) : all;
  for (const c of want) {
    const start = Date.now(), len = Math.ceil(+o.seconds / c.duration - .01) * c.duration;    // whole loops only
    const total = o.sheet ? 12 : Math.round(len * fps), at = i => o.sheet ? i / 12 * c.duration : i / fps;
    let next = 0;
    await Promise.all(pages.map(async p => {
      await p.evaluate(([n, w, h, a]) => setup(n, w, h, a), [c.name, W, H, +o.angle]);
      for (let i; (i = next++) < total;) {
        const d = await p.evaluate(t => shot(t), at(i));
        await writeFile(path.join(tmp, `${c.name}-${String(i).padStart(4, '0')}.jpg`), Buffer.from(d.split(',')[1], 'base64'));
      }
    }));
    const src = path.join(tmp, `${c.name}-%04d.jpg`), out = path.join(OUT, c.name.toLowerCase() + (o.sheet ? '-sheet.jpg' : '.mp4'));
    await run('ffmpeg', ['-y', '-v', 'error', '-framerate', `${fps}`, '-i', src, ...(o.sheet ? ['-vf', 'tile=6x2', '-frames:v', '1'] : ['-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart']), out]);
    console.log(`${out}  ${total} frames in ${((Date.now() - start) / 1000).toFixed(1)}s`);
  }
} finally { await browser.close(); server.close(); await rm(tmp, { recursive: true }); }

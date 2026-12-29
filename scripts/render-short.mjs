// Renders the short.  npm run short -- [--size 1080x1920] [--fps 30] [--samples 24] [--from 0 --to 4]
// npm run short -- --stills 0.8,2.3,3.6   writes still frames instead.
import { createRequire } from 'node:module'; import { mkdir, writeFile, rename, access } from 'node:fs/promises';
import { execFile } from 'node:child_process'; import { promisify, parseArgs } from 'node:util'; import path from 'node:path'; import { serve } from './serve.mjs';
const { chromium } = createRequire(import.meta.url)('playwright'), run = promisify(execFile);
const { values: o } = parseArgs({ options: { size: { type: 'string', default: '1080x1920' }, fps: { type: 'string', default: '30' }, samples: { type: 'string', default: '24' },
  stills: { type: 'string' }, cam: { type: 'string' }, workers: { type: 'string', default: '4' }, out: { type: 'string', default: 'short' }, film: { type: 'string', default: 'short/film' }, resume: { type: 'boolean', default: false } } });
const [W, H] = o.size.split('x').map(Number), OUT = path.resolve(import.meta.dirname, '../out'), dir = path.join(OUT, o.out + '-frames'); await mkdir(dir, { recursive: true });
// One browser per worker: pages of the same browser share a single drawing process and leave most of the processor idle.
const server = await serve(), browsers = [], launch = async () => { const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); browsers.push(b); return b; };
try {
  const open = async () => {
    const p = await (await launch()).newPage({ viewport: { width: W, height: H } }); p.on('pageerror', e => console.error('page error:', e.message)); p.on('console', m => m.type() === 'error' && console.error(m.text()));
    await p.goto(`http://127.0.0.1:${server.address().port}/short.html?w=${W}&h=${H}&film=${o.film}`); await p.waitForFunction('window.duration', null, { timeout: 90000 }); return p;
  };
  const first = await open(), fps = +o.fps, times = o.stills ? o.stills.split(',').map(Number) : Array.from({ length: Math.round(await first.evaluate('duration') * fps) }, (_, i) => i / fps);
  const pages = [first, ...await Promise.all(Array.from({ length: Math.min(+o.workers, times.length) - 1 }, open))], start = Date.now(); let next = 0;
  await Promise.all(pages.map(async p => {
    for (let i; (i = next++) < times.length;) {
      const f = o.stills ? path.join(OUT, `${o.out}-${times[i]}.jpg`) : path.join(dir, String(i).padStart(4, '0') + '.jpg');
      if (o.resume && await access(f).then(() => 1, () => 0)) continue;
      const d = await p.evaluate(([t, n, c]) => shot(t, n, c), [times[i] + 1e-4, +o.samples, o.cam && JSON.parse(o.cam)]); await writeFile(f + '.part', Buffer.from(d.split(',')[1], 'base64')); await rename(f + '.part', f);
      if (!o.stills && i % 20 === 0) console.log(`frame ${i}/${times.length} at ${((Date.now() - start) / 1000).toFixed(0)}s`);
    }
  }));
  if (!o.stills) await run('ffmpeg', ['-y', '-v', 'error', '-framerate', o.fps, '-i', path.join(dir, '%04d.jpg'), '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path.join(OUT, o.out + '.mp4')]);
  console.log(`done in ${((Date.now() - start) / 1000).toFixed(1)}s`);
} finally { await Promise.all(browsers.map(b => b.close())); server.close(); }

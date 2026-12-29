// Adds captions and sound to a finished render.
// npm run captions -- --video ../out/x.mp4 --audio ../out/x.wav --words ../out/x.words.json --out ../out/x-final.mp4 [--size 1080x1920] [--fps 30] [--still 3.2]
import { bundle } from '@remotion/bundler'; import { renderMedia, renderStill, selectComposition } from '@remotion/renderer';
import { parseArgs } from 'node:util'; import { readFile, cp, mkdtemp, rm } from 'node:fs/promises'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
const { values: o } = parseArgs({ options: { video: { type: 'string' }, audio: { type: 'string' }, words: { type: 'string' }, out: { type: 'string' }, size: { type: 'string', default: '1080x1920' }, fps: { type: 'string', default: '30' }, seconds: { type: 'string' }, still: { type: 'string' } } });
const here = import.meta.dirname, pub = await mkdtemp(path.join(here, '.public-')), [width, height] = o.size.split('x').map(Number);
try {
  await cp(path.join(here, 'public'), pub, { recursive: true }); if (o.video) await cp(o.video, path.join(pub, 'video.mp4')); if (o.audio) await cp(o.audio, path.join(pub, 'audio' + path.extname(o.audio)));
  const seconds = +(o.seconds ?? execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', o.video]).toString());
  const inputProps = { video: o.video && 'video.mp4', audio: o.audio && 'audio' + path.extname(o.audio), words: JSON.parse(await readFile(o.words, 'utf8')), width, height, fps: +o.fps, seconds };
  const serveUrl = await bundle({ entryPoint: path.join(here, 'src/index.jsx'), publicDir: pub }), browserExecutable = process.env.CHROME ?? '/opt/pw-browsers/chromium_headless_shell', common = { serveUrl, inputProps, browserExecutable, chromeMode: 'headless-shell' };
  const composition = await selectComposition({ ...common, id: 'Short' });
  if (o.still) for (const t of o.still.split(',')) await renderStill({ ...common, composition, frame: Math.round(t * o.fps), output: o.out.replace(/\.\w+$/, `-${t}.png`) });
  else await renderMedia({ ...common, composition, codec: 'h264', crf: 17, audioBitrate: '192k', outputLocation: o.out, concurrency: 4 });
  console.log('captions done');
} finally { await rm(pub, { recursive: true, force: true }); }

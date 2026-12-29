// Local server for web/. Swaps the Three.js CDN links for the copy in node_modules.
import http from 'node:http'; import { readFile } from 'node:fs/promises'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.glb': 'model/gltf-binary', '.woff2': 'font/woff2', '.jpg': 'image/jpeg' };
export const serve = (port = 0) => new Promise(done => {
  const s = http.createServer(async (q, r) => {
    let p = decodeURIComponent(new URL(q.url, 'http://x').pathname);
    if (p === '/') p = '/index.html';
    const base = p.startsWith('/node_modules/three/') ? ROOT : path.join(ROOT, 'web'), file = path.join(base, p);
    try {
      if (!file.startsWith(base + path.sep)) throw 0;
      let body = await readFile(file);
      if (file.endsWith('.html')) body = body.toString().replaceAll(/https:\/\/cdn\.jsdelivr\.net\/npm\/three@[\d.]+\//g, '/node_modules/three/');
      r.writeHead(200, { 'content-type': TYPES[path.extname(file)] ?? 'application/octet-stream', 'cache-control': 'no-store' }).end(body);
    } catch { r.writeHead(404).end(); }
  }).listen(port, '127.0.0.1', () => done(s));
});
if (process.argv[1] === fileURLToPath(import.meta.url)) { const s = await serve(+process.env.PORT || 5173); console.log(`http://localhost:${s.address().port}`); }

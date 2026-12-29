// Draws the flat, thick-line faces. Units are studs on the head; x = 0 is the nose line.
import * as THREE from 'three';
const S = 1000, W = 1366, H = 1000, INK = '#060505';
const X = x => W / 2 + x * S, Y = y => (1.06 - y) * S;

/** f: { open 0-1, smile -1..1, width, eyes 0-1, closed 'arc'|'flat', brow null|{ y, tilt }, look [x, y] } */
function draw(g, f) {
  g.clearRect(0, 0, W, H);
  g.strokeStyle = g.fillStyle = INK; g.lineCap = g.lineJoin = 'round';
  const [lx, ly] = f.look ?? [0, 0], eyes = f.eyes ?? 1;
  for (const s of [-1, 1]) {
    const ex = X(s * .2 + lx), ey = Y(.685 + ly);
    if (eyes > .3) { g.beginPath(); g.ellipse(ex, ey, .062 * S, .098 * S * eyes, 0, 0, 7); g.fill(); }
    else {
      g.lineWidth = .04 * S; g.beginPath(); g.moveTo(ex - .1 * S, ey - .012 * S);
      const dip = f.closed === 'arc' ? .075 : .012; g.quadraticCurveTo(ex, ey + dip * S, ex + .1 * S, ey - .012 * S); g.stroke();
    }
    if (f.brow) {
      const { y, tilt } = f.brow; g.lineWidth = .042 * S; g.beginPath();        // tilt > 0: inner ends down (annoyed)
      g.moveTo(ex - s * .1 * S, Y(.685 + ly + y - tilt * .5)); g.lineTo(ex + s * .085 * S, Y(.685 + ly + y + tilt * .5)); g.stroke();
    }
  }
  const mx = X(lx * 1.1), w = (f.width ?? .13) * S, open = f.open ?? 0, my = Y(.44 + ly * .5);
  g.lineWidth = .044 * S; g.beginPath();
  if (open < .12) {
    const c = (f.smile ?? .5) * .1 * S; g.moveTo(mx - w, my - c * .5); g.quadraticCurveTo(mx, my + c * 1.5, mx + w, my - c * .5); g.stroke();
  } else {
    const h = open * .29 * S, top = my - .035 * S;
    g.moveTo(mx - w, top); g.quadraticCurveTo(mx, top + .012 * S, mx + w, top);
    g.bezierCurveTo(mx + w * 1.02, top + h * .75, mx + w * .55, top + h, mx, top + h); g.bezierCurveTo(mx - w * .55, top + h, mx - w * 1.02, top + h * .75, mx - w, top);
    g.closePath(); g.fillStyle = '#f5140c'; g.fill(); g.stroke();
  }
}
export function makeFace(mesh) {
  const c = document.createElement('canvas'); c.width = W; c.height = H;
  const map = new THREE.CanvasTexture(c); map.colorSpace = THREE.SRGBColorSpace; map.flipY = false; map.anisotropy = 8;
  mesh.material = new THREE.MeshStandardMaterial({ map, transparent: true, roughness: .6, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 });
  let last = '';
  return f => { const k = JSON.stringify(f); if (k !== last) { last = k; draw(c.getContext('2d'), f); map.needsUpdate = true; } };
}

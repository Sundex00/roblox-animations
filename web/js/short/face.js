// Draws the flat, thick-line faces. Units are studs on the head; x = 0 is the nose line.
import * as THREE from 'three';
const S = 1000, W = 1366, H = 1000, INK = '#060505';
const X = x => W / 2 + x * S, Y = y => (1.06 - y) * S;

function heart(g, x, y, r, color) {
  g.save(); g.fillStyle = color; g.beginPath(); g.moveTo(x, y + r); g.bezierCurveTo(x - r * 1.7, y - r * .1, x - r * .8, y - r * 1.4, x, y - r * .45); g.bezierCurveTo(x + r * .8, y - r * 1.4, x + r * 1.7, y - r * .1, x, y + r); g.fill(); g.restore();
}
/** f: { open 0-1, smile -1..1, width, eyes 0-1, closed 'arc'|'flat', brow null|{ y, tilt }, look [x, y],
 *  frown (open mouth turns down), lashes, blush '#rgb', freckles, charm '#rgb' (heart in each eye), wink -1|1 (closes one eye), tears (seconds: runs drops down the cheeks), none (blank) } */
function draw(g, f) {
  g.clearRect(0, 0, W, H); if (f.none) return;
  g.strokeStyle = g.fillStyle = INK; g.lineCap = g.lineJoin = 'round';
  const [lx, ly] = f.look ?? [0, 0], eyes = f.eyes ?? 1;
  for (const s of [-1, 1]) {
    if (f.blush) { g.save(); g.globalAlpha = .5; g.filter = `blur(${.02 * S}px)`; g.fillStyle = f.blush; g.beginPath(); g.ellipse(X(s * .36), Y(.5), .085 * S, .045 * S, 0, 0, 7); g.fill(); g.restore(); }
    if (f.freckles) { g.save(); g.fillStyle = f.freckles; for (const [a, b] of [[.27, .53], [.33, .505], [.38, .54]]) { g.beginPath(); g.arc(X(s * a), Y(b), .013 * S, 0, 7); g.fill(); } g.restore(); }
    const ex = X(s * .2 + lx), ey = Y(.685 + ly);
    if (eyes > .3 && f.wink !== s) { g.beginPath(); g.ellipse(ex, ey, .062 * S, .098 * S * eyes, 0, 0, 7); g.fill();
      if (f.lashes) { g.lineWidth = .026 * S; g.beginPath(); for (const [a, b] of [[.03, .085], [.05, .055]]) { g.moveTo(ex + s * a * S, ey - b * S * eyes); g.lineTo(ex + s * (a + .06) * S, ey - (b + .035) * S * eyes); } g.stroke(); }
      if (f.charm) heart(g, ex, ey + .005 * S, .05 * S, f.charm);
      else if (f.shine) { g.fillStyle = '#fff'; g.beginPath(); g.ellipse(ex - .018 * S, ey - .045 * S * eyes, .016 * S, .022 * S * eyes, 0, 0, 7); g.fill(); g.fillStyle = INK; }
    }
    else {
      g.lineWidth = .04 * S; g.beginPath(); g.moveTo(ex - .1 * S, ey - .012 * S);
      const dip = f.closed === 'arc' ? (f.wink ? -.085 : .075) : .012; g.quadraticCurveTo(ex, ey + dip * S, ex + .1 * S, ey - .012 * S); g.stroke();
    }
    if (f.brow) {
      const { y, tilt } = f.brow; g.lineWidth = .042 * S; g.beginPath();        // tilt > 0: inner ends down (annoyed)
      g.moveTo(ex - s * .1 * S, Y(.685 + ly + y - tilt * .5)); g.lineTo(ex + s * .085 * S, Y(.685 + ly + y + tilt * .5)); g.stroke();
    }
  }
  if (f.tears != null) for (const s of [-1, 1]) for (const [d, x0] of [[0, .27], [.45, .17]]) {              // drops well up under the eye and run down the cheek
    const k = ((f.tears * .9 + d + (s > 0 ? .2 : 0)) % 1), y = .6 - .42 * k * k, r = .034 * Math.min(1, k * 5), cx = X(s * (x0 + .02 * k) + lx), cy = Y(y);
    g.save(); g.fillStyle = '#8fd4ff'; g.strokeStyle = '#3f8fd0'; g.lineWidth = .009 * S; g.beginPath(); g.moveTo(cx, cy - 2.1 * r * S); g.bezierCurveTo(cx + 1.3 * r * S, cy - .2 * r * S, cx + r * S, cy + r * S, cx, cy + r * S); g.bezierCurveTo(cx - r * S, cy + r * S, cx - 1.3 * r * S, cy - .2 * r * S, cx, cy - 2.1 * r * S); g.fill(); g.stroke(); g.fillStyle = '#fff'; g.beginPath(); g.arc(cx - .3 * r * S, cy + .1 * r * S, .25 * r * S, 0, 7); g.fill(); g.restore();
  }
  const mx = X(lx * 1.1), w = (f.width ?? .13) * S, open = f.open ?? 0, my = Y(.44 + ly * .5);
  g.lineWidth = .044 * S; g.beginPath();
  if (open < .12) {
    const c = (f.smile ?? .5) * .1 * S; g.moveTo(mx - w, my - c * .5); g.quadraticCurveTo(mx, my + c * 1.5, mx + w, my - c * .5); g.stroke();
  } else {
    const h = open * .29 * S, top = my - .035 * S;
    g.moveTo(mx - w, top); g.quadraticCurveTo(mx, top + .012 * S, mx + w, top);
    g.bezierCurveTo(mx + w * 1.02, top + h * .75, mx + w * .55, top + h, mx, top + h); g.bezierCurveTo(mx - w * .55, top + h, mx - w * 1.02, top + h * .75, mx - w, top);
    if (f.frown) {                                                        // upside-down D: fear, pleading, anger
      const b = top + h; g.beginPath(); g.moveTo(mx - w, b); g.quadraticCurveTo(mx, b - .03 * S, mx + w, b);
      g.bezierCurveTo(mx + w * 1.02, b - h * .75, mx + w * .55, top, mx, top); g.bezierCurveTo(mx - w * .55, top, mx - w * 1.02, b - h * .75, mx - w, b);
    }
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

// Turns the pose functions in clips.js into Three.js AnimationClips.
import * as THREE from 'three';

const RAD = Math.PI / 180, FPS = 30;
const X = new THREE.Vector3(1, 0, 0), Z = new THREE.Vector3(0, 0, 1);
const MORPHS = { blink: ['Eyes', 'Glints', 'Blink'], mouth: ['Mouth', 'MouthOpen'] };

/** Smooth keyframes: kf(t, [[time, value], ...]). Values may be numbers or arrays. */
export function kf(t, keys) {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    const [t1, b] = keys[i], [t0, a] = keys[i - 1];
    if (t > t1) continue;
    let u = (t - t0) / (t1 - t0); u = u * u * (3 - 2 * u);
    return Array.isArray(a) ? a.map((v, k) => v + (b[k] - v) * u) : a + (b - a) * u;
  }
  return keys.at(-1)[1];
}

/** How far the ankle must rise so a pitched foot pivots on its toe or heel instead of sinking. */
function pivotLift(pitch) {
  const s = Math.sin(pitch * RAD), sole = .32, toe = .65, heel = .51;
  return Math.max(0, sole * Math.cos(pitch * RAD) + Math.max(toe * s, -heel * s) - sole);
}

/** Two-bone leg IK: puts the ankle at `foot` ([x, y, z] offset from standing) with the sole pitched. */
function solveLeg(b, side, foot = [0, 0, 0], pitch = 0, yaw = 0) {
  const hip = b[side + 'UpperLeg'], knee = b[side + 'LowerLeg'], ankle = b[side + 'Foot'], pelvis = b.LowerTorso;
  const L1 = -knee.position.y, L2 = -ankle.position.y;
  const target = new THREE.Vector3(hip.position.x + foot[0], pelvis.userData.rest.y - L1 - L2 + foot[1] + pivotLift(pitch), foot[2]);
  const inv = pelvis.quaternion.clone().invert();
  const v = target.sub(pelvis.position).applyQuaternion(inv).sub(hip.position);
  const roll = Math.atan2(v.x, -v.y), down = Math.hypot(v.x, v.y);
  const d = Math.min(Math.hypot(down, v.z), L1 + L2 - 1e-3);
  const k = Math.PI - Math.acos(THREE.MathUtils.clamp((L1 * L1 + L2 * L2 - d * d) / (2 * L1 * L2), -1, 1));
  const h = Math.atan2(-v.z, down) - Math.atan2(L2 * Math.sin(k), L1 + L2 * Math.cos(k));
  hip.quaternion.setFromAxisAngle(Z, roll).multiply(new THREE.Quaternion().setFromAxisAngle(X, h));
  knee.quaternion.setFromAxisAngle(X, k);
  ankle.quaternion.copy(pelvis.quaternion).multiply(hip.quaternion).multiply(knee.quaternion).invert()
    .multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(pitch * RAD, yaw * RAD, 0, 'YXZ')));
}

export function getBones(model) {
  const bones = {};
  model.traverse(o => { if (o.isBone) { bones[o.name] = o; o.userData.rest ??= o.position.clone(); } });
  return bones;
}

function applyPose(b, p) {
  for (const o of Object.values(b)) { o.quaternion.identity(); o.position.copy(o.userData.rest); }
  for (const [name, r] of Object.entries(p.joints ?? {})) {
    if (!b[name]) throw new Error(`Unknown joint "${name}"`);
    b[name].quaternion.setFromEuler(new THREE.Euler(r[0] * RAD, (r[1] ?? 0) * RAD, (r[2] ?? 0) * RAD));
  }
  const [x = 0, y = 0, z = 0] = p.hips ?? [];
  b.LowerTorso.position.add(new THREE.Vector3(x, y, z));
  for (const s of ['Left', 'Right']) {
    const f = p.feet?.[s] ?? {};
    solveLeg(b, s, f.pos, f.pitch, f.yaw);
  }
}

/** Samples def.pose(t) into an AnimationClip that any Three.js mixer can play. */
export function bakeClip(model, def) {
  const b = getBones(model), names = Object.keys(b).filter(n => n !== 'Root');
  const n = Math.round(def.duration * FPS), times = [], hips = [], face = { blink: [], mouth: [] };
  const rot = Object.fromEntries(names.map(k => [k, []])), last = {};
  for (let i = 0; i <= n; i++) {
    const t = i / n * def.duration, p = def.pose(t);
    applyPose(b, p);
    times.push(t);
    hips.push(...b.LowerTorso.position.toArray());
    for (const k of names) {
      const q = b[k].quaternion.clone();
      if (last[k] && last[k].dot(q) < 0) q.set(-q.x, -q.y, -q.z, -q.w);
      rot[k].push(...q.toArray()); last[k] = q;
    }
    for (const k in face) face[k].push(p[k] ?? 0);
  }
  applyPose(b, {});
  const tracks = names.map(k => new THREE.QuaternionKeyframeTrack(`${k}.quaternion`, times, rot[k]));
  tracks.push(new THREE.VectorKeyframeTrack('LowerTorso.position', times, hips));
  for (const [k, list] of Object.entries(MORPHS)) for (const mesh of list.slice(0, -1))
    tracks.push(new THREE.NumberKeyframeTrack(`${mesh}.morphTargetInfluences[${list.at(-1)}]`, times, face[k]));
  return new THREE.AnimationClip(def.name, def.duration, tracks);
}

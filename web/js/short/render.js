// Film renderer. Each frame is the average of many cheap passes; every pass moves the sun, the sky direction and
// the lens a little, which gives soft shadows, contact shading, depth of field and anti-aliasing in one go.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { FullScreenQuad } from 'three/addons/postprocessing/Pass.js';
import { Reflector } from 'three/addons/objects/Reflector.js';
import { makeFace } from './face.js';

const RAD = Math.PI / 180;
const halton = (i, b) => { let f = 1, r = 0; for (; i > 0; i = Math.floor(i / b)) { f /= b; r += f * (i % b); } return r; };
const VS = 'varying vec2 v; void main(){ v = uv; gl_Position = vec4(position.xy, 0., 1.); }';

/** film: { shots, captions, perform, MODEL?, CAST?, LAMP? } - see film.js
 *  FAR: how far the camera sees. LAMPS: number of point lights a frame may use. MIRRORS: { set: [{ at, ry, w, h }] }, real reflections.
 *  setup({ THREE, scene, nodes }): may add its own objects and return update(frame, t), called for every frame. */
export async function createFilm(canvas, W, H, { shots, captions, perform, MODEL = 'short', CAST = ['Dad', 'Mom', 'Kid'], LAMP = [-6.1, 5.6, -4.2], CLONES = {}, frame, ROOMS = {}, FAR = 60, LAMPS = 2, MIRRORS = {}, setup }) {
  const renderer = new THREE.WebGLRenderer({ canvas, preserveDrawingBuffer: true });
  renderer.setSize(W, H, false); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.BasicShadowMap;      // the averaging does the softening
  const scene = new THREE.Scene(); scene.background = new THREE.Color('#bfe3f2');
  scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .2;
  const gltf = await new GLTFLoader().loadAsync(new URL(`../../models/${MODEL}.glb`, import.meta.url).href);
  scene.add(gltf.scene);
  for (const [n, from] of Object.entries(CLONES)) { const o = gltf.scene.getObjectByName(from).clone(true); o.traverse(c => { c.name = c.name.replace(from, n); }); gltf.scene.add(o); }
  const nodes = {};
  const matte = new Map();                         // surfaces with no visible gloss use a cheaper material
  gltf.scene.traverse(o => {
    nodes[o.name] = o;
    if (o.isMesh && o.material.roughness >= .8) {
      const m = o.material;
      if (!matte.has(m)) matte.set(m, new THREE.MeshLambertMaterial({ name: m.name, map: m.map, color: m.color, normalMap: m.normalMap, normalScale: m.normalScale, emissive: m.emissive, emissiveMap: m.emissiveMap, emissiveIntensity: m.emissiveIntensity }));
      o.material = matte.get(m);
    }
    if (!o.isMesh) return;
    const name = o.name;
    o.receiveShadow = true; o.castShadow = !/^(Wall|Floor|View|Rug|LampShade|Grass|Path|Road)|_Face/.test(name);
    for (const k of ['map', 'normalMap']) if (o.material[k]) o.material[k].anisotropy = 2;
    if (/^(Curtain|Wall)/.test(name)) o.material.side = THREE.DoubleSide;
  });
  // Rooms listed by the film get the same corner shading, with their own dimensions [half width, back z, height].
  for (const [set, [x, z, y]] of Object.entries(ROOMS)) nodes['Set_' + set].traverse(o => {
    if (!o.isMesh || !/^(Wall|Floor)/.test(o.name)) return;
    const m = o.material = o.material.clone(); m.side = THREE.DoubleSide;
    m.onBeforeCompile = s => {
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vRoom;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvRoom = (modelMatrix * vec4(position, 1.)).xyz;');
      s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vRoom;\nfloat nearPlane(float d){ return d < .02 ? 1. : 1. - .34 * exp(-d / .75); }')
        .replace('#include <color_fragment>', `#include <color_fragment>\ndiffuseColor.rgb *= nearPlane(vRoom.x + ${x.toFixed(2)}) * nearPlane(${x.toFixed(2)} - vRoom.x) * nearPlane(vRoom.z - (${z.toFixed(2)})) * nearPlane(vRoom.y) * nearPlane(${y.toFixed(2)} - vRoom.y);`);
    }; m.customProgramCacheKey = () => 'room' + set;
  });
  // Room corners gather shade: darken the shell near where its planes meet.
  for (const n of ['Wall', 'Floor', 'Ceiling']) gltf.scene.traverse(o => {
    if (!o.isMesh || o.material.name !== n || o.material.userData.ao) return;
    o.material.userData.ao = 1; o.material.side = THREE.DoubleSide;
    o.material.onBeforeCompile = s => {
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vRoom;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvRoom = (modelMatrix * vec4(position, 1.)).xyz;');
      s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vRoom;\nfloat nearPlane(float d){ return d < .02 ? 1. : 1. - .34 * exp(-d / .75); }')
        .replace('#include <color_fragment>', '#include <color_fragment>\ndiffuseColor.rgb *= nearPlane(vRoom.x + 7.5) * nearPlane(8. - vRoom.x) * nearPlane(vRoom.z + 6.) * nearPlane(vRoom.y) * nearPlane(10.5 - vRoom.y);');
    };
  });
  const cast = {};
  for (const n of CAST) cast[n] = { root: nodes[n], y: nodes[n].position.y, face: makeFace(nodes[n + '_Face']), j: j => nodes[`${n}_${j}`] };

  const light = (color, size, extent) => {
    const l = new THREE.DirectionalLight(color, 1); l.castShadow = true; l.shadow.mapSize.set(size, size);
    Object.assign(l.shadow.camera, { left: -extent, right: extent, top: extent, bottom: -extent, near: 1, far: 50 });
    l.shadow.bias = -.0005; l.shadow.normalBias = .025; l.target.position.set(0, 2, -1); scene.add(l, l.target); return l;
  };
  const sun = light('#ffe9c8', 2048, 11), sky = light('#fff0dc', 1024, 11);
  const hemi = new THREE.HemisphereLight('#fff3e0', '#d08a55', .95), lamp2 = new THREE.PointLight('#fff', 0, 30, 1.6); scene.add(hemi, lamp2);
  const lamp = new THREE.PointLight('#ffcf8a', 9, 9, 2); if (LAMP) lamp.position.set(...LAMP); else lamp.intensity = 0; scene.add(lamp);
  const lamps = [lamp, lamp2, ...Array.from({ length: LAMPS - 2 }, () => { const l = new THREE.PointLight('#fff', 0, 30, 1.6); scene.add(l); return l; })];

  const camera = new THREE.PerspectiveCamera(40, W / H, .3, FAR);
  const opt = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter };
  const pass = new THREE.WebGLRenderTarget(W, H, opt), sum = new THREE.WebGLRenderTarget(W, H, { ...opt, type: THREE.FloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, depthBuffer: false });
  const add = new FullScreenQuad(new THREE.ShaderMaterial({ uniforms: { t: { value: pass.texture }, k: { value: 1 } }, vertexShader: VS, fragmentShader: 'varying vec2 v; uniform sampler2D t; uniform float k; void main(){ gl_FragColor = vec4(min(texture2D(t, v).rgb, vec3(4.)) * k, 1.); }', blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, depthTest: false, depthWrite: false }));

  const text = document.createElement('canvas'); text.width = W; text.height = H; const g = text.getContext('2d');
  const textMap = new THREE.CanvasTexture(text);
  await new FontFace('Poppins', `url(${new URL('../../fonts/poppins-latin-700-normal.woff2', import.meta.url)})`, { weight: '700' }).load().then(f => document.fonts.add(f));
  const grade = new FullScreenQuad(new THREE.ShaderMaterial({ uniforms: { t: { value: sum.texture }, c: { value: textMap }, e: { value: 1 }, tint: { value: new THREE.Vector3(1.02, 1, 1) }, sat: { value: 1.1 }, vig: { value: 1 }, fade: { value: 0 } }, vertexShader: VS, depthTest: false, fragmentShader: `
    varying vec2 v; uniform sampler2D t, c; uniform float e, sat, vig, fade; uniform vec3 tint;
    void main(){
      vec3 x = texture2D(t, v).rgb * e;
      x = mix(vec3(dot(x, vec3(.2126, .7152, .0722))), x, sat) * tint;
      x = max(x, 0.); x = mix(x, 1. - .32 * exp(-(x - .68) / .32), step(.68, x));          // soft highlight shoulder
      x = mix(x * 12.92, 1.055 * pow(max(x, vec3(1e-5)), vec3(1. / 2.4)) - .055, step(.0031308, x));
      x = mix(x, x * x * (3. - 2. * x), .22);                                               // contrast
      vec2 q = v - .5; x *= 1. - .35 * vig * dot(q, q); x *= 1. - .3 * smoothstep(.88, 1., v.y); x *= 1. - fade;
      vec4 s = texture2D(c, v); gl_FragColor = vec4(mix(x, s.rgb / max(s.a, 1e-4), s.a), 1.);
    }` }));

  // ---- films that describe whole frames: { set, light, cam, cast, props } ----
  const sets = Object.keys(nodes).filter(n => n.startsWith('Set_')), propNames = Object.keys(nodes).filter(n => /^Prop_[A-Za-z0-9]+$/.test(n));
  const LIGHT = { sun: '#ffe9c8', sunI: 1.95, from: [4.5, 11, 9.5], soft: 4.2, sky: '#fff0dc', skyI: 2.1, hemi: ['#fff3e0', '#d08a55', .95], bg: '#bfe3f2', env: .2, exp: 1, tint: [1.02, 1, 1], sat: 1.1, vig: 1, lamps: [], hide: [] };
  let lit = LIGHT;
  function stage(f) {
    for (const n of sets) nodes[n].visible = n === 'Set_' + f.set;
    lit = { ...LIGHT, ...f.light }; sun.color.set(lit.sun); sky.color.set(lit.sky); hemi.color.set(lit.hemi[0]); hemi.groundColor.set(lit.hemi[1]); hemi.intensity = lit.hemi[2]; scene.background.set(lit.bg); scene.environmentIntensity = lit.env;
    lamps.forEach((l, i) => { const d = lit.lamps[i]; l.intensity = d ? d.i : 0; if (d) { l.position.set(...d.at); l.color.set(d.c); l.distance = d.d ?? 30; } });
    const U = grade.material.uniforms; U.e.value = lit.exp; U.tint.value.set(...lit.tint); U.sat.value = lit.sat; U.vig.value = lit.vig; U.fade.value = f.fade ?? 0;
    const at = f.focusAt ?? f.cam.look; for (const l of [sun, sky]) l.target.position.set(at[0], 2, at[2]);
    for (const n of CAST) {
      const p = f.cast[n], c = cast[n]; c.root.visible = !!p; if (!p) continue;
      c.root.position.set(...p.at); c.root.rotation.set((p.rx ?? 0) * RAD, (p.ry ?? 0) * RAD, (p.rz ?? 0) * RAD, 'YXZ'); Array.isArray(p.s) ? c.root.scale.set(...p.s) : c.root.scale.setScalar(p.s ?? 1);
      if (mirrors.length) c.root.traverse(o => o.layers.set(p.only === 'mirror' ? 1 : 0));                 // layer 1 is seen by mirrors alone
      for (const j of ['Torso', 'Head', 'LeftArm', 'RightArm', 'LeftLeg', 'RightLeg']) { const r = p[j] ?? [0, 0, 0]; c.j(j).rotation.set(r[0] * RAD, r[1] * RAD, r[2] * RAD, 'YXZ'); }
      c.face(p.face ?? {});
    }
    for (const n of propNames) nodes[n].visible = false;
    for (let [n, p] of Object.entries(f.props ?? {})) {
      if (n.includes(':') && !nodes['Prop_' + n]) { nodes['Prop_' + n] = nodes['Prop_' + n.split(':')[0]].clone(true); propNames.push(n = 'Prop_' + n); n = n.slice(5); }
      const o = nodes['Prop_' + n], parent = p.in ? nodes[p.in] : gltf.scene; if (!o) throw Error('no prop ' + n); if (o.parent !== parent) parent.add(o); o.visible = true;
      o.position.set(...p.at); o.rotation.set((p.rx ?? 0) * RAD, (p.ry ?? 0) * RAD, (p.rz ?? 0) * RAD, 'YXZ'); Array.isArray(p.s) ? o.scale.set(...p.s) : o.scale.setScalar(p.s ?? 1);
    }
    if (nodes.WallF) nodes.WallF.visible = !!f.light?.front;
    for (const n of f.light?.hide ?? []) nodes[n].visible = false;
    for (const n of hidden) if (!(f.light?.hide ?? []).includes(n)) nodes[n].visible = true;
    hidden = f.light?.hide ?? []; effects(f.fx); beam(f.beams);
    for (const m of mirrors) m.visible = m.userData.set === f.set;
  }
  // Fire and steam: every puff has a birth time, so any frame can be drawn on its own. An emitter sits on a joint
  // (in, at, dir in that joint's space) and puffs leave it, spread, rise and shrink.
  const PUFFS = 700, puffs = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 2), new THREE.MeshBasicMaterial(), PUFFS); puffs.frustumCulled = false; scene.add(puffs);
  const rnd = (k, s) => { const x = Math.sin(k * 127.1 + s * 311.7) * 43758.5453; return x - Math.floor(x); }, UP = new THREE.Vector3(0, 1, 0);
  const RAMP = { fire: [[0, 1.5, 1.15, .5], [.2, 1.35, .68, .1], [.45, 1.15, .27, .02], [.75, .8, .07, .01], [1, .3, .02, .01]], steam: [[0, .95, .97, 1], [1, .85, .9, .95]] };
  const m4 = new THREE.Matrix4(), at0 = new THREE.Vector3(), d0 = new THREE.Vector3(), vel = new THREE.Vector3(), pos = new THREE.Vector3(), q0 = new THREE.Quaternion(), sc = new THREE.Vector3(), colr = new THREE.Color();
  function effects(list = []) {
    let n = 0; scene.updateMatrixWorld();
    list.forEach((e, ei) => {
      const { t, rate = 90, life = .5, speed = 7, spread = .22, size = .42, rise = 4, from = 0, to = 1e9, kind = 'fire', stretch = 1.7, sway = .25 } = e, ramp = RAMP[kind];
      const joint = nodes[e.in]; at0.set(...e.at); d0.set(...(e.dir ?? [0, 0, 1])); if (joint) { at0.applyMatrix4(joint.matrixWorld); d0.transformDirection(joint.matrixWorld); }
      for (let k = Math.ceil((t - life) * rate); k <= t * rate && n < PUFFS; k++) {
        const born = k / rate; if (born < from || born > to) continue;
        const s = k + ei * 977, a = t - born, L = life * (.65 + .35 * rnd(s, 1)), p = a / L; if (p >= 1) continue;
        const th = rnd(s, 2) * 6.283, r = spread * Math.sqrt(rnd(s, 3)), sp = speed * (.75 + .5 * rnd(s, 4));
        vel.set(Math.cos(th) * r, Math.sin(th) * r, Math.sin(th * 2) * r).add(d0).normalize().multiplyScalar(sp * (1 - .45 * p));
        pos.copy(vel).multiplyScalar(a); pos.y += rise * a * a; const w = sway * p; pos.x += w * Math.sin(born * 31 + a * 14); pos.z += w * Math.cos(born * 27 + a * 12); pos.add(at0);
        vel.y += 2 * rise * a; const grow = Math.min(1, .22 + p * 2.6), sz = size * grow * (1 - p ** 2.2) * (.6 + .6 * rnd(s, 5)); if (sz < .01) continue;
        q0.setFromUnitVectors(UP, vel.normalize()); sc.set(sz, sz * stretch, sz); m4.compose(pos, q0, sc); puffs.setMatrixAt(n, m4);
        let i = 0; while (i < ramp.length - 2 && p > ramp[i + 1][0]) i++; const A = ramp[i], B = ramp[i + 1], f = Math.min(1, (p - A[0]) / (B[0] - A[0])), hue = .85 + .3 * rnd(s, 6);
        colr.setRGB(A[1] + (B[1] - A[1]) * f, (A[2] + (B[2] - A[2]) * f) * hue, A[3] + (B[3] - A[3]) * f); puffs.setColorAt(n++, colr);
      }
    });
    puffs.count = n; puffs.visible = n > 0; puffs.instanceMatrix.needsUpdate = true; if (puffs.instanceColor) puffs.instanceColor.needsUpdate = true;
  }
  let hidden = [];
  // Mirrors: a second camera behind the glass redraws the room. It also sees layer 1.
  const mirrors = Object.entries(MIRRORS).flatMap(([set, list]) => list.map(({ at, ry = 0, w, h, tint = 0xdfe6f2 }) => {
    const m = new Reflector(new THREE.PlaneGeometry(w, h), { textureWidth: Math.round(W * .9), textureHeight: Math.round(H * .9), color: tint, multisample: 0, clipBias: .002, shader: { ...Reflector.ReflectorShader, fragmentShader: 'uniform vec3 color; uniform sampler2D tDiffuse; varying vec4 vUv; void main(){ gl_FragColor = vec4(texture2DProj(tDiffuse, vUv).rgb * color, 1.); }' } });
    m.position.set(...at); m.rotation.y = ry * RAD; m.userData.set = set; m.getReflectionCamera(camera).layers.enable(1); scene.add(m); return m;
  }));
  // Beams of light: soft cones. { in, at, dir (in that joint's space), len, r0, r1, c, i }
  const cones = []; const beamMat = () => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { c: { value: new THREE.Color() }, i: { value: 1 } },
    vertexShader: 'varying float k; varying vec3 n, e; void main(){ k = uv.y; vec4 p = modelViewMatrix * vec4(position, 1.); n = normalize(normalMatrix * normal); e = normalize(-p.xyz); gl_Position = projectionMatrix * p; }',
    fragmentShader: 'varying float k; varying vec3 n, e; uniform vec3 c; uniform float i; void main(){ float f = pow(abs(dot(normalize(n), normalize(e))), 1.6) * pow(k, 1.7); gl_FragColor = vec4(c * i * f, 1.); }' });
  function beam(list = []) {
    list.forEach((b, j) => {
      const o = cones[j] ??= (() => { const x = new THREE.Mesh(new THREE.BufferGeometry(), beamMat()); x.frustumCulled = false; scene.add(x); return x; })(), key = [b.len, b.r0, b.r1].join();
      if (o.userData.key !== key) { o.geometry.dispose(); o.geometry = new THREE.CylinderGeometry(b.r0 ?? .15, b.r1 ?? 1.6, b.len ?? 8, 40, 12, true).translate(0, -(b.len ?? 8) / 2, 0); o.userData.key = key; }
      const J = nodes[b.in]; at0.set(...b.at); d0.set(...b.dir); if (J) { J.updateWorldMatrix(true, false); at0.applyMatrix4(J.matrixWorld); d0.transformDirection(J.matrixWorld); }
      o.position.copy(at0); o.quaternion.setFromUnitVectors(new THREE.Vector3(0, -1, 0), d0.normalize()); o.material.uniforms.c.value.set(b.c ?? '#ffeebb'); o.material.uniforms.i.value = b.i ?? .5; o.visible = true;
    });
    for (let j = list.length; j < cones.length; j++) cones[j].visible = false;
  }
  const extra = setup?.({ THREE, scene, nodes }); if (extra?.ready) await extra.ready;          // pictures and the like
  function pose(t) {
    for (const [n, p] of Object.entries(perform(t))) {
      const c = cast[n]; c.root.position.y = c.y + (p.sit ?? 0) + (p.y ?? 0);
      const set = (j, r) => c.j(j).rotation.set(r[0] * RAD, r[1] * RAD, r[2] * RAD, 'YXZ');
      set('Torso', p.torso); set('Head', p.head); for (const j of ['LeftArm', 'RightArm', 'LeftLeg', 'RightLeg']) set(j, p[j]);
      c.face(p.face);
    }
  }
  function caption(t) {
    g.clearRect(0, 0, W, H);
    const c = captions.find(([a, b]) => t >= a && t < b);
    if (c) {
      const u = Math.min(1, (t - c[0]) / .1), k = .86 + .14 * u * (2 - u) + .05 * Math.sin(Math.PI * u), s = W / 1080;
      g.save(); g.translate(W / 2, H * .775); g.scale(k * s, k * s);
      g.font = '700 98px Poppins'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.letterSpacing = '-1.5px';
      g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = 14 * s; g.shadowOffsetY = 5 * s; g.lineWidth = 27; g.strokeStyle = '#000'; g.strokeText(c[2], 0, 0);
      g.shadowColor = 'transparent'; g.fillStyle = '#fff'; g.fillText(c[2], 0, 0); g.restore();
    }
    textMap.needsUpdate = true;
  }
  const v = new THREE.Vector3(), right = new THREE.Vector3(), up = new THREE.Vector3(), fwd = new THREE.Vector3(), base = new THREE.Vector3(), aim = new THREE.Vector3();
  return {
    scene, camera, nodes,
    /** Poses a frame without drawing it, for scripts/check-film.mjs. */
    poseOnly(t) { const F = frame(t), c = F.cam; stage(F); extra?.(F, t); camera.fov = c.fov; camera.clearViewOffset(); camera.up.set(0, 1, 0); camera.position.fromArray(c.pos); camera.lookAt(new THREE.Vector3(...c.look)); camera.rotateZ((c.roll ?? 0) * RAD); scene.updateMatrixWorld(); camera.updateMatrixWorld(); return F; },
    render(t, samples = 24, override) {
      const F = frame?.(t); F ? stage(F) : pose(t); extra?.(F, t); caption(override ? -1 : t);
      const c = override ?? F?.cam ?? (shots.find(s => t < s.to) ?? shots.at(-1)).camera(t);
      if (!F) for (const n of [...CAST, 'Chair']) if (nodes[n]) nodes[n].visible = !c.hide?.includes(n);
      camera.fov = c.fov; base.fromArray(c.pos); aim.fromArray(c.look);
      camera.up.set(0, 1, 0); camera.position.copy(base); camera.lookAt(aim); camera.rotateZ((c.roll ?? 0) * RAD); camera.updateMatrixWorld();
      camera.matrixWorld.extractBasis(right, up, fwd); right.multiplyScalar(1); up.multiplyScalar(1);
      const focus = base.clone().addScaledVector(fwd, -(c.focus ?? 8)), q = camera.quaternion.clone();
      renderer.setRenderTarget(sum); renderer.setClearColor(0, 1); renderer.clear(); renderer.autoClear = false;
      add.material.uniforms.k.value = 1 / samples;
      for (let i = 0; i < samples; i++) {
        const a = halton(i + 1, 2), b = halton(i + 1, 3), d = halton(i + 1, 5), e = halton(i + 1, 7);
        const T = F ? sun.target.position : { x: 0, z: 0 }; sun.position.set(T.x + lit.from[0] + (a - .5) * lit.soft, lit.from[1] + (d - .5) * 2, T.z + lit.from[2] + (b - .5) * lit.soft); sun.intensity = lit.sunI;
        const ph = 2 * Math.PI * (i * .618034 % 1), y = .12 + .88 * (i + .5) / samples, r = Math.sqrt(1 - y * y);
        sky.position.set(Math.cos(ph) * r, y, Math.sin(ph) * r + .25).normalize().multiplyScalar(22).add(sky.target.position); sky.intensity = lit.skyI;
        // lens jitter: shift the camera on a disc, shear the frustum so the focus plane stays put
        const lr = (c.lens ?? 0) * Math.sqrt(d), la = 2 * Math.PI * e, dx = Math.cos(la) * lr, dy = Math.sin(la) * lr;
        camera.position.copy(base).addScaledVector(right, dx).addScaledVector(up, dy); camera.quaternion.copy(q);
        const px = H / 2 / Math.tan(camera.fov * RAD / 2) / (c.focus ?? 8);
        camera.setViewOffset(W, H, a - .5 - dx * px, b - .5 + dy * px, W, H); camera.updateMatrixWorld();
        renderer.setRenderTarget(pass); renderer.clear(); renderer.render(scene, camera);
        renderer.setRenderTarget(sum); add.render(renderer);
      }
      renderer.setRenderTarget(null); renderer.autoClear = true; grade.render(renderer);
    },
  };
}

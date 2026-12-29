// Film renderer. Each frame is the average of many cheap passes; every pass moves the sun, the sky direction and
// the lens a little, which gives soft shadows, contact shading, depth of field and anti-aliasing in one go.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { FullScreenQuad } from 'three/addons/postprocessing/Pass.js';
import { makeFace } from './face.js';

const RAD = Math.PI / 180;
const halton = (i, b) => { let f = 1, r = 0; for (; i > 0; i = Math.floor(i / b)) { f /= b; r += f * (i % b); } return r; };
const VS = 'varying vec2 v; void main(){ v = uv; gl_Position = vec4(position.xy, 0., 1.); }';

/** film: { shots, captions, perform, MODEL?, CAST?, LAMP? } - see film.js */
export async function createFilm(canvas, W, H, { shots, captions, perform, MODEL = 'short', CAST = ['Dad', 'Mom', 'Kid'], LAMP = [-6.1, 5.6, -4.2] }) {
  const renderer = new THREE.WebGLRenderer({ canvas, preserveDrawingBuffer: true });
  renderer.setSize(W, H, false); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.BasicShadowMap;      // the averaging does the softening
  const scene = new THREE.Scene(); scene.background = new THREE.Color('#bfe3f2');
  scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .2;
  const gltf = await new GLTFLoader().loadAsync(new URL(`../../models/${MODEL}.glb`, import.meta.url).href);
  scene.add(gltf.scene);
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
    o.receiveShadow = true; o.castShadow = !/^(Wall|Floor|View|Rug|LampShade)|_Face/.test(name);
    for (const k of ['map', 'normalMap']) if (o.material[k]) o.material[k].anisotropy = 2;
    if (/^(Curtain|Wall)/.test(name)) o.material.side = THREE.DoubleSide;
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
  scene.add(new THREE.HemisphereLight('#fff3e0', '#d08a55', .95));
  const lamp = new THREE.PointLight('#ffcf8a', 9, 9, 2); if (LAMP) { lamp.position.set(...LAMP); scene.add(lamp); }

  const camera = new THREE.PerspectiveCamera(40, W / H, .3, 60);
  const opt = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter };
  const pass = new THREE.WebGLRenderTarget(W, H, opt), sum = new THREE.WebGLRenderTarget(W, H, { ...opt, type: THREE.FloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, depthBuffer: false });
  const add = new FullScreenQuad(new THREE.ShaderMaterial({ uniforms: { t: { value: pass.texture }, k: { value: 1 } }, vertexShader: VS, fragmentShader: 'varying vec2 v; uniform sampler2D t; uniform float k; void main(){ gl_FragColor = vec4(min(texture2D(t, v).rgb, vec3(4.)) * k, 1.); }', blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, depthTest: false, depthWrite: false }));

  const text = document.createElement('canvas'); text.width = W; text.height = H; const g = text.getContext('2d');
  const textMap = new THREE.CanvasTexture(text);
  await new FontFace('Poppins', `url(${new URL('../../fonts/poppins-latin-700-normal.woff2', import.meta.url)})`, { weight: '700' }).load().then(f => document.fonts.add(f));
  const grade = new FullScreenQuad(new THREE.ShaderMaterial({ uniforms: { t: { value: sum.texture }, c: { value: textMap }, e: { value: 1 } }, vertexShader: VS, depthTest: false, fragmentShader: `
    varying vec2 v; uniform sampler2D t, c; uniform float e;
    void main(){
      vec3 x = texture2D(t, v).rgb * e;
      x = mix(vec3(dot(x, vec3(.2126, .7152, .0722))), x, 1.1) * vec3(1.02, 1., 1.);
      x = max(x, 0.); x = mix(x, 1. - .32 * exp(-(x - .68) / .32), step(.68, x));          // soft highlight shoulder
      x = mix(x * 12.92, 1.055 * pow(max(x, vec3(1e-5)), vec3(1. / 2.4)) - .055, step(.0031308, x));
      x = mix(x, x * x * (3. - 2. * x), .22);                                               // contrast
      vec2 q = v - .5; x *= 1. - .22 * dot(q, q) * 1.6; x *= 1. - .3 * smoothstep(.88, 1., v.y);
      vec4 s = texture2D(c, v); gl_FragColor = vec4(mix(x, s.rgb / max(s.a, 1e-4), s.a), 1.);
    }` }));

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
    render(t, samples = 24, override) {
      pose(t); caption(override ? -1 : t);
      const c = override ?? (shots.find(s => t < s.to) ?? shots.at(-1)).camera(t);
      for (const n of [...CAST, 'Chair']) if (nodes[n]) nodes[n].visible = !c.hide?.includes(n);
      camera.fov = c.fov; base.fromArray(c.pos); aim.fromArray(c.look);
      camera.up.set(0, 1, 0); camera.position.copy(base); camera.lookAt(aim); camera.rotateZ((c.roll ?? 0) * RAD); camera.updateMatrixWorld();
      camera.matrixWorld.extractBasis(right, up, fwd); right.multiplyScalar(1); up.multiplyScalar(1);
      const focus = base.clone().addScaledVector(fwd, -(c.focus ?? 8)), q = camera.quaternion.clone();
      renderer.setRenderTarget(sum); renderer.setClearColor(0, 1); renderer.clear(); renderer.autoClear = false;
      add.material.uniforms.k.value = 1 / samples;
      for (let i = 0; i < samples; i++) {
        const a = halton(i + 1, 2), b = halton(i + 1, 3), d = halton(i + 1, 5), e = halton(i + 1, 7);
        sun.position.set(4.5 + (a - .5) * 4.2, 11 + (d - .5) * 2, 9.5 + (b - .5) * 4.2); sun.intensity = 1.95;
        const ph = 2 * Math.PI * (i * .618034 % 1), y = .12 + .88 * (i + .5) / samples, r = Math.sqrt(1 - y * y);
        sky.position.set(Math.cos(ph) * r, y, Math.sin(ph) * r + .25).normalize().multiplyScalar(22).add(sky.target.position); sky.intensity = 2.1;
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

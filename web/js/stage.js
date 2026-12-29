// Scene, lights, floor and playback. Shared by the viewer and the video renderer.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { bakeClip } from './rig.js';
import { clips } from './clips.js';
import modelData from './character.js';

const SKY = '#ffc92e', FLOOR = '#f7b414';

export async function createStage(canvas) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(SKY);
  scene.fog = new THREE.Fog(SKY, 13, 25);
  const camera = new THREE.PerspectiveCamera(30, 1, .1, 100);

  scene.add(new THREE.HemisphereLight('#ffffff', '#ffb340', 1.9));
  const sun = new THREE.DirectionalLight('#fff6e8', 2.6);
  sun.position.set(5, 10, 7);
  sun.castShadow = true;
  sun.shadow.mapSize.set(1024, 1024);
  Object.assign(sun.shadow.camera, { left: -6, right: 6, top: 8, bottom: -5, near: 1, far: 26 });
  sun.shadow.radius = 4; sun.shadow.bias = -.0004; sun.shadow.normalBias = .03;
  scene.add(sun);

  // Studded baseplate; stud tops sit at y = 0 so the feet rest on them.
  const N = 44, H = .12, floor = new THREE.Group(), mat = new THREE.MeshStandardMaterial({ color: FLOOR, roughness: .6 });
  const plate = new THREE.Mesh(new THREE.PlaneGeometry(N, N).rotateX(-Math.PI / 2).translate(0, -H, 0), mat);
  const studs = new THREE.InstancedMesh(new THREE.CylinderGeometry(.3, .32, H, 18).translate(0, -H / 2, 0), mat, N * N);
  const m = new THREE.Matrix4();
  for (let i = 0; i < N * N; i++) studs.setMatrixAt(i, m.makeTranslation(i % N - N / 2 + .5, 0, Math.floor(i / N) - N / 2 + .5));
  plate.receiveShadow = studs.receiveShadow = true;
  floor.add(plate, studs);
  scene.add(floor);

  const gltf = await new GLTFLoader().parseAsync(Uint8Array.from(atob(modelData), c => c.charCodeAt(0)).buffer, '');
  const model = gltf.scene;
  model.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; o.frustumCulled = o.material.fog = false; } });
  scene.add(model);

  const mixer = new THREE.AnimationMixer(model);
  const actions = Object.fromEntries(clips.map(c => [c.name, mixer.clipAction(bakeClip(model, c))]));
  let def = null;

  const stage = {
    THREE, renderer, scene, camera, model, mixer, clips,
    get clip() { return def; },
    get time() { return def ? actions[def.name].time : 0; },
    play(name, fade = .25) {
      const next = clips.find(c => c.name === name);
      if (!next || next === def) return;
      const a = actions[name].reset().play();
      if (def && fade) a.crossFadeFrom(actions[def.name], fade); else if (def) actions[def.name].stop();
      def = next;
    },
    seek(t) {                                   // exact pose, no blending
      for (const [n, a] of Object.entries(actions)) if (n !== def.name) a.stop();
      const a = actions[def.name].stopFading().setEffectiveWeight(1);
      a.time = t % def.duration; mixer.update(0);
      floor.position.z = -((def.speed ?? 0) * t % 1);
    },
    update(dt) {
      mixer.update(dt);
      floor.position.z = (floor.position.z - (def?.speed ?? 0) * dt) % 1;
    },
    resize(w, h, ratio = 1) {
      renderer.setPixelRatio(ratio); renderer.setSize(w, h, false);
      camera.aspect = w / h; camera.updateProjectionMatrix();
    },
    frame(azimuth = 28, distance = 14.5, targetY = 2.9, elevation = 9) {
      const a = azimuth * Math.PI / 180, e = elevation * Math.PI / 180;
      camera.position.set(Math.sin(a) * Math.cos(e) * distance, targetY + Math.sin(e) * distance, Math.cos(a) * Math.cos(e) * distance);
      camera.lookAt(0, targetY, 0);
    },
    render() {
      const d = camera.position.length();       // keep the floor's fade the same at any zoom
      scene.fog.near = d * .9; scene.fog.far = d + 11;
      renderer.render(scene, camera);
    },
  };
  return stage;
}

const $ = id => document.getElementById(id), msg = $('msg');
try {
  const { createStage } = await import('./stage.js');
  const { OrbitControls } = await import('three/addons/controls/OrbitControls.js');
  const stage = await createStage($('c'));
  const { camera, clips } = stage, orbit = new OrbitControls(camera, $('c'));
  Object.assign(orbit, { enableDamping: true, enablePan: false, minDistance: 6, maxDistance: 32, maxPolarAngle: 1.55 });
  orbit.target.set(0, 3.4, 0);

  const fit = () => {
    const w = innerWidth, h = innerHeight;
    stage.resize(w, h, Math.min(devicePixelRatio, 2));
    camera.setViewOffset(w, h, 0, 40, w, h);        // lift the character clear of the dock
  };
  fit(); addEventListener('resize', fit);
  stage.frame(28, innerWidth < innerHeight ? 25 : 20, 3.4);

  const speeds = [1, .5, .25, 2];
  let playing = !matchMedia('(prefers-reduced-motion: reduce)').matches, speed = 1;
  for (const c of clips) {
    const b = document.createElement('button');
    b.textContent = c.name; b.id = 'clip-' + c.name.toLowerCase();
    b.onclick = () => { history.replaceState(null, '', '#' + c.name.toLowerCase()); select(c.name); };
    $('list').append(b);
  }
  const label = () => { $('play').textContent = playing ? 'Pause' : 'Play'; };
  function select(name) {
    stage.play(name, playing ? .25 : 0);
    if (!playing) stage.seek(0);
    for (const b of $('list').children) b.setAttribute('aria-pressed', b.textContent === name);
  }
  const fromHash = () => select((clips.find(c => '#' + c.name.toLowerCase() === location.hash) ?? clips[0]).name);
  fromHash(); addEventListener('hashchange', fromHash);
  $('play').onclick = () => { playing = !playing; label(); };
  $('speed').onclick = () => { speed = speeds[(speeds.indexOf(speed) + 1) % speeds.length]; $('speed').textContent = speed + '×'; };
  $('seek').oninput = e => { playing = false; label(); stage.seek(Math.min(e.target.value, .9999) * stage.clip.duration); };
  label();
  msg.textContent = 'Drag to look around, scroll or pinch to zoom';

  let last = performance.now();
  stage.renderer.setAnimationLoop(now => {
    const dt = Math.min((now - last) / 1000, .1); last = now;
    if (playing) { stage.update(dt * speed); $('seek').value = stage.time / stage.clip.duration; }
    $('time').textContent = `${stage.time.toFixed(1)} / ${stage.clip.duration.toFixed(1)}s`;
    orbit.update(); stage.render();
  });
} catch (e) {
  console.error(e);
  msg.textContent = 'The 3D view could not start: ' + e.message;
}

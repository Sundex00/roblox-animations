# Project rules

- The user's reference images define the **style only**: blocky R6 bodies, painted clothing, chunky painted hair, thick-line faces, warm soft lighting, bold outlined captions, hard cuts.
- Every new short needs **original characters** designed for its script. Never copy characters, outfits or hairstyles from the references.
- Dad, Mom and Kid in the `dad-joke` sample stay close to the references. They are a quality test only: do not reuse them in new shorts.
- No real brand logos on clothes or props.
- Known fixes to carry into new characters: less stripy hair, and no visible neck strip when a head tilts back.

See README.md for the commands.

## Production notes for the official short

**Voice-over: ElevenLabs "Adam", sped up so the pitch rises with it.**
- Voice ID `pNInz6obpgDQGcFmaJgB` (ElevenLabs default voice: deep male narrator).
- Generate at normal speed, then play about 1.3-1.4x faster with pitch lock OFF (about +4.5 to +6 semitones). Start at 1.35x:
  `ffmpeg -i in.wav -af "aresample=44100,asetrate=44100*1.35,aresample=44100" out.wav`
- Target pace after the speed-up: about 225-265 words per minute.
- Confidence: likely, not confirmed. It is the voice named most often, but no creator has confirmed it and channels differ. Compare a test line by ear with a video the user picks before recording everything.
- Needs an ElevenLabs API key from the user. Check that their plan allows commercial use before publishing.
- Order: voice first, then word timings from the final sped-up audio, then animation and captions timed to them.

**Captions: made with Remotion**, over a caption-free Three.js render. Not installed yet.

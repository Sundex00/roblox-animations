# Project rules

- The user's reference images define the **style only**: blocky R6 bodies, painted clothing, chunky painted hair, thick-line faces, warm soft lighting, bold outlined captions, hard cuts.
- Every new short needs **original characters** designed for its script. Never copy characters, outfits or hairstyles from the references.
- Dad, Mom and Kid in the `dad-joke` sample stay close to the references. They are a quality test only: do not reuse them in new shorts.
- No real brand logos on clothes or props.
- Known fixes to carry into new characters: less stripy hair, and no visible neck strip when a head tilts back.

See README.md for the commands.

## Production notes for the official short

**Voice-over: ElevenLabs "Adam - Dominant, Firm", Turbo v2.5, sped up 1.37x with the pitch rising.**
- Voice ID `pNInz6obpgDQGcFmaJgB`, model `eleven_turbo_v2_5`, default settings. Generate through the connected ElevenLabs tools.
- Speed-up: `ffmpeg -i in.mp3 -af "aresample=44100:resampler=soxr,asetrate=44100*1.37,aresample=44100:resampler=soxr,loudnorm=I=-14:TP=-1.5" -ar 44100 out.wav`
- Basis: the user's reference clip, same script regenerated. Adam needs 1.37x for tempo and 1.38x for pitch, so one plain speed-up explains both; Brian does not fit (1.42x / 1.67x). Target pace about 250 words per minute.
- Status: approved by the user on 2026-12-29. Use this voice for the official short.
- Plan: Creator since 2026-12-29, which includes commercial use. The official voice-over was recorded after the upgrade.
- Other voices in the official short: Ivy = Jessica `cgSgspJ2msm6clMCkdW9` at 1.12x, agent = Brian `nPczCjzI2devNBz1zQrb` at 1.0x (approved: the user chose version A).
- Order: voice first, then divide the ElevenLabs word timings by 1.37, then animate and caption to them.

**Captions: made with Remotion** (`captions/`), over a caption-free Three.js render: `npm run captions -- --video … --audio … --words … --out …`. Word colours: narrator white, Ivy pink, agent red capitals.

**Cast for the official short** (approved): Remy, Ivy, Bram, Holt, Pia, Agent. Built by `npm run cast:textures`, then `npm run cast:model`; character sheet: `npm run short -- --film cast/sheet --stills 0,1,2 --out cast`.

**This repo is public.** The script and voice files stay in `out/`, and the story's film in `web/private/` (neither is tracked), until the user agrees to publish them.

## Second short (town set)

- **Cast:** Wren (narrator), Nell (mum), Briggs (officer), Otis, Tam, Ruth, Gus, Hollow, and a dog as props. Built by `npm run town:textures`, then `npm run town:model`; sheet: `--film town/sheet`. New shorts still need their own cast.
- **Voices:** narrator = Adam at 1.37x as above; mum = "Erin - Warm & Calm" `KgfQg1ByO5uLRtY4mzkh`, model `eleven_v4`, tags `[whispering, frightened]`, 1.0x. Mum's captions are pink (`MOM`).
- Film: `web/private/moon/` and `out/moon/`, both untracked.

## Third short (bright town set)

- **Look:** sunny, saturated, comic; something funny to look at in every shot. Open mid-action on the first line; end on the punchline with no fade so it loops.
- **Cast:** Robin (narrator, they), Walter (dad), Dot (officer), Juno (judge), Milo, Bea, Ned, Fay, Sly, Kit, Lola. Built by `npm run kidtown:textures`, then `npm run kidtown:model`; sheet: `--film kidtown/sheet`. Shared Blender helpers: `blender/parts.py`.
- **Voices:** narrator = Adam as above; dad = Miller `pCL8Ua4MoAGISUaDmw69` at 1.08x; officer = Lulu `ocZQ262SsZb9RIxcQBOj` and judge = Fena `BlgEcC0TfWpBak7FmvHW`, both at 1.06x. Caption colours: dad sky blue, officer yellow, judge orange.
- **Sound:** effects and two music tracks from ElevenLabs, small sounds synthesised, all timed to the picture, music ducked under the voice, about -14.5 LUFS. The last music section ends on a bar line so the loop runs on.
- Film, sounds and mix: `web/private/kids/` and `out/kids/`, both untracked.

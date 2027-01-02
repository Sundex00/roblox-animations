# Roblox-style character animations

Blender builds the character, Three.js animates it, and the result is shared as an interactive page or an MP4.

| Step | Command | Result |
| --- | --- | --- |
| Model | `npm run model` | `blender/character.blend`, `web/models/character.glb` |
| Preview | `npm run dev` | viewer on localhost:5173 |
| Check | `npm run check` | loop seams, feet through floor, foot sliding, viewer |
| Render | `npm run render -- Walk Wave` | `out/*.mp4` (`--size 1080x1920`, `--angle`, `--fps`, `--seconds`, `--sheet`) |

- **Change the character:** edit `blender/build_character.py`. It regenerates `character.blend`, so hand edits to the .blend are overwritten.
- **Add an animation:** add an entry to `web/js/clips.js`; its header explains the pose format.
- **Rig:** 15 body parts with Roblox R15 names plus a root. 1 unit = 1 stud. Legs use IK. Face shapes: blink, open mouth.

## Shorts (vertical story videos)

A living-room set and three R6-style characters (Dad, Mom, Kid), rendered at 1080x1920 with captions.

| Step | Command |
| --- | --- |
| Paint textures (clothes, hair, wood, fabric) | `npm run textures` |
| Build the set and cast in Blender | `npm run short:model` |
| Preview stills | `npm run short -- --stills 0.7,2.4 --size 540x960 --samples 8` |
| Render the video to `out/short.mp4` | `npm run short` |

- **Story, timing, cameras, captions, acting:** `web/js/short/film.js`
- **Expressions:** `web/js/short/face.js` (mouth, eyes and brows are drawn live)
- **Outfits and hair colours:** `blender/textures.py`; **hair shapes, props and room:** `blender/build_short.py`
- Rendering averages `--samples` passes per frame for soft shadows and depth of field. More is smoother and slower; `--resume` continues a stopped render.

### Longer shorts: school sets, own cast, voice-over

| Step | Command |
| --- | --- |
| Cast (`blender/cast.py`) and its character sheet | `npm run cast:textures`, `npm run cast:model` |
| School yard, exam room, hall, classroom, cafeteria, rooftop, props | `npm run school:textures`, `npm run school:model` |
| Render a film without captions | `npm run short -- --film cast/sheet --out name` |
| Small town: street, houses, bedroom, hallway, rooftop, hospital corridor, own cast and props | `npm run town:textures`, `npm run town:model` (preview: `--film town/sheet`) |
| Bright town: street, bank, station, kitchen, council, den, court, own cast and comedy props | `npm run kidtown:textures`, `npm run kidtown:model` (preview: `--film kidtown/sheet`) |
| Harbour town: street, square with a great clock in its paving, kitchen, own cast and props | `npm run harbour:textures`, `npm run harbour:model` (preview: `--film harbour/sheet`) |
| Retake the hero's ID photo on the file card (then rerun textures and model) | `npm run school:photo` |
| Find bodies inside each other, furniture or walls, and floating characters | `npm run check:film -- --film cast/sheet` |
| Add captions and sound (Remotion) | `npm run captions -- --video a.mp4 --audio a.wav --words a.words.json --out b.mp4` |

- A film can also use real mirrors (`MIRRORS`), flashlight beams (`beams`), more lamps (`LAMPS`), and its own sky or effects (`setup`). They are described at the top of `web/js/short/render.js`; `web/js/town/sheet.js` shows them.
- A film exports `frame(t)`, which returns the set, light, camera, cast poses and props for that moment. Reusable poses and expressions: `web/js/short/poses.js`.
- `--film private/...` loads from `web/private/`, which is not tracked: unpublished stories go there.
- `words.json` is a list of `[speaker, word, start, end]` in seconds.

Captions use Poppins (SIL Open Font License, `web/fonts/OFL.txt`).

## Setup on a new machine
Needs Node 22+, ffmpeg, Blender 5.3 on the PATH, `npm install`, and `npm install --prefix captions` for captions. Textures need Python with numpy and Pillow. Rendering also needs Playwright with Chromium.

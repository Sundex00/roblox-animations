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

## Setup on a new machine
Needs Node 22+, ffmpeg, Blender 5.3 on the PATH, and `npm install`. Rendering also needs Playwright with Chromium.

# Production methods

Tested on macOS with After Effects and Illustrator 2026.

## 1. Collect before you create

The brand's own material beats anything invented.

- Search the brand folder for old posts, PSDs and banners. `scripts/psd_layers.py` lists and extracts cut-outs without opening Photoshop.
- Look for a character, object or phrase the brand already uses. It is often the best hero for the film.
- Look for the user's own sound packs, overlays, grain, smoke and presets.
- Leave client, personal and financial folders alone.

## 2. Design still frames first

Finish one still per scene before animating anything, and show them.

1. Compose each scene as an SVG with one `<g id="name">` per moving part.
2. Run `scripts/svg_to_ai.jsx` to get an Illustrator file with a named layer per part.
3. Import into After Effects as **Composition - Retain Layer Sizes** (`ImportAsType.COMP_CROPPED_LAYERS`).

Illustrator ignores nested `<svg>` clipping. Clip or fit artwork yourself.

## 3. Choose the right kind of asset

| Need | Method |
|---|---|
| Object that rotates or catches moving light | Real 3D model (section 4) |
| Hero prop seen from one angle | AI-made render on transparency (section 5) |
| Text, interface, lines, charts | Illustrator or shape layers |
| Logo | The supplied vector, always |

Keep one look across all of them: same accent colour, same rim light, same materials.

## 4. Real 3D in After Effects

- `scripts/models/` builds bevelled extrusions, lathes, tubes and rounded boxes as `.glb`. Start from `example_icons.py`.
- `scripts/studio_lights.py` makes the reflection image. Without one, metal looks grey and dead.
- `scripts/model_scene.jsx` imports, places and lights the models.
- Light low first. Dark metal with bright edges looks expensive; even light looks cheap.
- Generous bevels matter more than detail. They are what catches the light.

## 5. AI-made props

Use the image tool the user prefers, in their own account, and only when they ask for it.

- Ask for four separate objects per sheet, wide spacing, no text, nothing cropped.
- Repeat the same material and lighting sentence in every prompt so sets match.
- Ask for transparency if the tool supports it. Otherwise use flat green and key it, then check glass and chrome for green spill.
- Never ask for real logos, real people or another studio's characters.

## 6. Flow between scenes

- One continuous flight or camera move beats separate slides.
- Keep the hero on one top layer for the whole film; let scenes travel past behind it.
- Give layers different speeds by depth. Near things leave first and fastest.
- End each scene on something that starts the next one.

## 7. Problems already solved

| Symptom | Cause and fix |
|---|---|
| "Invalid numeric result (divide by zero)" | A script read `.value` on a 3D model layer. Only set values |
| Popups while the user works | Scripts sent during playback. Send one at a time, only when idle |
| Script stops with no message | JavaScript debugger is on, or dialogs are open. Use `beginSuppressDialogs` |
| Empty result file | Curly quotes in the error text. Set the file encoding to UTF-8 |
| Children jump or tilt when parented | Use `setParentWithJump`, then set their position |
| Wrong branch chosen | ExtendScript reads `a ? b : c ? d : e` from the left. Add brackets |
| `setSpatialTangentsAtKey` fails | Give three values, even on 2D layers |
| Black patches on a model | Triangle winding disagrees with the normals |
| "Can not create a file" when rendering | Several renders started together. Use a folder per part and retry |
| Huge MP4 | Film grain. Cap the bitrate |

## 8. Working with the person

- Use the exact file they attach. Do not swap in another version of the logo.
- Confirm colours from what they say, not only from old posts.
- Show one finished shot or a set of stills before building a whole film.
- When they reject a look, change the method, not just the settings.

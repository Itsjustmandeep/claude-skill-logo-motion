---
name: logo-motion
description: Design and build professional logo animations (logo stings, intros, reveals, brand openers) in Adobe After Effects with Illustrator and Photoshop, from concept to rendered video with sound. Use when someone shares a logo and asks to animate it, wants a logo reveal, intro, outro or motion identity, asks for concepts for a logo animation, wants work in the style of @motionbyakash, or says an existing logo animation looks cheap. Not for captions, talking-head edits or explainer videos.
---

# Logo motion

Turn a logo into a short film in which a story object *becomes* the logo. Work in the real Adobe apps so the user gets an editable project.

Read `references/playbook.md` before choosing a concept: it holds the eight concept families, six story-to-logo transformations, timing tables, motion rules and effect recipes. Read `references/production.md` before building: it covers collecting assets, Illustrator layers, real 3D, AI-made props, scene flow and known After Effects problems with their fixes.

## Workflow

1. **Inspect.** Find the true vector (SVG, AI, PDF). Look at the brand's own posts for the full lockup, icon and accent colour. The supplied file may be only the wordmark. Open branding files only; leave client and private folders alone.
2. **Brief.** Establish what the brand does, how it should feel and where the animation plays. Infer what you can from the brand files; ask only what would change the work.
3. **Concept.** Write each idea as one sentence: "[object] does [action] and becomes [logo part]". Find the match shape. Reject any idea that would suit another brand. Offer three directions, unless the user has said to go ahead: then choose the strongest and say why.
4. **Collect and design.** Use the brand's own assets first. Make one still frame per scene and show them before animating.
5. **Prepare.** One named layer per letter and per icon part, as paths. Never trace a PNG when a vector exists.
6. **Block.** Place the finished logo first, then animate towards it. Rough timing for the whole piece before polish.
7. **Refine.** Ease every move, stagger, overlap, motion blur, a longer settle, a few accents, then light.
8. **Look at it.** Render frames across the whole timeline as a contact sheet, plus closer steps around the transformation. Fix what you see and repeat.
9. **Sound.** One hit on the transformation, soft movement sounds, a clean tail. Prefer real recordings.
10. **Deliver.** Editable .aep, a high-quality MP4, and extra sizes or a transparent version when needed.

## Driving After Effects on a Mac

`scripts/run_ae.sh file.jsx result.txt` runs a script in After Effects and prints what the script wrote to the result file. AppleScript only returns 0 (ran) or 1 (stopped), so scripts must write their results out.

- Check `app.project` first. Never close, overwrite or edit a project the user has open.
- New shape layers sit at the comp centre. Set position to `[0,0]` when drawing in comp coordinates.
- `comp.saveFrameToPng(time, File)` gives quick previews; it finishes asynchronously, so wait for the files. Frames keep transparency, so add a background layer.
- Adding a property to a shape group can invalidate earlier references. Fetch them again by match name.
- Use match names (`ADBE Vector Trim End`), not display names.

- Send scripts one at a time and never while the user is playing a preview.
- Only set transform values on 3D model layers; reading them can raise an error.

`scripts/letter_reveal.jsx` is a tested example of the two-colour chasing letter reveal. Set `OUT` at the top before running it.

## Quality bar

- You can point to the exact frame where story becomes logo.
- Nothing moves at constant speed; nothing starts together by accident.
- It reads at phone size and with the sound off.
- The last frame matches the supplied logo exactly. Compare them.
- Never copy another studio's scenes. Borrow craft, not concepts.
- Say what was checked and what was not. You cannot hear audio; report measurements only.

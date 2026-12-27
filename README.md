# Claude Skill: Logo Motion (Logo Animation)

A [Claude Code](https://claude.com/claude-code) skill that designs and builds logo animations in Adobe After Effects, from the first idea to a rendered video.

Give Claude a logo. It studies the shape and the brand, finds a story that can *become* that logo, and builds it as an editable After Effects project.

## What is inside

| File | Purpose |
|---|---|
| `SKILL.md` | The workflow Claude follows and the quality bar |
| `references/playbook.md` | Eight concept families, six story-to-logo transformations, timing, motion rules, effect recipes |
| `references/production.md` | Collecting assets, Illustrator layers, real 3D, AI-made props, scene flow, known problems and fixes |
| `scripts/run_ae.sh` | Runs a script in After Effects from the terminal |
| `scripts/letter_reveal.jsx` | Example: two-colour chasing letter reveal |
| `scripts/svg_to_ai.jsx` | SVG to Illustrator, one named layer per part |
| `scripts/psd_layers.py` | Lists and extracts PSD layers without Photoshop |
| `scripts/models/` | Builds glossy 3D icons as `.glb` files |
| `scripts/studio_lights.py` | Makes the reflection image that lights metal and glass |
| `scripts/model_scene.jsx` | Loads the 3D models into a lit After Effects scene |
| `scripts/render_parts.sh` | Renders in parallel parts, checks each one and joins them |

## Requirements

- Claude Code
- Adobe After Effects (tested with 2026)
- macOS for `run_ae.sh`. On Windows, run the `.jsx` files from **File > Scripts > Run Script File**.
- Python 3 with [Pillow](https://pypi.org/project/pillow/) for the Python tools
- Illustrator, Photoshop, Media Encoder and ffmpeg are useful but optional

If scripts cannot write files, turn on **Allow Scripts to Write Files and Access Network** in After Effects under **Settings > Scripting & Expressions**.

## Install

```bash
git clone https://github.com/Itsjustmandeep/claude-skill-logo-motion.git ~/.claude/skills/logo-motion
chmod +x ~/.claude/skills/logo-motion/scripts/*.sh
```

Start a new Claude Code session afterwards. To install for one project only, clone into `.claude/skills/logo-motion` inside that project.

## Use

```text
Here is my logo: ~/brand/logo.svg. Animate it for our YouTube intro.
```

```text
/logo-motion give me three concepts for this logo
```

A vector file (SVG, AI, PDF or EPS) gives the best result.

### Try the example

```bash
~/.claude/skills/logo-motion/scripts/run_ae.sh ~/.claude/skills/logo-motion/scripts/letter_reveal.jsx /tmp/letter_reveal.txt
```

It adds a composition named `letter_reveal` to the open project.

### Try real 3D icons

```bash
cd ~/.claude/skills/logo-motion/scripts
python3 models/example_icons.py /tmp/models
python3 studio_lights.py /tmp/studio.png
./run_ae.sh model_scene.jsx /tmp/model_scene.txt
```

## Limits

- Claude checks rendered frames, but cannot judge sound by ear. Listen before you publish.
- The playbook was written from still frames and transcripts, so its easing notes are partly interpretation.

## Credit

The craft notes come from studying the public work of motion designer Akash Goel, [@motionbyakash](https://www.youtube.com/@motionbyakash). Watch his channel; it is excellent. This project is independent and is not affiliated with or endorsed by him, Adobe, Anthropic or any brand mentioned. It contains none of his videos, images or project files.

## License

[MIT](LICENSE)

# Reel templates · numbered reel formats

Say **"make a reel in format 1"** and Claude picks that format, maps it to the numbered skills in
[video-editing-skills](https://github.com/sangramdeb90-art/video-editing-skills) and runs them on your local video.

![all formats](previews.png)

| # | Preview | Format | Look | Skills |
|---|---|---|---|---|
| **1** | <img src="formats/01_mono-gold-depth/preview.png" width="140"> | [Mono Gold Depth](formats/01_mono-gold-depth/README.md) | Black & white footage, giant yellow/white 3D words behind you, white 3D captions with yellow key words. | `004,006,010,147,173,174,091,105,139,030` |
| **2** | <img src="formats/02_mono-red-alert/preview.png" width="140"> | [Mono Red Alert](formats/02_mono-red-alert/README.md) | Black & white footage, red/white 3D words behind you, bold punch captions, camera shake on hits. | `004,006,010,147,173,174,099,105,115,140,139,030` |
| **3** | <img src="formats/03_warm-gold-luxe/preview.png" width="140"> | [Warm Gold Luxe](formats/03_warm-gold-luxe/README.md) | Warm sepia-mono footage, gold metallic captions, soft editorial serif, cinematic glow. | `004,006,010,149,173,144,146,174,093,105,030` |
| **4** | <img src="formats/04_neon-night/preview.png" width="140"> | [Neon Night](formats/04_neon-night/README.md) | Dark crushed colour grade, neon glow captions, RGB glitch hits, whip-zoom hook. | `004,006,010,148,145,144,107,132,096,105,139,030` |
| **5** | <img src="formats/05_punch-bold-color/preview.png" width="140"> | [Punch Bold Colour](formats/05_punch-bold-color/README.md) | Natural colour, big high-contrast word-by-word captions, pattern interrupt every 4 s, hook progress bar. | `004,006,010,147,108,136,115,099,105,139,030` |
| **6** | <img src="formats/06_myth-vs-fact/preview.png" width="140"> | [Myth vs Fact](formats/06_myth-vs-fact/README.md) | 3D card flip MYTH -> FACT, red cross / green check slams, 3D captions, whip hook. | `004,006,010,015,147,091,094,105,107,108,124,125,139,030` |
| **7** | <img src="formats/07_clean-tech-glass/preview.png" width="140"> | [Clean Tech Glass](formats/07_clean-tech-glass/README.md) | Natural colour, frosted-glass caption capsules, glass stat pills and counting numbers. | `004,006,010,148,095,105,138,128,139,030` |
| **8** | <img src="formats/08_kinetic-wall-hook/preview.png" width="140"> | [Kinetic Wall Hook](formats/08_kinetic-wall-hook/README.md) | Moody gym grade, full-screen kinetic word wall on the hook, elastic bounce captions, beat flashes. | `004,006,010,147,023,121,101,105,114,139,140,030` |

Previews are mock-ups drawn with the same fonts and 3D text engine (a stand-in presenter, not real footage).

## How to use
- **"Make a reel in format 1"**: Claude reads `TEMPLATES.json` -> `formats["1"]`, runs the skill list as one recipe with its overrides.
- **Tweak in words**: "format 2 but captions yellow", "format 1, background words NO EXCUSES then LEG DAY".
- **Mix**: "format 1 footage with format 6 myth cards" -> Claude merges the two skill lists.

## Install (Claude Code on your Mac)
```bash
git clone https://github.com/sangramdeb90-art/reel-templates ~/reel-templates
python3 ~/reel-templates/install.py      # adds the reel-formats skill to ~/.claude/skills
```
Needs the skills repo installed too (`python3 ~/video-editing-skills/install.py`). Formats 1-3 use skills 173-174 (added Dec 2026).

## Add your own format
Drop reference screenshots in `references/`, then ask Claude: "add format 9 from references/my-style.jpg". It appends to
`tools/build.py`, maps the look to skill numbers and regenerates previews, JSON and this table (`python3 tools/build.py`).

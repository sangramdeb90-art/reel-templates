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
| **9** | <img src="formats/09_split-stack-retention/preview.png" width="140"> | [Split Stack Retention](formats/09_split-stack-retention/README.md) | You on top, satisfying b-roll or gameplay underneath, phrase-jumping captions on the seam, a cut every few seconds. | `004,006,010,147,110,108,094,139,030` |
| **10** | <img src="formats/10_greenscreen-explainer/preview.png" width="140"> | [Green-Screen Explainer](formats/10_greenscreen-explainer/README.md) | Your screenshots, charts and photos fill the frame; you are cut out at the bottom corner, swapping sides with each new visual. | `004,006,010,148,175,095,139,030` |
| **11** | <img src="formats/11_video-essay-explainer/preview.png" width="140"> | [Video Essay Explainer](formats/11_video-essay-explainer/README.md) | One clean sans font, newspaper headline cut-outs, counting numbers and arrows that point at the evidence. | `004,006,010,148,022,135,128,134,102,105,139,030` |
| **12** | <img src="formats/12_static-talking-head/preview.png" width="140"> | [Static Talking Head](formats/12_static-talking-head/README.md) | One locked shot, no jump cuts, no b-roll: just you and calm lowercase caption blocks slightly off-centre. | `006,010,106,030` |
| **13** | <img src="formats/13_transformation-after-first/preview.png" width="140"> | [Transformation (After First)](formats/13_transformation-after-first/README.md) | Show the result in second one, then rewind: before/after collage, wipe slider, freeze-frame outline and shutter hits. | `004,010,147,123,049,113,114,141,101,105,030` |
| **14** | <img src="formats/14_documentary-cinematic/preview.png" width="140"> | [Documentary Cinematic](formats/14_documentary-cinematic/README.md) | Phone-first cinematic: one restrained film grade, slow push-ins, grain and glow, captions only where needed. | `004,006,010,149,022,025,032,106,105,030` |
| **15** | <img src="formats/15_beat-sync-montage/preview.png" width="140"> | [Beat-Sync Montage](formats/15_beat-sync-montage/README.md) | No talking: speed ramps locked to the beat, flash frames on drops, shake and motion blur, loops back to the start. | `116,114,115,143,109,030` |
| **16** | <img src="formats/16_pov-storytime/preview.png" width="140"> | [POV Storytime](formats/16_pov-storytime/README.md) | POV hook text up top, DM and comment pop-ups that drive the story, typewriter captions, loops back to the start. | `004,006,010,147,126,127,102,109,139,030` |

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
Needs the skills repo installed too (`python3 ~/video-editing-skills/install.py`). Formats 1-3 use skills 173-174 and format 10 uses 175 (added Dec 2026).

## Why formats 9-16
They follow the Shorts styles most cited as working in late 2026: split-screen "stack" edits for retention, green-screen
explainers with side swaps, video-essay graphics, calm static talking heads, after-first transformations, phone-first
cinematic/documentary looks, beat-synced montages and POV storytimes. Caption rules everywhere: bold sans, white with a
yellow accent, 2-5 words, kept out of the bottom 20% and right edge (skill 105). Sources:
[OpusClip: 11 editing aesthetics 2026](https://www.opus.pro/blog/editing-aesthetics-dominating-short-form-2026),
[Teleprompter: trending Shorts formats 2026](https://www.teleprompter.com/blog/trending-youtube-shorts),
[Blitzcut: caption style for Shorts 2026](https://blitzcutai.com/blog/best-caption-style-youtube-shorts-2026).

## Add your own format
Drop reference screenshots in `references/`, then ask Claude: "add format 9 from references/my-style.jpg". It appends to
`tools/build.py`, maps the look to skill numbers and regenerates previews, JSON and this table (`python3 tools/build.py`).

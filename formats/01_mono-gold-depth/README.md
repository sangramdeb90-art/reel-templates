# Format 1 · Mono Gold Depth

![preview](preview.png)

Black & white footage, giant yellow/white 3D words behind you, white 3D captions with yellow key words.

| | |
|---|---|
| Footage | Full black & white, high contrast, light grain and vignette (173). |
| Colours | accent `#FFD23F`, text `#FFFFFF`, footage `monochrome` |
| Fonts | Anton (147); captions Anton/Montserrat Black 3D extruded (091). |
| Text behind presenter | 1-2 huge 3D words per key moment, alternating yellow then white lines, placed BEHIND the presenter (174). |
| Captions | 3D extruded white captions, key words yellow, in the 72-82% safe band (091 + 105). |
| Motion | Background word pops in on the voice and holds about 2.5 s. |
| Sound | Quiet whoosh/pop on cuts (139). |
| Best for | Motivation, gym, discipline, myth-busting talking reels. |

## Skills (video-editing-skills)
`004, 006, 010, 147, 173, 174, 091, 105, 139, 030`

| Override | Value |
|---|---|
| `173.contrast` | `1.3` |
| `174.colors` | `#FFD23F,#FFFFFF` |
| `091.hl` | `#FFD23F` |

```bash
python3 "$VES/_core/ves.py" recipe 004,006,010,147,173,174,091,105,139,030 "<video>" --set 173.contrast=1.3 --set 174.colors=#FFD23F,#FFFFFF --set 091.hl=#FFD23F
```

Prompt: **"Make a reel in format 1"** (add the words you want behind you, e.g. "format 1, background words NO EXCUSES then DISCIPLINE").

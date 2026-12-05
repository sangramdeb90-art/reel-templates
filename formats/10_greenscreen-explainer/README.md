# Format 10 · Green-Screen Explainer

![preview](preview.png)

Your screenshots, charts and photos fill the frame; you are cut out at the bottom corner, swapping sides with each new visual.

| | |
|---|---|
| Footage | Visuals full-frame, you cut out with AI (no green screen) and parked bottom-left/right (175). |
| Colours | accent `#64D2FF`, text `#FFFFFF`, footage `your visuals` |
| Fonts | Clean tech modern (148). |
| Text behind presenter | Your images (study, chart, tweet, product). |
| Captions | Full-sentence frosted-glass capsule captions near the top so they never cover the visual focus (095 y=20). |
| Motion | New visual + side swap every 4-6 s with a quick slide (175). |
| Sound | Clean voice, soft pops on swaps. |
| Best for | Science-backed fitness claims, news, reacting to a post or study. |

## Skills (video-editing-skills)
`004, 006, 010, 148, 175, 095, 139, 030`

| Override | Value |
|---|---|
| `175.images` | `<img1.png|img2.png|...>` |
| `175.every` | `5` |
| `175.outline` | `10` |
| `095.y` | `20` |

```bash
python3 "$VES/_core/ves.py" recipe 004,006,010,148,175,095,139,030 "<video>" --set 175.images=<img1.png|img2.png|...> --set 175.every=5 --set 175.outline=10 --set 095.y=20
```

Prompt: **"Make a reel in format 10"** (add the words you want behind you, e.g. "format 10, background words NO EXCUSES then DISCIPLINE").

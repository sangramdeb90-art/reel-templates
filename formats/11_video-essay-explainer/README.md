# Format 11 · Video Essay Explainer

![preview](preview.png)

One clean sans font, newspaper headline cut-outs, counting numbers and arrows that point at the evidence.

| | |
|---|---|
| Footage | Original colour, light teal-orange (022 amount 0.5). |
| Colours | accent `#FF9F0A`, text `#FFFFFF`, footage `natural colour` |
| Fonts | Clean tech modern, one font throughout (148). |
| Text behind presenter | None. |
| Captions | Typewriter snap captions (102). |
| Motion | Headline cut-out (135), odometer stat (128), arrow tracker (134), one every 8-10 s. |
| Sound | Low music ducked under the voice if you add a track (142). |
| Best for | Deep-dive facts, history of a supplement, "why X happens". |

## Skills (video-editing-skills)
`004, 006, 010, 148, 022, 135, 128, 134, 102, 105, 139, 030`

| Override | Value |
|---|---|
| `022.amount` | `0.5` |

```bash
python3 "$VES/_core/ves.py" recipe 004,006,010,148,022,135,128,134,102,105,139,030 "<video>" --set 022.amount=0.5
```

Prompt: **"Make a reel in format 11"** (add the words you want behind you, e.g. "format 11, background words NO EXCUSES then DISCIPLINE").

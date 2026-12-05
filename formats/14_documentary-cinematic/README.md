# Format 14 · Documentary Cinematic

![preview](preview.png)

Phone-first cinematic: one restrained film grade, slow push-ins, grain and glow, captions only where needed.

| | |
|---|---|
| Footage | Teal-orange film grade (022 amount 0.6), 35 mm grain + halation (025), slow Ken Burns push (032). |
| Colours | accent `#F2C48D`, text `#FFFFFF`, footage `cinematic colour` |
| Fonts | Editorial (149). |
| Text behind presenter | None. |
| Captions | Minimal lowercase captions (106). |
| Motion | Slow push-ins only. |
| Sound | Natural sound, soft ambience. |
| Best for | Day-in-the-life, journeys, training montages with a voice-over. |

## Skills (video-editing-skills)
`004, 006, 010, 149, 022, 025, 032, 106, 105, 030`

| Override | Value |
|---|---|
| `022.amount` | `0.6` |

```bash
python3 "$VES/_core/ves.py" recipe 004,006,010,149,022,025,032,106,105,030 "<video>" --set 022.amount=0.6
```

Prompt: **"Make a reel in format 14"** (add the words you want behind you, e.g. "format 14, background words NO EXCUSES then DISCIPLINE").

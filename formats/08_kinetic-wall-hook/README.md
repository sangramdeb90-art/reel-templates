# Format 8 · Kinetic Wall Hook

![preview](preview.png)

Moody gym grade, full-screen kinetic word wall on the hook, elastic bounce captions, beat flashes.

| | |
|---|---|
| Footage | Moody dark gym grade (023), skin keeps colour. |
| Colours | accent `#FFD23F`, text `#FFFFFF`, footage `moody colour` |
| Fonts | Anton / Montserrat Black / Bebas mix (147). |
| Text behind presenter | Kinetic typography wall over a dimmed frame for the first line (121). |
| Captions | Elastic overshoot captions (101). |
| Motion | Beat flash frames on the drop (114). |
| Sound | Whoosh on the wall, boom on the drop (139, 140). |
| Best for | Hooks that need to stop the scroll, motivation. |

## Skills (video-editing-skills)
`004, 006, 010, 147, 023, 121, 101, 105, 114, 139, 140, 030`

| Override | Value |
|---|---|
| `121.start` | `0` |
| `121.dur` | `3` |

```bash
python3 "$VES/_core/ves.py" recipe 004,006,010,147,023,121,101,105,114,139,140,030 "<video>" --set 121.start=0 --set 121.dur=3
```

Prompt: **"Make a reel in format 8"** (add the words you want behind you, e.g. "format 8, background words NO EXCUSES then DISCIPLINE").

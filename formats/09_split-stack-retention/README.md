# Format 9 · Split Stack Retention

![preview](preview.png)

You on top, satisfying b-roll or gameplay underneath, phrase-jumping captions on the seam, a cut every few seconds.

| | |
|---|---|
| Footage | Original colour, 50/50 top-bottom stack (110 me=top); bottom = any looping b-roll, gameplay or satisfying clip. |
| Colours | accent `#FFD23F`, text `#FFFFFF`, footage `natural colour` |
| Fonts | Bold viral impact (147). |
| Text behind presenter | None. |
| Captions | White phrase captions with a jumping colour pill on the key word, sitting on the split line (094 y=50). |
| Motion | Pattern interrupt every ~4 s (108). |
| Sound | Pop on interrupts (139). |
| Best for | Storytime, facts, long explanations that need extra retention. |

## Skills (video-editing-skills)
`004, 006, 010, 147, 110, 108, 094, 139, 030`

| Override | Value |
|---|---|
| `110.me` | `top` |
| `110.with` | `<bottom clip: b-roll / gameplay>` |
| `094.y` | `50` |

```bash
python3 "$VES/_core/ves.py" recipe 004,006,010,147,110,108,094,139,030 "<video>" --set 110.me=top --set 110.with=<bottom clip: b-roll / gameplay> --set 094.y=50
```

Prompt: **"Make a reel in format 9"** (add the words you want behind you, e.g. "format 9, background words NO EXCUSES then DISCIPLINE").

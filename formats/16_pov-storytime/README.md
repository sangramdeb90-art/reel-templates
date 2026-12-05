# Format 16 · POV Storytime

![preview](preview.png)

POV hook text up top, DM and comment pop-ups that drive the story, typewriter captions, loops back to the start.

| | |
|---|---|
| Footage | Original colour. |
| Colours | accent `#34C759`, text `#FFFFFF`, footage `natural colour` |
| Fonts | Bold viral impact (147). |
| Text behind presenter | None. |
| Captions | Typewriter captions placed high (102 y=24) so pop-ups own the middle. |
| Motion | iMessage/DM pop-ups (126), comment-reply sticker (127), seamless loop (109). |
| Sound | Notification pops (139). |
| Best for | "POV: your coach sees your diet", storytimes, replying to comments. |

## Skills (video-editing-skills)
`004, 006, 010, 147, 126, 127, 102, 109, 139, 030`

| Override | Value |
|---|---|
| `102.y` | `24` |

```bash
python3 "$VES/_core/ves.py" recipe 004,006,010,147,126,127,102,109,139,030 "<video>" --set 102.y=24
```

Prompt: **"Make a reel in format 16"** (add the words you want behind you, e.g. "format 16, background words NO EXCUSES then DISCIPLINE").

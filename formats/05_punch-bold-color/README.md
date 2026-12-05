# Format 5 · Punch Bold Colour

![preview](preview.png)

Natural colour, big high-contrast word-by-word captions, pattern interrupt every 4 s, hook progress bar.

| | |
|---|---|
| Footage | Original colour, untouched. |
| Colours | accent `#FFE600`, text `#FFFFFF`, footage `natural colour` |
| Fonts | Bold viral impact (147). |
| Text behind presenter | None. |
| Captions | Punch captions, 1-3 words, yellow key word, thick outline (099). |
| Motion | Zoom/angle change every ~4 s (108), progress bar on the hook (136), shake on hits (115). |
| Sound | Pop on each interrupt (139). |
| Best for | Tips, lists, education, business reels. |

## Skills (video-editing-skills)
`004, 006, 010, 147, 108, 136, 115, 099, 105, 139, 030`

| Override | Value |
|---|---|
| `099.hl` | `#FFE600` |

```bash
python3 "$VES/_core/ves.py" recipe 004,006,010,147,108,136,115,099,105,139,030 "<video>" --set 099.hl=#FFE600
```

Prompt: **"Make a reel in format 5"** (add the words you want behind you, e.g. "format 5, background words NO EXCUSES then DISCIPLINE").

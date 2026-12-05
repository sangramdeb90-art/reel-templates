# Format 12 · Static Talking Head

![preview](preview.png)

One locked shot, no jump cuts, no b-roll: just you and calm lowercase caption blocks slightly off-centre.

| | |
|---|---|
| Footage | Original, untouched; only retakes removed (006), no silence chopping. |
| Colours | accent `#FFFFFF`, text `#FFFFFF`, footage `natural colour` |
| Fonts | Inter / Poppins regular (106 default). |
| Text behind presenter | None. |
| Captions | Minimal lowercase blocks of up to 6 words, a little above centre (106 max_words=6 y=62). |
| Motion | None on purpose: the honesty is the hook. |
| Sound | Voice only. |
| Best for | Personal stories, honest advice, confessions, coaching talk. |

## Skills (video-editing-skills)
`006, 010, 106, 030`

| Override | Value |
|---|---|
| `106.max_words` | `6` |
| `106.y` | `62` |

```bash
python3 "$VES/_core/ves.py" recipe 006,010,106,030 "<video>" --set 106.max_words=6 --set 106.y=62
```

Prompt: **"Make a reel in format 12"** (add the words you want behind you, e.g. "format 12, background words NO EXCUSES then DISCIPLINE").

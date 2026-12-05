# Format 3 · Warm Gold Luxe

![preview](preview.png)

Warm sepia-mono footage, gold metallic captions, soft editorial serif, cinematic glow.

| | |
|---|---|
| Footage | Warm-toned monochrome (173 tone=warm, low contrast) + halation glow (144). |
| Colours | accent `#E8C170`, text `#F7F1E3`, footage `warm monochrome` |
| Fonts | Editorial serif + clean sans (149). |
| Text behind presenter | One elegant gold word behind the presenter at the key line (174 colors gold/cream). |
| Captions | Gold metallic bevel captions (093) in the safe band. |
| Motion | Slow, no shake; light leak on the opening (146). |
| Sound | Soft risers only. |
| Best for | Mindset, lifestyle, premium coaching, storytelling. |

## Skills (video-editing-skills)
`004, 006, 010, 149, 173, 144, 146, 174, 093, 105, 030`

| Override | Value |
|---|---|
| `173.tone` | `warm` |
| `173.contrast` | `1.1` |
| `174.colors` | `#E8C170,#F7F1E3` |
| `174.font` | `playfair` |
| `174.upper` | `false` |

```bash
python3 "$VES/_core/ves.py" recipe 004,006,010,149,173,144,146,174,093,105,030 "<video>" --set 173.tone=warm --set 173.contrast=1.1 --set 174.colors=#E8C170,#F7F1E3 --set 174.font=playfair --set 174.upper=false
```

Prompt: **"Make a reel in format 3"** (add the words you want behind you, e.g. "format 3, background words NO EXCUSES then DISCIPLINE").

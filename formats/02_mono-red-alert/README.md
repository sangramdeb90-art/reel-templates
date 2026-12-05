# Format 2 · Mono Red Alert

![preview](preview.png)

Black & white footage, red/white 3D words behind you, bold punch captions, camera shake on hits.

| | |
|---|---|
| Footage | Black & white, crushed blacks (173 contrast 1.45, no tint). |
| Colours | accent `#FF3B30`, text `#FFFFFF`, footage `monochrome` |
| Fonts | Anton titles, Montserrat Black captions (147 accent red). |
| Text behind presenter | Red then white 3D words behind the presenter (174). |
| Captions | High-contrast punch captions, 1-3 words, key word red (099 + 105). |
| Motion | Impact shake + bass drop on the key claim (115 + 140). |
| Sound | Sub boom on the claim, whooshes on cuts. |
| Best for | "Stop doing this" warnings, hot takes, exposés. |

## Skills (video-editing-skills)
`004, 006, 010, 147, 173, 174, 099, 105, 115, 140, 139, 030`

| Override | Value |
|---|---|
| `147.accent` | `#FF3B30` |
| `173.contrast` | `1.45` |
| `174.colors` | `#FF3B30,#FFFFFF` |
| `099.hl` | `#FF3B30` |

```bash
python3 "$VES/_core/ves.py" recipe 004,006,010,147,173,174,099,105,115,140,139,030 "<video>" --set 147.accent=#FF3B30 --set 173.contrast=1.45 --set 174.colors=#FF3B30,#FFFFFF --set 099.hl=#FF3B30
```

Prompt: **"Make a reel in format 2"** (add the words you want behind you, e.g. "format 2, background words NO EXCUSES then DISCIPLINE").

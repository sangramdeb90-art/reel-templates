# Format 15 · Beat-Sync Montage

![preview](preview.png)

No talking: speed ramps locked to the beat, flash frames on drops, shake and motion blur, loops back to the start.

| | |
|---|---|
| Footage | Original colour, speed-ramped to the music (116). |
| Colours | accent `#FFFFFF`, text `#FFFFFF`, footage `natural colour` |
| Fonts | None needed. |
| Text behind presenter | None. |
| Captions | None. |
| Motion | Velocity warp (116), beat flash (114), impact shake (115), motion blur (143), seamless loop (109). |
| Sound | The track carries it. |
| Best for | Workout montages, PR attempts, car/gym b-roll edits. |

## Skills (video-editing-skills)
`116, 114, 115, 143, 109, 030`

| Override | Value |
|---|---|
| `116.music` | `<track.mp3>` |

```bash
python3 "$VES/_core/ves.py" recipe 116,114,115,143,109,030 "<video>" --set 116.music=<track.mp3>
```

Prompt: **"Make a reel in format 15"** (add the words you want behind you, e.g. "format 15, background words NO EXCUSES then DISCIPLINE").

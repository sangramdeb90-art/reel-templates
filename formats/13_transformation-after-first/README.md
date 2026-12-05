# Format 13 · Transformation (After First)

![preview](preview.png)

Show the result in second one, then rewind: before/after collage, wipe slider, freeze-frame outline and shutter hits.

| | |
|---|---|
| Footage | Original colour; opens on the "after" photo/clip. |
| Colours | accent `#FFD23F`, text `#FFFFFF`, footage `natural colour` |
| Fonts | Bold viral impact (147). |
| Text behind presenter | None. |
| Captions | Elastic bounce captions (101). |
| Motion | Then/now collage (123), before/after wipe (049), freeze-frame white outline (113), flash frames (114). |
| Sound | Camera shutter on reveals (141). |
| Best for | Body transformations, room/gym makeovers, progress updates. |

## Skills (video-editing-skills)
`004, 010, 147, 123, 049, 113, 114, 141, 101, 105, 030`

| Override | Value |
|---|---|
| `123.then` | `<before.jpg>` |
| `123.now` | `<after.jpg>` |
| `123.then_label` | `DAY 1` |
| `123.now_label` | `DAY 90` |
| `049.after` | `<after clip or photo>` |

```bash
python3 "$VES/_core/ves.py" recipe 004,010,147,123,049,113,114,141,101,105,030 "<video>" --set 123.then=<before.jpg> --set 123.now=<after.jpg> --set 123.then_label=DAY 1 --set 123.now_label=DAY 90 --set 049.after=<after clip or photo>
```

Prompt: **"Make a reel in format 13"** (add the words you want behind you, e.g. "format 13, background words NO EXCUSES then DISCIPLINE").

---
name: reel-formats
description: Numbered reel formats (format 1, format 2 ...). Use when the user says "make a reel in format N", "format N", names a format (e.g. Mono Gold Depth), or asks for a reel "like the B&W one with yellow 3D text behind me".
---

# Reel formats: pick a numbered template and run it

The library lives in the reel-templates repo (path in `~/.reel-templates-home`, written by install.py).
The editing engine is the video-editing-skills repo (path in `~/.video-editing-skills-home`).

## "Make a reel in format N"
1. Read `<templates>/TEMPLATES.json` -> `formats["N"]`. Open its `preview.png` to see the target look.
2. Find the video (ask only if none is named). Tell the user which format and skill numbers you are using.
3. Background words (skill 174): pick 3-6 short punchy phrases from the transcript (run 009/010 first), e.g.
   `--set '174.text=NO/EXCUSES@word:excuses|LEG DAY@word:leg'` ( `|` next card, `/` line break, `@` start time or word ).
   If the user gave the words, use theirs. Without text, 174 picks spoken words of 4+ letters automatically.
4. Preview first on the busiest 6-8 s: `python3 <ves>/_core/ves.py recipe <skills> "<video>" <sets> --preview 10-17 --still 3`,
   look at the PNG (face never covered by captions, text readable behind the head), then run the full recipe.
5. Word-level changes ("format 1 but red", "no background words") map to `--set` overrides or dropping a skill number.
   Mixing formats = merge both skill lists (the runner orders by pipeline stage).

## House rules (from the skills router)
Voice keeps its original level; SFX quiet; captions land on measured word timings; export 1080x1920 (030).

## Adding a format
When the user shares reference images: save them in `<templates>/references/`, describe the look (footage grade, colours,
fonts, where text sits, motion), map each element to skill numbers (SKILL_INDEX.json), append to `FORMATS` in
`tools/build.py` with a preview function, run `python3 tools/build.py`, then commit.

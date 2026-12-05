#!/usr/bin/env python3
"""Build the reel format library: formats/NN_slug/{format.json, README.md, preview.png}, TEMPLATES.json, README.md, previews.png.

  python3 tools/build.py              # everything
  python3 tools/build.py --no-images  # only JSON + README

Previews are drawn with the video-editing-skills engine (fonts, 3D text): set VES_HOME or keep both repos side by side.
To add a format: append a dict to FORMATS (next number), add a draw_<slug> preview function, re-run.
"""
import json, math, os, random, sys

ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
W, H = 1080, 1920

FORMATS = [
    dict(n=1, slug='mono-gold-depth', name='Mono Gold Depth',
         tagline='Black & white footage, giant yellow/white 3D words behind you, white 3D captions with yellow key words.',
         footage='Full black & white, high contrast, light grain and vignette (173).',
         palette={'accent': '#FFD23F', 'text': '#FFFFFF', 'footage': 'monochrome'},
         fonts='Anton (147); captions Anton/Montserrat Black 3D extruded (091).',
         background_text='1-2 huge 3D words per key moment, alternating yellow then white lines, placed BEHIND the presenter (174).',
         captions='3D extruded white captions, key words yellow, in the 72-82% safe band (091 + 105).',
         motion='Background word pops in on the voice and holds about 2.5 s.', sound='Quiet whoosh/pop on cuts (139).',
         best_for='Motivation, gym, discipline, myth-busting talking reels.',
         skills=['004', '006', '010', '147', '173', '174', '091', '105', '139', '030'],
         sets={'173.contrast': '1.3', '174.colors': '#FFD23F,#FFFFFF', '091.hl': '#FFD23F'}),
    dict(n=2, slug='mono-red-alert', name='Mono Red Alert',
         tagline='Black & white footage, red/white 3D words behind you, bold punch captions, camera shake on hits.',
         footage='Black & white, crushed blacks (173 contrast 1.45, no tint).',
         palette={'accent': '#FF3B30', 'text': '#FFFFFF', 'footage': 'monochrome'},
         fonts='Anton titles, Montserrat Black captions (147 accent red).',
         background_text='Red then white 3D words behind the presenter (174).',
         captions='High-contrast punch captions, 1-3 words, key word red (099 + 105).',
         motion='Impact shake + bass drop on the key claim (115 + 140).', sound='Sub boom on the claim, whooshes on cuts.',
         best_for='"Stop doing this" warnings, hot takes, exposés.',
         skills=['004', '006', '010', '147', '173', '174', '099', '105', '115', '140', '139', '030'],
         sets={'147.accent': '#FF3B30', '173.contrast': '1.45', '174.colors': '#FF3B30,#FFFFFF', '099.hl': '#FF3B30'}),
    dict(n=3, slug='warm-gold-luxe', name='Warm Gold Luxe',
         tagline='Warm sepia-mono footage, gold metallic captions, soft editorial serif, cinematic glow.',
         footage='Warm-toned monochrome (173 tone=warm, low contrast) + halation glow (144).',
         palette={'accent': '#E8C170', 'text': '#F7F1E3', 'footage': 'warm monochrome'},
         fonts='Editorial serif + clean sans (149).',
         background_text='One elegant gold word behind the presenter at the key line (174 colors gold/cream).',
         captions='Gold metallic bevel captions (093) in the safe band.',
         motion='Slow, no shake; light leak on the opening (146).', sound='Soft risers only.',
         best_for='Mindset, lifestyle, premium coaching, storytelling.',
         skills=['004', '006', '010', '149', '173', '144', '146', '174', '093', '105', '030'],
         sets={'173.tone': 'warm', '173.contrast': '1.1', '174.colors': '#E8C170,#F7F1E3', '174.font': 'playfair', '174.upper': 'false'}),
    dict(n=4, slug='neon-night', name='Neon Night',
         tagline='Dark crushed colour grade, neon glow captions, RGB glitch hits, whip-zoom hook.',
         footage='Colour, crushed blacks (145), glow on highlights (144).',
         palette={'accent': '#00E5FF', 'accent2': '#FF2E88', 'text': '#FFFFFF', 'footage': 'dark colour'},
         fonts='Clean tech sans (148).',
         background_text='None.',
         captions='Neon glow aura captions, cyan with pink key words (096).',
         motion='Whip-zoom hook in the first 3 s (107), RGB glitch on punchlines (132).', sound='Whoosh + shutter hits.',
         best_for='Night gym, cars, tech, hype edits.',
         skills=['004', '006', '010', '148', '145', '144', '107', '132', '096', '105', '139', '030'],
         sets={'096.hl': '#FF2E88'}),
    dict(n=5, slug='punch-bold-color', name='Punch Bold Colour',
         tagline='Natural colour, big high-contrast word-by-word captions, pattern interrupt every 4 s, hook progress bar.',
         footage='Original colour, untouched.',
         palette={'accent': '#FFE600', 'text': '#FFFFFF', 'footage': 'natural colour'},
         fonts='Bold viral impact (147).',
         background_text='None.',
         captions='Punch captions, 1-3 words, yellow key word, thick outline (099).',
         motion='Zoom/angle change every ~4 s (108), progress bar on the hook (136), shake on hits (115).',
         sound='Pop on each interrupt (139).', best_for='Tips, lists, education, business reels.',
         skills=['004', '006', '010', '147', '108', '136', '115', '099', '105', '139', '030'],
         sets={'099.hl': '#FFE600'}),
    dict(n=6, slug='myth-vs-fact', name='Myth vs Fact',
         tagline='3D card flip MYTH -> FACT, red cross / green check slams, 3D captions, whip hook.',
         footage='Original colour.',
         palette={'accent': '#34C759', 'accent2': '#FF3B30', 'text': '#FFFFFF', 'footage': 'natural colour'},
         fonts='Bold viral impact (147).',
         background_text='None.',
         captions='3D extruded captions (091) with jumping pill on the key word (094).',
         motion='Myth/fact card flip (124), cross/check slam (125), whip hook (107), interrupts (108).',
         sound='Whoosh/pop (139).', best_for='Fitness and nutrition myth-busting.',
         skills=['004', '006', '010', '015', '147', '091', '094', '105', '107', '108', '124', '125', '139', '030'], sets={}),
    dict(n=7, slug='clean-tech-glass', name='Clean Tech Glass',
         tagline='Natural colour, frosted-glass caption capsules, glass stat pills and counting numbers.',
         footage='Original colour, slight warmth.',
         palette={'accent': '#64D2FF', 'text': '#FFFFFF', 'footage': 'natural colour'},
         fonts='Clean tech modern (148).',
         background_text='None.',
         captions='Frosted-glass capsule captions (095).',
         motion='Glass stat pills (138), odometer counters (128).', sound='Subtle pops.',
         best_for='Data, science, product and app explainers.',
         skills=['004', '006', '010', '148', '095', '105', '138', '128', '139', '030'], sets={}),
    dict(n=8, slug='kinetic-wall-hook', name='Kinetic Wall Hook',
         tagline='Moody gym grade, full-screen kinetic word wall on the hook, elastic bounce captions, beat flashes.',
         footage='Moody dark gym grade (023), skin keeps colour.',
         palette={'accent': '#FFD23F', 'text': '#FFFFFF', 'footage': 'moody colour'},
         fonts='Anton / Montserrat Black / Bebas mix (147).',
         background_text='Kinetic typography wall over a dimmed frame for the first line (121).',
         captions='Elastic overshoot captions (101).', motion='Beat flash frames on the drop (114).',
         sound='Whoosh on the wall, boom on the drop (139, 140).', best_for='Hooks that need to stop the scroll, motivation.',
         skills=['004', '006', '010', '147', '023', '121', '101', '105', '114', '139', '140', '030'],
         sets={'121.start': '0', '121.dur': '3'}),
]


def folder(f):
    return f"formats/{f['n']:02d}_{f['slug']}"


def recipe_cmd(f):
    sets = ' '.join(f'--set {k}={v}' for k, v in f['sets'].items())
    return f"python3 \"$VES/_core/ves.py\" recipe {','.join(f['skills'])} \"<video>\"" + (f' {sets}' if sets else '')


# ------------------------------------------------------------------ previews

def engine():
    home = os.environ.get('VES_HOME') or os.path.join(os.path.dirname(ROOT), 'video-editing-skills')
    marker = os.path.expanduser('~/.video-editing-skills-home')
    if not os.path.isdir(home) and os.path.exists(marker):
        home = open(marker).read().strip()
    sys.path.insert(0, os.path.join(home, '_core'))
    from ves import gfx, common  # noqa
    return gfx, common


def scene(mono, tone=None, mood=1.0, seed=3):
    """Procedural gym-like backdrop + presenter silhouette. Returns (bg RGB, person RGBA, person mask L)."""
    from PIL import Image, ImageDraw, ImageFilter
    rnd = random.Random(seed)
    bg = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(bg)
    for y in range(H):
        k = y / H
        d.line([(0, y), (W, y)], fill=(int(48 + 40 * k), int(52 + 30 * k), int(62 + 18 * k)))
    d.rectangle([0, int(H * 0.72), W, H], fill=(70, 62, 58))
    d.polygon([(int(W * .62), 0), (W, 0), (W, int(H * .5)), (int(W * .8), int(H * .45))], fill=(150, 150, 140))   # window light
    for i in range(7):                                                   # racks, plates, lights
        x = rnd.randint(-40, W); w = rnd.randint(18, 40)
        d.rectangle([x, int(H * .18), x + w, int(H * .74)], fill=(28, 28, 32))
        d.ellipse([x - 60, int(H * .55), x + 70, int(H * .55) + 130], fill=(160, 40, 40) if i % 3 == 0 else (35, 35, 40))
    for i in range(5):
        x = rnd.randint(0, W); d.ellipse([x, 60, x + 120, 110], fill=(255, 235, 200))
    bg = bg.filter(ImageFilter.GaussianBlur(14))
    # presenter
    mask = Image.new('L', (W, H), 0); m = ImageDraw.Draw(mask)
    cx = W * 0.5
    m.ellipse([cx - 400, H * 0.60, cx + 400, H * 1.25], fill=255)          # shoulders/torso
    m.rounded_rectangle([cx - 330, H * 0.66, cx + 330, H], 160, fill=255)
    m.rectangle([cx - 75, H * 0.52, cx + 75, H * 0.66], fill=255)           # neck
    m.ellipse([cx - 165, H * 0.33, cx + 165, H * 0.57], fill=255)           # head
    mask = mask.filter(ImageFilter.GaussianBlur(2))
    person = Image.new('RGB', (W, H))
    p = ImageDraw.Draw(person)
    for y in range(H):
        k = y / H
        p.line([(0, y), (W, y)], fill=(int(92 - 40 * k), int(98 - 40 * k), int(112 - 40 * k)))   # tee, lit from above
    p.ellipse([cx - 165, H * 0.33, cx + 165, H * 0.57], fill=(196, 150, 120))                  # skin
    p.rectangle([cx - 75, H * 0.52, cx + 75, H * 0.64], fill=(176, 132, 104))
    p.chord([cx - 175, H * 0.315, cx + 175, H * 0.47], 180, 360, fill=(30, 24, 22))             # hair
    p.ellipse([cx - 90, H * 0.43, cx - 40, H * 0.455], fill=(40, 30, 28)); p.ellipse([cx + 40, H * 0.43, cx + 90, H * 0.455], fill=(40, 30, 28))
    p.arc([cx - 60, H * 0.475, cx + 60, H * 0.515], 20, 160, fill=(120, 60, 55), width=8)
    p.polygon([(cx - 75, H * 0.64), (cx, H * 0.70), (cx + 75, H * 0.64)], fill=(176, 132, 104))
    edge = mask.filter(ImageFilter.GaussianBlur(10)); rim = Image.eval(edge, lambda v: 255 if 40 < v < 215 else 0).filter(ImageFilter.GaussianBlur(4))
    person = Image.composite(Image.new('RGB', (W, H), (215, 220, 230)), person, Image.eval(rim, lambda v: v // 3))   # rim light
    person = person.filter(ImageFilter.GaussianBlur(1.5))
    if mono:
        from PIL import ImageOps, ImageEnhance
        def g(im):
            im = ImageEnhance.Contrast(ImageOps.grayscale(im)).enhance(1.35).convert('RGB')
            if tone == 'warm':
                im = Image.merge('RGB', [c.point(lambda v, a=a: min(255, int(v * a))) for c, a in zip(im.split(), (1.08, 1.0, 0.84))])
            return im
        bg, person = g(bg), g(person)
    elif mood < 1:
        from PIL import ImageEnhance
        bg = ImageEnhance.Brightness(ImageEnhance.Color(bg).enhance(0.6)).enhance(mood)
    return bg, person, mask


def compose(bg, person, mask, behind=None, front=None):
    from PIL import Image
    base = bg.convert('RGBA')
    if behind:
        base.alpha_composite(behind)
    out = Image.composite(person.convert('RGBA'), base, mask)
    if front:
        out.alpha_composite(front)
    return out


def stack_3d(gfx, lines, colors, font='anton', y=0.34, width=0.94, depth=16):
    from PIL import Image
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    imgs = []
    for i, ln in enumerate(lines):
        im = gfx.extrude(ln, font, 260, face=colors[i % len(colors)], depth=depth, outline=4)
        im = im.crop(im.getbbox())
        s = min(W * width / im.width, H * 0.17 / im.height)
        imgs.append(im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS))
    tot = sum(i.height * 1.04 for i in imgs); yy = H * y - tot / 2
    for im in imgs:
        gfx.place(lay, im, W / 2, yy + im.height * .52); yy += im.height * 1.04
    return lay


def caption(gfx, words, hl_idx, face='#FFFFFF', hl='#FFD23F', style='3d', font='anton', size=150, y=0.76):
    from PIL import Image
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    parts = []
    for i, w in enumerate(words):
        col = hl if i in hl_idx else face
        if style == '3d':
            parts.append(gfx.extrude(w, font, size, face=col, depth=8, outline=4))
        elif style == 'punch':
            parts.append(gfx.text_img(w, font, size, fill=col, stroke=10, stroke_fill='#000000'))
        elif style == 'neon':
            t = gfx.text_img(w, font, size, fill='#FFFFFF')
            parts.append(gfx.glow(t, radius=22, color=col, strength=3))
        elif style == 'gold':
            parts.append(gfx.metallic_text(w, font, size, base=col))
        else:
            parts.append(gfx.text_img(w, font, size, fill=col))
    gap = 24; tw = sum(p.width for p in parts) + gap * (len(parts) - 1)
    sc = min(1.0, W * 0.84 / tw); x = W / 2 - tw * sc / 2
    for p in parts:
        gfx.place(lay, p, x + p.width * sc / 2, H * y, scale=sc); x += (p.width + gap) * sc
    return lay


def badge(img, f, gfx):
    from PIL import Image
    t = gfx.text_img(f"FORMAT {f['n']} · {f['name'].upper()}", 'inter-bold', 34, fill='#FFFFFF')
    card = gfx.rounded(t.width + 40, t.height + 16, 22, (0, 0, 0, 170))
    card.alpha_composite(t, (20, 8))
    img.alpha_composite(card, (40, 40))
    return img


def draw(f, gfx):
    from PIL import Image, ImageDraw
    s = f['slug']
    if s == 'mono-gold-depth':
        bg, pe, m = scene(True)
        return compose(bg, pe, m, stack_3d(gfx, ['NO', 'EXCUSES'], ['#FFD23F', '#FFFFFF'], y=0.31),
                       caption(gfx, ['DISCIPLINE', 'BEATS', 'MOOD'], {0}))
    if s == 'mono-red-alert':
        bg, pe, m = scene(True, seed=5)
        return compose(bg, pe, m, stack_3d(gfx, ['STOP', 'THIS'], ['#FF3B30', '#FFFFFF'], y=0.31),
                       caption(gfx, ['THIS', 'KILLS', 'GAINS'], {1}, hl='#FF3B30', style='punch', font='montserrat-black'))
    if s == 'warm-gold-luxe':
        bg, pe, m = scene(True, tone='warm', seed=8)
        glow = Image.new('RGBA', (W, H), (255, 190, 110, 40))
        return compose(bg, pe, m, stack_3d(gfx, ['Patience'], ['#E8C170'], font='playfair', y=0.36, depth=10),
                       Image.alpha_composite(glow, caption(gfx, ['quiet', 'consistency'], {1}, face='#F7F1E3', hl='#E8C170', style='gold', font='playfair', size=100)))
    if s == 'neon-night':
        bg, pe, m = scene(False, mood=0.55, seed=11)
        fr = caption(gfx, ['NIGHT', 'SESSION', 'MODE'], {1}, face='#00E5FF', hl='#FF2E88', style='neon', font='rajdhani', size=130)
        d = ImageDraw.Draw(fr)
        for i in range(6):                                                    # glitch slices
            y = 300 + i * 190; d.rectangle([0, y, W, y + 6], fill=(255, 46, 136, 90) if i % 2 else (0, 229, 255, 90))
        return compose(bg, pe, m, None, fr)
    if s == 'punch-bold-color':
        bg, pe, m = scene(False, seed=2)
        fr = caption(gfx, ['3', 'MISTAKES', 'BEGINNERS', 'MAKE'], {1}, hl='#FFE600', style='punch', font='montserrat-black', size=105)
        d = ImageDraw.Draw(fr); d.rounded_rectangle([60, 250, W - 60, 272], 11, fill=(255, 255, 255, 60)); d.rounded_rectangle([60, 250, int(W * .55), 272], 11, fill='#FFE600')
        return compose(bg, pe, m, None, fr)
    if s == 'myth-vs-fact':
        bg, pe, m = scene(False, seed=4)
        fr = caption(gfx, ['CARBS', 'MAKE', 'YOU', 'FAT?'], {0}, hl='#FFD23F')
        card = gfx.rounded(620, 300, 36, (20, 20, 24, 225)); t = gfx.text_img('MYTH', 'anton', 150, fill='#FF3B30'); card.alpha_composite(t, (310 - t.width // 2, 70))
        gfx.place(fr, gfx.perspective(card, tilt_y=0.25), W / 2, H * 0.22)
        gfx.place(fr, gfx.cross_icon(170), W * 0.82, H * 0.13)
        return compose(bg, pe, m, None, fr)
    if s == 'clean-tech-glass':
        bg, pe, m = scene(False, seed=9)
        fr = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        cap = gfx.glass_card(760, 150, 75); t = gfx.text_img('Sleep 7-9 hours', 'inter-bold', 70); cap.alpha_composite(t, (380 - t.width // 2, 75 - t.height // 2))
        gfx.place(fr, cap, W / 2, H * 0.76)
        for i, (lab, val) in enumerate([('Recovery', '+23%'), ('Strength', '+11%')]):
            pill = gfx.glass_card(400, 120, 60); a = gfx.text_img(val, 'inter-extrabold', 56, fill='#64D2FF'); b = gfx.text_img(lab, 'inter-semibold', 36)
            pill.alpha_composite(a, (36, 60 - a.height // 2)); pill.alpha_composite(b, (60 + a.width, 60 - b.height // 2))
            gfx.place(fr, pill, W * (0.3 if i == 0 else 0.7), H * 0.2)
        return compose(bg, pe, m, None, fr)
    if s == 'kinetic-wall-hook':
        bg, pe, m = scene(False, mood=0.7, seed=6)
        fr = Image.new('RGBA', (W, H), (8, 8, 10, 175))
        ims = []
        for i, (w, fnt) in enumerate([('YOU', 'anton'), ('DON\'T NEED', 'montserrat-black'), ('MOTIVATION', 'bebas'), ('YOU NEED', 'anton'), ('A PLAN', 'montserrat-black')]):
            im = gfx.text_img(w, fnt, 200, fill='#FFD23F' if i % 3 == 2 else '#FFFFFF'); sc = W * .9 / im.width
            ims.append(im.resize((int(im.width * sc), int(im.height * sc))))
        tot = sum(i.height * .82 for i in ims); k = min(1, H * .7 / tot); y = H / 2 - tot * k / 2
        for im in ims:
            im = im.resize((int(im.width * k), int(im.height * k))); fr.alpha_composite(im, ((W - im.width) // 2, int(y))); y += im.height * .82
        return compose(bg, pe, m, None, fr)
    raise SystemExit(f'no preview for {s}')


def previews():
    from PIL import Image
    gfx, _ = engine()
    thumbs = []
    for f in FORMATS:
        img = badge(draw(f, gfx).convert('RGBA'), f, gfx)
        os.makedirs(os.path.join(ROOT, folder(f)), exist_ok=True)
        small = img.convert('RGB').resize((540, 960), Image.LANCZOS)
        small.save(os.path.join(ROOT, folder(f), 'preview.png'), optimize=True)
        thumbs.append(small.resize((270, 480), Image.LANCZOS))
    cols = 4; rows = math.ceil(len(thumbs) / cols)
    sheet = Image.new('RGB', (cols * 270 + (cols + 1) * 16, rows * 480 + (rows + 1) * 16), (18, 18, 20))
    for i, t in enumerate(thumbs):
        sheet.paste(t, (16 + (i % cols) * 286, 16 + (i // cols) * 496))
    sheet.save(os.path.join(ROOT, 'previews.png'), optimize=True)


# ------------------------------------------------------------------ docs

def write_docs():
    index = {'_how': 'User says "format N" -> formats[N]. Run its skills as one recipe with the video-editing-skills engine, '
                     'applying sets as --set id.param=value. Replace the example words with words from the actual video.',
             'skills_repo': 'https://github.com/sangramdeb90-art/video-editing-skills', 'formats': {}}
    for f in FORMATS:
        d = os.path.join(ROOT, folder(f)); os.makedirs(d, exist_ok=True)
        rec = {k: f[k] for k in ('n', 'slug', 'name', 'tagline', 'footage', 'palette', 'fonts', 'background_text', 'captions',
                                 'motion', 'sound', 'best_for', 'skills', 'sets')}
        rec.update(folder=folder(f), preview=f"{folder(f)}/preview.png", recipe=recipe_cmd(f),
                   prompts=[f"make a reel in format {f['n']}", f"format {f['n']}", f"{f['name'].lower()} style"])
        json.dump(rec, open(os.path.join(d, 'format.json'), 'w'), indent=2, ensure_ascii=False)
        index['formats'][str(f['n'])] = rec
        sets = '\n'.join(f'| `{k}` | `{v}` |' for k, v in f['sets'].items()) or '| (none) | |'
        open(os.path.join(d, 'README.md'), 'w').write(f"""# Format {f['n']} · {f['name']}

![preview](preview.png)

{f['tagline']}

| | |
|---|---|
| Footage | {f['footage']} |
| Colours | {', '.join(f'{k} `{v}`' for k, v in f['palette'].items())} |
| Fonts | {f['fonts']} |
| Text behind presenter | {f['background_text']} |
| Captions | {f['captions']} |
| Motion | {f['motion']} |
| Sound | {f['sound']} |
| Best for | {f['best_for']} |

## Skills (video-editing-skills)
`{', '.join(f['skills'])}`

| Override | Value |
|---|---|
{sets}

```bash
{recipe_cmd(f)}
```

Prompt: **"Make a reel in format {f['n']}"** (add the words you want behind you, e.g. "format {f['n']}, background words NO EXCUSES then DISCIPLINE").
""")
    json.dump(index, open(os.path.join(ROOT, 'TEMPLATES.json'), 'w'), indent=2, ensure_ascii=False)
    rows = '\n'.join(f"| **{f['n']}** | <img src=\"{folder(f)}/preview.png\" width=\"140\"> | [{f['name']}]({folder(f)}/README.md) | {f['tagline']} | `{','.join(f['skills'])}` |"
                     for f in FORMATS)
    open(os.path.join(ROOT, 'README.md'), 'w').write(f"""# Reel templates · numbered reel formats

Say **"make a reel in format 1"** and Claude picks that format, maps it to the numbered skills in
[video-editing-skills](https://github.com/sangramdeb90-art/video-editing-skills) and runs them on your local video.

![all formats](previews.png)

| # | Preview | Format | Look | Skills |
|---|---|---|---|---|
{rows}

Previews are mock-ups drawn with the same fonts and 3D text engine (a stand-in presenter, not real footage).

## How to use
- **"Make a reel in format 1"**: Claude reads `TEMPLATES.json` -> `formats["1"]`, runs the skill list as one recipe with its overrides.
- **Tweak in words**: "format 2 but captions yellow", "format 1, background words NO EXCUSES then LEG DAY".
- **Mix**: "format 1 footage with format 6 myth cards" -> Claude merges the two skill lists.

## Install (Claude Code on your Mac)
```bash
git clone https://github.com/sangramdeb90-art/reel-templates ~/reel-templates
python3 ~/reel-templates/install.py      # adds the reel-formats skill to ~/.claude/skills
```
Needs the skills repo installed too (`python3 ~/video-editing-skills/install.py`). Formats 1-3 use skills 173-174 (added Dec 2026).

## Add your own format
Drop reference screenshots in `references/`, then ask Claude: "add format 9 from references/my-style.jpg". It appends to
`tools/build.py`, maps the look to skill numbers and regenerates previews, JSON and this table (`python3 tools/build.py`).
""")


if __name__ == '__main__':
    write_docs()
    if '--no-images' not in sys.argv:
        previews()
    print(f'{len(FORMATS)} formats built')

#!/usr/bin/env python3
"""
video.py: makes a 30-60 second captioned vertical video (1080x1920 MP4) from a published study's chart cards.

  python3 tools/distribute/video.py SPEC.json OUT.mp4

SPEC is JSON:
  {"title": "<the study's published title>",
   "kicker": "Research",                                   (optional label above the title)
   "slides": [{"image": "path/to/chart-card.png", "caption": "<the published sentence for this chart>"}, ...],
   "url": "https://theeconomicnode.com/research/<slug>/"}

Every caption must be a sentence from the published page (PLAYBOOK.md): the video adds no claim. Frames are drawn in the
site's fonts and colours with headless Chrome (tools/cards/card.py), then joined with ffmpeg. No voice, no music: a
silent audio track is included because some platforms expect one. Captions are burned in, so it reads without sound.
"""
import html, json, math, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'cards'))
from card import INK, INK2, INK3, SOFT, BTC_BRAND, SERIF, SANS, SITE, FORBIDDEN, wordmark, shell, render  # noqa: E402

W, H, FPS = 1080, 1920, 30
MIN_TOTAL, MAX_TOTAL = 30, 60
FADE = 0.4


# Safe area for the platforms' own buttons and captions over a 9:16 video (founder, Dec 14, 2026: content was top-heavy
# with a large empty area below it). TikTok and Instagram Reels cover roughly the bottom 400 px and a column of buttons
# about 130 px wide on the right of the lower half; YouTube Shorts, Bluesky and X overlay less. Text and charts stay
# inside SAFE (top, right, bottom, left), and each frame's content is centred vertically within it.
SAFE = (210, 150, 380, 72)


def _safe_box(extra=''):
    t, r, b, l = SAFE
    return (f'position:absolute;top:{t}px;right:{r}px;bottom:{b}px;left:{l}px;display:flex;flex-direction:column;'
            f'justify-content:center;{extra}')


def _header(right=''):
    return (f'<div style="position:absolute;left:{SAFE[3]}px;top:110px">{wordmark(38)}</div>'
            + (f'<div style="position:absolute;right:{SAFE[3]}px;top:120px;font:500 30px/1 {SANS};color:{INK3}">{right}</div>'
               if right else ''))


def _footer():
    """A quiet footer in the band the platforms may cover: harmless where it is hidden, and it keeps the bottom of the
    frame from looking empty where it isn't (Bluesky, X)."""
    return (f'<div style="position:absolute;left:{SAFE[3]}px;right:{SAFE[3]}px;bottom:250px;border-top:2px solid #e3e1dc;'
            f'padding-top:26px;font:500 30px/1 {SANS};color:{INK3}">{html.escape(SITE["domain"])}</div>')


def frame_title(spec):
    kicker = html.escape(spec.get('kicker', 'Research'))
    return shell(W, H, f'''
<div style="position:absolute;inset:0;background:{SOFT}"></div>
<div style="position:absolute;left:0;top:0;bottom:0;width:14px;background:{BTC_BRAND}"></div>
{_header()}
<div style="{_safe_box(f'padding-left:24px')}">
  <div style="font:600 32px/1 {SANS};letter-spacing:.08em;text-transform:uppercase;color:{INK2}">{kicker}</div>
  <div style="margin-top:36px;font:600 92px/1.08 {SERIF};color:{INK};letter-spacing:-.01em;text-wrap:balance">{html.escape(spec["title"])}</div>
  <div style="margin-top:56px;font:500 36px/1 {SANS};color:{INK2}">{html.escape(SITE["domain"])}</div>
</div>''')


def frame_slide(slide, i, n):
    """The caption reads first, as the headline, with the chart under it; the pair is centred in the safe area on a soft
    background, the chart on a white card, so the frame is balanced whatever the caption's length."""
    img = 'file://' + os.path.abspath(slide['image'])
    words = len(slide['caption'].split())
    size = 60 if words <= 18 else 54 if words <= 28 else 48 if words <= 40 else 42
    img_h = 700 if words <= 28 else 600 if words <= 40 else 520
    return shell(W, H, f'''
<div style="position:absolute;inset:0;background:{SOFT}"></div>
{_header(f"{i} / {n}")}{_footer()}
<div style="{_safe_box('gap:56px')}">
 <div style="font:600 {size}px/1.25 {SANS};color:{INK};text-wrap:pretty;letter-spacing:-.005em">{html.escape(slide["caption"])}</div>
 <div style="background:#fff;border:1px solid #e3e1dc;border-radius:18px;padding:20px;box-shadow:0 2px 10px rgba(0,0,0,.05)">
  <img src="{img}" style="display:block;width:100%;height:auto;max-height:{img_h}px;object-fit:contain">
 </div>
</div>''')


def frame_end(spec):
    url = spec['url'].replace('https://', '')
    return shell(W, H, f'''
<div style="position:absolute;inset:0;background:{SOFT}"></div>
<div style="position:absolute;left:0;top:0;bottom:0;width:14px;background:{BTC_BRAND}"></div>
{_header()}
<div style="{_safe_box('padding-left:24px')}">
  <div style="font:600 76px/1.12 {SERIF};color:{INK};text-wrap:balance">Read the study, its methods and data</div>
  <div style="margin-top:48px;font:600 40px/1.3 {SANS};color:#1f5fae;word-break:break-all">{html.escape(url)}</div>
  <div style="margin-top:64px;font:400 30px/1.4 {SANS};color:{INK2}">Not financial advice. Charts and text CC BY 4.0.</div>
</div>''')


def durations(spec):
    """Seconds per frame: 4 s title, reading time per caption (about 2.6 words a second, 7 to 20 s), 5 s end card,
    scaled to land between 30 and 60 seconds in total."""
    slides = [min(20.0, max(7.0, len(s['caption'].split()) / 2.6 + 3)) for s in spec['slides']]
    total = 4 + sum(slides) + 5
    k = MAX_TOTAL / total if total > MAX_TOTAL else (MIN_TOTAL / total if total < MIN_TOTAL else 1)
    return [4 * k] + [d * k for d in slides] + [5 * k]


def check(spec):
    import re
    errs = []
    if not spec.get('title') or not spec.get('url', '').startswith(f'https://{SITE["domain"]}/'):
        errs.append('title and a url on our site are required')
    if not 1 <= len(spec.get('slides', [])) <= 4:
        errs.append('1 to 4 slides')
    for s in spec.get('slides', []):
        if not os.path.isfile(s.get('image', '')):
            errs.append(f'image not found: {s.get("image")}')
        if not s.get('caption'):
            errs.append('every slide needs its published caption')
    text = ' '.join([spec.get('title', '')] + [s.get('caption', '') for s in spec.get('slides', [])])
    errs += [f'"{m.group(0)}": {why}' for pat, why in FORBIDDEN for m in re.finditer(pat, text, re.I)]
    return errs


def make(spec, out):
    if errs := check(spec):
        sys.exit('Refused:\n  ' + '\n  '.join(errs))
    frames = [frame_title(spec)] + [frame_slide(s, i, len(spec['slides'])) for i, s in enumerate(spec['slides'], 1)] + [frame_end(spec)]
    durs = durations(spec)
    with tempfile.TemporaryDirectory() as d:
        pngs = []
        for i, doc in enumerate(frames):
            p = os.path.join(d, f'f{i}.png')
            render(doc, (W, H), p)
            pngs.append(p)
        cmd = ['ffmpeg', '-y', '-loglevel', 'error']
        for p, t in zip(pngs, durs):
            cmd += ['-loop', '1', '-framerate', str(FPS), '-t', f'{t:.2f}', '-i', p]
        total = sum(durs)
        cmd += ['-f', 'lavfi', '-t', f'{total:.2f}', '-i', 'anullsrc=channel_layout=stereo:sample_rate=44100']
        chains = [f'[{i}:v]scale={W}:{H},format=yuv420p,fade=t=in:st=0:d={FADE},fade=t=out:st={t - FADE:.2f}:d={FADE}[v{i}]'
                  for i, t in enumerate(durs)]
        filt = ';'.join(chains) + ';' + ''.join(f'[v{i}]' for i in range(len(durs))) + f'concat=n={len(durs)}:v=1:a=0[v]'
        cmd += ['-filter_complex', filt, '-map', '[v]', '-map', f'{len(durs)}:a', '-c:v', 'libx264', '-preset', 'medium',
                '-crf', '23', '-r', str(FPS), '-c:a', 'aac', '-b:a', '64k', '-shortest', '-movflags', '+faststart', out]
        subprocess.run(cmd, check=True)
    print(f'Wrote {out} ({W}x{H}, {sum(durs):.0f} s, {os.path.getsize(out) / 1e6:.1f} MB)')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    make(json.load(open(sys.argv[1], encoding='utf-8')), sys.argv[2])

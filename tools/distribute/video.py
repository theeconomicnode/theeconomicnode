#!/usr/bin/env python3
"""
video.py: makes a narrated, captioned vertical video (1080x1920 MP4, about 30-90 s) from a published study's chart cards.

  python3 tools/distribute/video.py SPEC.json OUT.mp4

SPEC is JSON:
  {"title": "<the study's published title>",
   "kicker": "Research",                                   (optional label above the title)
   "slides": [{"image": "path/to/chart-card.png", "caption": "<the published sentence for this chart>"}, ...],
   "url": "https://theeconomicnode.com/research/<slug>/",
   "summary": "<the study's published one-sentence finding>",   (optional; shown and read on the title card)
   "cover": "path/to/key-chart-card.png",                   (optional; the chart on the title card, default: first slide)
   "narrate": true}                                          (optional, default true when "summary" is set)

Every caption must be a sentence from the published page (PLAYBOOK.md): the video adds no claim. Frames are drawn in the
site's fonts and colours with headless Chrome (tools/cards/card.py), then joined with ffmpeg. Narrated videos (founder,
Dec 14, 2026) read exactly the words on screen (title, summary, each chart's caption) in the podcast's AI voice
(tools/media/tts.py), then a closing line that discloses the voice and gives the site; each frame stays up while its words
are read, and at least long enough to look at its chart. The text is burned in, so the video also works without sound.
No music. A thin progress bar runs along the top.
"""
import html, json, math, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'cards'))
from card import INK, INK2, INK3, SOFT, BTC_BRAND, SERIF, SANS, SITE, FORBIDDEN, wordmark, shell, render  # noqa: E402

W, H, FPS = 1080, 1920, 30
MIN_TOTAL, MAX_TOTAL = 30, 60          # silent videos
MAX_NARRATED = 90                       # narrated: measured after synthesis
# Founder, Dec 19, 2026 (release-process audit, item 3): estimate the narrated length before release and fail early. The
# voice reads about 1.9 words a second (#6, Dec 19, 2026: 173 words took 91 s, 154 words 77 s); 1.85 keeps a margin, and
# 85 s leaves room under the 90 s cap.
WPS_NARRATED = 1.85
EST_MAX_NARRATED = 85
MIN_FRAME = {'title': 4.5, 'slide': 6.0, 'end': 4.0}   # seconds a narrated frame stays up, at least
OUTRO = ('Read by an AI-generated voice from the published study. The full study, its data and its limitations are at '
         'theeconomicnode.com.')
FADE = 0.3


# Safe area for the platforms' own buttons and captions over a 9:16 video (founder, Dec 14, 2026: content was top-heavy
# with a large empty area below it). TikTok and Instagram Reels cover roughly the bottom 400 px and a column of buttons
# about 130 px wide on the right of the lower half; YouTube Shorts, Bluesky and X overlay less. Text and charts stay
# inside SAFE (top, right, bottom, left), and each frame's content is centred vertically within it.
SAFE = (210, 150, 380, 72)


def _safe_box(extra=''):
    t, r, b, l = SAFE
    return (f'position:absolute;top:{t}px;right:{r}px;bottom:{b}px;left:{l}px;display:flex;flex-direction:column;'
            f'justify-content:center;{extra}')


def _header(right='', voice=False):
    return (f'<div style="position:absolute;left:{SAFE[3]}px;top:110px">{wordmark(38)}</div>'
            + (f'<div style="position:absolute;left:{SAFE[3]}px;top:164px;font:500 24px/1 {SANS};color:{INK3}">'
               'AI-generated voice · published text</div>' if voice else '')
            + (f'<div style="position:absolute;right:{SAFE[3]}px;top:120px;font:500 30px/1 {SANS};color:{INK3}">{right}</div>'
               if right else ''))


def _footer():
    """A quiet footer in the band the platforms may cover: harmless where it is hidden, and it keeps the bottom of the
    frame from looking empty where it isn't (Bluesky, X)."""
    return (f'<div style="position:absolute;left:{SAFE[3]}px;right:{SAFE[3]}px;bottom:250px;border-top:2px solid #e3e1dc;'
            f'padding-top:26px;font:500 30px/1 {SANS};color:{INK3}">{html.escape(SITE["domain"])}</div>')


def frame_title(spec):
    """The first frame, which is the cover on TikTok and Instagram and a likely Shorts pick. Founder, Dec 15, 2026: covers
    always show the chart, in the layout of the model reel ("Does anyone price in bitcoin?"): orange rule along the top,
    wordmark, a small upper-case label, the title in the serif, then the study's key chart across the full width."""
    from card import LINE
    kicker = html.escape(spec.get('kicker', 'The finding'))
    summ = spec.get('summary')
    img = cover_image(spec)
    tsize = 58 if len(spec['title']) <= 70 else 52
    extra = (f'<div style="margin-top:28px;font:500 36px/1.34 {SANS};color:{INK2};text-wrap:pretty">'
             f'{html.escape(summ)}</div>') if summ else ''
    chart = (f'<img src="file://{os.path.abspath(img)}" style="display:block;width:100%;height:auto;max-height:100%;'
             f'object-fit:contain;object-position:top;border:1px solid {LINE};border-radius:12px;background:#fff">') if img else (
             f'<div style="font:500 36px/1 {SANS};color:{INK2}">{html.escape(SITE["domain"])}</div>')
    return shell(W, H, f'''
<div style="position:absolute;inset:0;background:#fff"></div>
<div style="position:absolute;left:0;top:0;right:0;height:12px;background:{BTC_BRAND}"></div>
{_header(voice=narrates(spec))}
<div style="position:absolute;left:{SAFE[3]}px;right:{SAFE[3]}px;top:250px;bottom:{SAFE[2]}px;display:flex;flex-direction:column;gap:40px">
  <div>
    <div style="font:600 30px/1.2 {SANS};letter-spacing:.06em;text-transform:uppercase;color:{INK2}">{kicker}</div>
    <div style="margin-top:22px;font:600 {tsize}px/1.12 {SERIF};color:{INK};letter-spacing:-.01em;text-wrap:balance">{html.escape(spec["title"])}</div>
    {extra}
  </div>
  <div style="flex:1;min-height:0;margin:0 -32px">{chart}</div>
</div>''')


def cover_image(spec):
    """The chart on the title card: spec "cover" (the study's key chart card), else the first slide's chart."""
    img = spec.get('cover') or next((sl.get('image') for sl in spec.get('slides', []) if sl.get('image')), None)
    return img if img and os.path.isfile(img) else None


def narrates(spec):
    return bool(spec.get('narrate', bool(spec.get('summary'))))


def frame_slide(slide, i, n, voice=False):
    """The caption reads first, as the headline, with the chart under it; the pair is centred in the safe area on a soft
    background, the chart on a white card, so the frame is balanced whatever the caption's length."""
    img = 'file://' + os.path.abspath(slide['image'])
    words = len(slide['caption'].split())
    size = 60 if words <= 18 else 54 if words <= 28 else 48 if words <= 40 else 42
    img_h = 700 if words <= 28 else 600 if words <= 40 else 520
    return shell(W, H, f'''
<div style="position:absolute;inset:0;background:{SOFT}"></div>
{_header(f"{i} / {n}", voice)}{_footer()}
<div style="{_safe_box('gap:56px')}">
 <div style="font:600 {size}px/1.25 {SANS};color:{INK};text-wrap:pretty;letter-spacing:-.005em">{html.escape(slide["caption"])}</div>
 <div style="background:#fff;border:1px solid #e3e1dc;border-radius:18px;padding:20px;box-shadow:0 2px 10px rgba(0,0,0,.05)">
  <img src="{img}" style="display:block;width:100%;height:auto;max-height:{img_h}px;object-fit:contain">
 </div>
</div>''')


def frame_end(spec):
    url = spec['url'].replace('https://', '')
    note = ('Narrated by an AI-generated voice from the published text. ' if narrates(spec) else '')
    return shell(W, H, f'''
<div style="position:absolute;inset:0;background:{SOFT}"></div>
<div style="position:absolute;left:0;top:0;bottom:0;width:14px;background:{BTC_BRAND}"></div>
{_header(voice=narrates(spec))}
<div style="{_safe_box('padding-left:24px')}">
  <div style="font:600 76px/1.12 {SERIF};color:{INK};text-wrap:balance">Read the study, its methods and data</div>
  <div style="margin-top:48px;font:600 40px/1.3 {SANS};color:#1f5fae;word-break:break-all">{html.escape(url)}</div>
  <div style="margin-top:64px;font:400 30px/1.4 {SANS};color:{INK2}">{note}Not financial advice. Charts and text CC BY 4.0.</div>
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
    text = ' '.join([spec.get('title', ''), spec.get('summary', '')] + [s.get('caption', '') for s in spec.get('slides', [])])
    errs += [f'"{m.group(0)}": {why}' for pat, why in FORBIDDEN for m in re.finditer(pat, text, re.I)]
    return errs


def frame_words(spec):
    """Words read aloud per frame (title and summary, each caption, the closing line), as narrate() reads them."""
    return ([(spec.get('title', '') + ' ' + spec.get('summary', '')).split()]
            + [s.get('caption', '').split() for s in spec.get('slides', [])] + [OUTRO.split()])


def estimate_narrated(spec):
    """Estimated seconds of the narrated video, without synthesising it."""
    kinds = ['title'] + ['slide'] * len(spec.get('slides', [])) + ['end']
    return sum(max(len(w) / WPS_NARRATED, MIN_FRAME[k]) for w, k in zip(frame_words(spec), kinds))


class OverCap(Exception):
    pass


def without_optional(spec):
    """The spec with its last slide marked optional removed, or None when no slide is optional. Founder, Dec 19, 2026:
    trimming only ever removes material the study's editor marked optional, never the finding or its qualification."""
    idx = [i for i, s in enumerate(spec.get('slides', [])) if s.get('optional')]
    if not idx or len(spec['slides']) <= 1:
        return None
    return {**spec, 'slides': [s for i, s in enumerate(spec['slides']) if i != idx[-1]]}


def narrate(spec, wav):
    """Reads each frame's words (tools/media/tts.py) into wav; returns the seconds each frame stays up."""
    import numpy as np
    sys.path.insert(0, os.path.join(HERE, '..', 'media'))
    import tts
    groups = ([('title', [{'kind': 'title', 'text': spec['title']}]
                + ([{'kind': 'para', 'text': spec['summary']}] if spec.get('summary') else []))]
              + [('slide', [{'kind': 'para', 'text': sl['caption']}]) for sl in spec['slides']]
              + [('end', [{'kind': 'outro', 'text': OUTRO}])])
    audio, durs = [], []
    for kind, blocks in groups:
        a, _, _ = tts.synthesize(blocks)
        need = int(MIN_FRAME[kind] * tts.RATE)
        if len(a) < need:
            a = np.concatenate([a, np.zeros(need - len(a), dtype=np.float32)])
        audio.append(a)
        durs.append(len(a) / tts.RATE)
    if sum(durs) > MAX_NARRATED:
        raise OverCap(f'narrated video: {sum(durs):.0f} s, over {MAX_NARRATED} s; use fewer or shorter published captions, '
                      'or mark a slide optional = true in distribution/media/<slug>.toml')
    pcm = np.clip(np.concatenate(audio), -1, 1).astype('<f4').tobytes()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(tts.RATE), '-ac', '1', '-i', '-',
                    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-ac', '2', wav], input=pcm, check=True)
    return durs


REFUSED = 3   # exit code when check() refuses the content (package.py stops on it; other failures are recorded)


def make(spec, out, spec_path=None):
    if errs := check(spec):
        print('Refused:\n  ' + '\n  '.join(errs), file=sys.stderr)
        sys.exit(REFUSED)
    while True:
        try:
            r = _make(spec, out)
            if spec_path:   # write back the slides actually used, so the post describes the video it carries
                with open(spec_path, 'w', encoding='utf-8') as f:
                    json.dump(spec, f, indent=2)
            return r
        except OverCap as e:
            shorter = without_optional(spec)
            if shorter is None:
                sys.exit(str(e))
            gone = next(x for x in spec['slides'] if x not in shorter['slides'])
            print(f'{e}: dropping the optional slide "{gone.get("caption", "")[:50]}..." and narrating again')
            spec = shorter


def _make(spec, out):
    voice = narrates(spec)
    frames = ([frame_title(spec)] + [frame_slide(s, i, len(spec['slides']), voice) for i, s in enumerate(spec['slides'], 1)]
              + [frame_end(spec)])
    with tempfile.TemporaryDirectory() as d:
        wav = os.path.join(d, 'voice.wav')
        durs = narrate(spec, wav) if voice else durations(spec)
        pngs = []
        for i, doc in enumerate(frames):
            p = os.path.join(d, f'f{i}.png')
            render(doc, (W, H), p)
            pngs.append(p)
        cmd = ['ffmpeg', '-y', '-loglevel', 'error']
        for p, t in zip(pngs, durs):
            cmd += ['-loop', '1', '-framerate', str(FPS), '-t', f'{t:.3f}', '-i', p]
        total = sum(durs)
        if voice:
            cmd += ['-i', wav]
        else:
            cmd += ['-f', 'lavfi', '-t', f'{total:.2f}', '-i', 'anullsrc=channel_layout=stereo:sample_rate=44100']
        chains = [f'[{i}:v]scale={W}:{H},format=yuv420p,setsar=1,{f"fade=t=in:st=0:d={FADE}," if i else ""}fade=t=out:st={t - FADE:.3f}:d={FADE}[v{i}]'
                  for i, t in enumerate(durs)]   # no fade-in on the first frame: it is the cover (TikTok, Instagram), never black
        # Progress along the top: a bar that slides in from the left. drawbox can't do it: its size is fixed when the video
        # starts (its "t" is the line thickness, not the time), so the bar stood full width, and ffmpeg 6.1 refuses it.
        filt = (';'.join(chains) + ';' + ''.join(f'[v{i}]' for i in range(len(durs))) + f'concat=n={len(durs)}:v=1:a=0[c];'
                f'color=c=0xF7931A:s={W}x10:r={FPS}:d={total:.3f}[b];'
                f"[c][b]overlay=x='-W+W*t/{total:.3f}':y=0:eof_action=pass,format=yuv420p[v]")
        cmd += ['-filter_complex', filt, '-map', '[v]', '-map', f'{len(durs)}:a', '-c:v', 'libx264', '-preset', 'medium',
                '-tune', 'stillimage', '-crf', '22', '-r', str(FPS), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k',
                '-shortest', '-movflags', '+faststart', out]
        subprocess.run(cmd, check=True)
    print(f'Wrote {out} ({W}x{H}, {sum(durs):.0f} s, {"narrated" if voice else "silent"}, {os.path.getsize(out) / 1e6:.1f} MB)')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding='utf-8') as f:
        make(json.load(f), sys.argv[2], sys.argv[1])

#!/usr/bin/env python3
"""
thumbnail.py: the chart thumbnail for a YouTube upload (founder, Dec 15, 2026: thumbnails always show the study's chart,
never a text frame).

  python3 tools/distribute/thumbnail.py POST_DIR       write POST_DIR/thumb.png from the post's study key chart

The thumbnail is the study's key chart card (studies/<slug>/cards/<key chart>.png, the same card the posts use) centred
on a 1280x720 canvas in the site's soft background. publish.py sets it with thumbnails.set after each YouTube upload;
a post's own [video] thumbnail = "<file>" wins over the key chart. Vertical videos also open on the key chart
(video.py title card), so TikTok, Instagram and Shorts covers show it too.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SIZE = (1280, 720)
SOFT = (245, 244, 240)
SITE_DOMAIN = 'theeconomicnode.com'


def study_slug(source):
    m = re.search(r'/research/([^/]+)/?', source or '')
    return m.group(1) if m else None


def key_card(slug):
    """Path of the study's key chart card, or None."""
    sd = os.path.join(ROOT, 'studies', slug or '')
    try:
        st = json.load(open(os.path.join(sd, 'study.json'), encoding='utf-8'))
    except (OSError, ValueError):
        return None
    files = [(st.get('key_chart') or {}).get('file')] + [c.get('file') for c in st.get('charts', []) if not c.get('page_only')]
    for f in files:
        if f:
            p = os.path.join(sd, 'cards', os.path.splitext(os.path.basename(f))[0] + '.png')
            if os.path.isfile(p):
                return p
    return None


def source_image(post_dir, video, source):
    """The image the thumbnail is made from: the post's own [video] thumbnail, else the study's key chart card."""
    own = (video or {}).get('thumbnail')
    if own:
        p = os.path.join(post_dir, own)
        return p if os.path.isfile(p) else None
    return key_card(study_slug(source))


def make(image, out):
    from PIL import Image
    src = Image.open(image).convert('RGB')
    canvas = Image.new('RGB', SIZE, SOFT)
    pad = 28
    k = min((SIZE[0] - 2 * pad) / src.width, (SIZE[1] - 2 * pad) / src.height)
    im = src.resize((max(1, round(src.width * k)), max(1, round(src.height * k))), Image.LANCZOS)
    canvas.paste(im, ((SIZE[0] - im.width) // 2, (SIZE[1] - im.height) // 2))
    canvas.save(out, 'PNG')
    return out


def chart_source(image, source):
    """The study's own chart (outputs/<name>.svg: drawn for phones, close to square) for a card image, else the image."""
    slug = study_slug(source)
    stem = os.path.splitext(os.path.basename(image))[0]
    svg = os.path.join(ROOT, 'studies', slug or '', 'outputs', stem + '.svg')
    return svg if slug and os.path.isfile(svg) else image


def study_title(source):
    try:
        reg = json.load(open(os.path.join(ROOT, 'studies.json'), encoding='utf-8'))
        return next((s.get('title') for s in reg.get('studies', []) if s.get('slug') == study_slug(source)), None)
    except (OSError, ValueError):
        return None


def portrait(image, out, size=(1080, 1350), source=None, link=None, kicker='The finding'):
    """A 4:5 Instagram image in the layout of the founder's model reel ("Does anyone price in bitcoin?", Dec 15, 2026):
    orange rule along the top, wordmark, a small upper-case label, the study title in the serif, then the study's own
    chart across the full width, and the short link at the bottom; inside the centre 3:4 the grid tile shows. Drawn with
    the site's card renderer (headless Chrome); without Chrome, the chart is centred on the canvas instead."""
    try:
        return _portrait_card(chart_source(image, source), out, size, study_title(source), link, kicker)
    except (SystemExit, Exception) as e:   # noqa: BLE001: fall back to the plain layout, never lose the post
        print(f'  portrait card not drawn ({str(e)[:120]}); plain layout used')
    from PIL import Image
    src = Image.open(image).convert('RGB')
    canvas = Image.new('RGB', size, SOFT)
    box = (size[0] * 0.86, size[1] * 0.9)
    k = min(box[0] / src.width, box[1] / src.height)
    im = src.resize((max(1, round(src.width * k)), max(1, round(src.height * k))), Image.LANCZOS)
    canvas.paste(im, ((size[0] - im.width) // 2, (size[1] - im.height) // 2))
    canvas.save(out, 'PNG')
    return out


def _portrait_card(image, out, size, title, link, kicker):
    import html
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'cards'))
    from card import INK, INK2, INK3, LINE, BTC_BRAND, SERIF, SANS, wordmark, shell, render
    w, h = size
    side = 60                                     # clear of the 3:4 grid crop (about 34 px a side)
    head = (f'<div style="font:600 28px/1.2 {SANS};letter-spacing:.06em;text-transform:uppercase;color:{INK2}">'
            f'{html.escape(kicker)}</div>'
            f'<div style="margin-top:18px;font:600 {56 if len(title) <= 60 else 48}px/1.12 {SERIF};color:{INK};'
            f'letter-spacing:-.01em;text-wrap:balance">{html.escape(title)}</div>') if title else ''
    body = f'''
<div style="position:absolute;inset:0;background:#fff"></div>
<div style="position:absolute;left:0;top:0;right:0;height:12px;background:{BTC_BRAND}"></div>
<div style="position:absolute;left:{side}px;top:64px">{wordmark(36)}</div>
<div style="position:absolute;left:{side}px;right:{side}px;top:150px;bottom:100px;display:flex;flex-direction:column;gap:36px">
  <div>{head}</div>
  <div style="flex:1;min-height:0;display:flex;align-items:flex-start;justify-content:center">
    <img src="file://{os.path.abspath(image)}" style="display:block;width:100%;height:auto;max-height:100%;object-fit:contain;
      border:1px solid {LINE};border-radius:12px">
  </div>
</div>
<div style="position:absolute;left:{side}px;right:{side}px;bottom:44px;font:500 28px/1 {SANS};color:{INK3}">
  {html.escape(link or SITE_DOMAIN)}</div>'''
    render(shell(w, h, body), size, out)
    if not os.path.isfile(out):
        raise RuntimeError('renderer wrote nothing')
    return out


def for_post(post_dir, video, source, out):
    """Writes the chart thumbnail for a post to out; returns out, or None when no chart is found."""
    img = source_image(post_dir, video, source)
    return make(img, out) if img else None


if __name__ == '__main__':
    import tomllib
    d = sys.argv[1]
    data = tomllib.load(open(os.path.join(d, 'post.toml'), 'rb'))
    out = for_post(d, data.get('video'), data.get('source'), os.path.join(d, 'thumb.png'))
    print(out or 'no chart found')
    sys.exit(0 if out else 1)

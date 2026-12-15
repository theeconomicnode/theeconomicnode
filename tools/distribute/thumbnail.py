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
    files = [(st.get('key_chart') or {}).get('file')] + [c.get('file') for c in st.get('charts', [])]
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


def portrait(image, out, size=(1080, 1350), side=0.07):
    """A chart image centred on a 4:5 canvas for Instagram (founder, Dec 15, 2026: landscape charts were cropped in the
    grid). The chart stays clear of the side bands that Instagram's 3:4 grid tile cuts off."""
    from PIL import Image
    src = Image.open(image).convert('RGB')
    canvas = Image.new('RGB', size, SOFT)
    box = (size[0] * (1 - 2 * side), size[1] * 0.9)
    k = min(box[0] / src.width, box[1] / src.height)
    im = src.resize((max(1, round(src.width * k)), max(1, round(src.height * k))), Image.LANCZOS)
    canvas.paste(im, ((size[0] - im.width) // 2, (size[1] - im.height) // 2))
    canvas.save(out, 'PNG')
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

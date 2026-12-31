#!/usr/bin/env python3
"""
postcards.py: big-number cards for queued bank posts (founder, Dec 20, 2026: the reader simulation found a card with one
big number and one plain line stopped 10 of 12 readers, a text-only post 0.6; distribution/READING-ORDER.md "Social posts").

  python3 tools/distribute/postcards.py build [NAME ...]   render every card in distribution/postcards.toml (or only the named ones) and attach it
  python3 tools/distribute/postcards.py check      every card file exists, its numbers are on the published page
  python3 tools/distribute/postcards.py layout NAME   which picture layouts fit this card's finding, the one to use first

Vary the layout (founder, December 24, 2026: "continue varying chart design as long as it's still clear"; three cards in a row
were the same two bars). card.py LAYOUTS is the pool of approved layouts; `fits` says which of them can draw a card's
finding, and a new card takes one that neither of the two carded posts before it (by send time) nor its study's last card
used, when one fits. check warns on a repeat, and fails for posts due from January 4, 2027 (the cards queued and reviewed
before the rule are left as they are).

Each [[card]] in distribution/postcards.toml names a queued post (id), its study (slug) and the card's sentence (the post's own
claim: a plain-sentence card, social voice rule S4); with a `number` and `caveat` it is the older big-number discovery card.
With `picture` ("dots" or "bars"), `title`, `sub`, `limit` and [[card.rows]] it is a PICTURE card: the post's own numbers drawn as
a picture (founder, December 23, 2026: "the graphic should be the most interesting part of the post"). New cards are picture
cards whenever the post has two or three figures to compare; a plain-sentence card is for a post with no figure to draw. build renders the PNG with tools/cards/card.py (the discovery card), writes it to the post folder (card.png, what
Bluesky, Nostr and X upload) and to static/social/<name>.png (the public address https://theeconomicnode.com/social/<name>.png
that Instagram and Threads fetch; the site build copies static/), and sets the post's image to it. Figures on a card must be on
the study's published page (the same rule as bank cards). The founder approves every card in the post pull request.
"""
import datetime as dt, os, re, sys, tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'cards'))
SITE = 'https://theeconomicnode.com'
MANIFEST = os.path.join(ROOT, 'distribution', 'postcards.toml')


def load():
    return tomllib.load(open(MANIFEST, 'rb')).get('card', []) if os.path.isfile(MANIFEST) else []


def spec_of(c):
    import bank
    sd = bank.study_dir(c['slug'])
    import json
    st = json.load(open(os.path.join(sd, 'study.json'), encoding='utf-8'))
    if c.get('picture'):   # a picture card: the post's own numbers as dots or bars (card.py picture_card)
        return {k: c.get(k) for k in ('title', 'sub', 'picture', 'scale', 'whole', 'total', 'each', 'rows', 'limit')} | {
            'source': c.get('source') or st.get('title') or c['slug'], 'url': f'{SITE}/research/{c["slug"]}/'}
    return {'number': c.get('number'), 'sentence': c['sentence'], 'caveat': c.get('caveat'),
            'title': c.get('title') or st.get('title') or c['slug'], 'version': st.get('version'),
            'url': f'{SITE}/research/{c["slug"]}/'}


def problems(c):
    import bank
    E = []
    page = bank.page_text(c['slug'])
    texts = {k: c.get(k) for k in ('number', 'sentence', 'caveat', 'title', 'sub', 'limit', 'each')}
    for i, r in enumerate(c.get('rows') or []):
        texts[f'row {i + 1}'] = f'{r.get("label", "")} {r.get("big", "")} {r.get("small", "")}'
    for k, v in texts.items():
        if not v or (k == 'title' and not c.get('picture')):
            continue
        miss = bank.missing_numbers(v, page)
        if miss:
            E.append(f'{c["id"]}: {k} has figures not on the published page: {", ".join(miss)}')
    return E


def vague_title(c):
    """Warning (founder, Dec 31, 2026): a picture card's bold title is the most interesting finding in plain words, not a
    vague hedge ("A few extra amounts sat on round numbers"); a figure inside the hedge ("like $50") does not rescue it."""
    t = c.get('title') or ''
    if c.get('picture') and re.match(r'\s*(a few|a handful|some|several|a little|slightly|a bit)\b', t, re.I):
        return [f'{c["id"]}: title "{t[:60]}" is a vague hedge; the bold line is the most interesting finding in plain words']
    return []


def mismatches(c):
    """Warnings (social voice audit, Dec 20, 2026): a card repeats its post's own claim. Simulated readers noticed a card
    whose big figure was not in the post under it and trusted neither. Every figure in the card's big line must be in the
    post's first part."""
    import tomllib
    p = os.path.join(ROOT, 'distribution', 'queue', c['id'], 'post.toml')
    if not os.path.isfile(p):
        return []
    parts = tomllib.load(open(p, 'rb')).get('parts') or [{}]
    text = parts[0].get('text', '')
    fig = re.compile(r'\d[\d,.]*%?')
    said = {n.rstrip('.,') for n in fig.findall(text)}   # whole figures: "2%" is not in a post that only says "22%"
    big = ' '.join([c.get('number') or ''] + [str(r.get('big', '')) for r in c.get('rows') or []])
    miss = [n for n in (x.rstrip('.,') for x in fig.findall(big)) if n not in said]
    return [f'{c["id"]}: the card\'s big line has {", ".join(miss)}, which the post\'s first part does not say; a card repeats '
            'the post\'s own claim (PLAYBOOK 7f rule 7)'] if miss else []


VARIETY_FROM = '2027-01-04'   # posts due from this day (UTC) fail on a repeated layout; earlier ones only warn


def layout_of(c):
    return c.get('picture') or ('number' if c.get('number') else 'sentence')


def fits(c):
    """The approved layouts (card.py LAYOUTS) that can draw this card's finding, by its shape. A count out of a whole
    (`whole`, `total`, or already dots) is "parts": dots when it is out of 100 or a small total, or bars or columns with
    the whole as the scale. Anything else is two to four things, or one thing in two periods, on one scale: bars,
    columns, or units when every figure is a whole count up to 100."""
    import card as C
    rows = c.get('rows') or []
    vals = [float(r.get('value', 0)) for r in rows]
    if c.get('total'):
        opts = ['dots']
    elif c.get('whole') or c.get('picture') == 'dots':
        opts = (['dots'] if float(c.get('scale') or 100) == 100 else []) + ['bars', 'columns']
    else:
        opts = ['bars', 'columns'] + (['units'] if vals and all(v == int(v) and 1 <= v <= 100 for v in vals) else [])
    return [k for k in opts if C.LAYOUTS[k]['rows'][0] <= len(rows) <= C.LAYOUTS[k]['rows'][1]]


def _due(c):
    for base in ('queue', 'held'):
        p = os.path.join(ROOT, 'distribution', base, c['id'], 'post.toml')
        if os.path.isfile(p):
            return str(tomllib.load(open(p, 'rb')).get('scheduled') or '')
    return ''


def pick(c, cards=None):
    """(layouts to choose from, best first; the layouts of the two carded posts sent just before this one; the layout of
    this study's card before it). Best = fits the finding and was used by none of those; if every fitting layout was,
    then any but the one straight before."""
    cards = load() if cards is None else cards
    when = _due(c)
    before = sorted(((_due(o), o) for o in cards if o is not c and _due(o) and (not when or _due(o) < when)), key=lambda t: t[0])
    last2 = [layout_of(o) for _, o in before[-2:]]
    same = [layout_of(o) for _, o in before if o['slug'] == c['slug']][-1:]
    opts = fits(c)
    best = [k for k in opts if k not in last2 + same] or [k for k in opts if k not in last2] or [k for k in opts if k not in last2[-1:]] or opts
    return best, last2, same


def variety(c, cards=None):
    """('FAIL' or 'warn', message) when a picture card repeats a layout it had no need to repeat; else None."""
    if not c.get('picture') or _due(c)[:10] < dt.date.today().isoformat():   # nothing already posted is rebuilt
        return None
    best, last2, same = pick(c, cards)
    if c['picture'] in best:
        return None
    level = 'FAIL' if _due(c)[:10] >= VARIETY_FROM else 'warn'
    recent = 'the two cards before it: ' + (', '.join(last2) or 'none') + ("; this study's last card: " + same[0] if same else '')
    return level, (f'{c["id"]}: picture "{c["picture"]}" repeats a recent layout ({recent}). Use {" or ".join(best)}: vary the '
                   'layout while it stays clear (founder, December 24, 2026; postcards.py layout NAME)')


def attach(post_path, name, alt, url):
    """Replace the post's chart image (or add one) with the card, in the base parts and the X variant."""
    s = open(post_path, encoding='utf-8').read()
    block = f'[[parts.images]]\nfile = "card.png"\nalt = """{alt}"""\nurl = "{url}"\n'
    xblock = f'[[variants.x.parts.images]]\nfile = "card.png"\nalt = """{alt}"""\nurl = "{url}"\n'
    img = re.compile(r'\[\[parts\.images\]\]\n.*?(?=\n\[\[|\Z)', re.S)
    ximg = re.compile(r'\[\[variants\.x\.parts\.images\]\]\n.*?(?=\n\[\[|\Z)', re.S)
    if img.search(s):
        s = img.sub(lambda m: block.rstrip('\n') + '\n', s, count=1)
    else:   # first part: add after its text block
        s = re.sub(r'(\[\[parts\]\]\ntext = """.*?"""\n)', lambda m: m.group(1) + block, s, count=1, flags=re.S)
    if ximg.search(s):
        s = ximg.sub(lambda m: xblock.rstrip('\n') + '\n', s, count=1)
    elif '[[variants.x.parts]]' in s:
        s = re.sub(r'(\[\[variants\.x\.parts\]\]\ntext = """.*?"""\n)', lambda m: m.group(1) + xblock, s, count=1, flags=re.S)
    open(post_path, 'w', encoding='utf-8').write(s)


def build(only=()):
    import card as C
    cards = [c for c in load() if not only or c['id'] in only or c['name'] in only]
    errs = []
    for c in cards:
        errs += problems(c)
    if errs:
        print('\n'.join(errs)); return 1
    for c in cards:
        doc, size, alt = (C.picture_card if c.get('picture') else C.discovery_card if c.get('number') else C.sentence_card)(spec_of(c))
        qdir = os.path.join(ROOT, 'distribution', 'queue', c['id'])
        pub = os.path.join(ROOT, 'static', 'social')
        os.makedirs(pub, exist_ok=True)
        C.render(doc, size, os.path.join(qdir, 'card.png'))
        C.render(doc, size, os.path.join(pub, c['name'] + '.png'))
        attach(os.path.join(qdir, 'post.toml'), c['name'], alt, f'{SITE}/social/{c["name"]}.png')
        print(f'card for {c["id"]}')
    return 0


def check():
    errs = []
    for c in load():
        errs += problems(c)
        for f in (os.path.join(ROOT, 'static', 'social', c['name'] + '.png'),):
            if not os.path.isfile(f):
                errs.append(f'{c["id"]}: {os.path.relpath(f, ROOT)} is missing; run postcards.py build')
    cards = load()
    for c in cards:
        for w in mismatches(c) + vague_title(c):
            print('warn  ' + w)
        v = variety(c, cards)
        if v and v[0] == 'FAIL':
            errs.append(v[1])
        elif v:
            print('warn  ' + v[1])
    print('\n'.join(errs) or f'{len(load())} card(s) ok')
    return 1 if errs else 0


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'layout' and len(sys.argv) == 3:
        c = next((c for c in load() if sys.argv[2] in (c['name'], c['id'])), None)
        if not c:
            sys.exit(f'no card named {sys.argv[2]} in distribution/postcards.toml')
        best, last2, same = pick(c)
        print('fits: ' + ', '.join(fits(c)))
        print('the two cards before it: ' + (', '.join(last2) or 'none'))
        if same:
            print("this study's last card: " + same[0])
        print('use: ' + (best[0] if best else "no approved layout fits; use the study's shared chart"))
        sys.exit(0)
    sys.exit(build(sys.argv[2:]) if cmd == 'build' else check() if cmd == 'check' else print(__doc__) or 2)

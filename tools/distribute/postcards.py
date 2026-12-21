#!/usr/bin/env python3
"""
postcards.py: big-number cards for queued bank posts (founder, Dec 20, 2026: the reader simulation found a card with one
big number and one plain line stopped 10 of 12 readers, a text-only post 0.6; distribution/READING-ORDER.md "Social posts").

  python3 tools/distribute/postcards.py build      render every card in distribution/postcards.toml and attach it
  python3 tools/distribute/postcards.py check      every card file exists, its numbers are on the published page

Each [[card]] in distribution/postcards.toml names a queued post (id), its study (slug) and the card's sentence (the post's own
claim: a plain-sentence card, social voice rule S4); with a `number` and `caveat` it is the older big-number discovery card. build renders the PNG with tools/cards/card.py (the discovery card), writes it to the post folder (card.png, what
Bluesky, Nostr and X upload) and to static/social/<name>.png (the public address https://theeconomicnode.com/social/<name>.png
that Instagram and Threads fetch; the site build copies static/), and sets the post's image to it. Figures on a card must be on
the study's published page (the same rule as bank cards). The founder approves every card in the post pull request.
"""
import os, re, sys, tomllib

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
    return {'number': c.get('number'), 'sentence': c['sentence'], 'caveat': c.get('caveat'),
            'title': c.get('title') or st.get('title') or c['slug'], 'version': st.get('version'),
            'url': f'{SITE}/research/{c["slug"]}/'}


def problems(c):
    import bank
    E = []
    page = bank.page_text(c['slug'])
    for k in ('number', 'sentence', 'caveat'):
        if not c.get(k):
            continue
        miss = bank.missing_numbers(c[k], page)
        if miss:
            E.append(f'{c["id"]}: {k} has figures not on the published page: {", ".join(miss)}')
    return E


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
    miss = [n for n in (x.rstrip('.,') for x in fig.findall(c.get('number') or '')) if n not in said]
    return [f'{c["id"]}: the card\'s big line has {", ".join(miss)}, which the post\'s first part does not say; a card repeats '
            'the post\'s own claim (PLAYBOOK 7f rule 7)'] if miss else []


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


def build():
    import card as C
    errs = []
    for c in load():
        errs += problems(c)
    if errs:
        print('\n'.join(errs)); return 1
    for c in load():
        doc, size, alt = (C.discovery_card if c.get('number') else C.sentence_card)(spec_of(c))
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
    for c in load():
        for w in mismatches(c):
            print('warn  ' + w)
    print('\n'.join(errs) or f'{len(load())} card(s) ok')
    return 1 if errs else 0


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    sys.exit(build() if cmd == 'build' else check() if cmd == 'check' else print(__doc__) or 2)

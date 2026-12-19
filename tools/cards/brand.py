#!/usr/bin/env python3
"""
brand.py: makes The Economic Node's social media brand kit, in the site's fonts and colours (same rendering as card.py).

  python3 tools/cards/brand.py kit static/brand        avatar, banners and an example text card into static/brand/
  python3 tools/cards/brand.py text SPEC.json OUT.png  a text card for a post (1200x675) plus OUT.alt.txt

Text card spec (JSON): {"kind": "explainer" | "announcement" | "methods", "title": "...", "subtitle": "...",
"url": "https://theeconomicnode.com/...", "alt": "..."}. Chart cards stay in card.py.
  python3 tools/cards/brand.py youtube OUT.png       the YouTube channel banner only
Kit sizes: avatar 1000x1000 (safe inside a circle crop), Bluesky banner 3000x1000, X and Nostr banner 1500x500,
YouTube banner 2560x1440 (all text inside the 1546x423 centre that YouTube shows on every device).
"""
import html, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from card import (INK, INK2, INK3, LINE, SOFT, BTC_BRAND, SERIF, SANS, SITE, FORBIDDEN, wordmark, shell, render)

TEXT_KINDS = {'explainer': 'Explainer', 'announcement': 'Announcement', 'methods': 'Methods note'}
TAGLINE = 'Independent research into Bitcoin as an economic system'


def blocks(n, size, gap, last_orange=True):
    """The chain-of-blocks motif from the site card."""
    out = []
    for i in range(n):
        x = i * (size + gap)
        fill = BTC_BRAND if (last_orange and i == n - 1) else LINE
        out.append(f'<rect x="{x}" y="0" width="{size}" height="{size}" rx="{size // 8}" fill="{fill}"/>')
        if i < n - 1:
            out.append(f'<line x1="{x + size}" y1="{size / 2}" x2="{x + size + gap}" y2="{size / 2}" stroke="{LINE}" '
                       f'stroke-width="{max(2, size // 16)}"/>')
    w = n * size + (n - 1) * gap
    return f'<svg width="{w}" height="{size}" viewBox="0 0 {w} {size}" aria-hidden="true">{"".join(out)}</svg>'


def avatar():
    s = 1000
    body = f'''
<div style="position:absolute;inset:0;background:{SOFT}"></div>
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:48px">
  <div style="font:700 470px/0.8 {SERIF};letter-spacing:-0.03em;color:#4d4d4d">E<span style="color:{BTC_BRAND}">N</span></div>
  {blocks(4, 64, 30)}
</div>'''
    return shell(s, s, body), (s, s), 'The Economic Node logo: the letters E N, with N in Bitcoin orange, above a row of four linked blocks.'


def banner(w, h):
    """X/Nostr 1500x500 and Bluesky 3000x1000. Everything sits centred in the middle 800x340 of the 1500x500 design:
    X desktop crops about 125px off each side, and the profile photo covers the bottom-left corner, so nothing
    sits near the left or right edge or in the bottom-left."""
    k = h / 500                                   # scale from the 1500x500 design
    body = f'''
<div style="position:absolute;inset:0;background:{SOFT}"></div>
<div style="position:absolute;left:0;top:0;bottom:0;width:{10 * k:.0f}px;background:{BTC_BRAND}"></div>
<div style="position:absolute;left:{350 * k:.0f}px;width:{800 * k:.0f}px;top:0;bottom:{10 * k:.0f}px;display:flex;flex-direction:column;
align-items:center;justify-content:center;text-align:center;gap:{20 * k:.0f}px">
  {blocks(3, round(30 * k), round(14 * k))}
  <div>{wordmark(round(34 * k))}</div>
  <div style="font:400 {52 * k:.0f}px/1.15 {SERIF};color:{INK};letter-spacing:-0.01em;text-wrap:balance">{TAGLINE}</div>
  <div style="font:500 {22 * k:.0f}px/1 {SANS};color:{INK2}">{html.escape(SITE['domain'])}</div>
</div>'''
    return shell(w, h, body), (w, h), f'The Economic Node banner: "{TAGLINE}", theeconomicnode.com.'


def youtube_banner():
    """2560x1440. YouTube crops to the full image on TVs, a 2560x423 strip on desktop and only the central 1546x423 on
    phones, so the wordmark, tagline and domain all sit inside that central area; the rest is background."""
    w, h, sw, sh = 2560, 1440, 1546, 423
    x0, y0 = (w - sw) // 2, (h - sh) // 2
    body = f'''
<div style="position:absolute;inset:0;background:{SOFT}"></div>
<div style="position:absolute;left:0;top:0;bottom:0;width:20px;background:{BTC_BRAND}"></div>
<div style="position:absolute;left:{x0}px;top:{y0}px;width:{sw}px;height:{sh}px;display:flex;flex-direction:column;
align-items:center;justify-content:center;text-align:center;gap:22px">
  <div>{wordmark(52)}</div>
  <div style="font:400 54px/1.12 {SERIF};color:{INK};letter-spacing:-0.01em;white-space:nowrap">{TAGLINE}</div>
  <div style="display:flex;align-items:center;gap:28px">{blocks(3, 26, 12)}
    <span style="font:500 30px/1 {SANS};color:{INK2}">{html.escape(SITE['domain'])}</span></div>
</div>'''
    return shell(w, h, body), (w, h), f'The Economic Node YouTube banner: "{TAGLINE}", theeconomicnode.com.'


def text_card(spec):
    for k in ('kind', 'title', 'url', 'alt'):
        if not spec.get(k):
            sys.exit(f'spec needs {k}')
    if spec['kind'] not in TEXT_KINDS:
        sys.exit(f'kind must be one of {", ".join(TEXT_KINDS)}')
    if not spec['url'].startswith(SITE['base_url']):
        sys.exit('url must be a page on ' + SITE['base_url'])
    for field in ('title', 'subtitle', 'alt'):
        for pat, why in FORBIDDEN:
            if re.search(pat, spec.get(field, ''), re.I):
                sys.exit(f'{field}: {why}')
    w, h = 1200, 675
    sub = html.escape(spec.get('subtitle', ''))
    body = f'''
<div style="position:absolute;inset:0;background:#fff"></div>
<div style="position:absolute;left:0;top:0;right:0;height:8px;background:{BTC_BRAND}"></div>
<div style="position:absolute;left:84px;top:64px;font:600 22px/1 {SANS};color:{INK3};letter-spacing:0.06em;text-transform:uppercase">
{TEXT_KINDS[spec["kind"]]}</div>
<div style="position:absolute;left:84px;right:110px;top:120px;display:flex;flex-direction:column;gap:30px">
  <div style="font:600 62px/1.12 {SERIF};color:{INK};letter-spacing:-0.01em;text-wrap:balance">{html.escape(spec["title"])}</div>
  <div style="font:400 28px/1.4 {SANS};color:{INK2}">{sub}</div>
</div>
<div style="position:absolute;left:84px;right:84px;bottom:56px;display:flex;align-items:center;justify-content:space-between;
border-top:1px solid {LINE};padding-top:26px">
  <div>{wordmark(28)}</div>
  <div style="font:500 22px/1 {SANS};color:{INK2}">{html.escape(spec["url"].replace("https://", ""))}</div>
</div>'''
    return shell(w, h, body), (w, h), spec['alt']


def main(a):
    if len(a) == 2 and a[0] == 'kit':
        out = a[1]
        os.makedirs(out, exist_ok=True)
        items = [('avatar.png', avatar()), ('banner-bluesky.png', banner(3000, 1000)), ('banner-x-nostr.png', banner(1500, 500)),
                 ('banner-youtube.png', youtube_banner()),
                 ('text-card-example.png', text_card({
                     'kind': 'methods', 'title': 'We fix the question and the test before we look at the results',
                     'subtitle': 'How a study protocol is written, frozen and timestamped on Bitcoin in advance.',
                     'url': SITE['base_url'] + '/methods/',
                     'alt': 'Text card: "We fix the question and the test before we look at the results." How a study '
                            'protocol is written, frozen and timestamped on Bitcoin in advance. theeconomicnode.com/methods/'}))]
        alts = []
        for name, (doc, size, alt) in items:
            render(doc, size, os.path.join(out, name))
            alts.append(f'{name} ({size[0]}x{size[1]}): {alt}')
            print(f'Wrote {os.path.join(out, name)} ({size[0]}x{size[1]})')
        with open(os.path.join(out, 'ALT.txt'), 'w', encoding='utf-8') as f:
            f.write('\n'.join(alts) + '\n')
    elif len(a) == 2 and a[0] == 'youtube':
        doc, size, alt = youtube_banner()
        render(doc, size, a[1])
        print(f'Wrote {a[1]} ({size[0]}x{size[1]})')
    elif len(a) == 3 and a[0] == 'text':
        doc, size, alt = text_card(json.load(open(a[1], encoding='utf-8')))
        render(doc, size, a[2])
        alt_file = re.sub(r'\.(png|html)$', '', a[2]) + '.alt.txt'
        open(alt_file, 'w', encoding='utf-8').write(alt + '\n')
        print(f'Wrote {a[2]} and {alt_file}')
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])

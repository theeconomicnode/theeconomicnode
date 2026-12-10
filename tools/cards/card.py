#!/usr/bin/env python3
"""
card.py: makes The Economic Node's branded image cards. Standard library only; PNGs are rendered with headless Chrome or Chromium.

  python3 tools/cards/card.py site  OUT.png                 the site's social preview card (1200x630)
  python3 tools/cards/card.py chart SPEC.json OUT.png       a chart card for a post (1200x675) plus OUT.alt.txt
  python3 tools/cards/card.py discovery SPEC.json OUT.png   a data discovery card: {number, sentence, caveat, title, version, url}
  python3 tools/cards/card.py site static/og/default.png    regenerate the site card after a tagline or brand change
  python3 tools/cards/card.py chart SPEC.json OUT.html      the same card as HTML only (no browser needed)

A chart spec is JSON (see tools/cards/README.md and example-chart.json). The tool refuses a spec that has no source,
no alt text or an unknown kind, or whose text looks like a Bitcoin address, transaction id or "peer review" claim.
Set CHROME=/path/to/chrome if the browser is not found automatically.
"""
import glob, html, json, math, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = json.load(open(os.path.join(HERE, '..', '..', 'site.json')))

# Brand: the site's own colours (static/style.css). Series colours validated for colour-vision deficiency
# (orange/blue adjacent-pair CVD dE 26.6); orange is below 3:1 on white, so every line carries a direct end label.
INK, INK2, INK3, LINE, SOFT, BTC_BRAND = '#191919', '#5f5f5f', '#757575', '#e3e1dc', '#f6f5f2', '#f7931a'
SERIES = ['#f47230', '#257de0', '#2a9d6f', '#8a5cc2']   # fixed order, never cycled; at most four series
SERIF = "'Source Serif 4','Iowan Old Style','Palatino Linotype',Palatino,Georgia,'Liberation Serif','DejaVu Serif',serif"
SANS = "Inter,system-ui,-apple-system,'Segoe UI',Roboto,Arial,'Liberation Sans','DejaVu Sans',sans-serif"

# What a card may say it is. Labels follow the operating rules and match the site's publication badges (build.py CATS):
# studies, research notes and methods notes stay distinct.
KINDS = {
    'research': 'Study',
    'research-note': 'Research note · preliminary',
    'methods-note': 'Methods note · how we work',
    'statistics': 'The Week on Chain · statistics update',
    'example': 'Example · synthetic data, not a finding',
}
FORBIDDEN = [
    (r'\b(bc1|tb1)[02-9ac-hj-np-z]{20,}\b', 'looks like a Bitcoin address'),
    (r'\b[13][1-9A-HJ-NP-Za-km-z]{25,34}\b', 'looks like a Bitcoin address'),
    (r'\b[0-9a-fA-F]{64}\b', 'looks like a transaction id or hash'),
    (r'\bpeer[- ]review', 'AI review is never called peer review'),
    (r'\b(price target|will reach|buy signal|sell signal)\b', 'no price predictions or trading signals'),
]

def wordmark(size):
    return (f'<span style="font:650 {size}px/1 {SERIF};color:#4d4d4d;letter-spacing:-0.01em">'
            f'The Economic <span style="color:{BTC_BRAND}">Node</span></span>')

# The site's self-hosted fonts (static/fonts), so cards use the same type as the website on any machine.
FONTS = os.path.abspath(os.path.join(HERE, '..', '..', 'static', 'fonts'))
FONT_FACES = (f"@font-face{{font-family:'Source Serif 4';font-weight:200 900;src:url('file://{FONTS}/source-serif-4-latin-wght-normal.woff2')}}"
              f"@font-face{{font-family:Inter;font-weight:100 900;src:url('file://{FONTS}/inter-latin-wght-normal.woff2')}}")

def shell(w, h, body):
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>
{FONT_FACES}
html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;background:#fff;color:{INK};font-family:{SANS}}}
*{{box-sizing:border-box}}
</style></head><body>{body}</body></html>'''

# ---------- site card ----------

def site_card():
    w, h = 1200, 630
    # A quiet motif: a chain of blocks along the right edge, the last one in brand orange.
    blocks = ''.join(f'<rect x="{i*44}" y="0" width="32" height="32" rx="4" fill="{BTC_BRAND if i == 5 else LINE}"/>'
                     + (f'<line x1="{i*44+32}" y1="16" x2="{i*44+44}" y2="16" stroke="{LINE}" stroke-width="2"/>' if i < 5 else '')
                     for i in range(6))
    body = f'''
<div style="position:absolute;inset:0;background:{SOFT}"></div>
<div style="position:absolute;left:0;top:0;right:0;height:8px;background:{BTC_BRAND}"></div>
<div style="position:absolute;left:96px;top:84px">{wordmark(40)}</div>
<div style="position:absolute;left:96px;right:120px;top:190px;font:600 66px/1.12 {SERIF};color:{INK};letter-spacing:-0.01em">
Independent research into Bitcoin as an economic system</div>
<div style="position:absolute;left:96px;bottom:76px;font:500 26px/1 {SANS};color:{INK2}">{html.escape(SITE['domain'])}</div>
<svg style="position:absolute;right:96px;bottom:72px" width="252" height="32" viewBox="0 0 252 32" aria-hidden="true">{blocks}</svg>'''
    return shell(w, h, body), (w, h), ('The Economic Node: independent research into Bitcoin as an economic system. theeconomicnode.com')

# ---------- chart card ----------

def nice_ticks(lo, hi, n=5):
    if hi == lo: hi = lo + 1
    raw = (hi - lo) / n
    mag = 10 ** math.floor(math.log10(raw))
    step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw)
    start = math.floor(lo / step) * step
    ticks, t = [], start
    while t <= hi + step * 1e-9:
        ticks.append(round(t, 10)); t += step
    if ticks[-1] < hi: ticks.append(round(t, 10))
    return ticks

def fmt(v, unit=''):
    a = abs(v)
    if a >= 1e9: s = f'{v/1e9:.3g}B'
    elif a >= 1e6: s = f'{v/1e6:.3g}M'
    elif a >= 1e4: s = f'{v/1e3:.3g}K'
    elif a >= 100 or v == int(v): s = f'{v:,.0f}'
    else: s = f'{v:.3g}'
    return s + unit

def line_chart(spec, W, H):
    series = spec['series']
    xs = spec['x']
    pad_l, pad_r, pad_t, pad_b = 64, 190, 12, 40
    pw, ph = W - pad_l - pad_r, H - pad_t - pad_b
    vals = [v for s in series for v in s['values'] if v is not None]
    lo = min(0, min(vals)) if spec.get('zero', True) else min(vals)
    ticks = nice_ticks(lo, max(vals))
    y0, y1 = ticks[0], ticks[-1]
    X = lambda i: pad_l + pw * i / max(1, len(xs) - 1)
    Y = lambda v: pad_t + ph * (1 - (v - y0) / (y1 - y0))
    unit = spec.get('unit', '')
    out = []
    for t in ticks:
        out.append(f'<line x1="{pad_l}" x2="{pad_l+pw}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" stroke="{LINE}" stroke-width="1"/>'
                   f'<text x="{pad_l-12}" y="{Y(t)+6:.1f}" text-anchor="end" font-size="18" fill="{INK3}">{fmt(t, unit)}</text>')
    step = max(1, round(len(xs) / 6))
    for i in range(0, len(xs), step):
        out.append(f'<text x="{X(i):.1f}" y="{H-8}" text-anchor="middle" font-size="18" fill="{INK3}">{html.escape(str(xs[i]))}</text>')
    ends = []
    for k, s in enumerate(series):
        c = SERIES[k]
        pts = [(X(i), Y(v)) for i, v in enumerate(s['values']) if v is not None]
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        out.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')
        x, y = pts[-1]
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{c}" stroke="#fff" stroke-width="2"/>')
        last = [v for v in s['values'] if v is not None][-1]
        ends.append([y, x, s['name'], fmt(last, unit)])
    ends.sort()
    for i in range(1, len(ends)):                      # keep end labels at least 46px apart
        ends[i][0] = max(ends[i][0], ends[i-1][0] + 46)
    for y, x, name, val in ends:
        out.append(f'<text x="{pad_l+pw+18}" y="{y-2:.1f}" font-size="20" font-weight="600" fill="{INK}">{html.escape(val)}</text>'
                   f'<text x="{pad_l+pw+18}" y="{y+20:.1f}" font-size="17" fill="{INK2}">{html.escape(name)}</text>')
    return ''.join(out)

def bar_chart(spec, W, H):
    labels, vals = spec['x'], spec['series'][0]['values']
    unit = spec.get('unit', '')
    pad_l = 260
    band = H / len(labels)
    bar = min(28, band * 0.6)
    vmax = max(vals) or 1
    pw = W - pad_l - 120
    # Bar labels share one precision, as the source prints them (2.0% next to 3.9%, never 2%).
    dec = max((len(f'{v}'.split('.')[1].rstrip('0')) if '.' in f'{v}' else 0) for v in vals)
    label = (lambda v: f'{v:,.{dec}f}{unit}') if 0 < dec <= 2 and max(abs(v) for v in vals) < 1e4 else (lambda v: fmt(v, unit))
    out = []
    for i, (lab, v) in enumerate(zip(labels, vals)):
        cy = band * i + band / 2
        w = max(2, pw * v / vmax)
        r = min(4, w / 2)
        x0, y0 = pad_l, cy - bar / 2
        # square at the baseline, 4px rounded data end
        d = f'M{x0},{y0} H{x0+w-r} Q{x0+w},{y0} {x0+w},{y0+r} V{y0+bar-r} Q{x0+w},{y0+bar} {x0+w-r},{y0+bar} H{x0} Z'
        out.append(f'<text x="{pad_l-16}" y="{cy+7:.1f}" text-anchor="end" font-size="20" fill="{INK}">{html.escape(str(lab))}</text>'
                   f'<path d="{d}" fill="{SERIES[0]}"/>'
                   f'<text x="{x0+w+12:.1f}" y="{cy+7:.1f}" font-size="20" font-weight="600" fill="{INK}">{label(v)}</text>')
    out.append(f'<line x1="{pad_l}" x2="{pad_l}" y1="0" y2="{H}" stroke="{LINE}" stroke-width="1"/>')
    return ''.join(out)

def validate(spec):
    errs = []
    for f in ('kind', 'title', 'source', 'alt', 'chart', 'x', 'series'):
        if not spec.get(f): errs.append(f'missing "{f}"')
    if spec.get('kind') and spec['kind'] not in KINDS: errs.append(f'kind must be one of {", ".join(KINDS)}')
    if spec.get('chart') not in (None, 'line', 'bar'): errs.append('chart must be "line" or "bar"')
    src = spec.get('source') or {}
    if spec.get('kind') in ('research', 'research-note', 'methods-note', 'statistics') and not (src.get('title') and src.get('url')):
        errs.append('source needs a title and url (a published study, research note or statistics page)')
    if src.get('url') and not src['url'].startswith(SITE['base_url'] + '/'):
        errs.append(f'source url must be on {SITE["base_url"]}')
    if spec.get('kind') == 'research' and not src.get('version'): errs.append('research cards need source.version')
    series = spec.get('series') or []
    if len(series) > len(SERIES): errs.append(f'at most {len(SERIES)} series; fold the rest into "Other" or use separate cards')
    if spec.get('chart') == 'bar' and len(series) != 1: errs.append('bar cards take exactly one series')
    for s in series:
        if len(s.get('values', [])) != len(spec.get('x', [])): errs.append(f'series "{s.get("name")}" length does not match x')
    if len(spec.get('alt', '')) > 1000: errs.append('alt text over 1,000 characters (Bluesky and X limits)')
    text = json.dumps(spec, ensure_ascii=False)
    for pat, why in FORBIDDEN:
        if re.search(pat, text, re.I if 'peer' in pat or 'price' in pat else 0): errs.append(why)
    return errs

def chart_card(spec):
    errs = validate(spec)
    if errs: sys.exit('Spec refused:\n  ' + '\n  '.join(errs))
    w, h = 1200, 675
    cw, ch = w - 2 * 72, 330
    plot = line_chart(spec, cw, ch) if spec['chart'] == 'line' else bar_chart(spec, cw, ch)
    src = spec['source']
    src_txt = 'Synthetic example data' if spec['kind'] == 'example' else (
        f'{src["title"]}' + (f', v{src["version"]}' if src.get('version') else '') + ' · ' + src['url'].replace('https://', ''))
    stamp = ''
    if spec['kind'] == 'example':
        stamp = (f'<div style="position:absolute;right:72px;top:46px;border:2px solid #b3261e;color:#b3261e;border-radius:6px;'
                 f'padding:6px 12px;font:700 17px/1 {SANS};letter-spacing:.06em">EXAMPLE · NOT A FINDING</div>')
    body = f'''
<div style="position:absolute;left:0;top:0;right:0;height:8px;background:{BTC_BRAND}"></div>
{stamp}
<div style="position:absolute;left:72px;right:72px;top:48px">
  <div style="font:600 17px/1 {SANS};letter-spacing:.08em;text-transform:uppercase;color:{INK2}">{html.escape(KINDS[spec['kind']])}</div>
  <div style="margin-top:16px;font:600 44px/1.12 {SERIF};color:{INK};letter-spacing:-0.01em;max-height:100px;overflow:hidden;text-wrap:balance">{html.escape(spec['title'])}</div>
  <div style="margin-top:10px;font:400 21px/1.3 {SANS};color:{INK2}">{html.escape(spec.get('subtitle', ''))}</div>
</div>
<svg style="position:absolute;left:72px;top:250px;font-family:{SANS}" width="{cw}" height="{ch}" viewBox="0 0 {cw} {ch}" role="img">{plot}</svg>
<div style="position:absolute;left:72px;right:72px;bottom:30px;display:flex;justify-content:space-between;align-items:flex-end;gap:24px;border-top:1px solid {LINE};padding-top:14px">
  <div style="font:400 16px/1.35 {SANS};color:{INK3}">Source: {html.escape(src_txt)}{('<br>' + html.escape(spec['note'])) if spec.get('note') else ''}</div>
  <div style="flex:none">{wordmark(24)}</div>
</div>'''
    return shell(w, h, body), (w, h), spec['alt']

# ---------- data discovery card ----------

def discovery_card(spec):
    """One surprising number, one plain sentence, the caveat, the source (PLAYBOOK.md 7a "discovery"). 1200x675."""
    for k in ('number', 'sentence', 'caveat', 'title', 'url'):
        if not spec.get(k):
            sys.exit(f'discovery card needs {k}')
    for k in ('number', 'sentence', 'caveat', 'title'):
        for pat, why in FORBIDDEN:
            if re.search(pat, spec[k], re.I):
                sys.exit(f'{k}: {why}')
    w, h = 1200, 675
    src = spec['title'] + (f', v{spec["version"]}' if spec.get('version') else '') + ' · ' + spec['url'].replace('https://', '')
    size = 150 if len(spec['number']) <= 10 else 112 if len(spec['number']) <= 16 else 88
    body = f'''
<div style="position:absolute;left:0;top:0;right:0;height:8px;background:{BTC_BRAND}"></div>
<div style="position:absolute;left:72px;right:72px;top:48px">
  <div style="font:600 17px/1 {SANS};letter-spacing:.08em;text-transform:uppercase;color:{INK2}">{html.escape(KINDS['research'])} · data discovery</div>
  <div style="margin-top:56px;font:650 {size}px/1 {SERIF};color:{INK};letter-spacing:-0.02em;white-space:nowrap">{html.escape(spec['number'])}</div>
  <div style="margin-top:34px;font:500 34px/1.3 {SANS};color:{INK};max-height:132px;overflow:hidden;text-wrap:balance">{html.escape(spec["sentence"])}</div>
  <div style="margin-top:18px;font:400 21px/1.35 {SANS};color:{INK2};max-height:58px;overflow:hidden">What this does not show: {html.escape(spec['caveat'])}</div>
</div>
<div style="position:absolute;left:72px;right:72px;bottom:30px;display:flex;justify-content:space-between;align-items:flex-end;gap:24px;border-top:1px solid {LINE};padding-top:14px">
  <div style="font:400 16px/1.35 {SANS};color:{INK3}">Source: {html.escape(src)}</div>
  <div style="flex:none">{wordmark(24)}</div>
</div>'''
    alt = (f'Data discovery card from The Economic Node. In large type: {spec["number"]}. {spec["sentence"]} '
           f'What this does not show: {spec["caveat"]} Source: {src}.')[:1000]
    return shell(w, h, body), (w, h), alt

# ---------- rendering ----------

def find_chrome():
    cands = [os.environ.get('CHROME')] + [shutil.which(n) for n in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome')]
    cands += sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome'))
    cands += ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', r'C:\Program Files\Google\Chrome\Application\chrome.exe']
    return next((c for c in cands if c and os.path.exists(c)), None)

def render(doc, size, out):
    if out.endswith('.html'):
        open(out, 'w', encoding='utf-8').write(doc); return
    chrome = find_chrome()
    if not chrome: sys.exit('No Chrome or Chromium found. Install one, set CHROME=/path/to/chrome, or write .html instead.')
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, 'card.html'); open(src, 'w', encoding='utf-8').write(doc)
        subprocess.run([chrome, '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1', '--virtual-time-budget=3000',
                        f'--window-size={size[0]},{size[1]}', f'--screenshot={os.path.abspath(out)}', 'file://' + src],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not os.path.exists(out): sys.exit('Rendering failed: no PNG written.')

def main(a):
    if len(a) == 2 and a[0] == 'site':
        doc, size, alt = site_card(); out = a[1]
    elif len(a) == 3 and a[0] == 'chart':
        doc, size, alt = chart_card(json.load(open(a[1], encoding='utf-8'))); out = a[2]
    elif len(a) == 3 and a[0] == 'discovery':
        doc, size, alt = discovery_card(json.load(open(a[1], encoding='utf-8'))); out = a[2]
    else:
        sys.exit(__doc__)
    render(doc, size, out)
    if a[0] == 'site':                      # the site card's alt text lives in site.json (og_image_alt)
        print(f'Wrote {out} ({size[0]}x{size[1]})'); return
    alt_file = re.sub(r'\.(png|html)$', '', out) + '.alt.txt'
    open(alt_file, 'w', encoding='utf-8').write(alt + '\n')
    print(f'Wrote {out} ({size[0]}x{size[1]}) and {alt_file}')

if __name__ == '__main__':
    main(sys.argv[1:])

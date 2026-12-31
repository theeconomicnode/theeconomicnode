#!/usr/bin/env python3
"""
card.py: makes The Economic Node's branded image cards. Standard library only; PNGs are rendered with headless Chrome or Chromium.

  python3 tools/cards/card.py site  OUT.png                 the site's social preview card (1200x630)
  python3 tools/cards/card.py chart SPEC.json OUT.png       a chart card for a post (1200x675) plus OUT.alt.txt
  python3 tools/cards/card.py discovery SPEC.json OUT.png   a data discovery card: {number, sentence, caveat, title, version, url}
  python3 tools/cards/card.py picture SPEC.json OUT.png     a picture card: the post's own numbers as dots or bars (1200x675)
  python3 tools/cards/card.py site static/og/default.png    regenerate the site card after a tagline or brand change
  python3 tools/cards/card.py chart SPEC.json OUT.html      the same card as HTML only (no browser needed)
  python3 tools/cards/card.py --shape phone chart|discovery SPEC.json OUT.png   the phone share shape (1080x1350)

Shapes: "wide" (1200x675, the default), "phone" (1080x1350, 4:5, for feeds read on a phone; no lettering under 32px) and
"link" (1200x630, 1.91:1, a discovery card shown as a link preview: X, Facebook, LinkedIn and Bluesky show link images at
1.91:1 and crop anything taller, founder Dec 28, 2026; bigger type, nothing in the cropped margins).
A card never cuts text off: the sentence and caveat shrink to a floor, and if the text still does not fit, or a chart
label runs past the edge, or lettering is under the shape's minimum, the tool stops with the reason and writes no image.

A chart spec is JSON (see tools/cards/README.md and example-chart.json). The tool refuses a spec that has no source,
no alt text or an unknown kind, or whose text looks like a Bitcoin address, transaction id or "peer review" claim.
Set CHROME=/path/to/chrome if the browser is not found automatically.
"""
import glob, html, json, math, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = json.load(open(os.path.join(HERE, '..', '..', 'site.json')))
sys.path.insert(0, os.path.join(HERE, '..'))
import chart_palette as PALETTE
import shortlink as SHORTLINK

# Brand: the site's own text colours (static/style.css). Series colours come from the one shared palette
# (tools/chart_palette.py: fixed order, fixed meanings, all at least 3:1 on white); every line still carries a direct
# end label, so identity never rests on colour alone.
INK, INK2, INK3, LINE, SOFT, BTC_BRAND = '#191919', '#5f5f5f', '#757575', '#e3e1dc', '#f6f5f2', PALETTE.BRAND_ORANGE
SERIES = PALETTE.SERIES   # fixed order, never cycled; at most four series

# Shapes. "wide" is the link-preview and desktop shape. "phone" is the share shape for feeds read on a phone: 4:5, and
# no lettering under MIN_TYPE px (about 11px once a feed shows it 360px wide). The wordmark is a mark, not lettering.
SHAPES = {'wide': (1200, 675), 'phone': (1080, 1350), 'link': (1200, 630)}
MIN_TYPE = {'wide': 0, 'phone': 32, 'link': 0}
SERIF = "'Source Serif 4','Iowan Old Style','Palatino Linotype',Palatino,Georgia,'Liberation Serif','DejaVu Serif',serif"
SANS = "Inter,system-ui,-apple-system,'Segoe UI',Roboto,Arial,'Liberation Sans','DejaVu Sans',sans-serif"

# What a card may say it is. Labels follow the operating rules and match the site's publication badges (build.py CATS):
# studies and methods notes stay distinct.
KINDS = {
    'research': 'Study',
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

def esc(text):
    """html.escape for card text, with year and number ranges kept on one line ("2013–16" never breaks at the dash)."""
    return re.sub(r'(?<=\d)([–-])(?=\d)', '\\1\u2060', html.escape(str(text)))


def wordmark(size):
    return (f'<span data-brand="1" style="font:650 {size}px/1 {SERIF};color:#4d4d4d;letter-spacing:-0.01em">'
            f'The Economic <span style="color:{BTC_BRAND}">Node</span></span>')

# The site's self-hosted fonts (static/fonts), so cards use the same type as the website on any machine.
FONTS = os.path.abspath(os.path.join(HERE, '..', '..', 'static', 'fonts'))
FONT_FACES = (f"@font-face{{font-family:'Source Serif 4';font-weight:200 900;src:url('file://{FONTS}/source-serif-4-latin-wght-normal.woff2')}}"
              f"@font-face{{font-family:Inter;font-weight:100 900;src:url('file://{FONTS}/inter-latin-wght-normal.woff2')}}")

# Runs in the card page before it is photographed. (A line of serif type overhangs its own line box by a few pixels,
# so height is judged with 0.3em of slack; a real extra line adds more than a whole em.)
#  Text marked data-fit shrinks one pixel at a time to its data-min
# floor until it fits its box; whatever still does not fit, any chart label past the picture's edge and any lettering
# under the shape's minimum is written to <html data-card-problems>, which render() reads and refuses.
FIT_JS = '''(function(){function run(){var bad=[],root=document.documentElement;
function over(e){var slack=Math.max(1,0.3*parseFloat(getComputedStyle(e).fontSize));return (e.getAttribute('data-axis')!=='x'&&e.scrollHeight>e.clientHeight+slack)||e.scrollWidth>e.clientWidth+1}
document.querySelectorAll('[data-fit]').forEach(function(e){var min=parseFloat(e.getAttribute('data-min')||0),fs=parseFloat(getComputedStyle(e).fontSize);
while(over(e)&&fs>min){fs=Math.max(min,fs-1);e.style.fontSize=fs+'px'}
if(over(e))bad.push(e.getAttribute('data-fit')+' does not fit, even at '+fs+'px: shorten it')});
var c=document.getElementById('card').getBoundingClientRect(),W=c.width,H=c.height;
var cr=document.getElementById('card').getBoundingClientRect();
document.querySelectorAll('svg text').forEach(function(t){if(!t.textContent.trim())return;var r=t.getBoundingClientRect(),o=t.ownerSVGElement,
b=(o&&getComputedStyle(o).overflow!=='visible')?o.getBoundingClientRect():cr;
if(r.left<b.left-0.5||r.right>b.right+0.5||r.top<b.top-0.5||r.bottom>b.bottom+0.5)bad.push('chart label "'+t.textContent.trim().slice(0,40)+'" runs past the edge')});
var min=parseFloat(root.getAttribute('data-min-type')||0);
if(min){var seen={};document.querySelectorAll('body *').forEach(function(e){if(e.closest('[data-brand],script,style'))return;
var own=Array.prototype.some.call(e.childNodes,function(n){return n.nodeType===3&&n.textContent.trim()});if(!own)return;
var fs=parseFloat(getComputedStyle(e).fontSize);if(e.ownerSVGElement){var m=e.getScreenCTM();if(m)fs*=Math.abs(m.a)}
if(fs<min-0.5){var k=Math.round(fs);if(!seen[k]){seen[k]=1;bad.push('lettering at '+k+'px is under the '+min+'px minimum ("'+e.textContent.trim().slice(0,30)+'")')}}})}
root.setAttribute('data-card-problems',bad.join(' | '));root.setAttribute('data-card-checked','1')}
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(run);else run()})();'''


def shell(w, h, body, min_type=0):
    return f'''<!DOCTYPE html><html lang="en" data-min-type="{min_type}"><head><meta charset="utf-8"><style>
{FONT_FACES}
html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;background:#fff;color:{INK};font-family:{SANS}}}
*{{box-sizing:border-box}}
</style></head><body><div id="card" style="position:relative;width:{w}px;height:{h}px;overflow:hidden">{body}</div><script>{FIT_JS}</script></body></html>'''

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

def line_chart(spec, W, H, k=1):
    series = spec['series']
    xs = spec['x']
    pad_l, pad_r, pad_t, pad_b = round(64 * k), round(190 * k), round(12 * k), round(40 * k)
    f18, f17, f20 = round(18 * k), max(round(17 * k), round(18 * k)), round(20 * k)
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
                   f'<text x="{pad_l-12}" y="{Y(t)+f18/3:.1f}" text-anchor="end" font-size="{f18}" fill="{INK3}">{fmt(t, unit)}</text>')
    step = max(1, round(len(xs) / (6 if k == 1 else 3)))
    for i in range(0, len(xs), step):
        out.append(f'<text x="{X(i):.1f}" y="{H-8}" text-anchor="middle" font-size="{f18}" fill="{INK3}">{html.escape(str(xs[i]))}</text>')
    ends = []
    for j, s in enumerate(series):
        c = SERIES[j]
        pts = [(X(i), Y(v)) for i, v in enumerate(s['values']) if v is not None]
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        out.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')
        x, y = pts[-1]
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{c}" stroke="#fff" stroke-width="2"/>')
        last = [v for v in s['values'] if v is not None][-1]
        ends.append([y, x, s['name'], fmt(last, unit)])
    ends.sort()
    for i in range(1, len(ends)):                      # keep end labels at least 46px apart
        ends[i][0] = max(ends[i][0], ends[i-1][0] + round(46 * k))
    for y, x, name, val in ends:
        out.append(f'<text x="{pad_l+pw+18}" y="{y-2:.1f}" font-size="{f20}" font-weight="600" fill="{INK}">{html.escape(val)}</text>'
                   f'<text x="{pad_l+pw+18}" y="{y+f20:.1f}" font-size="{f17}" fill="{INK2}">{html.escape(name)}</text>')
    return ''.join(out)

def bar_chart(spec, W, H, k=1):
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
    if k != 1:      # phone shape: the label sits above its bar, so long labels and big type both have room
        fs = round(20 * k); bar = min(round(28 * k), band * 0.36); pw = W - round(150 * k)
        for i, (lab, v) in enumerate(zip(labels, vals)):
            top = band * i + (band - fs * 1.5 - bar) / 2
            w = max(2, pw * v / vmax); r = min(4, w / 2); y0 = top + fs * 1.5
            d = f'M0,{y0:.1f} H{w-r:.1f} Q{w:.1f},{y0:.1f} {w:.1f},{y0+r:.1f} V{y0+bar-r:.1f} Q{w:.1f},{y0+bar:.1f} {w-r:.1f},{y0+bar:.1f} H0 Z'
            out.append(f'<text x="0" y="{top+fs:.1f}" font-size="{fs}" font-weight="600" fill="{INK}">{html.escape(str(lab))}</text>'
                       f'<path d="{d}" fill="{SERIES[0]}"/>'
                       f'<text x="{w+12:.1f}" y="{y0+bar/2+fs/3:.1f}" font-size="{fs}" font-weight="600" fill="{INK}">{label(v)}</text>')
        return ''.join(out)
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
    if spec.get('shape', 'wide') not in SHAPES: errs.append(f'shape must be one of {", ".join(SHAPES)}')
    src = spec.get('source') or {}
    if spec.get('kind') in ('research', 'methods-note', 'statistics') and not (src.get('title') and src.get('url')):
        errs.append('source needs a title and url (a published study or statistics page)')
    if src.get('url') and not src['url'].startswith(SITE['base_url'] + '/'):
        errs.append(f'source url must be on {SITE["base_url"]}')
    if spec.get('kind') == 'research' and not src.get('version'): errs.append('research cards need source.version')
    series = spec.get('series') or []
    if len(series) > len(SERIES): errs.append(f'at most {len(SERIES)} series; fold the rest into "Other" or use separate cards')
    if spec.get('chart') == 'bar' and len(series) != 1: errs.append('bar cards take exactly one series')
    if spec.get('chart') == 'bar' and spec.get('shape') == 'phone' and len(spec.get('x') or []) > 7:
        errs.append('a phone bar card takes at most 7 bars; a share image shows a few bars, not a table')
    for s in series:
        if len(s.get('values', [])) != len(spec.get('x', [])): errs.append(f'series "{s.get("name")}" length does not match x')
    if len(spec.get('alt', '')) > 1000: errs.append('alt text over 1,000 characters (Bluesky and X limits)')
    text = json.dumps(spec, ensure_ascii=False)
    for pat, why in FORBIDDEN:
        if re.search(pat, text, re.I if 'peer' in pat or 'price' in pat else 0): errs.append(why)
    return errs

def article_link(url):
    """What a card prints bottom left: the address of the article it was drawn from (founder, December 24, 2026: the grey
    line on every new graphic is a link to the article, not a note). A study page gives its short address,
    theeconomicnode.com/<code> (tools/shortlink.py; build.py short_links() serves the redirect); any other page gives its
    own address without the scheme. The alt text still names the source by its title."""
    m = re.fullmatch(re.escape(SITE['base_url']) + r'/research/([^/]+)/?', url or '')
    if m:
        code = SHORTLINK.code(m.group(1))
        if code:
            return SITE['base_url'].split('://', 1)[1] + f'/{code}'   # no "/s/" since Dec 28, 2026; /s/<code> still redirects
    return re.sub(r'^https?://', '', url or '').rstrip('/')

def chart_card(spec):
    errs = validate(spec)
    if errs: sys.exit('Spec refused:\n  ' + '\n  '.join(errs))
    shape = spec.get('shape', 'wide')
    w, h = SHAPES[shape]
    phone = shape == 'phone'
    k = 1.9 if phone else 1                              # the smallest chart lettering (17px) clears the phone minimum
    cw, ch = w - 2 * 72, 600 if phone else 330
    drop = 42 if spec.get('boundary') and not phone else 0     # wide shape: the one-line boundary takes this much room
    ch -= drop
    plot = line_chart(spec, cw, ch, k) if spec['chart'] == 'line' else bar_chart(spec, cw, ch, k)
    src = spec['source']
    src_txt = 'Source: synthetic example data' if spec['kind'] == 'example' else article_link(src['url'])
    stamp = ''
    if spec['kind'] == 'example':
        stamp = (f'<div style="position:absolute;right:72px;top:46px;border:2px solid #b3261e;color:#b3261e;border-radius:6px;'
                 f'padding:6px 12px;font:700 {32 if phone else 17}px/1 {SANS};letter-spacing:.06em">EXAMPLE · NOT A FINDING</div>')
    # One optional line straight under the title, in body-size ink: what the chart counts and does not (for charts about
    # coins or amounts, "This counts coins, not people or purchases."). The only text a share image adds to the chart.
    kind_px, title_px, sub_px, foot_px = (32, 60, 34, 32) if phone else (20, 44, 21, 19)
    boundary = (f'<div data-fit="boundary line" data-min="{max(MIN_TYPE[shape], sub_px - 2)}" style="margin-top:12px;font:500 {sub_px + 2}px/1.3 {SANS};'
                f'color:{INK};max-height:{round((sub_px + 2) * (2.7 if phone else 1.4))}px;overflow:hidden">{esc(spec["boundary"])}</div>') if spec.get('boundary') else ''
    head = f'''<div style="font:600 {kind_px}px/1 {SANS};letter-spacing:.08em;text-transform:uppercase;color:{INK2}{';margin-top:' + ('64px' if stamp and phone else '0')}">{html.escape(KINDS[spec['kind']])}</div>
  <div data-fit="title" data-min="{title_px - (12 if phone else 8)}" style="margin-top:16px;font:600 {title_px}px/1.12 {SERIF};color:{INK};letter-spacing:-0.01em;max-height:{round(title_px * (1.12 * (3 if phone else 2) + 0.3))}px;overflow:hidden;text-wrap:balance">{esc(spec['title'])}</div>
  {boundary}
  <div data-fit="subtitle" data-min="{max(MIN_TYPE[shape], sub_px - 3)}" style="margin-top:10px;font:400 {sub_px}px/1.3 {SANS};color:{INK2};max-height:{round(sub_px * 1.3 * (3 if phone else 2)) + 2}px;overflow:hidden">{esc(spec.get('subtitle', ''))}</div>'''
    foot = (f'<div data-fit="source line" data-min="{max(MIN_TYPE[shape], foot_px - 2)}" style="font:400 {foot_px}px/1.35 {SANS};color:{INK3};max-height:{round(foot_px * 1.35 * (4 if phone else 3)) + 2}px;overflow:hidden">'
            f'{html.escape(src_txt)}{("<br>" + html.escape(spec["note"])) if spec.get("note") else ""}</div>')
    if phone:
        body = f'''
<div style="position:absolute;left:0;top:0;right:0;height:10px;background:{BTC_BRAND}"></div>
{stamp}
<div style="position:absolute;inset:56px 72px 40px;display:flex;flex-direction:column">
  {head}
  <svg style="margin-top:36px;flex:none;font-family:{SANS}" width="{cw}" height="{ch}" viewBox="0 0 {cw} {ch}" role="img">{plot}</svg>
  <div style="margin-top:auto;border-top:1px solid {LINE};padding-top:18px">{foot}<div style="margin-top:14px">{wordmark(34)}</div></div>
</div>'''
    else:
        body = f'''
<div style="position:absolute;left:0;top:0;right:0;height:8px;background:{BTC_BRAND}"></div>
{stamp}
<div style="position:absolute;left:72px;right:72px;top:48px">
  {head}
</div>
<svg style="position:absolute;left:72px;top:{250 + drop}px;font-family:{SANS}" width="{cw}" height="{ch}" viewBox="0 0 {cw} {ch}" role="img">{plot}</svg>
<div style="position:absolute;left:72px;right:72px;bottom:30px;display:flex;justify-content:space-between;align-items:flex-end;gap:24px;border-top:1px solid {LINE};padding-top:14px">
  {foot}
  <div style="flex:none">{wordmark(24)}</div>
</div>'''
    return shell(w, h, body, MIN_TYPE[shape]), (w, h), spec['alt']

# ---------- link card with a call to action (variant D) ----------

def link_cue_card(spec):
    """Variant D of the link-preview card (founder Dec 28, 2026: "I like the Variant D"): the study's question as the big
    line, one takeaway line that differs from the post text, and an obvious link cue (a "Read the full study" button and the
    full address). Used when a discovery spec has a "takeaway"; the caveat stays in the alt text and the post, not on the
    picture. 1200x630."""
    for f in ('title', 'takeaway', 'url'):
        for pat, why in FORBIDDEN:
            if re.search(pat, spec[f], re.I):
                sys.exit(f'{f}: {why}')
    q = spec.get('hook') or spec.get('question') or spec['title']   # a hook line, when the study has one, replaces the literal question
    body = f'''
<div style="position:absolute;left:0;top:0;right:0;height:10px;background:{BTC_BRAND}"></div>
<div style="position:absolute;inset:38px 64px 40px;display:flex;flex-direction:column">
  <div style="flex:none;display:flex;justify-content:space-between;align-items:center"><div style="font:700 24px/1 {SANS};letter-spacing:.08em;text-transform:uppercase;color:{INK2}">{html.escape(KINDS['research'])}</div>{wordmark(30)}</div>
  <div data-fit="question" data-min="44" style="flex:none;margin-top:26px;max-height:200px;overflow:hidden;font:650 66px/1.08 {SERIF};color:{INK};letter-spacing:-0.01em">{esc(q)}</div>
  <div data-fit="takeaway" data-min="28" style="flex:1 1 0;min-height:0;overflow:hidden;margin-top:26px;font-size:40px"><div style="font:500 1em/1.28 {SANS};color:{INK2};border-left:6px solid {BTC_BRAND};padding-left:22px;height:100%;display:flex;align-items:center;text-wrap:balance"><span>{esc(spec['takeaway'])}</span></div></div>
  <div style="flex:none;margin-top:18px;display:flex;align-items:center;gap:22px;border-top:1px solid {LINE};padding-top:18px">
    <div style="flex:none;background:{INK};color:#fff;font:700 28px/1 {SANS};padding:15px 26px;border-radius:999px">Full study here →</div>
    <div data-fit="link" data-min="22" style="font:600 28px/1 {SANS};color:{INK};white-space:nowrap;overflow:hidden">{html.escape(article_link(spec["url"]))}</div></div>
</div>'''
    alt = (f'Link card from The Economic Node. Study: {q} {spec["takeaway"]} '
           + (f'What it doesn\'t show: {spec["caveat"]} ' if spec.get('caveat') else '') + 'Full study at ' + article_link(spec['url']) + '.')[:1000]
    return shell(1200, 630, body), (1200, 630), alt


# ---------- data discovery card ----------

def discovery_card(spec):
    """One surprising number, one plain sentence, the caveat, the source (PLAYBOOK.md 7a "discovery"). The sentence
    and the caveat shrink to a floor to fit and are never cut: if they do not fit at the floor, render() refuses.
    spec shape: "wide" (1200x675), "phone" (1080x1350) or "link" (1200x630, the link-preview shape)."""
    for f in ('number', 'sentence', 'caveat', 'title', 'url'):
        if not spec.get(f):
            sys.exit(f'discovery card needs {f}')
    for f in ('number', 'sentence', 'caveat', 'title'):
        for pat, why in FORBIDDEN:
            if re.search(pat, spec[f], re.I):
                sys.exit(f'{f}: {why}')
    shape = spec.get('shape', 'wide')
    if shape not in SHAPES:
        sys.exit(f'shape must be one of {", ".join(SHAPES)}')
    if shape == 'link' and spec.get('takeaway'):
        return link_cue_card(spec)
    w, h = SHAPES[shape]
    phone = shape == 'phone'
    link = shape == 'link'
    src = spec['title'] + (f', v{spec["version"]}' if spec.get('version') else '') + ' · ' + spec['url'].replace('https://', '')
    n = len(spec['number'])
    if link:   # link preview: 1200x630, type sized for a card shown about 350px wide
        size, kind_px, sent, sent_min, cav, foot, mark = (150 if n <= 10 else 112 if n <= 16 else 92 if n <= 24 else 70), 24, 40, 30, 30, 26, 30
    elif phone:
        size, kind_px, sent, sent_min, cav, foot, mark = (200 if n <= 8 else 150 if n <= 12 else 112 if n <= 16 else 84), 32, 52, 44, 38, 32, 34
    else:
        size, kind_px, sent, sent_min, cav, foot, mark = (150 if n <= 10 else 112 if n <= 16 else 88), 20, 34, 26, 26, 19, 24
    mt = 72 if phone else 24 if link else 48
    if n <= 24:   # a short figure or comparison: one line of big type
        headline = (f'<div data-fit="number" data-axis="x" data-min="{round(size * 0.6)}" style="flex:none;margin-top:{mt}px;font:650 {size}px/1 {SERIF};'
                    f'color:{INK};letter-spacing:-0.02em;white-space:nowrap;overflow:hidden">{html.escape(spec["number"])}</div>')
    else:         # a plain finding sentence (founder, Dec 31, 2026): up to two lines, balanced
        hs = 64 if phone else 50 if link else 54
        headline = (f'<div data-fit="title" data-min="{round(hs * 0.7)}" style="flex:none;margin-top:{mt}px;font:650 {hs}px/1.1 {SERIF};color:{INK};'
                    f'letter-spacing:-0.01em;text-wrap:balance;max-height:{round(hs * 1.1 * 2 + 4)}px;overflow:hidden">{html.escape(spec["number"])}</div>')
    body = f'''
<div style="position:absolute;left:0;top:0;right:0;height:{10 if phone or link else 8}px;background:{BTC_BRAND}"></div>
<div style="position:absolute;inset:{56 if phone else 38 if link else 48}px {64 if link else 72}px {40 if phone or link else 30}px;display:flex;flex-direction:column">
  <div style="flex:none;font:{700 if link else 600} {kind_px}px/1 {SANS};letter-spacing:.08em;text-transform:uppercase;color:{INK2}">{html.escape(KINDS['research'])} · data discovery</div>
  {headline}
  <div data-fit="text" data-min="{sent_min}" style="flex:1 1 0;min-height:0;overflow:hidden;margin-top:{44 if phone else 18 if link else 30}px;font-size:{sent}px">
    <div style="font:500 1em/{1.28 if link else 1.3} {SANS};color:{INK};text-wrap:balance">{esc(spec["sentence"])}</div>
    <div class="caveat" style="margin-top:{28 if phone else 14 if link else 16}px;font:400 {cav / sent:.4f}em/1.35 {SANS};color:{INK2}">What it doesn't show: {esc(spec['caveat'])}</div>
  </div>
  <div style="flex:none;margin-top:14px;display:flex;{'flex-direction:column;gap:14px' if phone else 'justify-content:space-between;align-items:flex-end;gap:24px'};border-top:1px solid {LINE};padding-top:14px">
    <div data-fit="source line" data-min="{max(MIN_TYPE[shape], foot - 2)}" style="font:{500 if link else 400} {foot}px/1.35 {SANS};color:{INK2 if link else INK3};max-height:{round(foot * 1.35 * (3 if phone else 2)) + 2}px;overflow:hidden">{html.escape(article_link(spec["url"]))}</div>
    <div style="flex:none">{wordmark(mark)}</div>
  </div>
</div>'''
    alt = (f'Data discovery card from The Economic Node. In large type: {spec["number"]}. {spec["sentence"]} '
           f'What it doesn\'t show: {spec["caveat"]} Source: {src}.')[:1000]
    return shell(w, h, body, MIN_TYPE[shape]), (w, h), alt


# ---------- a study's own chart (SVG) as a card ----------

def svg_card(svg, strip='', strip_h=0, width=1440, pad=24):
    """A chart a study publishes as SVG, as a PNG card: the drawing with a small margin, then an optional strip (the
    wordmark and short link). The margin and overflow:visible keep a label that the drawing sets flush against, or a
    little past, its own edge inside the picture; anything still past the picture's edge makes render() refuse."""
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
    inner = width - 2 * pad
    h = (round(inner * float(m.group(2)) / float(m.group(1))) if m else 800) + 2 * pad + strip_h
    doc = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{FONT_FACES}html,body{{margin:0;background:#fff;width:{width}px;height:{h}px;overflow:hidden}}'
           f'.c{{padding:{pad}px}}.c svg{{display:block;width:{inner}px;height:auto;overflow:visible}}</style></head><body>'
           f'<div id="card" style="width:{width}px;height:{h}px;overflow:hidden"><div class="c">{svg}</div>{strip}</div><script>{FIT_JS}</script></body></html>')
    return doc, (width, h)


def sentence_card(spec):
    """A card whose big line is one plain sentence (the post's own claim), with the source underneath (social voice rule S4,
    founder Dec 20, 2026: a sentence card stopped 71% of readers, a bare big number 25%). 1200x675."""
    for k in ('sentence', 'title', 'url'):
        if not spec.get(k):
            sys.exit(f'sentence card needs {k}')
    for pat, why in FORBIDDEN:
        if re.search(pat, spec['sentence'], re.I):
            sys.exit(f'sentence: {why}')
    w, h = 1200, 675
    src = spec['title'] + (f', v{spec["version"]}' if spec.get('version') else '') + ' · ' + spec['url'].replace('https://', '')
    n = len(spec['sentence'])
    size = 72 if n <= 90 else 62 if n <= 130 else 54 if n <= 170 else 46
    body = f'''
<div style="position:absolute;left:0;top:0;right:0;height:8px;background:{BTC_BRAND}"></div>
<div style="position:absolute;left:72px;right:72px;top:48px">
  <div style="font:600 20px/1 {SANS};letter-spacing:.08em;text-transform:uppercase;color:{INK2}">{html.escape(KINDS['research'])}</div>
  <div style="margin-top:70px;font:650 {size}px/1.18 {SERIF};color:{INK};letter-spacing:-0.01em;text-wrap:balance">{html.escape(spec["sentence"])}</div>
</div>
<div style="position:absolute;left:72px;right:72px;bottom:30px;display:flex;justify-content:space-between;align-items:flex-end;gap:24px;border-top:1px solid {LINE};padding-top:14px">
  <div style="font:400 19px/1.35 {SANS};color:{INK3}">{html.escape(article_link(spec["url"]))}</div>
  <div style="flex:none">{wordmark(24)}</div>
</div>'''
    alt = (f'Card from The Economic Node: {spec["sentence"]} Source: {src}.')[:1000]
    return shell(w, h, body), (w, h), alt

# The approved picture layouts (founder, December 24, 2026: "continue varying chart design as long as it's still clear").
# A layout is in this pool only once six simulated newcomers said back the same sample finding right from the picture
# alone, with no misread that the layout caused (tools/cards/README.md "Layouts" has the results, and the four forms
# that were tried and dropped: a sloping line, a line through periods, two dots on a line, circles sized by area).
# `shapes` are the kinds of finding a layout may draw (postcards.py picks from them):
#   parts   a count out of a whole ("22 of every 100")      change  the same thing in two periods
#   groups  two to four things compared
LAYOUTS = {
    'bars':    {'rows': (1, 3), 'shapes': ('parts', 'change', 'groups'), 'what': 'bars lying on one scale that starts at zero'},
    'dots':    {'rows': (1, 2), 'shapes': ('parts',),                    'what': 'blocks of 100 dots (or one row of 2 to 16), some filled'},
    'columns': {'rows': (2, 4), 'shapes': ('parts', 'change', 'groups'), 'what': 'upright bars on one scale that starts at zero'},
    'units':   {'rows': (1, 2), 'shapes': ('change', 'groups'),          'what': 'one small square for each one counted, whole counts up to 100'},
}


def picture_card(spec):
    """A card whose main part is a picture of the post's own numbers (founder, Dec 23, 2026: "the graphic should be the
    most interesting part of the post"). 1200x675. The spec: title (the finding, plain words), sub (what is counted),
    picture, one of LAYOUTS: "dots" (each row a block of 100 dots, `value` of them filled; or, with `total` 2 to 16, one row
    of that many dots), "bars" (each row a bar on one shared scale of 0 to `scale`), "columns" (the same, upright) or
    "units" (one small square for each one counted, whole counts up to 100, with `each` saying what a square is). For
    bars and columns, `whole` true means the scale is the whole, such as 100 of every 100, and a grey track shows it. Without
    it no track is drawn, so a bar never looks like a part of something it is not: a reader took 11 of 100 on a scale of 15
    for "nearly all"), rows [{label, value, big, small, pale}], limit (the one thing the figures cannot show), source
    (study title, for the alt text) and url (printed bottom left as the article's short address). Every row carries its own label and its figure in words, so the picture works shared alone.
    In a simulated feed the picture was the most interesting part for 8 to 10 of 12 newcomers, against 0 to 3 for a
    plain-sentence card."""
    for k in ('title', 'sub', 'picture', 'rows', 'limit', 'source', 'url'):
        if not spec.get(k):
            sys.exit(f'picture card needs {k}')
    kind, rows = spec['picture'], spec['rows']
    if kind not in LAYOUTS:
        sys.exit('picture must be one of ' + ', '.join(f'"{k}"' for k in LAYOUTS))
    lo, hi = LAYOUTS[kind]['rows']
    if not lo <= len(rows) <= hi:
        sys.exit(f'a "{kind}" picture takes {lo} to {hi} rows: {LAYOUTS[kind]["what"]}')
    for r in rows:
        for k in ('label', 'value', 'big', 'small'):
            if r.get(k) in (None, ''):
                sys.exit(f'each row needs {k}')
    text = ' '.join([spec['title'], spec['sub'], spec['limit'], spec.get('each') or ''] + [f'{r["label"]} {r["big"]} {r["small"]}' for r in rows])
    for pat, why in FORBIDDEN:
        if re.search(pat, text, re.I):
            sys.exit(f'picture card: {why}')
    w, h = 1200, 675
    deep, pale, empty = SERIES[0], PALETTE.ordered(2)[0], '#d9d6cf'
    pic = ''
    if kind == 'dots':
        rad, gap = 11, 6
        gw, gh = 20 * (2 * rad + gap) - gap, 5 * (2 * rad + gap) - gap
        for r in rows:
            n, total = round(float(r['value'])), int(spec.get('total') or 100)
            if total not in (100,) and not 2 <= total <= 16:
                sys.exit('dots are counted out of 100, or out of a small total of 2 to 16 (one dot each, in one row)')
            if not 0 <= n <= total:
                sys.exit(f'a dots row is a count out of {total}')
            if total == 100:
                cells = ''.join(f'<circle cx="{rad + (i // 5) * (2 * rad + gap)}" cy="{rad + (i % 5) * (2 * rad + gap)}" r="{rad}" fill="{deep if i < n else empty}"/>'
                                for i in range(100))
            else:   # a small total: one row of bigger dots, centred in the same box
                br = min(22, (gw / total - 8) / 2); step = gw / total
                cells = ''.join(f'<circle cx="{step * (i + 0.5):.1f}" cy="{gh / 2}" r="{br:.1f}" fill="{deep if i < n else empty}"/>' for i in range(total))
            pic += (f'<div style="display:flex;align-items:center;gap:28px;height:{330 // len(rows)}px">'
                    f'<div data-fit="row label" style="flex:none;width:150px;font:600 30px/1.1 {SANS};color:{INK}">{esc(r["label"])}</div>'
                    f'<svg style="flex:none" width="{gw}" height="{gh}" viewBox="0 0 {gw} {gh}" aria-hidden="true">{cells}</svg>'
                    f'<div data-fit="figure" data-min="18" style="flex:1;min-width:0;overflow:hidden;white-space:nowrap;font:400 26px/1.15 {SANS};color:{INK2}"><span style="font-weight:700;font-size:2.4em;line-height:1;color:{INK}">{esc(r["big"])}</span><br>{esc(r["small"])}</div></div>')
    else:
        scale = float(spec.get('scale') or (max(float(r['value']) for r in rows) if kind == 'units' else 0))
        if scale <= 0 or any(not 0 <= float(r['value']) <= scale for r in rows):
            sys.exit(f'{kind} need a scale, and every value between 0 and the scale (one shared scale, starting at zero)')
        track = 480
    fig = lambda r, px, em: (f'<div data-fit="figure" data-min="18" style="align-self:stretch;min-width:0;overflow:hidden;white-space:nowrap;font:400 {px}px/1.15 {SANS};color:{INK2}">'
                             f'<span style="font-weight:700;font-size:{em}em;line-height:1;color:{INK}">{esc(r["big"])}</span><br>{esc(r["small"])}</div>')
    if kind == 'columns':     # upright bars on one zero-based scale, the figure in words over each, the label under it
        top = 190             # the tallest a column can be
        for r in rows:
            bh = max(6, round(top * float(r['value']) / scale)) if float(r['value']) > 0 else 0
            pic += (f'<div style="flex:1 1 0;min-width:0;height:330px;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;text-align:center">'
                    + fig(r, 23, 2.1) +
                    f'<div style="flex:none;position:relative;margin-top:8px;width:150px;height:{top if spec.get("whole") else bh}px;background:{SOFT if spec.get("whole") else "transparent"};border-radius:4px 4px 0 0">'
                    f'<div style="position:absolute;left:0;right:0;bottom:0;height:{bh}px;background:{pale if r.get("pale") else deep};border-radius:4px 4px 0 0"></div></div>'
                    f'<div style="flex:none;align-self:stretch;border-top:2px solid {INK2};padding-top:8px">'
                    f'<div data-fit="row label" data-min="20" style="height:32px;overflow:hidden;font:600 27px/1.15 {SANS};color:{INK}">{esc(r["label"])}</div></div></div>')
        pic = f'<div style="display:flex;height:330px">{pic}</div>'
    elif kind == 'units':     # one small square for each one counted, so 74 is 74 squares: nothing to read off a scale
        if any(float(r['value']) != int(float(r['value'])) or not 1 <= float(r['value']) <= 100 for r in rows) or not spec.get('each'):
            sys.exit('units draw one square for each one counted: whole values from 1 to 100, and `each` saying what one square is')
        for r in rows:
            cells = ''.join(f'<rect x="{(i % 25) * 20}" y="{(i // 25) * 20}" width="16" height="16" rx="2" fill="{pale if r.get("pale") else deep}"/>' for i in range(int(float(r['value']))))
            pic += (f'<div style="display:flex;align-items:center;gap:24px;height:{290 // len(rows)}px">'
                    f'<div data-fit="row label" data-min="20" style="flex:none;width:230px;max-height:{290 // len(rows) - 8}px;overflow:hidden;font:600 28px/1.15 {SANS};color:{INK}">{esc(r["label"])}</div>'
                    f'<div style="flex:none;width:496px"><svg style="display:block" width="496" height="{(nlines := -(-int(float(r["value"])) // 25)) * 20 - 4}" viewBox="0 0 496 {nlines * 20 - 4}" aria-hidden="true">{cells}</svg></div>'
                    f'<div style="flex:1;min-width:0;overflow:hidden">' + fig(r, 24, 2.3) + '</div></div>')
        pic += f'<div data-fit="key" data-min="18" style="height:36px;overflow:hidden;font:400 21px/36px {SANS};color:{INK2}"><span style="display:inline-block;width:16px;height:16px;border-radius:2px;background:{deep};vertical-align:-1px;margin-right:10px"></span>{esc(spec["each"])}</div>'
    elif kind == 'bars':
        for r in rows:
            bw = max(6, round(track * float(r['value']) / scale)) if float(r['value']) > 0 else 0   # nothing found draws no bar
            pic += (f'<div style="display:flex;align-items:center;gap:24px;height:{min(140, 330 // len(rows))}px">'
                    f'<div data-fit="row label" style="flex:none;width:230px;font:600 28px/1.15 {SANS};color:{INK}">{esc(r["label"])}</div>'
                    f'<div style="flex:none;position:relative;width:{track}px;height:64px;background:{SOFT if spec.get("whole") else "transparent"};border-radius:4px">'
                    f'<div style="position:absolute;left:0;top:0;bottom:0;width:{bw}px;background:{pale if r.get("pale") else deep};border-radius:0 4px 4px 0"></div></div>'
                    f'<div data-fit="figure" data-min="18" style="flex:1;min-width:0;overflow:hidden;white-space:nowrap;font:400 24px/1.15 {SANS};color:{INK2}"><span style="font-weight:700;font-size:2.3em;line-height:1;color:{INK}">{esc(r["big"])}</span><br>{esc(r["small"])}</div></div>')
    src = spec['source'] + ' · ' + spec['url'].replace('https://', '').split('/')[0]
    body = f"""
<div style="position:absolute;left:0;top:0;right:0;height:8px;background:{BTC_BRAND}"></div>
<div style="position:absolute;left:64px;right:64px;top:38px;height:150px;overflow:hidden">
  <div data-fit="title" data-min="36" style="max-height:106px;overflow:hidden;font:650 46px/1.12 {SERIF};color:{INK};letter-spacing:-0.01em">{esc(spec["title"])}</div>
  <div data-fit="sub" data-min="21" style="margin-top:12px;max-height:34px;overflow:hidden;font:400 25px/1.3 {SANS};color:{INK2}">{esc(spec["sub"])}</div>
</div>
<div id="pic" style="position:absolute;left:64px;right:64px;top:196px;height:330px;overflow:hidden">{pic}</div>
<div data-fit="limit" data-min="21" style="position:absolute;left:64px;right:64px;top:536px;height:64px;overflow:hidden;font:500 24px/1.3 {SANS};color:{INK}">{esc(spec["limit"])}</div>
<div style="position:absolute;left:64px;right:64px;bottom:22px;display:flex;justify-content:space-between;align-items:flex-end;gap:24px;border-top:1px solid {LINE};padding-top:12px">
  <div style="font:400 18px/1.3 {SANS};color:{INK3};white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{esc(article_link(spec["url"]))}</div>
  <div style="flex:none">{wordmark(24)}</div>
</div>"""
    said = '; '.join(f'{r["label"]}: {r["big"]} {r["small"]}' for r in rows)
    drawn = {'dots': f'Rows of {spec["total"]} dots' if spec.get('total') else 'Blocks of 100 dots', 'bars': 'Bars on one scale',
             'columns': 'Columns on one scale', 'units': 'Rows of small squares, one for each one counted'}[kind]
    alt = (f'Picture card from The Economic Node. {spec["title"]}. {spec["sub"]}. {drawn}. {said}. {spec["limit"]} Source: {src}.')[:1000]
    return shell(w, h, body), (w, h), alt

# ---------- rendering ----------

def find_chrome():
    cands = [os.environ.get('CHROME')] + [shutil.which(n) for n in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome')]
    cands += sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome'))
    cands += ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', r'C:\Program Files\Google\Chrome\Application\chrome.exe']
    return next((c for c in cands if c and os.path.exists(c)), None)

def problems(chrome, src, size):
    """What the card page reports about itself once laid out (FIT_JS): text that does not fit, a chart label past the
    edge, lettering under the shape's minimum. A page that never reports is itself a problem: nothing is assumed fine."""
    r = subprocess.run([chrome, '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                        '--virtual-time-budget=3000', f'--window-size={size[0] + 200},{size[1] + 400}', '--dump-dom', 'file://' + src],
                       capture_output=True, text=True)
    m = re.search(r'<html[^>]*\bdata-card-problems="([^"]*)"', r.stdout)
    if 'data-card-checked="1"' not in r.stdout or not m:
        return ['the card could not be checked for cut-off text (the page did not report)']
    return [html.unescape(x) for x in m.group(1).split(' | ') if x]


def render(doc, size, out):
    if out.endswith('.html'):
        open(out, 'w', encoding='utf-8').write(doc); return
    chrome = find_chrome()
    if not chrome: sys.exit('No Chrome or Chromium found. Install one, set CHROME=/path/to/chrome, or write .html instead.')
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, 'card.html'); open(src, 'w', encoding='utf-8').write(doc)
        bad = problems(chrome, src, size)
        if bad:
            sys.exit(f'Card refused ({os.path.basename(out)}), nothing written:\n  ' + '\n  '.join(bad))
        subprocess.run([chrome, '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1', '--virtual-time-budget=3000',
                        f'--window-size={size[0]},{size[1]}', f'--screenshot={os.path.abspath(out)}', 'file://' + src],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not os.path.exists(out): sys.exit('Rendering failed: no PNG written.')

def main(a):
    shape = None
    if len(a) >= 2 and a[0] == '--shape':
        shape, a = a[1], a[2:]
    def load(path):
        spec = json.load(open(path, encoding='utf-8'))
        return {**spec, 'shape': shape} if shape else spec
    if len(a) == 2 and a[0] == 'site':
        doc, size, alt = site_card(); out = a[1]
    elif len(a) == 3 and a[0] == 'chart':
        doc, size, alt = chart_card(load(a[1])); out = a[2]
    elif len(a) == 3 and a[0] == 'sentence':
        doc, size, alt = sentence_card(json.load(open(a[1], encoding='utf-8'))); out = a[2]
    elif len(a) == 3 and a[0] == 'picture':
        doc, size, alt = picture_card(json.load(open(a[1], encoding='utf-8'))); out = a[2]
    elif len(a) == 3 and a[0] == 'discovery':
        doc, size, alt = discovery_card(load(a[1])); out = a[2]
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

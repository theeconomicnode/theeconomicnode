#!/usr/bin/env python3
"""
standalone_check.py: does each reused text make sense on its own? (founder, December 19, 2026;
distribution/WRITING-STANDARD.md, the standalone ("cold reader") requirement).

A study's headline, finding sentence, search title and description, reader question and summary are reused on the
homepage, the register, search results, posts and feeds, away from the page that gives them context. This checks the
demonstrable failures only; ambiguous cases are left to the editorial reviewer, which quotes each text on its own.

  python3 tools/standalone_check.py studies/<slug> [...]     checks study.json fields (also run by release_check.py
                                                             and build.py --check)

FAIL (blocks): a reused text that opens with a pronoun or demonstrative that points outside it ("It", "This", "They",
"These", "Such", "The gap ..." unless the gap is named straight after, "The gap between ..."), or with a bare answer to a
question the reader can't see ("Yes, strongly: ...", "Small coins, yes: ...", "Mostly the US dollar."), or that uses
"did it" / "do it" / "does so" for an action it never names; a headline or search title that states a rise, fall or cause
as a present-tense general rule ("When blocks come slower, fees rise"), unless study.json says "causal_design": true.
Studies dated before SHORT_FROM only warn on short_answer, whose rule is newer.
WARN (the reviewer decides): a finding sentence with no number or period in it (missing scope); a title, chart title or
caption that opens "When/As/If ..." with no past-tense verb (tense carries strength, WRITING-STANDARD section 3); a label
coined inside the study ("the bar", "main measure", "H1"); a word for people, payments or decisions where the chain
records coins and amounts (evidence_words.NOUNS); a caption over 170 characters.
CHARTS (same file): each chart must carry a finding title, a subtitle, a source line, the subject (Bitcoin) and no cut-off text, and its title must not point at the article ("the bar", "both tests"). Studies dated from Dec 19, 2026 fail; older ones warn until their next version. Captions get the text checks above.
Every chart, shared or page-only (study.json chart "page_only": true, WRITING-STANDARD.md section 3b): one typeface (Inter) and no
text past the chart's edges, judged from each text's position and anchor. Shared charts also warn on study shorthand anywhere in
the chart ("set in advance", "main test", "Population B"; "the bar" fails), on more than two ranges written into labels as
"(a to b)" (draw them instead), and on "points" or "pts" with no "percentage" to say what kind of points. A page-only chart can't
be the key chart.
CHART RULES FROM THE DECEMBER 20, 2026 CHART AUDIT (STUDY-PACKAGE.md "Chart rules from the reader tests"). All warn; they
were added as warnings and are raised to failures only by a recorded decision:
  words inside the plot that simulated newcomers stopped at ("sats", "tenth", "log scale", "annualised", "beyond chance",
  "held out", "Fixed age mix", "timestamp shift", "inscriptions", "×2"), looked for in every label of a shared chart, not only its title;
  a number axis that runs backwards (high values on the left, or at the bottom), or a note that has to say so ("fewer to
  the right"): a chart reads in the direction of its title;
  a colour that is not in tools/chart_palette.py;
  a chart whose title on the page differs from the title drawn in its image: one title per chart.
"""
import json, os, re, sys

FIELDS = ('title', 'search_title', 'finding_sentence', 'search_description', 'reader_question', 'summary', 'short_answer')
# A noun phrase such as "The gap" points outside the text unless the text names it straight away ("The gap between ...").
OPENER = re.compile(r"^\W*(it|this|that|these|those|they|them|such|the (?:gap|reset|result|effect|pattern|change|rule|former|latter)\b(?! (?:between|of)\b))\b", re.I)
SOFT_THE = re.compile(r"^\W*the same\b", re.I)
# A bare answer to a question the reader never sees (founder, December 16, 2026; same rule as posts in tools/distribute/check.py).
ANSWER_OPENER = re.compile(r"^\s*(?:(?:yes|no|partly|mostly|not really|not clearly|somewhat|largely|only partly)\b[^.?!\n]{0,25}?[,:;.]"
                           r"|[^.?!\n]{0,40}?,\s*(?:yes|no)\s*[:;,])", re.I)
SHORT_FROM = '2026-12-20'   # short_answer joined the checked fields on December 19, 2026; older studies warn
# Labels coined while doing a study, which a cold reader can't place (WRITING-STANDARD section 3, "No private names").
PRIVATE = re.compile(r"\b(?:the bar|its bar|(?:our )?main measure|the (?:dollar|bitcoin) side|H[1-9]\b|class (?:confirmed|supported)|"
                     r"point estimate|preset (?:doubling|bar)|held[- ]out|population [A-Z]\b|specifications?\b|both tests|every version)", re.I)
# A general rule in the present tense: "When/As/If X, Y" with no past-tense verb anywhere (WRITING-STANDARD section 3, tense).
WHEN_START = re.compile(r"^\W*(?:when|as|if|whenever|once)\b", re.I)
PAST = re.compile(r"\b(?:\w+ed|came|were|was|rose|fell|grew|got|went|made|had|did|paid|kept|held|took|gave|shrank|left|ran|sat|"
                  r"spent|sent|became|drew|brought|stood|saw|bore|led|meant|won|lost)\b", re.I)
ELLIPSIS = re.compile(r"\b(?:did|do|does|doing|done) (?:it|so)\b(?! (?:again|too|differently))", re.I)
# "When X, Y rise(s)/fall(s)", "X cause(s)/drive(s)/make(s) Y": a general rule in the present tense.
RULE = re.compile(r"^(?:when|as|if|whenever|once)\b[^,?]{3,80},[^?]{2,80}\b(?:rise|rises|fall|falls|grow|grows|shrink|shrinks|jump|jumps|drop|drops|surge|surges)\W*$", re.I)
CAUSE = re.compile(r"\b(?:causes?|drives?|makes?|forces?|leads? to|results? in)\b", re.I)


def dangling_action(t):
    """"did it" and the like, when it sits in the FIRST sentence, where nothing earlier in the text can name the action.
    Later in a text the action is usually named by an earlier sentence ("...leaving block space unused. One pool doing it..."),
    which is fine, so that case is left to the reviewer."""
    m = ELLIPSIS.search(t)
    if not m or re.search(r'[.!?]\s', t[:m.start()]):
        return None
    # "do so" after a modal that names the action earlier in the same sentence ("Miners could slow blocks ..., but ... they
    # did so") is fine; "did it" always needs its action named.
    if m.group(0).lower().endswith(' so') and re.search(r"\b(?:could|would|can|may|might|should)\s+(?!be\b|have\b)[a-z]{3,}", t[:m.start()], re.I):
        return None
    return m


YEARISH = re.compile(r"\b(?:19|20)\d\d\b|\d")


def tense_warning(field, t):
    """WARN when a title or caption reads as a present-tense general rule ("When fees rise, clean-ups get smaller")."""
    if t.rstrip().endswith('?') or not WHEN_START.match(t) or PAST.search(t):
        return []
    return [('WARN', f'{field} reads as a present-tense rule ("{t[:60]}"); use the past tense for what happened in the period studied, unless the design is causal')]


def soft_warnings(field, t):
    """Judgement calls the reviewer decides: private labels and words for people, payments or decisions."""
    import evidence_words
    out = []
    m = PRIVATE.search(t)
    if m:
        out.append(('WARN', f'{field} uses "{m.group(0)}", a label from inside the study; say what it is or leave it out'))
    for w in evidence_words.noun_hits(t)[:1]:
        out.append(('WARN', f'{field} says "{w}": the chain records coins, amounts and addresses, not people, payments or decisions; check the study shows it'))
    return out


def check_text(field, text, causal=False, strict_short=True):
    """Returns [(level, message)] for one reused text."""
    out = []
    t = (text or '').strip()
    if not t:
        return out
    hard = 'FAIL' if (field != 'short_answer' or strict_short) else 'WARN'
    if field != 'reader_question' and OPENER.match(t):
        out.append((hard, f'{field} opens with "{OPENER.match(t).group(1)}", which points outside the text; name the subject'))
    elif field != 'reader_question' and SOFT_THE.match(t):
        out.append(('WARN', f'{field} opens with "the same"; check that the text names what it is the same as'))
    if field != 'reader_question' and ANSWER_OPENER.match(t):
        # Blocks only the short answer, which is where the habit lives; elsewhere "No pool, in 2009-2026, ..." is a fine opening.
        out.append((hard if field == 'short_answer' else 'WARN', f'{field} opens by answering a question the reader can\'t see ("{t[:30]}..."); state the finding with its subject'))
    elif field == 'reader_question' and re.match(r"^\W*(it|this|that|these|those|they)\b", t, re.I):
        out.append(('FAIL', f'{field} opens with a pronoun that points outside the text; name the subject'))
    m = dangling_action(t)
    if m and field in ('finding_sentence', 'search_description', 'summary', 'title', 'search_title', 'short_answer'):
        out.append((hard, f'{field} says "{m.group(0)}" without naming the action; the sentence must stand without the headline'))
    if field in ('title', 'search_title') and not causal:
        if RULE.match(t):
            out.append(('FAIL', f'{field} states a present-tense rule ("{t}"); say what happened in the period studied, e.g. "came slower, ... were higher"'))
        elif CAUSE.search(t) and field == 'title' and not t.rstrip().endswith('?'):
            out.append(('FAIL', f'{field} states a cause ("{t}"); say what went with what, unless study.json sets "causal_design": true'))
    if field == 'finding_sentence' and not YEARISH.search(t):
        out.append(('WARN', f'{field} has no number or period in it, so its scope is unstated'))
    if field in ('title', 'search_title') and not causal and not any(l == 'FAIL' and 'rule' in msg for l, msg in out):
        out += tense_warning(field, t)
    out += soft_warnings(field, t)
    return out


def check_study(d):
    p = os.path.join(d, 'study.json')
    try:
        sj = json.load(open(p, encoding='utf-8'))
    except Exception as ex:
        return [('FAIL', f'cannot read {p}: {ex}')]
    out = []
    strict_short = str(sj.get('date') or '') >= SHORT_FROM
    for f in FIELDS:
        v = sj.get(f)
        if isinstance(v, str):
            out += check_text(f, v, bool(sj.get('causal_design')), strict_short)
    out += check_charts(d)
    return out


CAPTION_MAX = 170
CAPTION_POINTER = re.compile(r"^\W*(?:both|neither|these|those|the same|the (?:ratio|bar|line|gap|former|latter)\b(?! (?:between|of)\b))\b", re.I)
MANY_DOTS = 60                 # more marks than three yearly lines carry: a scatter, whatever is drawn through it
SIZE_CLASS = re.compile(r'\d[\d,.]*\s?\+\s?BTC|\d[\d,.]*\s?BTC or more|\bwhales?\b', re.I)
NOT_PEOPLE = re.compile(r'not (?:people|holders|owners|persons)|coins, not', re.I)
OTHER_LINES_MAX = 3            # a shared chart that is not the key chart: three lines still read (11 of 12 restated one correctly)
CHART_FROM = '2026-12-19'     # studies dated from this day fail; older published studies warn until their next version
UNDEFINED_TITLE = re.compile(r"^(?:both|these|those|this|that|the same)\b|\b(?:the bar|the line|the gap|the former|the latter)\b", re.I)


def chart_texts(svg):
    """(title, subtitle, other visible text lines) of a chart SVG made by tools/ or a study's rebuild code."""
    import html as _h
    # A <text> may hold its wrapped lines as <tspan>s (charts from the December 18 chart code on): read it as one
    # text for the title and subtitle, and as separate lines for the cut-off check.
    els, ts = [], []
    for m in re.finditer(r'<text([^>]*)>(.*?)</text>', svg, re.S):
        lines = [_h.unescape(x).strip() for x in re.split(r'<tspan[^>]*>|</tspan>', m.group(2))]
        lines = [x for x in lines if x and '<' not in x]
        if lines:
            els.append((m.group(1), ' '.join(lines))); ts += lines
    # A wrapped title or subtitle is several elements in a row at the same size (20 or 22 px, then 13 to 16 px). The
    # subtitle is only the run directly under the title: legend and row labels of the same size are the plot.
    big = lambda a: re.search(r'font-size="2[02]"', a)
    title = ' '.join(t for a, t in els[:4] if big(a)) or (ts[0] if ts else '')
    rest = [(a, t) for a, t in els if not big(a)]
    size = lambda a: (re.search(r'font-size="(\d+)"', a) or [None, ''])[1]
    yof = lambda a: float((re.search(r'\by="([\d.]+)"', a) or [None, '0'])[1])
    xof = lambda a: (re.search(r'\bx="([\d.]+)"', a) or [None, ''])[1]
    run = []
    for a, t in rest[:8]:
        if size(a) not in ('13', '14', '15', '16') or 'text-anchor' in a: break
        if run and (size(a) != size(run[0][0]) or xof(a) != xof(run[0][0]) or not 0 < yof(a) - yof(run[-1][0]) <= 24): break
        run.append((a, t))
    sub = ' '.join(t for a, t in run)[:400]
    return title, sub, ts


def drawn_title(svg):
    """The title drawn in a chart image, or '' when the file has no title in the house form (a 20 or 22 px line among
    its first four texts). chart_texts() falls back to the first text of any kind; a caller that shows the title to
    readers must not."""
    first = re.findall(r'<text([^>]*)>', svg, re.S)[:4]
    return chart_texts(svg)[0].strip() if any(re.search(r'font-size="2[02]"', a) for a in first) else ''


def chart_footer(svg):
    """The note under the chart: the run of consecutive <text> lines at the same x that contains the Source line."""
    key = lambda a: tuple(m.group(1) if m else None for m in (re.search(r'\b%s="([^"]+)"' % k, a) for k in ('x', 'font-size')))
    items = [(key(a), t) for a, t in re.findall(r'<text([^>]*)>([^<]+)</text>', svg)]
    src = [i for i, (_, t) in enumerate(items) if re.search(r'\bsource\b', t, re.I)]
    if not src:
        return ''
    i = j = src[-1]
    while i > 0 and items[i - 1][0] == items[j][0]: i -= 1
    while j + 1 < len(items) and items[j + 1][0] == items[src[-1]][0]: j += 1
    return ' '.join(t for _, t in items[i:j + 1])


# Study shorthand: words that only make sense inside the study (WRITING-STANDARD.md section 3b). "the bar" fails because the
# rule names it; the rest warn, because a few have plain uses.
BAR = re.compile(r"\bthe bar\b", re.I)
SHORTHAND = re.compile(r"\b(?:set in advance|preset|the test|tested measure|main test|main measure|main comparison|second comparison|"
                       r"other half of (?:the )?data|population [a-z]\b|baseline years?|pooled|held[- ]out|break point|own trend|added trend)", re.I)
# Words that make a chart title or subtitle unreadable alone (founder, December 21, 2026: "this title and subtitle should have
# been clearer"). The F17 chart said "extra spending of hour-old coins ... than nearby ages predict" and passed every other check.
TITLE_JARGON = re.compile(r"\b(?:nearby ages?|ages? predict\w*|predict(?:s|ed|ion|ions)?|hour-old|extra spending|bunching|baseline|placebo|"
                          r"counterfactual|excess|residuals?|elasticity|z-scores?|blocks? old|six to seven blocks)\b", re.I)
WRITTEN_RANGE = re.compile(r"\(\s*[−+-]?[\d.,]+\s*(?:%|s|pts?|×)?\s*(?:to|–)\s*[−+-]?[\d.,]+")
BARE_POINTS = re.compile(r"(?:\d|\bin|\bper)\s*(?:points|pts)\b", re.I)   # a unit ("+5 points", "in points"), not "data points"


def _width(text, size, bold=False):
    """Rough rendered width of a line of Inter: within about 10% of what a browser draws for the charts in studies/."""
    w = 0.0
    for ch in text:
        w += (0.3 if ch in "il.,:;'|!’ ()[]ftjrI" else 0.45 if ch == '1' else 0.85 if ch in 'mwMW%' else
              0.64 if ch.isupper() or ch.isdigit() or ch in '+−-–×$#?' else 0.27 if ch == ' ' else 0.55)
    return w * size * (1.06 if bold else 1)


def _geometry(svg):
    """(x_min, x_max, font-family, text) of every line of text (a <text>, or each of its <tspan> lines), its x shifted by any
    translate() of the groups around it. None when the file is not well-formed XML (a browser then shows nothing or
    falls back to defaults)."""
    import xml.etree.ElementTree as ET
    try:
        root = ET.fromstring(svg)
    except ET.ParseError:
        return None
    out = []

    def num(v, d):
        try:
            return float(str(v).split()[0])
        except (TypeError, ValueError, IndexError):
            return d

    def walk(el, dx, fam, anchor, size, weight):
        m = re.match(r'\s*translate\(\s*([-\d.]+)', el.get('transform') or '')
        dx += float(m.group(1)) if m else 0
        fam, anchor = el.get('font-family') or fam, el.get('text-anchor') or anchor
        size, weight = num(el.get('font-size'), size), el.get('font-weight') or weight
        if el.tag.split('}')[-1] == 'text':
            spans = [c for c in el if c.tag.split('}')[-1] == 'tspan']
            lines = [(num(c.get('x'), num(el.get('x'), 0)), num(c.get('font-size'), size), ''.join(c.itertext()).strip()) for c in spans] \
                or [(num(el.get('x'), 0), size, ''.join(el.itertext()).strip())]
            for x, fs, t in lines:
                if not t:
                    continue
                w = _width(t, fs, str(weight).isdigit() and int(weight) >= 600)
                x0 = x + dx - (w if anchor == 'end' else w / 2 if anchor == 'middle' else 0)
                out.append((x0, x0 + w, fam, t))
            return
        for ch in el:
            walk(ch, dx, fam, anchor, size, weight)
    walk(root, 0.0, root.get('font-family'), 'start', 16.0, '400')
    return out


# Words inside the plot that simulated newcomers stopped at (chart audit and reader tests, December 20, 2026;
# distribution/READING-ORDER.md, "Charts"). Looked for in every line of a shared chart. A warning: a few have plain uses.
PLOT_WORDS = re.compile(r"\b(?:sats|satoshis?|tenths?|deciles?|quintiles?|percentiles?|log(?:arithmic)?[- ]scale|annuali[sz]ed|"
                        r"beyond chance|fixed age mix|timestamp shift|the test['’]s bar|inscriptions?|basis points|bps|"
                        r"vbytes?|sat/vB|p[- ]?value|std\.? ?dev|sigma|held[- ]out|fortnights?|what[- ]ifs?)\b|[×÷]\s?\d|\d\s?[×÷]", re.I)
SAYS_REVERSED = re.compile(r"\b(?:fewer|less|lower|smaller|slower|older|weaker|cheaper) (?:to|on) the right\b|"
                           r"\b(?:more|higher|larger|bigger|faster|newer|stronger|dearer) (?:to|on) the left\b|"
                           r"\b(?:reversed|inverted|flipped) (?:axis|scale)\b|\baxis (?:is )?(?:reversed|inverted|flipped)\b", re.I)
_TICK = re.compile(r"^[−+-]?\$?\d[\d,]*(?:\.\d+)?\s?(?:%|[kKmM]|bn|pp)?$")


def _tick_value(t):
    """The number a tick label stands for, or None when the label is not a bare number ("2013–16", "100 BTC or more")."""
    t = t.strip()
    if not _TICK.match(t):
        return None
    v = float(re.sub(r"[^\d.]", '', t.replace(',', '')) or 0)
    mult = {'k': 1e3, 'm': 1e6}.get(t[-1].lower(), 1e9 if t.endswith('bn') else 1)
    return (-v if t[0] in '−-' else v) * mult


def _placed_text(svg):
    """(x, y, anchor, text) of every <text> with no <tspan> lines, shifted by the translate() of the groups around it."""
    import xml.etree.ElementTree as ET
    try:
        root = ET.fromstring(svg)
    except ET.ParseError:
        return []
    out = []

    def num(v):
        try:
            return float(str(v).split()[0])
        except (TypeError, ValueError, IndexError):
            return 0.0

    def walk(el, dx, dy, anchor):
        m = re.match(r'\s*translate\(([^)]*)\)', el.get('transform') or '')
        if m:
            nums = re.findall(r'-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?', m.group(1))
            dx += float(nums[0]) if nums else 0.0
            dy += float(nums[1]) if len(nums) > 1 else 0.0
        anchor = el.get('text-anchor') or anchor
        if el.tag.split('}')[-1] == 'text':
            if not len(el) and 'rotate' not in (el.get('transform') or ''):
                out.append((num(el.get('x')) + dx, num(el.get('y')) + dy, anchor, (el.text or '').strip()))
            return
        for ch in el:
            walk(ch, dx, dy, anchor)
    walk(root, 0.0, 0.0, 'start')
    return out


def reversed_axes(svg):
    """Names of number axes that run backwards: 'across' when the tick values fall from left to right, 'up' when they
    grow downwards. An axis is three or more bare-number labels on one line (across) or in one right-aligned column (up).
    Years in a column are left alone: a table of years reads from the top down."""
    rows, cols = {}, {}
    for x, y, anchor, t in _placed_text(svg):
        v = _tick_value(t)
        if v is None:
            continue
        rows.setdefault(round(y), []).append((x, v))
        if anchor == 'end':
            cols.setdefault(round(x), []).append((y, v))
    bad = []
    for pts in rows.values():
        vals = [v for _, v in sorted(pts)]
        if len(vals) >= 3 and all(a > b for a, b in zip(vals, vals[1:])):
            bad.append('across')
    for pts in cols.values():
        vals = [v for _, v in sorted(pts)]
        if len(vals) >= 3 and all(a < b for a, b in zip(vals, vals[1:])) and not all(v == int(v) and 1990 <= v <= 2100 for v in vals):
            bad.append('up')
    return sorted(set(bad))


def check_direction(svg, name='chart'):
    """A chart reads in the direction of its title (chart audit, December 20, 2026): no number axis that runs backwards,
    and no note that has to tell the reader it does."""
    out = []
    for ax in reversed_axes(svg):
        out.append(('WARN', f'{name}: the number axis {"across" if ax == "across" else "going up"} runs backwards '
                            f'({"high values on the left" if ax == "across" else "high values at the bottom"}); '
                            'draw it the usual way round, so the chart reads in the direction of its title'))
    m = SAYS_REVERSED.search(' '.join(chart_texts(svg)[2]))
    if m:
        out.append(('WARN', f'{name}: "{m.group(0)}" tells the reader an axis runs backwards; turn the axis round instead'))
    return out


def check_palette(svg, name='chart'):
    """Every colour in a published chart comes from tools/chart_palette.py (one colour system; chart audit, December 20, 2026)."""
    import chart_palette
    ok = {c.lower() for c in chart_palette.ALL}

    def six(c):
        c = c.lower()
        return '#' + ''.join(ch * 2 for ch in c[1:]) if len(c) == 4 else c[:7]
    used = {six(c) for c in re.findall(r'(?:fill|stroke|stop-color|color)\s*[=:]\s*"?\s*(#[0-9a-fA-F]{3,8})\b', svg)}
    odd = sorted(used - ok)
    if odd:
        return [('WARN', f'{name}: colour{"s" if len(odd) > 1 else ""} {", ".join(odd[:4])} not in tools/chart_palette.py; '
                         'use its series colours, or chart_palette.ordered(n) for ordered groups')]
    return []


def _norm_title(t):
    import html as _h
    t = _h.unescape(re.sub(r'<[^>]+>', '', t or '')).lower().replace('’', "'").replace('–', '-').replace('—', '-')
    return re.sub(r'\s+', ' ', re.sub(r"[^\w%$'+-]+", ' ', t)).strip()


def page_chart_title(page, figure):
    """The title the study page prints over a chart: <p class="ctitle"> inside <figure id="...">, or ''."""
    m = re.search(r'(?is)<figure\b[^>]*\bid="' + re.escape(figure or '\0') + r'"[^>]*>(.*?)</figure>', page or '')
    t = re.search(r'(?is)<p class="ctitle"[^>]*>(.*?)</p>', m.group(1)) if m else None
    import html as _h
    return re.sub(r'\s+', ' ', _h.unescape(re.sub(r'<[^>]+>', '', t.group(1)))).strip() if t else ''


def check_one_title(svg, page, figure, name='chart'):
    """One title per chart (chart audit, December 20, 2026): the title on the page is the title drawn in the image, which
    is also the heading in the chart gallery. Simulated readers who saw a stronger title on one of them left with a
    stronger belief than the study supports."""
    on_page, in_image = page_chart_title(page, figure), drawn_title(svg)
    if on_page and in_image and _norm_title(on_page) != _norm_title(in_image):
        return [('WARN', f'{name}: the page titles this chart "{on_page}" and its image says "{in_image}"; '
                         'use one title for both, never stronger than the picture')]
    return []


MULTIPLYING = re.compile(r"[×÷]\s?\d|\blog(?:arithmic)?[- ]scale\b|\beach (?:step|gridline)[^.]{0,40}\b(?:multipl|times|doubl)", re.I)
KEY_BARS_MAX, KEY_LINES_MAX = 7, 2


def picture_form(svg, lines_max=None):
    """Why a chart is not a simple picture, as a list of short reasons ([] = fine). Every chart that is not marked
    "page_only" leaves the page as a picture (its card, the gallery, a post, a link preview), and the key chart is the
    one that travels most. Shown as a picture with no article, a few
    bars with the number in the title stopped 12 of 12 simulated readers and all 12 restated it correctly; scatters,
    dot plots and charts of several lines stopped 1 to 7 (chart audit, December 20, 2026). Judged from the drawing:
    bars are <rect>s other than the background and legend squares, or filled closed <path>s; lines are unfilled <polyline>/<path>s, dots <circle>s.
    A second test (remaining-pages audit, December 20, 2026: five live charts as pictures) gave the same answer: only
    the simplest line chart was restated correctly (11 of 12); the others 1 to 7, and one gave 9 of 12 a wrong belief."""
    m = re.search(r'viewBox="0 0 ([\d.]+)', svg)
    width = float(m.group(1)) if m else 600.0
    num = lambda a, k: float((re.search(r'\b%s="([\d.]+)' % k, a) or [0, '0'])[1])
    bars = [a for a in re.findall(r'<rect\b([^>]*)>', svg)
            if num(a, 'width') < width * 0.98 and not (num(a, 'width') == num(a, 'height') and num(a, 'width') <= 20)
            and not re.search(r'fill="none"', a)]
    # a column with a rounded top is drawn as a filled, closed <path> of straight sides and corner curves: a bar too.
    # The same exclusions as for <rect>: not the background, not a small legend square; an area or band (L, C) is no bar.
    def path_box(a):
        d = (re.search(r'\bd="([^"]*)"', a) or [0, ''])[1]
        if not re.fullmatch(r'[MVHQ\d\s.,-]*Z\s*', d) or 'V' not in d or 'H' not in d:
            return None
        xs, ys = [], []
        for cmd, args in re.findall(r'([MVHQ])([^MVHQZ]*)', d):
            n = [float(v) for v in re.findall(r'-?[\d.]+', args)]
            if cmd == 'V': ys += n
            elif cmd == 'H': xs += n
            else: xs += n[0::2]; ys += n[1::2]
        return (max(xs) - min(xs), max(ys) - min(ys)) if xs and ys else None
    for a in re.findall(r'<path\b([^>]*)>', svg):
        box = None if re.search(r'fill="none"', a) or not re.search(r'\bfill="', a) else path_box(a)
        if box and box[0] < width * 0.98 and not (box[0] <= 20 and box[1] <= 20):
            bars.append(a)
    lines = [a for a in re.findall(r'<(?:polyline|path)\b([^>]*)>', svg) if re.search(r'fill="none"', a) and 'stroke=' in a]
    dots = len(re.findall(r'<circle\b', svg))
    title, _, ts = chart_texts(svg)
    why = []
    if len(bars) > KEY_BARS_MAX:
        why.append(f'{len(bars)} bars or cells (at most {KEY_BARS_MAX})')
    if len(lines) > (lines_max or KEY_LINES_MAX):
        why.append(f'{len(lines)} lines (one, or two to compare)' if not lines_max else f'{len(lines)} lines (at most {lines_max})')
    if not bars and not lines and dots > KEY_BARS_MAX:
        why.append(f'a chart of {dots} dots (a scatter or a long dot plot)')
    if not bars and not lines and not dots:
        why.append('no bars or line found in the drawing')
    if dots > MANY_DOTS and not any('dots' in w for w in why):
        why.append(f'{dots} dots (a scatter, even with a line through it)')
    if any(MULTIPLYING.search(t) for t in ts):   # each label by itself: "43.7×" before "2020–22" is a value, not a scale
        why.append('a multiplying scale ("×2", "log scale")')
    return why


def key_chart_form(svg):
    """picture_form() plus the key chart's own rule: the number in the title."""
    why = picture_form(svg)
    if not re.search(r'\d', chart_texts(svg)[0]):
        why.append('no number in the title')
    return why


def check_mechanics(svg, name='chart'):
    """Checks that apply to every chart, shared or page-only: one typeface, nothing drawn past the edges."""
    out = []
    m = re.search(r'viewBox="0 0 ([\d.]+)', svg)
    width = float(m.group(1)) if m else 600
    geo = _geometry(svg)
    if geo is None:
        return [('FAIL', f'{name}: the SVG is not well-formed XML, so browsers may drop or misdraw parts of it')]
    odd = sorted({t for _, _, f, t in geo if not (f or '').startswith('Inter')})
    if odd:
        out.append(('FAIL', f'{name}: text not set in Inter (the house typeface): "{odd[0][:40]}"'))
    edge = [t for x0, x1, _, t in geo if x0 < 0 or x1 > width]
    if edge:
        out.append(('FAIL', f'{name}: "{edge[0][:40]}" runs past the chart edge; move or shorten it'))
    return out


def check_chart(svg, name='chart'):
    """A chart must stand alone: people embed it, copy it and see it in the chart gallery with no article around it
    (founder, December 19, 2026). Returns [(level, message)]; the caller raises WARN to FAIL for new studies."""
    out = []
    title, sub, ts = chart_texts(svg)
    m = re.search(r'viewBox="0 0 (\d+)', svg)
    width = int(m.group(1)) if m else 600
    if not title or not sub:
        out.append(('FAIL', f'{name}: needs a title that states the finding and a subtitle that says what is measured'))
    if not any(re.search(r'\bsource\b', t, re.I) for t in ts):
        out.append(('FAIL', f'{name}: no source line ("Source: The Economic Node.")'))
    if not re.search(r'bitcoin', ' '.join(ts), re.I):
        out.append(('FAIL', f'{name}: nothing in the chart says it is about Bitcoin; put the subject in the subtitle or scope line'))
    out += tense_warning(f'{name}: the title', title)
    if UNDEFINED_TITLE.search(title):
        out.append(('FAIL', f'{name}: the title "{title}" refers to something only the article explains ("{UNDEFINED_TITLE.search(title).group(0)}"); name the thing'))
    note = ' '.join(t for t in ts if re.search(r'\bsource\b', t, re.I))
    foot = chart_footer(svg)
    for what, text, cap in (('title', title, 80), ('subtitle', sub, 120), ('note', foot or note, 170)):
        if len(text) > cap:
            out.append(('FAIL', f'{name}: the {what} is {len(text)} characters (limit {cap}); keep chart text minimal, the article carries the detail'))
    clipped = [t for t in ts if len(t) * 6.0 > width - 48]
    if clipped:
        out.append(('FAIL', f'{name}: this line may be cut off at the chart edge: "{clipped[0][:60]}..."; wrap it'))
    allt = ' '.join(ts)
    tj = sorted({m.group(0).lower() for m in TITLE_JARGON.finditer(title + ' ' + sub)})
    if tj:
        out.append(('FAIL', f'{name}: the title or subtitle uses words a newcomer cannot read alone ({", ".join(tj)}); '
                            'say what was counted and compared in everyday words (WRITING-STANDARD 3b, plain-reader test)'))
    if BAR.search(allt):
        out.append(('FAIL', f'{name}: "the bar" is study shorthand; say what the line means ("the smallest change that would matter")'))
    sh = sorted({m.group(0).lower() for m in SHORTHAND.finditer(allt)})
    if sh:
        out.append(('WARN', f'{name}: study shorthand in the chart ({", ".join(sh)}); say it plainly, or mark the chart page_only'))
    rng = [t for t in ts if WRITTEN_RANGE.search(t)]
    if len(rng) > 2:
        out.append(('WARN', f'{name}: {len(rng)} labels write out a range ("{rng[0][:40]}"); draw ranges, do not write them'))
    if BARE_POINTS.search(allt) and not re.search(r'percentage', allt, re.I):
        out.append(('WARN', f'{name}: "points" with no unit; say "percentage points" once'))
    pw = sorted({m.group(0).lower() for t in ts for m in PLOT_WORDS.finditer(t)})
    if pw:
        out.append(('WARN', f'{name}: words in the chart that readers new to Bitcoin stopped at ({", ".join(pw[:6])}); '
                            'use the words from the article, or say it in the title'))
    out += check_direction(svg, name)
    return out


def check_charts(d):
    """Chart check for one study directory. Studies dated before CHART_FROM only warn."""
    try:
        sj = json.load(open(os.path.join(d, 'study.json'), encoding='utf-8'))
    except Exception:
        return []
    new = str(sj.get('date') or '') >= CHART_FROM
    out = []
    ip = os.path.join(d, 'index.html')
    page = open(ip, encoding='utf-8', errors='ignore').read() if os.path.isfile(ip) else ''
    kc = (sj.get('key_chart') or {}).get('file')
    for c in sj.get('charts', []) or []:
        p = os.path.join(d, 'outputs', c.get('file', ''))
        if not os.path.exists(p) or not p.endswith('.svg'):
            continue
        svg = open(p, encoding='utf-8').read()
        for lvl, msg in check_mechanics(svg, c['file']):
            out.append((lvl if new else 'WARN', msg))
        out += check_palette(svg, c['file'])
        out += check_one_title(svg, page, c.get('figure'), c['file'])
        if not c.get('page_only') and c['file'] != kc:
            why = picture_form(svg, OTHER_LINES_MAX)   # the key chart has its own, stricter line in the release check (36)
            if why:
                out.append(('WARN', f'{c["file"]}: this chart leaves the page as a picture (card, gallery, posts) and is not a simple one '
                                    f'({"; ".join(why)}); simplify it, or mark it "page_only" so it stays beside the article'))
        if not c.get('page_only'):
            t_, sub_, _ = chart_texts(svg)
            head = f'{t_} {sub_}'
            if SIZE_CLASS.search(head) and not NOT_PEOPLE.search(head):
                out.append(('WARN', f'{c["file"]}: the title names a size class of coins ("{SIZE_CLASS.search(head).group(0)}") and neither title nor subtitle '
                                    'says it counts coins, not people; 9 of 12 readers took such a picture for wealthy holders'))
        if c.get('page_only'):
            if c['file'] == kc:
                out.append(('FAIL', f'{c["file"]}: a page-only chart cannot be the key chart; pick the clearest shared chart'))
            continue
        for lvl, msg in check_chart(svg, c['file']):
            out.append((lvl if new else 'WARN', msg))
        cap = (c.get('caption') or '').strip()
        if cap and OPENER.match(cap):
            out.append(('FAIL' if new else 'WARN', f'{c["file"]}: caption opens with a word that points outside it'))
        if cap:
            # The caption travels beside the chart (gallery, chartbook, embeds, videos): one standalone sentence, no method.
            if ANSWER_OPENER.match(cap) or CAPTION_POINTER.match(cap):
                out.append(('WARN', f'{c["file"]}: caption refers to something only the article explains ("{cap[:40]}..."); name the thing'))
            if len(cap) > CAPTION_MAX:
                out.append(('WARN', f'{c["file"]}: caption is {len(cap)} characters; one sentence of about 25 words (under {CAPTION_MAX} characters) travels best'))
            out += tense_warning(f'{c["file"]}: caption', cap) + soft_warnings(f'{c["file"]}: caption', cap)
        if not c.get('alt') or not re.search(r'bitcoin', cap + ' ' + c.get('alt', ''), re.I):
            out.append(('FAIL' if new else 'WARN', f'{c["file"]}: caption or alt text should say the chart is about Bitcoin and what it measures'))
    return out


if __name__ == '__main__':
    bad = 0
    for d in sys.argv[1:]:
        for lvl, msg in check_study(d):
            print(f'{lvl} {d}: {msg}')
            bad += lvl == 'FAIL'
    sys.exit(1 if bad else 0)

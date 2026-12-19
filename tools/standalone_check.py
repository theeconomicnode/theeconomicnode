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
    return out


def check_charts(d):
    """Chart check for one study directory. Studies dated before CHART_FROM only warn."""
    try:
        sj = json.load(open(os.path.join(d, 'study.json'), encoding='utf-8'))
    except Exception:
        return []
    new = str(sj.get('date') or '') >= CHART_FROM
    out = []
    for c in sj.get('charts', []) or []:
        p = os.path.join(d, 'outputs', c.get('file', ''))
        if not os.path.exists(p) or not p.endswith('.svg'):
            continue
        for lvl, msg in check_chart(open(p, encoding='utf-8').read(), c['file']):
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

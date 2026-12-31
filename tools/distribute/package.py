#!/usr/bin/env python3
"""
package.py: turns one published study into its complete distribution package, queued for the publishing Action.

  python3 tools/distribute/package.py studies/<slug> [--date 2027-01-14] [--no-video]
  python3 tools/distribute/package.py --preflight studies/<slug>     every no-compute release check, writes nothing
  python3 tools/distribute/package.py --preflight-upcoming          the same for every study whose launch is ahead (CI)

Run it in the same pull request that publishes the study. That merge is the founder's research publication decision,
and it approves the package with it: there is no separate distribution approval (founder decision, December 9, 2026;
PLAYBOOK.md section 0).

It writes, under distribution/queue/:
  <date>-<slug>-thread   the launch thread in "the finding" format (observation, evidence with the key chart,
                         interpretation, caveat, source) for Bluesky, Nostr and X (X carries the link in the last part of the launch thread only), and the Nostr
                         long-form summary. Subscribers get the study in the weekly digest email (digest.py)
  <date>-<slug>-<angle>  follow-ups in the other editorial formats (PLAYBOOK.md section 7a): surprise (when study.json
                         has one), method, limits, next-question (when study.json has one). One standalone post each on
                         Bluesky and Nostr, at least three days apart, on days left free under the weekly cap of four
                         publication days, so they never crowd out a new publication. A new launch moves any future
                         follow-up or update out of its way (reschedule_for_launch)
  <date>-<slug>-video    a 30-60 second captioned video of those charts for Bluesky, X and YouTube (sent only when
                         VIDEO_ENABLED is true)
  <date>-<slug>-narrated the long-form YouTube video: the whole study read by the disclosed AI voice over its section
                         and chart cards, with burned-in subtitles and chapters (sent only when VIDEO_ENABLED is true)
  <date>-<slug>-short-finding
                         a narrated vertical YouTube Short (tools/media/shorts.py) with the finding. A second one,
                         <date>-<slug>-short-limits (what the study does not establish), is made only when
                         distribution/media/<slug>.toml says limits_short = true (founder, Dec 30, 2026). YouTube only, so they don't count against the social caps

The study's one narration (podcast, Listen line, long video) is made only by CI (media.yml, after the release merges;
founder, Dec 19, 2026). Once it is on the branch, this script queues the narrated video post; before that, the manifest
records it as missing (waiting for CI), and the release-day run reruns this script after the narration lands.

Everything is built from the published package only: studies.json (title, summary), studies/<slug>/study.json (question,
short_answer, finding_type, unit, population, period, limitations, key_chart, charts, protocol, and the optional
editorial fields finding_sentence, surprise, counterargument, next_questions, each checked to be word for word on the
published page) and the chart files in outputs/. Nothing is
reworded beyond joining published sentences, so every claim's support is the field it was copied from. Then run
check.py --preview, which applies the playbook's rules, as for any post.
"""
import html as html_mod
import argparse, datetime as dt, html, json, os, re, shutil, subprocess, sys, tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.dirname(HERE))
import postqueue as q  # noqa: E402
import usdates  # noqa: E402

SITE = q.SITE
SITE_HOST = re.sub(r"^https?://", "", SITE).rstrip("/")
RESULT = {'confirmed': 'Confirmed', 'confirmed-narrower': 'Confirmed, narrower than first stated', 'null': 'Null result',
          'inconclusive': 'Inconclusive'}



# One label per video format (founder, December 26, 2026, decision card "Add a short format label": two videos of one
# study with the same title looked like the same video posted twice on YouTube and TikTok). The limits Short's label is
# its heading (shorts.py ANGLES). check.py same_video_title blocks two videos with one title on a platform.
# A narrated video that reads only the top of the page (every one so far) must not say "full study".
VIDEO_LABELS = {'finding': 'The finding', 'video': 'In charts', 'narrated': 'Full study, read aloud',
                'narrated-top': 'Summary, read aloud'}


def fit_alt(text, limit=1000):
    """Alt text limit (X and Bluesky take 1000 characters): cut at the last whole sentence, never mid-word. The old
    `[:1000]` cut the #13 chart video's description at "after the price d" (Dec 29, 2026)."""
    if len(text) <= limit:
        return text
    cut = text[:limit]
    i = max(cut.rfind('. '), cut.rfind('.\u201d '), cut.rfind('? '))
    return cut[:i + 1] if i > limit // 2 else cut.rsplit(' ', 1)[0].rstrip(',;:') + '.'


def video_title(fmt, title, label=None):
    """'<label>: <study title>', cut to YouTube's 100 characters by shortening the study title, never the label."""
    label = label or VIDEO_LABELS[fmt]
    room = 100 - len(label) - 2
    return f'{label}: {title if len(title) <= room else title[:room - 3].rstrip() + "..."}'


def shared(st):
    """The study's charts that may leave the page: all but those marked "page_only" (WRITING-STANDARD.md section 3b)."""
    return [c for c in st.get('charts', []) if not c.get('page_only')]


SIMPLE_PICTURE_FROM = '2026-12-27'   # studies dated from this day; posts built and reviewed for earlier bookings are not changed


def simple_picture(study_dir, c):
    """A second chart goes out as a picture only if it is a simple one: a few bars or one or two lines, no multiplying
    scale (tools/standalone_check.py picture_form). Shown as pictures with no article, only the simplest charts were
    restated correctly by simulated readers (chart audit and remaining-pages audit, December 20, 2026; founder: "make sure
    we optimize current ones and all future generation like this"). A chart that is not an SVG is not judged."""
    p = os.path.join(study_dir, 'outputs', c.get('file') or '')
    if not p.lower().endswith('.svg') or not os.path.isfile(p):
        return True
    import standalone_check
    return not standalone_check.picture_form(open(p, encoding='utf-8').read(), standalone_check.OTHER_LINES_MAX)


def toml_str(s):
    return '"""' + str(s).replace('\\', '\\\\').replace('"""', '\\"""') + '"""'


def load(study_dir):
    with open(os.path.join(study_dir, 'study.json'), encoding='utf-8') as f:
        st = q.with_media(json.load(f))
    with open(os.path.join(q.ROOT, 'studies.json'), encoding='utf-8') as f:
        reg = {s['slug']: s for s in json.load(f)['studies']}
    entry = reg.get(st['slug'])
    if not entry or not entry.get('published'):
        sys.exit(f'{st["slug"]} is not marked published in studies.json; a package is made only for published work')
    return st, entry


def fit(text, platform, limit=None):
    """Keeps a published sentence whole; refuses rather than cut it, so a too-long field is fixed by hand in the PR."""
    lim = limit or q.LIMITS[platform]
    if q.text_length(platform, text) > lim:
        raise SystemExit(f'{platform}: "{text[:60]}..." is {q.text_length(platform, text)} characters (limit {lim}). '
                         'Shorten the published sentence on the page and in study.json first, or split it.')
    return text


def page_text(study_dir):
    """The published page's text (title, headings, paragraphs, list items), for the word-for-word check of the optional
    editorial fields. Empty when the page is missing (tests)."""
    page = os.path.join(study_dir, 'index.html')
    if not os.path.isfile(page):
        return ''
    sys.path.insert(0, os.path.join(q.ROOT, 'tools', 'media'))
    import narration
    html = open(page, encoding='utf-8').read()
    # the article, plus "Methods and full results": since the reading-order rebuild (Dec 20, 2026) the full method,
    # interpretation, limits and further charts sit there word for word, and a post may still quote them
    m = re.search(r'(?s)<details class="layer"[^>]*\bid="evidence"[^>]*>(.*?)(?=<details class="layer"|</main>|$)', html)
    methods = html_mod.unescape(' '.join(re.sub(r'(?s)<(script|style|svg)\b.*?</\1>|<[^>]+>', ' ', m.group(1)).split())) if m else ''
    return ' '.join(t for _, t in narration.extract(html)) + ' ' + methods


EDITORIAL = ('hook', 'finding_sentence', 'does_not_show', 'why_it_matters', 'surprise', 'counterargument', 'next_questions')


def editorial(st, text):
    """The optional editorial fields of study.json (tools/STUDY-PACKAGE.md), each a sentence that is on the published
    page word for word, so a post built from them says only what the page says. Returns them, refusing any that is not."""
    out = {'hook': st.get('hook'), 'finding_sentence': st.get('finding_sentence'), 'counterargument': st.get('counterargument'),
           'does_not_show': st.get('does_not_show'), 'why_it_matters': st.get('why_it_matters'),
           'surprise': st.get('surprise') or None, 'next_questions': list(st.get('next_questions') or [])}
    sentences = ([out['hook'], out['finding_sentence'], out['does_not_show'], out['why_it_matters'], out['counterargument'], (out['surprise'] or {}).get('text')]
                 + out['next_questions'])
    if text:
        for x in filter(None, sentences):
            if x not in text:
                sys.exit(f'study.json: "{x[:70]}..." is not word for word on the published page; the editorial fields '
                         f'({", ".join(EDITORIAL)}) must be published sentences.')
    return out


def finding(st, ed):
    return ed['finding_sentence'] or st['short_answer']


def standalone(st, ed):
    """The opening of a post that stands alone (founder, Dec 16, 2026: a video post opened "Yes, strongly: ...", the page's
    short answer to a question the reader never saw, in technical words). The plain one-sentence finding; never the short
    answer, which answers the reader question and may be technical."""
    if ed.get('finding_sentence'):
        return ed['finding_sentence']
    if st.get('finding_sentence'):
        return st['finding_sentence']
    sys.exit('study.json: finding_sentence is required for social posts (a standalone, plain one-sentence finding)')


NUM_RE = re.compile(r'\d[\d,]*(?:\.\d+)?')


def discovery(st, text):
    """The standalone data discovery (PLAYBOOK.md 7a, founder decision December 10, 2026): one surprising number, one
    plain sentence, one caveat, the study link, built to travel on its own on social media. Every study package has one.
    study.json discovery = {number, sentence}: the sentence is on the page word for word and every figure in the number
    appears on the page."""
    d = st.get('discovery') or {}
    if not d.get('number') or not d.get('sentence'):
        sys.exit('study.json needs "discovery": {"number": "21.5% → 6.7%", "sentence": "<one published sentence that says what '
                 'the number is>"}. Every study package carries one standalone data discovery (PLAYBOOK.md 7a).')
    if len(d['number']) > 24:
        sys.exit('discovery.number is over 24 characters; it is one striking figure or one comparison, not a sentence.')
    if text:
        if d['sentence'] not in text:
            sys.exit(f'discovery.sentence "{d["sentence"][:70]}..." is not word for word on the published page.')
        missing = [n for n in NUM_RE.findall(d['number']) if n not in text]
        if missing:
            sys.exit(f'discovery.number: {", ".join(missing)} does not appear on the published page.')
    return d


def discovery_parts(st, url, ed, d, with_link=True):
    first = f'{d["number"]}\n\n{d["sentence"]}'
    second = f"What it doesn't show: {caveat(st, ed)}" + (f'\n\n{url}' if with_link else '')
    return [first, second]


def caveat(st, ed=None):
    """The one-line "what this does not show" that travels with every piece of the package: study.json does_not_show
    (a published sentence), else the first limitation."""
    return (ed or {}).get('does_not_show') or st.get('does_not_show') or st['limitations'][0]


def caveat_claim(st, ed=None):
    c = caveat(st, ed)
    src = 'does_not_show (on the page)' if c != st['limitations'][0] else 'limitations[0]'
    return ('limitation', c, f'study.json {src}: \'{c}\'')


def thread_parts(st, entry, url, ed, chart, with_link=True):
    """The launch thread, in the house order (PLAYBOOK.md section 7a): observation, evidence, interpretation, caveat,
    source. Each part is a published sentence or a study.json field, labelled; parts that would run over a platform's
    limit are split at the labels, never cut."""
    res = RESULT.get(st['finding_type'], st['finding_type'])
    parts = [f'{entry["title"]}\n\n{finding(st, ed)}']
    if chart and chart['caption'] != finding(st, ed):   # a caption that repeats the finding goes with part 1 instead
        parts.append(chart['caption'])
    parts.append(f'The question: {st["question"]}\n\nResult: {res}. What we counted: {st["unit"]}. '
                 f'Population: {st["population"]}. Period: {st["period"]}.')
    parts.append(f'What this evidence cannot tell us: {caveat(st, ed)}')
    if ed['counterargument']:
        parts.append(f'The strongest alternative explanation: {ed["counterargument"]}')
    if with_link:
        parts.append(f'The study, its plan set in advance, data, code and reviews:\n{url}')
    return parts


def split_long(parts, platform):
    """Splits a part over the platform's limit at its blank lines, then between whole sentences; refuses if a single
    sentence is still too long (fit())."""
    out = []
    for p in parts:
        if q.text_length(platform, p) <= q.LIMITS[platform]:
            out.append(p)
            continue
        for piece in p.split('\n\n'):
            if q.text_length(platform, piece) <= q.LIMITS[platform]:
                out.append(piece)
                continue
            # Still too long: split between whole sentences, joining neighbours again while they fit. Nothing is reworded.
            piece = re.sub(r'(?<=[.?!])\s+(?=[A-Z(])', '\x00', piece)
            buf = ''
            for s in piece.split('\x00'):
                joined = f'{buf} {s}' if buf else s
                if buf and q.text_length(platform, joined) > q.LIMITS[platform]:
                    out.append(fit(buf, platform))
                    buf = s
                else:
                    buf = joined
            if buf:
                out.append(fit(buf, platform))
    return out


def followups(st, entry, url, ed):
    """The later angles of the editorial formats (the finding is the launch thread): [(angle, hook, parts, chart, claims)].
    Each is a two-part post that stands on its own: observation and evidence, then the caveat and the link. Method and
    limits are not angles of their own any more (founder, Dec 18, 2026).
    An angle is left out when the study has no published sentence for it."""
    lim = caveat(st, ed)
    cav = f'What this evidence cannot tell us: {lim}\n\n{url}'
    c_lim = caveat_claim(st, ed)
    out = []
    sp = ed['surprise']
    if sp and sp.get('text'):
        chart = next((c for c in shared(st) if c.get('file') == sp.get('chart')), None)
        out.append(('surprise', 'finding', [sp['text'], cav], chart,
                    [('surprise', sp['text'], f'study.json surprise.text (on the page): \'{sp["text"]}\''), c_lim]))
    # Founder, Dec 18, 2026 (PLAYBOOK 7f): no standalone method or limits posts; the caveat travels with each finding post.
    if ed['next_questions']:
        nq = ed['next_questions'][0]
        out.append(('next-question', 'question', [f'The question that remains: {nq}', f'What we found: {finding(st, ed)}\n\n{url}'],
                    None, [('next question', nq, f'study.json next_questions[0] (on the page): \'{nq}\''),
                           ('finding', finding(st, ed), 'study.json finding_sentence or short_answer')]))
    return out


def reschedule_for_launch(posts, launch, keep_ids, now):
    """A new publication takes precedence over follow-ups and updates (founder decision, December 10, 2026): if its
    launch day is taken by one, move it to the next free day. Rewrites their post.toml `scheduled` line; the founder's
    merge of this pull request approves the move. Returns [(post id, old date, new date)]."""
    moved = []
    while True:
        on_day = [p for p in q.slot_posts(posts) if p.id not in keep_ids and p.scheduled.date() == launch
                  and p.labels.get('slot') in ('follow-up', 'update') and p.scheduled > now]
        if not on_day:
            return moved
        p = on_day[0]
        new = q.free_day(posts, launch + dt.timedelta(days=1), occupied_extra={launch}, exclude={p.id} | set(keep_ids))
        new_dt = dt.datetime.combine(new, p.scheduled.time(), p.scheduled.tzinfo)
        raw = open(p.path, encoding='utf-8').read()
        raw = re.sub(r'(?m)^scheduled = .*$', f'scheduled = {new_dt.strftime("%Y-%m-%dT%H:%M:00Z")}', raw, count=1)
        open(p.path, 'w', encoding='utf-8').write(raw)
        moved.append((p.id, p.scheduled.date(), new))
        p.scheduled = new_dt


def video_slides(st, study_dir, page):
    """distribution/media/<slug>.toml [video] (study.json "video" in older packages): {"slides": [{"chart": "<file in outputs/>", "caption": "<sentences word for word on the page>"}]}.
    Founder rule, December 12, 2026: a clip carries the finding, the qualification that materially changes how it should
    be read, and why it matters, in published sentences that stay accurate heard on their own."""
    by_file = {c.get('file'): c for c in shared(st)}
    charts, slides = [], []
    flat = re.sub(r'\s+', ' ', page)
    for i, sl in enumerate(st['video'].get('slides') or []):
        c = by_file.get(sl.get('chart'))
        if not c or not os.path.isfile(os.path.join(study_dir, 'outputs', c['file'])):
            sys.exit(f'video slide {i + 1}: chart {sl.get("chart")} is not a published chart of this study')
        for sent in re.split(r'(?<=[.?!])\s+', sl.get('caption', '').strip()):
            if sent and sent not in flat:
                sys.exit(f'video slide {i + 1}: "{sent[:70]}..." is not word for word on the published page')
        charts.append({**c, 'caption': sl['caption']})
        slides.append({'image': os.path.join(study_dir, 'outputs', c['file']), 'caption': sl['caption'],
                       'optional': bool(sl.get('optional'))})   # only an optional slide may be dropped to fit the cap
    if not slides:
        sys.exit('video (distribution/media/<slug>.toml): no slides')
    return charts, slides


def claims(st, entry, ed=None, chart=None):
    ed = ed or {}
    extra = []
    if ed.get('finding_sentence'):
        extra.append(('finding', ed['finding_sentence'], f'study.json finding_sentence (on the page): \'{ed["finding_sentence"]}\''))
    if chart:
        extra.append(('chart', chart['caption'], f'study.json key_chart caption: \'{chart["caption"]}\''))
    if ed.get('counterargument'):
        extra.append(('alternative', ed['counterargument'], f'study.json counterargument (on the page): \'{ed["counterargument"]}\''))
    return extra + [('question', st['question'], f'study.json question: \'{st["question"]}\''),
            ('short answer', st['short_answer'], f'study.json short_answer: \'{st["short_answer"]}\''),
            ('result', st['finding_type'], f'study.json finding_type: \'{st["finding_type"]}\''),
            ('measure', f'{st["unit"]}; {st["population"]}; {st["period"]}',
             f'study.json unit/population/period: \'{st["unit"]}\' / \'{st["population"]}\' / \'{st["period"]}\''),
            caveat_claim(st, ed)]


def article(st, entry, url, ed=None):
    lims = '\n'.join(f'- {x}' for x in st['limitations'])
    body = (f'**Question.** {st["question"]}\n\n**Short answer.** {st["short_answer"]}\n\n'
            f"**What it doesn't show.** {caveat(st, ed)}\n\n"
            f'**Result.** {RESULT.get(st["finding_type"], st["finding_type"])} (published {usdates.long(st["date"])}).\n\n'
            f'**What we counted.** {st["unit"]}. Population: {st["population"]}. Period: {st["period"]}.\n\n'
            f'**What this evidence cannot tell us.**\n\n{lims}\n\n'
            f'The full study, with its frozen, timestamped protocol, aggregate data, code, reviews and our '
            f'responses: {url}\n\nText and charts: CC BY 4.0. Not financial advice.')
    summary = entry.get('summary') or st['short_answer']
    return {'title': entry['title'], 'summary': f"{summary} What it doesn't show: {caveat(st, ed)}", 'body': body}


def discovery_card(st, entry, url, ed, d, out_dir):
    """Renders the big-number card (tools/cards/card.py discovery) into out_dir/discovery.png; returns its alt text."""
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'cards'))
    import card as C
    spec = {'number': d['number'], 'sentence': d['sentence'], 'caveat': caveat(st, ed), 'title': entry['title'],
            'version': st.get('version'), 'url': url, 'shape': 'link'}
    if st.get('card_question') and st.get('card_takeaway'):   # variant D (founder Dec 28, 2026); either missing = the standard 1200x630 card
        spec['hook'], spec['takeaway'] = st['card_question'], st['card_takeaway']
    doc, size, alt = C.discovery_card(spec)
    os.makedirs(out_dir, exist_ok=True)
    C.render(doc, size, os.path.join(out_dir, 'discovery.png'))
    return alt


STRIP_H = 64   # the link strip under every chart posted to social media


def short_url(study_dir):
    """theeconomicnode.com/s/<code>: the short address (a redirect page built by build.py short_links()) of the study;
    letters only, never an internal study number (tools/shortlink.py, founder Dec 16, 2026)."""
    import shortlink
    code = shortlink.code(os.path.basename(os.path.normpath(study_dir)))
    if not code: sys.exit(f'{study_dir}: no short address yet (the study is not in studies.json); a card would print /s/None. Register it first.')
    return SITE_HOST + f'/{code}'   # no "/s/" since Dec 28, 2026


def link_strip(study_dir):
    """A thin band under the chart: our wordmark and the study's short address, so a screenshot shared anywhere, without
    its post, still leads back to the study (founder approval, December 10, 2026)."""
    import card as C
    return (f'<div style="height:{STRIP_H}px;box-sizing:border-box;display:flex;align-items:center;justify-content:space-between;'
            f'padding:0 40px;border-top:1px solid {C.LINE};background:#fff">{C.wordmark(26)}'
            f'<span style="font:500 24px/1 {C.SANS};color:{C.INK2}">{html.escape(short_url(study_dir))}</span></div>')


def postable(study_dir, c, url):
    """Social platforms take PNG or JPEG only. A chart published as SVG is rendered once to studies/<slug>/cards/<name>.png
    (published with the study, so Nostr can link it); returns the chart with 'src' (local file) and 'url' set."""
    src = os.path.join(study_dir, 'outputs', c['file'])
    if c['file'].lower().endswith(('.png', '.jpg', '.jpeg')):
        return {**c, 'src': src, 'url': f'{url}outputs/{c["file"]}'}
    if not c['file'].lower().endswith('.svg'):
        sys.exit(f'chart {c["file"]}: social platforms need PNG, JPEG or an SVG to render')
    name = os.path.splitext(c['file'])[0] + '.png'
    out_dir = os.path.join(study_dir, 'cards')
    os.makedirs(out_dir, exist_ok=True)
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'cards'))
    import card as C
    svg = open(src, encoding='utf-8').read()
    # card.svg_card keeps a small margin round the drawing and refuses a picture with a label past its edge
    doc, size = C.svg_card(svg, link_strip(study_dir), STRIP_H)
    C.render(doc, size, os.path.join(out_dir, name))
    return {**c, 'file': name, 'src': os.path.join(out_dir, name), 'url': f'{url}cards/{name}'}


# Founder, Dec 19, 2026 (release-process audit item 8): fix a post in its source (the content bank, or study.json for the
# built-in formats), never in the generated file, because the next run regenerates it. Each generated post.toml ends with
# the hash of what was generated; a rerun refuses to overwrite a file whose text no longer matches (it was edited by hand)
# unless --force is given, so a hand fix is never lost silently.
FORCE = False
GEN_MARK = '# generated-sha256 = '


def _content_hash(body):
    """Hash of a post's content. The id and scheduled lines are left out: moving a post (reschedule, re-date) is not an
    edit of its content."""
    import hashlib
    keep = [ln for ln in body.splitlines() if not re.match(r'\s*(?:scheduled|id)\s*=', ln)]
    return hashlib.sha256('\n'.join(keep).encode()).hexdigest()


def generated_text(lines):
    body = '\n'.join(lines) + '\n'
    return body + GEN_MARK + _content_hash(body) + '\n'


def hand_edited(path):
    """True when a generated post.toml was changed after package.py or bank.py wrote it."""
    try:
        with open(path, encoding='utf-8') as f:
            text = f.read()
    except OSError:
        return False
    body, sep, mark = text.rpartition(GEN_MARK)
    if not sep:
        return False   # written before the mark existed: nothing to compare
    return _content_hash(body) != mark.strip()


def write(qdir, pid, lines):
    d = os.path.join(qdir, pid)
    path = os.path.join(d, 'post.toml')
    if not FORCE and hand_edited(path):
        sys.exit(f'{os.path.relpath(path, q.ROOT)} was edited by hand after it was generated. Put the fix in its source '
                 '(distribution/bank/<slug>.toml, or study.json) and run again with --force, or keep the file and skip this run.')
    os.makedirs(d, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(generated_text(lines))
    return d


def claim_lines(cl):
    out = []
    for _, claim, support in cl:
        out += ['', '[[claims]]', f'claim = {toml_str(claim)}', f'support = {toml_str(support)}']
    return out


def lead(st, question=True):
    """How a YouTube description opens (founder, Dec 16, 2026: the bare short answer, "Yes, strongly: ...", gave no
    context): the reader's question, the short answer (scoped, as approved), and what the study does not show (outside
    review, Dec 16: the one-sentence finding alone dropped scope that changes its meaning). question=False leaves the
    question line out: in the newcomer read of narrated descriptions (Dec 21, 2026) the question was read as the
    answer ("bigger coins have more keys, like better security") in 5 of 12 reads; the finding and its limit alone
    drew no misreading."""
    # Founder, Dec 16 (later): plain and standalone. The plain one-sentence finding, not the technical short answer.
    out = ([st['reader_question']] if question and st.get('reader_question') else []) + [st.get('finding_sentence') or st['short_answer']]
    if st.get('does_not_show'):
        out.append(f'What it doesn\'t show: {st["does_not_show"]}')
    return '\n\n'.join(out)


# The lines every narrated description shares (Dec 21, 2026, newcomer comprehension gate). A description is read whole
# by the gate, so each extra sentence is one more thing a reader must say back: the long paragraph on how the narration
# was made (model name, "authoritative version", the podcast) took the narrated post and both Shorts below the pass
# mark. The disclosure stays, in one line; YouTube's altered-or-synthetic label carries it too.
AI_VOICE = "AI voice. The words are the study's own."
def full_study(url): return f'Read the full study, free: {url}'
LIMITS_HEAD = "What this study can't tell us:"
LIMITS_LINES = 2   # a limits Short reads up to five limits aloud; its description names the first two (5 lines: 2 of 6 said it back; 2 lines: 5 of 6)


def narrated_post_text(st, ed):
    """The one-sentence finding that opens the captioned video post on Bluesky and X. The page's finding sentence unless
    distribution/media/<slug>.toml sets it by hand ([narrated] post = "..."), for a finding sentence whose own words the
    plain-language check (PLAYBOOK 7c) rejects in a post but the page may keep (F23, Dec 25, 2026)."""
    f = q.media_file(st.get('slug', ''))
    if os.path.isfile(f):
        with open(f, 'rb') as fh: d = (tomllib.load(fh).get('narrated') or {}).get('post')
        if d: return d.strip()
    return standalone(st, ed)


def narrated_lead(st):
    """How the narrated video's description opens. A study may set it by hand in distribution/media/<slug>.toml:

        [narrated]
        description = "..."

    The captioned video's YouTube description and the finding Short's description open the same way (Dec 23, 2026), so
    one read wording serves all three. Use that for a wording that has passed the newcomer read, the feed test and the outside review as a post of its own,
    when the page's finding sentence does not pass as a description (F96, Dec 22, 2026: eight reads of the finding
    sentence scored 1 to 5 of 6; the launch post's wording scored 5 of 6). Otherwise: the finding and its limit."""
    f = q.media_file(st.get('slug', ''))
    if os.path.isfile(f):
        with open(f, 'rb') as fh: d = (tomllib.load(fh).get('narrated') or {}).get('description')
        if d: return d.strip()
    return lead(st, question=False)


def narrated_video_text(M, ep, st, entry, url):
    """Description, title and alt text of a study's narrated YouTube video. Since Dec 13, 2026 the video reads only the
    page top (episode.json "video"); the podcast has the whole article."""
    v = ep.get('video') or {}
    top = v.get('cut') == 'top'
    title = video_title('narrated-top' if top else 'narrated', entry['title'])
    chs = v.get('chapters', ep.get('chapters', [])) if v else ep.get('chapters', [])
    chap = '\n'.join(f'{M.clock(t)} {c}' for t, c in chs)
    # The chapters go last (Dec 22, 2026): they are navigation, and with them above the sign-off readers lost the limit.
    desc = (f'{narrated_lead(st)}\n\n{full_study(url)}\n\n{AI_VOICE}\n\n' + q.SIGNOFF
            + (f'\n\nChapters\n{chap}' if len(chs) >= 3 else ''))
    # The title is the study's own behind its format label (founder, Dec 26, 2026, replacing the Dec 16 "no label" rule);
    # the AI voice is disclosed in the description and by YouTube's altered-or-synthetic label (containsSyntheticMedia).
    dur = M.clock(v.get('duration_s', ep['duration_s']))
    alt = (f'Narrated video, {dur} long. An AI-generated voice reads the top of the study "{entry["title"]}" (its finding, '
           'summary and what it means) over a title card, one card per section and the study\'s key chart, with subtitles of '
           'every sentence.' if top else
           f'Narrated video, {dur} long. An AI-generated voice reads the study "{entry["title"]}" over '
           'a title card, one card per section heading and the study\'s charts, with subtitles of every sentence.')
    alt = fit_alt(alt)
    return desc, title, alt


def preflight(study_dir):
    """Founder, Dec 19, 2026 (release-process audit, item 3): every release-morning failure that needs no new compute,
    found on the release pull request instead. Writes nothing, renders nothing, makes no voice. Returns a list of errors:
    editorial fields word for word on the page, the content bank (bank.py check and its text rules), the key chart, the
    lengths of the launch thread and discovery post, the video slides and the narrated video's estimated length, and the
    two Shorts' scripts."""
    errs = []

    def run(what, fn, *args):
        try:
            return fn(*args)
        except SystemExit as e:
            errs.append(f'{what}: {e}')
        return None

    with open(os.path.join(study_dir, 'study.json'), encoding='utf-8') as f:
        st = q.with_media(json.load(f))
    slug = st['slug']
    with open(os.path.join(q.ROOT, 'studies.json'), encoding='utf-8') as f:
        entry = next((s for s in json.load(f)['studies'] if s['slug'] == slug), None)
    if not entry:
        return [f'{slug} is not in studies.json']
    url = f'{SITE}/research/{slug}/'
    text = page_text(study_dir)
    ed = run('editorial fields', editorial, st, text) or editorial(st, '')   # report, then go on with the fields as they are
    kc = st.get('key_chart') or next((c for c in shared(st) if c.get('file') and c.get('caption') and c.get('alt')), None)
    if kc and not os.path.isfile(os.path.join(study_dir, 'outputs', kc['file'])):
        errs.append(f'key chart {kc["file"]} is not in outputs/')
    run('finding sentence', standalone, st, ed)
    for c in shared(st):
        if c.get('file') and not os.path.isfile(os.path.join(study_dir, 'outputs', c['file'])):
            errs.append(f'chart {c["file"]} is listed in study.json but not in outputs/')
    bank_file = os.path.join(q.ROOT, 'distribution', 'bank', f'{slug}.toml')
    if os.path.isfile(bank_file):
        import bank as B
        b = B.load(bank_file)
        errs += [f'bank: {e}' for e in B.check(b) + B.check_rules(b, force_ahead=True)[0]]
        parts = (b.get('announcement') or {}).get('part', [])
        if not 1 <= len(parts) <= q.MAX_ANNOUNCEMENT_PARTS and b.get('announcement'):
            errs.append(f'announcement: {len(parts)} posts; at most {q.MAX_ANNOUNCEMENT_PARTS}')
        for n, ap_ in enumerate(parts, 1):
            run(f'announcement part {n} (bluesky)', fit, ap_.get('text', '').strip(), 'bluesky')
            run(f'announcement part {n} (x)', fit, (ap_.get('x_text') or ap_.get('text', '')).strip(), 'x')
    else:
        errs.append(f'no content bank at distribution/bank/{slug}.toml (PLAYBOOK 7d)')
    disc = run('discovery', discovery, st, text)
    if disc:
        for pl, link in (('bluesky', True), ('x', False)):
            for x in run('discovery', discovery_parts, st, url, ed, disc, link) or []:
                run(f'discovery ({pl})', fit, x, pl)
    charts = [c for c in shared(st) if c.get('file') and c.get('caption') and c.get('alt')][:3]
    slides = [{'caption': c['caption']} for c in charts]
    if st.get('video'):
        got = run('video slides', video_slides, st, study_dir, text)
        slides = [{'caption': s['caption'], 'optional': s.get('optional')} for s in got[1]] if got else []
    if slides:
        import video as V
        spec = {'title': entry['title'], 'summary': st.get('finding_sentence') or st['short_answer'], 'slides': slides}
        if not 1 <= len(slides) <= 4:
            errs.append(f'video: {len(slides)} slides; 1 to 4')
        vtext = ' '.join([spec['title'], spec['summary']] + [x['caption'] for x in slides])
        errs += [f'video: "{m.group(0)}": {why}' for pat, why in V.FORBIDDEN for m in re.finditer(pat, vtext, re.I)]
        est = V.estimate_narrated(spec)
        while est > V.EST_MAX_NARRATED and (shorter := V.without_optional(spec)):
            spec, est = shorter, V.estimate_narrated(shorter)
        if est > V.EST_MAX_NARRATED:
            words = sum(len(w) for w in V.frame_words(spec))
            errs.append(f'narrated social video: about {est:.0f} s estimated ({words} words read aloud), over the '
                        f'{V.EST_MAX_NARRATED} s preflight limit (cap {V.MAX_NARRATED} s). Add a [video] block to distribution/media/<slug>.toml '
                        'with fewer or shorter published sentences, or mark a non-essential slide "optional": true')
    sys.path.insert(0, os.path.join(q.ROOT, 'tools', 'media'))
    try:
        import shorts as SH
        sj, ptext = SH.load(study_dir)
        run('Shorts', SH.scripts, sj, ptext, SH.angles_of(sj['slug']))
    except ImportError as e:
        errs.append(f'Shorts: could not load tools/media/shorts.py ({e})')
    return errs


def upcoming_studies():
    """Study folders whose launch is still to be packaged (bank.py upcoming): booked or approved, not yet launched."""
    import bank as B
    root = os.path.join(q.ROOT, 'studies')
    return [os.path.join(root, s) for s in sorted(os.listdir(root))
            if os.path.isfile(os.path.join(root, s, 'study.json')) and B.upcoming(s)]


# Founder, Dec 19, 2026 (release-process audit item 7): the release owner accounts for every expected asset. package.py
# writes the launch's manifest next to its thread post: each asset is completed, skipped (on purpose, with the reason) or
# missing (it failed or could not be made here). check.py lists anything not completed, so a gap is never forgotten, and
# the owner updates the manifest when a follow-up pull request completes or deliberately skips it.
MANIFEST = 'package.toml'
MANIFEST_STATUSES = ('completed', 'skipped', 'missing')


V_REFUSED = 3   # video.py's exit code when check() refuses the content (as opposed to a cap or a missing tool)


def write_manifest(qdir, thread_pid, slug, assets):
    path = os.path.join(qdir, thread_pid, MANIFEST)
    L = ['# The launch package of this study (tools/distribute/package.py): every expected asset and its status.',
         '# completed | skipped (on purpose: reason required) | missing (failed or not made yet). Update it when a follow-up',
         '# pull request adds or deliberately skips an asset (PLAYBOOK 12b).', f'slug = "{slug}"',
         f'made = "{dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}"']
    for name, (status, note) in assets.items():
        L += ['', '[[asset]]', f'name = "{name}"', f'status = "{status}"', f'note = {toml_str(note or "")}']
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    return path


def main(argv):
    if argv[:1] in (['--preflight'], ['--preflight-upcoming']):
        bad = 0
        dirs = argv[1:] if argv[0] == '--preflight' else upcoming_studies()
        if not dirs:
            print('preflight: no study with a launch ahead')
        for d in dirs:
            errs = preflight(d)
            for e in errs:
                print(f'ERROR {os.path.basename(os.path.normpath(d))}: {e}')
            bad |= bool(errs)
            print(f'{d}: preflight {"FAILED" if errs else "passed"}')
        return 1 if bad else 0
    ap = argparse.ArgumentParser()
    ap.add_argument('study_dir')
    ap.add_argument('--date', help='publication day (default: study.json date)')
    ap.add_argument('--queue', default=q.QUEUE)
    ap.add_argument('--no-video', action='store_true')
    ap.add_argument('--no-media', action='store_true', help='skip the narration (podcast episode, long video) and the Shorts')
    ap.add_argument('--no-discovery', action='store_true', help='skip the standalone data-discovery post (needs --reason; recorded as skipped in the manifest)')
    ap.add_argument('--no-shorts', action='store_true', help='skip the narrated YouTube Shorts')
    ap.add_argument('--move-media', action='store_true', help='move study.json video/shorts into distribution/media/<slug>.toml, '
                    'then re-sign the study (founder, Dec 19, 2026)')
    ap.add_argument('--no-upload', action='store_true', help='ignored since Dec 19, 2026: CI makes the narration')
    ap.add_argument('--force', action='store_true', help='overwrite generated posts even if they were edited by hand')
    ap.add_argument('--reason', default='', help='why assets are skipped (--no-video, --no-media, --no-shorts, --no-discovery); '
                    'recorded in the package manifest')
    a = ap.parse_args(argv)
    global FORCE
    FORCE = a.force
    if a.move_media:
        done = q.move_media(a.study_dir)
        print('\n'.join(done) + f'\nNow re-sign: python3 tools/sign.py sign {a.study_dir} --key <key>' if done
              else 'study.json has no video or shorts block: nothing to move')
        return
    if (a.no_video or a.no_media or a.no_shorts or a.no_discovery) and not a.reason.strip():
        sys.exit('Give --reason "<why>" with --no-video, --no-media, --no-shorts or --no-discovery: a skipped asset is recorded with its '
                 'reason in the package manifest, so it is never confused with a forgotten one (founder, Dec 19, 2026).')
    assets = {}   # name -> (status, note): the package manifest (MANIFEST_STATUSES)
    st, entry = load(a.study_dir)
    slug = st['slug']
    url = f'{SITE}/research/{slug}/'
    day = dt.date.fromisoformat(a.date or st['date'])
    if day >= q.RELEASE_RULE_FROM and day.weekday() not in q.RELEASE_WEEKDAYS and day not in q.FOUNDER_RELEASE_DAYS:
        sys.exit(f'{day} is a {day:%A}: publications launch on {q.RELEASE_DAY_NAMES} only (PLAYBOOK section 10). '
                 f'Next release day: python3 tools/distribute/release_slot.py next')
    at = lambda d, t: q.ny_stamp(day + dt.timedelta(days=d), t)   # New York time, written in UTC (daylight saving safe)
    made = []

    text = page_text(a.study_dir)
    ed = editorial(st, text)
    kc = st.get('key_chart') or next((c for c in shared(st) if c.get('file') and c.get('caption') and c.get('alt')), None)
    if kc and not os.path.isfile(os.path.join(a.study_dir, 'outputs', kc['file'])):
        sys.exit(f'chart {kc["file"]} is listed in study.json but not in outputs/')
    now = dt.datetime.now(dt.timezone.utc)
    existing, _ = q.load_all(a.queue)
    mine = {p.id for p in existing if p.id.startswith(f'{day}-{slug}-')}
    if not FORCE:   # refuse before anything is written or moved, never halfway through
        edited = [p.id for p in existing if (p.id in mine or f'-{slug}-bank-' in p.id) and hand_edited(p.path)]
        if edited:
            sys.exit('Generated posts edited by hand: ' + ', '.join(edited) + '. Put each fix in its source '
                     '(distribution/bank/<slug>.toml, or study.json) and run again with --force.')
    for pid_, old, new in reschedule_for_launch(existing, day, mine, now):
        print(f'moved {pid_} from {old} to {new}: the launch of {slug} takes precedence')

    if kc:
        kc = postable(a.study_dir, kc, url)

    def img_lines(c):
        return ['[[parts.images]]', f'file = "{c["file"]}"', f'alt = {toml_str(c["alt"])}', f'url = "{c["url"]}"']

    # 1. The announcement: at most three posts, carrying the charts (founder standard, December 10, 2026; PLAYBOOK.md
    #    section 7a), + the Nostr long-form summary. Written by the agent in the content bank's [announcement] when there
    #    is one (the standard); otherwise built from published fields: the short answer with the key chart, the second
    #    chart with its caption, the caveat with the link. (Email: the weekly digest, digest.py.)
    bank_file = os.path.join(q.ROOT, 'distribution', 'bank', f'{slug}.toml')
    ann = None
    if os.path.isfile(bank_file):
        import bank as B
        ann = B.load(bank_file).get('announcement')
    art = article(st, entry, url, ed)
    pid = f'{day}-{slug}-thread'
    folder = os.path.join(a.queue, pid)
    os.makedirs(folder, exist_ok=True)
    L = [f'# Generated by tools/distribute/package.py from studies/{slug}/ (published). Approved by the study\'s publication merge.',
         f'id = "{pid}"', 'kind = "study"', f'scheduled = {at(0, q.LAUNCH_TIME)}',
         'platforms = ["bluesky", "nostr", "x"]', f'source = "{url}"', '',
         '[labels]', 'format = "thread"', 'hook = "finding"', 'angle = "finding"', 'slot = "launch"', 'link_position = "last"']
    if kc:
        L.append('visual = "chart"')
    if ann:
        import bank as B
        aparts = ann.get('part', [])
        if not 1 <= len(aparts) <= q.MAX_ANNOUNCEMENT_PARTS:
            sys.exit(f'the announcement has {len(aparts)} posts; the standard is at most {q.MAX_ANNOUNCEMENT_PARTS}')
        L += claim_lines([(None, c['claim'], c['support']) for c in ann.get('claims', [])] or claims(st, entry, ed, kc))
        rows = []
        for n, ap_ in enumerate(aparts):
            img = B.render_graphic({'slug': slug}, {**ap_, 'id': f'announcement-{n + 1}'}, url, folder)
            rows.append((fit(ap_['text'].strip(), 'bluesky'), fit((ap_.get('x_text') or ap_['text']).strip(), 'x'), img))
    else:
        charts2 = [c for c in shared(st) if c.get('file') and c.get('caption') and c.get('alt')
                   and (not kc or c['file'] != st.get('key_chart', {}).get('file'))]
        if str(st.get('date') or '') >= SIMPLE_PICTURE_FROM:
            charts2 = [c for c in charts2 if simple_picture(a.study_dir, c)]
        c2 = postable(a.study_dir, charts2[0], url) if charts2 else None
        p3 = f"What it doesn't show: {caveat(st, ed)}"
        trip = [(standalone(st, ed), kc), (c2['caption'], c2) if c2 else None, (p3 + '\n\n' + url, None)]
        rows = []
        for t in [x for x in trip if x]:
            try:
                b_ = fit(t[0], 'bluesky'); x_ = fit(t[0].replace('\n\n' + url, ''), 'x')
            except SystemExit as e:
                sys.exit(f'{e}\nWrite the announcement in the content bank instead ([announcement], PLAYBOOK.md section 7d).')
            img = None
            if t[1]:
                shutil.copy(t[1]['src'], os.path.join(folder, t[1]['file']))
                img = img_lines(t[1])
            rows.append((b_, x_, img))
        L += claim_lines(claims(st, entry, ed, kc))
    # Founder, Dec 28, 2026: the launch thread (and only it) carries the article link on X, in its last part (about $0.20
    # a post with a link against $0.015 without; four a week is about $3.50 a month).
    if rows and url not in rows[-1][1]:
        rows[-1] = (rows[-1][0], fit(rows[-1][1].rstrip() + '\n\n' + url, 'x'), rows[-1][2])
    for b_, _, img in rows:
        L += ['', '[[parts]]', f'text = {toml_str(b_)}'] + (img or [])
    for _, x_, img in rows:
        L += ['', '[[variants.x.parts]]', f'text = {toml_str(x_)}'] + [x.replace('[[parts.images]]', '[[variants.x.parts.images]]')
                                                                       for x in (img or [])]
    L += ['', '[article]', f'title = {toml_str(art["title"])}', f'summary = {toml_str(art["summary"])}', f'body = {toml_str(art["body"])}']
    made.append(write(a.queue, pid, L))
    assets['thread'] = ('completed', pid)

    # 1b. The standalone data discovery: one number, one sentence, one caveat, the link, with a big-number card. On every
    #     social platform (X as text), on the first free day after the launch.
    promised = [day]
    when = q.free_day(existing, day + dt.timedelta(days=2), occupied_extra=promised, exclude=mine)   # kept free when skipped, so the bank posts keep their days
    if a.no_discovery:
        promised.append(when)
        assets['discovery'] = ('skipped', a.reason)
    else:
        disc = discovery(st, text)
        slot_t = q.slot_time(existing, when, promised, exclude=mine)
        promised.append(when)
        pid = f'{day}-{slug}-discovery'
        dparts = [fit(x, 'bluesky') for x in discovery_parts(st, url, ed, disc)]
        xd = [fit(x, 'x') for x in discovery_parts(st, url, ed, disc, with_link=False)]
        L = [f'# Generated by tools/distribute/package.py from studies/{slug}/ (published). Format: discovery (PLAYBOOK.md section 7a).',
             f'id = "{pid}"', 'kind = "study"', f'scheduled = {q.ny_stamp(when, slot_t)}',
             'platforms = ["bluesky", "nostr", "x"]', f'source = "{url}"', '', '[labels]', 'format = "thread"', 'hook = "number"',
             'angle = "discovery"', 'slot = "follow-up"', 'visual = "card"', 'link_position = "last"']
        L += claim_lines([('number', disc['number'], f'study.json discovery.number (figures on the page): \'{disc["number"]}\''),
                          ('discovery', disc['sentence'], f'study.json discovery.sentence (on the page): \'{disc["sentence"]}\''),
                          caveat_claim(st, ed)])
        card = None
        try:
            card = discovery_card(st, entry, url, ed, disc, os.path.join(a.study_dir, 'cards'))   # published with the study
        except (SystemExit, ImportError, OSError) as e:
            print(f'discovery card not rendered ({e}); check.py will refuse the post until it has a picture (no text-only posts)')
        for i, x in enumerate(dparts):
            L += ['', '[[parts]]', f'text = {toml_str(x)}']
            if i == 0 and card:
                L += ['[[parts.images]]', 'file = "discovery.png"', f'alt = {toml_str(card)}', f'url = "{url}cards/discovery.png"']
        for i, x in enumerate(xd):
            L += ['', '[[variants.x.parts]]', f'text = {toml_str(x)}']
            if i == 0 and card:   # no text-only posts (founder, December 28, 2026): X carries the card too
                L += ['[[variants.x.parts.images]]', 'file = "discovery.png"', f'alt = {toml_str(card)}', f'url = "{url}cards/discovery.png"']
        made.append(write(a.queue, pid, L))
        if card:
            shutil.copy(os.path.join(a.study_dir, 'cards', 'discovery.png'), os.path.join(made[-1], 'discovery.png'))
            made.append(os.path.join(a.study_dir, 'cards', 'discovery.png'))
        assets['discovery'] = ('completed', pid + ('' if card else ' (text only: the card did not render)'))

    # 2. Supporting posts. The standard (PLAYBOOK.md section 7d): the study's content bank, distribution/bank/<slug>.toml,
    #    written by the agent before this run: up to seven candidates, the strongest (at most four) queued now on free
    #    days, the rest kept in reserve. One reserve post from an older study's bank joins the rolling queue with each
    #    launch. Without a bank (older studies, tests) the fixed follow-up formats below are used instead.
    bank_file = os.path.join(q.ROOT, 'distribution', 'bank', f'{slug}.toml')
    use_bank = os.path.isfile(bank_file) and os.path.abspath(a.queue) == os.path.abspath(q.QUEUE)
    if use_bank:
        import bank as B
        b = B.load(bank_file)
        if (errs := B.check(b) + B.check_rules(b, force_ahead=True)[0]):
            sys.exit('Content bank refused:\n  ' + '\n  '.join(errs))
        for pid_, d in B.queue_initial(b, after=when + dt.timedelta(days=1), extra_taken=promised):
            made.append(os.path.join(a.queue, pid_)); promised.append(d)
            assets[f'bank:{pid_.rsplit("-bank-", 1)[-1]}'] = ('completed', pid_)
        for pid_, d in B.release(1, after=day + dt.timedelta(days=1), exclude={slug}):
            made.append(os.path.join(a.queue, pid_)); print(f'released {pid_} for {d} from an older study\'s reserve')
    elif os.path.abspath(a.queue) == os.path.abspath(q.QUEUE):
        print(f'No content bank at distribution/bank/{slug}.toml: write one (PLAYBOOK.md section 7d) and rerun; '
              'using the fixed follow-up formats for now.')
    after = when + dt.timedelta(days=3)
    for angle, hook, fparts, chart, cl in ([] if use_bank else followups(st, entry, url, ed)):
        chart = postable(a.study_dir, chart, url) if chart else None
        try:
            fparts = split_long(fparts, 'bluesky')
        except SystemExit as e:
            print(f'left out the {angle} follow-up: {e}')
            continue
        when = q.free_day(existing, after, occupied_extra=promised, exclude=mine)
        slot_t = q.slot_time(existing, when, promised, exclude=mine)
        promised.append(when)
        after = when + dt.timedelta(days=3)
        pid = f'{day}-{slug}-{angle}'
        L = [f'# Generated by tools/distribute/package.py from studies/{slug}/ (published). Format: {angle} (PLAYBOOK.md section 7a).',
             f'id = "{pid}"', 'kind = "study"', f'scheduled = {q.ny_stamp(when, slot_t)}',
             'platforms = ["bluesky", "nostr"]', f'source = "{url}"', '', '[labels]', 'format = "single"', f'hook = "{hook}"',
             f'angle = "{angle}"', 'slot = "follow-up"', f'visual = "{"chart" if chart else "none"}"', 'link_position = "last"']
        L += claim_lines(cl)
        for i, x in enumerate(fparts):
            L += ['', '[[parts]]', f'text = {toml_str(x)}']
            if i == 0 and chart:
                L += img_lines(chart)
        made.append(write(a.queue, pid, L))
        if chart:
            shutil.copy(chart['src'], os.path.join(made[-1], chart['file']))

    charts = [c for c in shared(st) if c.get('file') and c.get('caption') and c.get('alt')][:3]
    for c in charts:
        if not os.path.isfile(os.path.join(a.study_dir, 'outputs', c['file'])):
            sys.exit(f'chart {c["file"]} is listed in study.json but not in outputs/')
    slides = [{'image': os.path.join(a.study_dir, 'outputs', c['file']), 'caption': c['caption']} for c in charts]
    if st.get('video'):   # chosen clip captions (PLAYBOOK 12b, short-clip rule): page sentences that stay accurate alone
        charts, slides = video_slides(st, a.study_dir, text)

    # 3. Captioned video of the same charts (Bluesky, X, YouTube), the day after the thread.
    if a.no_video:
        assets['video'] = ('skipped', a.reason)
    elif not slides:
        assets['video'] = ('skipped', 'no shareable chart with a caption and alt text')
    if slides and not a.no_video:
        pid = f'{day}-{slug}-video'
        d = os.path.join(a.queue, pid)
        os.makedirs(d, exist_ok=True)
        spec = os.path.join(d, 'video.json')
        with open(spec, 'w', encoding='utf-8') as f:
            summary = st.get('finding_sentence') or st['short_answer']   # the published one-sentence finding, read aloud
            cover = next((s['image'] for s in slides if kc and os.path.basename(s['image']) == os.path.basename(kc['file'])),
                         slides[0]['image'])   # title card shows the key chart: it is the cover (founder, Dec 15, 2026)
            json.dump({'title': entry['title'], 'kicker': 'The finding', 'summary': summary,
                       'cover': os.path.relpath(cover, q.ROOT), 'slides': [
                {'image': os.path.relpath(s['image'], q.ROOT), 'caption': s['caption'], **({'optional': True} if s.get('optional') else {})}
                for s in slides], 'url': url}, f, indent=2)
        had = os.path.isfile(os.path.join(d, 'post.toml'))
        r = subprocess.run([sys.executable, os.path.join(HERE, 'video.py'), spec, os.path.join(d, 'video.new.mp4')], cwd=q.ROOT,
                           capture_output=True, text=True)
        print(r.stdout + r.stderr, end='')
        last = ((r.stderr or r.stdout).strip().splitlines() or [str(r.returncode)])[-1]
        if r.returncode == V_REFUSED:   # the content itself was refused (wording, captions): fix it, never skip it
            sys.exit(f'video refused: {last}')
        if r.returncode:   # over the length cap after the voice was made, or a tool missing here: recorded, not lost
            if not had:
                shutil.rmtree(d)
            assets['video'] = ('missing', f'video.py failed: {last}' + ('; the earlier video post is kept' if had else ''))
            slides = []   # nothing more to write for the video
        else:
            os.replace(os.path.join(d, 'video.new.mp4'), os.path.join(d, 'video.mp4'))
            with open(spec, encoding='utf-8') as f:   # video.py writes back the slides it kept (optional ones may go)
                kept = [x['caption'] for x in json.load(f)['slides']]
            charts = [c for c in charts if c['caption'] in kept]
            slides = [x for x in slides if x['caption'] in kept]
    if slides and not a.no_video:
        title = video_title('video', entry['title'])
        alt = ('Narrated captioned video: an AI-generated voice reads the words on screen. Title card "' + entry['title'] +
               '" with the finding "' + summary + '", then ' + str(len(slides)) +
               ' charts from the study, each with its published caption: ' + ' '.join(c['alt'] for c in charts))
        alt = fit_alt(alt)
        # Same shape as the narrated descriptions (Dec 22, 2026): under the question title, a repeated question line was
        # read as the answer ("bigger coins have more keys to protect them", 1 of 12 in the feed test).
        desc = f'{narrated_lead(st)}\n\n{full_study(url)}\n\n{AI_VOICE}\n\n' + q.SIGNOFF
        # Founder, Dec 14, 2026: the video post carries the finding; a second post under it links the full study (a reply on
        # Bluesky and Threads; TikTok and Instagram join the parts, so the link lands in the caption). X keeps its house
        # rule: no link (a link post costs about 13 times as much and reaches fewer people).
        vtext = fit(narrated_post_text(st, ed), 'bluesky')
        ltext = f'The full study, with its data, methods and limitations: {url}'
        L = [f'# Generated by tools/distribute/package.py from studies/{slug}/ (published). Sent only when VIDEO_ENABLED is true.',
             f'id = "{pid}"', 'kind = "video"', f'scheduled = {at(1, q.VIDEO_TIME)}', 'platforms = ["bluesky", "x", "youtube"]',
             f'source = "{url}"', '', '[labels]', 'format = "video"', 'hook = "finding"', 'visual = "chart"', '',
             '[video]', 'file = "video.mp4"', 'synthetic = true', f'title = {toml_str(title)}', f'alt = {toml_str(alt)}']
        L += claim_lines([claims(st, entry)[1]] + [(None, summary, f'study.json {"finding_sentence" if st.get("finding_sentence") else "short_answer"}: \'{summary}\'')]
                         + [(None, c['caption'], f'study.json charts caption: \'{c["caption"]}\'') for c in charts])
        L += ['', '[[parts]]', f'text = {toml_str(vtext)}', '', '[[parts]]', f'text = {toml_str(ltext)}',
              '', '[[variants.x.parts]]', f'text = {toml_str(fit(narrated_post_text(st, ed), "x"))}',   # X: no link (house rule, cost)
              '', '[[variants.youtube.parts]]', f'text = {toml_str(desc)}']
        made.append(write(a.queue, pid, L))
        assets['video'] = ('completed', pid)

    # 4. The narration: podcast episode (the whole article) + the narrated video for YouTube (the page top only, about
    #    3 minutes; founder, Dec 13, 2026), two days after the thread.
    if a.no_media:
        assets['narrated'] = ('skipped', a.reason)
    if not a.no_media:
        sys.path.insert(0, os.path.join(q.ROOT, 'tools', 'media'))
        import make_media as M
        src = M.N.find(a.study_dir)
        # One narration path (founder, Dec 19, 2026, after the timing check): CI makes every narration (media.yml: the
        # main-branch catch-up narrates a new release a few minutes after it merges, and lands it on main). This script
        # never narrates; it queues the narrated video once that narration is on the branch it runs from.
        ep = M.N.episode(src) if M.N.state(src) == 'current' else None
        if not ep:
            ep = {'assets': {}}
            assets['narrated'] = ('missing', 'waiting for the CI narration (media.yml catch-up after the release merges); '
                                  'merge main in and run package.py again once it has landed')
        v = ep['assets'].get('video.mp4')
        if v:
            pid = f'{day}-{slug}-narrated'
            desc, title, alt = narrated_video_text(M, ep, st, entry, url)
            d = os.path.join(a.queue, pid); os.makedirs(d, exist_ok=True)
            L = [f'# Generated by tools/distribute/package.py from studies/{slug}/ (published). The video is fetched from the',
                 '# GitHub release named below and checked against its sha256 before upload. Sent only when VIDEO_ENABLED is true.',
                 f'id = "{pid}"', 'kind = "video"', f'scheduled = {at(2, q.VIDEO_TIME)}', 'platforms = ["youtube"]',
                 f'source = "{url}"', '', '[labels]', 'format = "video"', 'hook = "finding"', 'visual = "chart"', '',
                 '[video]', 'file = "video.mp4"', f'release = "{ep["release"]}"', f'sha256 = "{v["sha256"]}"', 'synthetic = true',
                 f'title = {toml_str(title)}', f'alt = {toml_str(alt)}']
            L += claim_lines([claims(st, entry)[1]])
            L += ['', '[[parts]]', f'text = {toml_str(desc)}']
            made.append(write(a.queue, pid, L))
            assets['narrated'] = ('completed', pid)
        else:
            assets.setdefault('narrated', ('missing', 'the narration has no long video yet (media workflow)'))

    # 5. The finding as a narrated YouTube Short on day 4 (YouTube only: outside the social caps), and on day 9 the limits
    #    Short when the study asks for it (founder, Dec 30, 2026: opt-in, one left out on purpose is never made again).
    if a.no_media or a.no_shorts:
        assets['short-finding'] = assets['short-limits'] = ('skipped', a.reason)
    if not a.no_media and not a.no_shorts:
        sys.path.insert(0, os.path.join(q.ROOT, 'tools', 'media'))
        import shorts as SH
        for angle, d_off in (('finding', 4), ('limits', 9)):
            if angle == 'limits' and not q.limits_short(slug):
                assets['short-limits'] = ('skipped', f'opt-in: distribution/media/{slug}.toml has no limits_short = true')
                continue
            pid = f'{day}-{slug}-short-{angle}'
            d = os.path.join(a.queue, pid); os.makedirs(d, exist_ok=True)
            sj, page = SH.load(a.study_dir)
            sc = SH.scripts(sj, page, (angle,))[angle]   # a script that is not published text, or too long, stops the run
            had = os.path.isfile(os.path.join(d, 'post.toml'))
            try:
                meta = SH.render_short(sj, a.study_dir, angle, sc, os.path.join(d, 'short.new.mp4'))
            except (ImportError, SystemExit) as e:   # over the cap after synthesis, or no voice here: recorded, not lost
                if not had:
                    shutil.rmtree(d, ignore_errors=True)
                why = ('the text-to-speech packages are not installed here (pip install -r tools/media/requirements.txt)'
                       if isinstance(e, ImportError) else str(e)) + ('; the earlier Short is kept' if had else '')
                assets[f'short-{angle}'] = ('missing', why)
                print(f'{angle} Short not made: {why}')
                continue
            os.replace(os.path.join(d, 'short.new.mp4'), os.path.join(d, 'short.mp4'))
            os.remove(os.path.join(d, 'short.new.json'))   # its content is in post.toml
            head = SH.ANGLES[angle]
            # Dec 26, 2026: every format carries its label, so two videos of one study never share a title (VIDEO_LABELS)
            title = video_title('finding', entry['title']) if angle == 'finding' else video_title(None, entry['title'], head)
            alt = (f'Vertical narrated Short, {meta["duration_s"]:.0f} seconds. An AI-generated voice reads published sentences from the '
                   f'study "{entry["title"]}" ({head.lower()}), shown as subtitles' + (' over the study\'s key chart' if sc['chart'] else '')
                   + ', then an end card with the link.')
            alt = fit_alt(alt)
            body = (narrated_lead(st) if angle == 'finding'
                    else '\n\n'.join([LIMITS_HEAD] + list(meta['lines'])[:LIMITS_LINES]))
            desc = f'{body}\n\n{full_study(url)}\n\n{AI_VOICE}\n\n' + q.SIGNOFF
            L = [f'# Generated by tools/distribute/package.py and tools/media/shorts.py from studies/{slug}/ (published).',
                 '# Sent only when VIDEO_ENABLED and YOUTUBE_ENABLED are true. YouTube only: outside the social posting caps.',
                 f'id = "{pid}"', 'kind = "video"', f'scheduled = {at(d_off, q.VIDEO_TIME)}', 'platforms = ["youtube"]',
                 f'source = "{url}"', '', '[labels]', 'format = "short"', f'hook = "{"finding" if angle == "finding" else "method"}"',
                 f'visual = "{"chart" if sc["chart"] else "none"}"', '',
                 '[video]', 'file = "short.mp4"', 'synthetic = true', f'title = {toml_str(title)}', f'alt = {toml_str(alt)}']
            L += claim_lines([(None, c['claim'], c['support']) for c in meta['claims']])
            L += ['', '[[parts]]', f'text = {toml_str(desc)}']
            made.append(write(a.queue, pid, L))
            assets[f'short-{angle}'] = ('completed', pid)

    made.append(write_manifest(a.queue, f'{day}-{slug}-thread', slug, assets))
    for name, (status, note) in assets.items():
        if status != 'completed':
            print(f'{status.upper()}: {name}: {note}')
    for m in made:
        print('wrote', os.path.relpath(m, q.ROOT))
    print('Next: python3 tools/distribute/check.py --preview')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

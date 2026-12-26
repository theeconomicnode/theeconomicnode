#!/usr/bin/env python3
"""
questions.py: the question layer's data (founder, December 23, 2026: agreed in principle; data only, no public page yet).

questions.json holds, per published study, a stable question id, the plain question a reader would type and an
evidence status (answered, partly, null, record_cannot_say), plus a "not answered yet" list. The answer text is never
written there: payload() copies short_answer and does_not_show from the study's own study.json, so an answer can
never say more than its study. build.py writes the payload to /research/questions.json (read by the MCP research
server's list_questions tool) and runs errors() in --check.

Rules: every published study gets exactly one entry (a missing one is listed as a notice, not a failure); ids are unique and never reused; the status is one of the four;
a "not answered yet" entry shows only when public is true (a study that is filed or in progress is not named
publicly before the founder says so).

  python3 tools/questions.py check
"""
import html, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
STATUSES = ('answered', 'partly', 'null', 'record_cannot_say')
STATES = ('in_progress', 'planned', 'out_of_scope')
ID_RE = re.compile(r'^[qn]-[a-z0-9]+(-[a-z0-9]+)*$')


def load(root=ROOT):
    path = os.path.join(root, 'questions.json')
    if not os.path.isfile(path):
        return {'statuses': {}, 'studies': {}, 'not_answered_yet': []}
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def _study(root, slug):
    with open(os.path.join(root, 'studies', slug, 'study.json'), encoding='utf-8') as f:
        return json.load(f)



def _words(t):
    return (t or '').split()


def _sentences(t):
    return [x.strip() for x in re.split(r'(?<=[.!?])\s+', (t or '').strip()) if x.strip()]


def _fit(text, limit):
    """Whole sentences of text, as many as fit in `limit` words; '' if even the first does not fit."""
    out = []
    for sent in _sentences(text):
        if len(_words(' '.join(out + [sent]))) > limit:
            break
        out.append(sent)
    return ' '.join(out)


def auto_entry(root, slug):
    """An answer entry made from the study's own study.json when questions.json has no hand-written one (founder, Dec 24, 2026:
    a new study's question must appear by itself, nothing manual). Every sentence is copied whole from text that already passed
    the study's own review: ask = reader_question, card = short_answer, found = finding_sentence, not established
    = does_not_show (or the first limitation), interpret = the first sentences of for_you. Status is study.json "question_status"
    if the study sets one, otherwise 'partly', the most cautious label (a hand-written entry in questions.json replaces this one
    and is the place to set a different status). Returns None if the study lacks the fields."""
    try:
        j = _study(root, slug)
    except (OSError, ValueError):
        return None
    ask = (j.get('reader_question') or '').strip()
    if not ask.endswith('?') or 'itcoin' not in ask:
        return None
    short, fs = (j.get('short_answer') or '').strip(), (j.get('finding_sentence') or '').strip()
    dns = (j.get('does_not_show') or '').strip()
    if dns and dns[0].islower():
        dns = 'The study does not show ' + dns
    if not dns:
        dns = next((x.strip() for x in (j.get('limitations') or []) if isinstance(x, str) and x.strip()), '')
    card = _fit(short, LIMITS['card']) or _fit(fs, LIMITS['card'])
    found = _fit(fs, LIMITS['found']) or card
    interpret = _fit(j.get('for_you'), LIMITS['interpret'])
    status = j.get('question_status') if j.get('question_status') in STATUSES else 'partly'
    if not (card and found and dns and interpret):
        return None
    words = [w for w in re.findall(r'[a-z0-9]+', slug.lower()) if w != 'bitcoin'][:6]
    return {'id': 'q-' + '-'.join(words), 'ask': ask, 'status': status, 'card': card, 'found': found,
            'not_established': _fit(dns, LIMITS['not_established']) or ' '.join(_words(dns)[:LIMITS['not_established']]),
            'interpret': interpret, 'auto': True, 'seo_title': (j.get('search_title') or '').strip()}


def entries(root, REG):
    """{slug: entry} for every published study: the hand-written entry in questions.json, else the automatic one."""
    data = load(root)
    out = {}
    for s in REG['studies']:
        slug = s['slug']
        if not s.get('published') or not os.path.isdir(os.path.join(root, 'studies', slug)):
            continue
        e = data['studies'].get(slug) or auto_entry(root, slug)
        if e:
            out[slug] = e
    return out


def payload(root, S, REG):
    """The public JSON: published studies only, answers copied from study.json."""
    data = load(root)
    base = S['base_url']
    out = []
    ent = entries(root, REG)
    for s in REG['studies']:
        slug = s['slug']
        e = ent.get(slug)
        if not s.get('published') or not e:
            continue
        j = _study(root, slug)
        out.append({'id': e['id'], 'question': e['ask'], 'status': e['status'],
                    'shortAnswer': j.get('short_answer'), 'doesNotShow': j.get('does_not_show'),
                    'study': {'title': s['title'], 'url': f'{base}/research/{slug}/', 'version': j.get('version'), 'date': j.get('date')}})
    pending = [{'id': n['id'], 'question': n['ask'], 'state': n['state']} for n in data['not_answered_yet'] if n.get('public')]
    return {'name': f'{S["name"]}: questions', 'url': f'{base}/research/questions.json',
            'license': 'https://creativecommons.org/licenses/by/4.0/',
            'note': 'Plain questions with the answer each published study gives, an evidence status and what it does not show. '
                    'answered: the study answers it in the scope it states. partly: a pattern was found but the main open part (often why) is not settled. '
                    'null: we looked for an effect big enough to matter and found none. record_cannot_say: the blockchain shows something nearby but cannot settle it. '
                    'Answers are copied from each study and say no more than it does.',
            'statuses': data.get('statuses', {}), 'questions': out, 'notAnsweredYet': pending}


def missing(root, REG):
    """Published studies with no entry yet: listed as a notice (like glossary entries), not a failure, so a release branch
    that predates this file still builds; the release pull request adds the entry."""
    data = load(root)
    return [s['slug'] for s in REG['studies'] if s.get('published') and os.path.isdir(os.path.join(root, 'studies', s['slug'])) and s['slug'] not in entries(root, REG)]


NUM_RE = re.compile(r'\d[\d,]*(?:\.\d+)?')
LIMITS = {'card': 40, 'found': 60, 'not_established': 60, 'interpret': 45}  # words; the founder asked for short interpretation paragraphs


def _study_text(root, slug):
    j = _study(root, slug)
    parts = [j.get('short_answer'), j.get('does_not_show'), j.get('for_you'), j.get('finding_sentence'), j.get('title')]
    parts += j.get('limitations') or []
    parts += [f.get('text') for f in (j.get('findings') or []) if isinstance(f, dict)]
    parts += [c.get('caption') for c in (j.get('charts') or []) if isinstance(c, dict)]
    parts += [c.get('alt') for c in (j.get('charts') or []) if isinstance(c, dict)]
    return ' '.join(x for x in parts if isinstance(x, str))


def _editorial(root, slug, e):
    """Answer wording is ours (plain words), so it is held to the study: short, and every number in it is in the study's own
    text, or listed in number_notes with where it comes from."""
    bad, src = [], None
    for k, mx in LIMITS.items():
        v = (e.get(k) or '').strip()
        if not v:
            bad.append(f'questions.json: {slug} needs "{k}"')
        elif len(v.split()) > mx:
            bad.append(f'questions.json: {slug} "{k}" is {len(v.split())} words (limit {mx})')
    if not os.path.isfile(os.path.join(root, 'studies', slug, 'study.json')):
        return bad
    src = _study_text(root, slug)
    allowed = set(e.get('number_notes') or {})
    for k in LIMITS:
        for m in NUM_RE.findall(e.get(k) or ''):
            n = m.rstrip('.,')
            if n not in src and n not in allowed:
                bad.append(f'questions.json: {slug} "{k}" has the number {n}, which is not in the study (add number_notes with the source if it is a restatement)')
    return bad


def errors(root, REG):
    data = load(root)
    bad, ids = [], set()
    published = [s['slug'] for s in REG['studies'] if s.get('published') and os.path.isdir(os.path.join(root, 'studies', s['slug']))]
    for slug, e in data['studies'].items():
        if slug not in published:
            bad.append(f'questions.json: {slug} is not a published study (add the entry in the release pull request)')
        if e.get('status') not in STATUSES:
            bad.append(f'questions.json: {slug} status must be one of {", ".join(STATUSES)}')
        if not (e.get('ask') or '').strip().endswith('?') or 'itcoin' not in e.get('ask', ''):
            bad.append(f'questions.json: {slug} "ask" must be a plain question that names Bitcoin and ends with ?')
        if not ID_RE.match(e.get('id', '')) or not e['id'].startswith('q-'):
            bad.append(f'questions.json: {slug} id must look like q-some-words')
        if e.get('id') in ids:
            bad.append(f'questions.json: duplicate id {e.get("id")}')
        ids.add(e.get('id'))
        d = ' '.join((e.get('description') or '').split())
        if 'description' in e and not (70 <= len(d) <= 160 and d[-1] in '.!?'):
            bad.append(f'questions.json: {slug} "description" must be one whole sentence of 70 to 160 characters ending in . ! or ? (now {len(d)})')
        bad += _editorial(root, slug, e)
    for slug, e in entries(root, REG).items():
        if e.get('auto'):
            if e['id'] in ids:
                bad.append(f'questions.json: automatic id {e["id"]} for {slug} clashes with another entry (add a hand-written entry with its own id)')
            ids.add(e['id'])
            bad += _editorial(root, slug, e)
    for n in data['not_answered_yet']:
        if n.get('state') not in STATES:
            bad.append(f'questions.json: {n.get("id")} state must be one of {", ".join(STATES)}')
        if not ID_RE.match(n.get('id', '')) or not n['id'].startswith('n-'):
            bad.append(f'questions.json: {n.get("id")} id must look like n-some-words')
        if n.get('id') in ids:
            bad.append(f'questions.json: duplicate id {n.get("id")}')
        ids.add(n.get('id'))
        if not isinstance(n.get('public'), bool):
            bad.append(f'questions.json: {n.get("id")} needs public true or false')
    return bad


if __name__ == '__main__':
    sys.path.insert(0, ROOT)
    reg = json.load(open(os.path.join(ROOT, 'studies.json'), encoding='utf-8'))
    problems = errors(ROOT, reg)
    print('\n'.join(problems) or 'questions.json OK')
    sys.exit(1 if problems else 0)


# ---- pages (founder approved Option 1 and the "Answer" label, December 23, 2026; built only when live() is true) ----
def live(data=None):
    """Off until the founder approves publication (pages_live in questions.json); TEN_QUESTIONS_PREVIEW=1 builds a noindex preview."""
    data = data or load()
    return bool(data.get('pages_live')) or os.environ.get('TEN_QUESTIONS_PREVIEW') == '1'


def slug_of(qid):
    return qid[2:] if qid.startswith('q-') else qid


def _e(x):
    return html.escape(x or '')


def _chip(data, key):
    return f'<span class="qst qst-{key.replace("_", "-")}">{_e(data["status_labels"][key])}</span>'


def list_body(S, root, REG):
    data = load(root)
    rows = []
    ent = entries(root, REG)
    for s in REG['studies']:
        e = ent.get(s['slug'])
        if s.get('published') and e:
            rows.append((s, e))
    cards = ''.join(
        f'<article class="card qcard">{_chip(data, e["status"])}<h3><a href="/questions/{_e(slug_of(e["id"]))}/">{_e(e["ask"])}</a></h3>'
        f'<p>{_e(e["card"])}</p><p class="go"><a href="/questions/{_e(slug_of(e["id"]))}/">Read the answer and its limits</a></p></article>'
        for s, e in rows)
    pend = ''.join(f'<li><span>{_e(n["ask"])}</span>{_chip(data, n["state"])}</li>' for n in data['not_answered_yet'] if n.get('public'))
    nay = (f'<h2>Not answered yet</h2><p class="lede2">These come up often. We have not published a test of them.</p><ul class="qnay">{pend}</ul>' if pend else '')
    return ('<div class="qa"><p class="kicker-top">Questions</p><h1>What do you want to know about Bitcoin\'s economy?</h1>'
            '<p class="lede">We answer only from our own published tests of the Bitcoin blockchain. Each answer says what the study found, what it does not establish, and how to interpret it.</p>'
            f'<h2>Questions with published research</h2><div class="qgrid">{cards}</div>{nay}</div>')


# One plain line on every answer page defining the two Bitcoin words that stopped most readers (founder, Dec 23, 2026, card "Add intro
# line, re-read once"). The gate reads it as part of the page (tools/reader_sim/short_items.py).
INTRO = 'Two words used below: a block is a batch of Bitcoin transactions, added about every ten minutes. A coin is one piece of bitcoin waiting to be spent.'


def _us_date(iso):
    """2026-12-17 -> December 17, 2026 (U.S. format; founder, Dec 23, 2026). No version number on question pages: versions appear only on study pages."""
    import datetime
    try: d = datetime.date.fromisoformat(str(iso)[:10])
    except ValueError: return str(iso or '')
    return f'{d.strftime("%B")} {d.day}, {d.year}'


# Offer block on three answer pages (founder, Dec 26, 2026: "merge" after the HTML preview; a small test, not every page).
# Key = question id, value = what the buyer could ask to have tested. English only (<!--en-only-->), so no translation changes.
CTA_VARIANTS = {
    'q-small-coins-fees': 'a different period or size band',
    'q-slow-blocks-fees': 'a different period or a different cut of the data',
    'q-big-coins-move-faster': 'a different period or size band',
}


def offer_block(qid):
    var = CTA_VARIANTS.get(qid)
    if not var:
        return ''
    return ('<!--en-only--><aside class="qcta" style="margin:28px 0;padding:18px 20px;border:1px solid #d9d4c9;border-radius:10px;background:#faf8f3">'
            f'<h2 style="margin-top:0">Want this tested for {_e(var)}?</h2>'
            '<p>We run one-question analyses on the public Bitcoin blockchain. A Focused analysis is one question and one stated method, delivered with a short method note, data and code.</p>'
            '<p>A Focused analysis starts at $1,000 and typically takes 2 to 3 business days. The final scope and fee are agreed in writing. '
            '<a href="/work-with-us/">See the sizes and example questions</a> or email <a href="mailto:research@theeconomicnode.com">research@theeconomicnode.com</a>.</p>'
            '</aside><!--/en-only-->')


def answer_body(S, root, REG, slug):
    data = load(root)
    e = entries(root, REG)[slug]
    j = _study(root, slug)
    base = '/research/' + slug + '/'
    return ('<div class="qa qans"><p class="kicker-top"><a href="/questions/">All questions</a> · Answer</p>'
            f'{_chip(data, e["status"])}<h1>{_e(e["ask"])}</h1>'
            f'<p class="muted qintro">{_e(INTRO)}</p>'
            f'<h2>What the study found</h2><p>{_e(e["found"])}</p>'
            f'<h2>What it does not establish</h2><p>{_e(e["not_established"])}</p>'
            f'<h2>How to interpret this finding</h2><p>{_e(e["interpret"])}</p>'
            f'{offer_block(e["id"])}'
            f'<p class="qsrc">Written from the study <a href="{base}">{_e(j.get("title"))}</a>, {_e(_us_date(j.get("date")))}.</p>'
            f'<p><a class="btn" href="{base}">Read the full study</a></p></div>')


def meta_description(card, lo=70, hi=160, description=None):
    """Search description from a card: a hand-written `description` when the entry has one (70 to 160 characters, a
    whole sentence; checked by errors()), else the whole card when it fits, else its first sentence when that is 70 to
    160 characters, else the card cut at the last whole word (no ellipsis, no trailing punctuation mark but a full stop)."""
    if description and description.strip():
        return ' '.join(description.split())
    card = ' '.join(card.split())
    if len(card) <= hi:
        return card
    m = re.match(r'(.+?[.!?])(?:\s|$)', card)
    if m and lo <= len(m.group(1)) <= hi:
        return m.group(1)
    cut = card[:hi + 1].rsplit(' ', 1)[0]
    return cut.rstrip(' ,;:-\u2013\u2014(')


def pages(S, root, REG):
    """[(meta, body)] for /questions/ and one answer page per published study with an entry. Empty unless live()."""
    data = load(root)
    if not live(data):
        return []
    noindex = not data.get('pages_live')
    out = [({'title': 'Questions about Bitcoin\'s economy', 'path': '/questions/', 'nav': 'start', 'noindex': noindex,
             'seo_title': f'Plain questions about Bitcoin\'s economy | {S["name"]}',
             'description': 'Plain questions about Bitcoin as money, each answered only from our published tests, with what the study found and what it does not establish.'},
            list_body(S, root, REG))]
    ent = entries(root, REG)
    for s in REG['studies']:
        e = ent.get(s['slug'])
        if not (s.get('published') and e):
            continue
        out.append(({'title': e['ask'], 'path': f'/questions/{slug_of(e["id"])}/', 'nav': 'start', 'noindex': noindex,
                     'seo_title': (f'{e["ask"]} | {S["name"]}' if len(e['ask']) + len(S['name']) + 3 <= 62 else (e['ask'] if len(e['ask']) <= 62 else (e.get('seo_title') or e['ask'][:62]))), 'description': meta_description(e['card'], description=e.get('description'))},
                    answer_body(S, root, REG, s['slug'])))
    return out


START_LEDE = '<p class="lede">You don\'t need to know Bitcoin. Pick the question you would most like answered.</p>'


def start_link(body):
    """Start here links to the question list, in English only, once the pages exist."""
    if not live() or START_LEDE not in body:
        return body
    return body.replace(START_LEDE, START_LEDE + '<!--en-only--><p class="lede2">Or read <a href="/questions/">short answers to plain questions</a>, with what each study does not show.</p><!--/en-only-->', 1)

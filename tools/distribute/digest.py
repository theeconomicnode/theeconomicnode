#!/usr/bin/env python3
"""
digest.py: the weekly email to newsletter subscribers. One email a week that lists the week's new publications
(studies and methods notes; at most four a week at the current pace), sent only in a week with at least
one. It replaced the per-study email (founder decision, December 10, 2026).

  python3 tools/distribute/digest.py --state <dir>             send (the weekly Action runs this, Mondays 16:00 UTC, after the Monday release)
  python3 tools/distribute/digest.py --state <dir> --dry-run   print the email; send nothing
  python3 tools/distribute/digest.py --preview                 print what next week's email would hold if sent now

What goes in: every publication on main that has not been in an earlier digest and whose date is within the last
WINDOW_DAYS days (so one merged late in a week goes out the following week, and nothing is ever sent twice). Each item is
built only from its published files, and only from the plain fields a general reader sees at the top of the page
(founder, December 14, 2026: the email follows the reading-level standard, PLAYBOOK 7c): the title, the reader's question
(study.json reader_question, never the technical protocol question), the one-sentence finding, the key chart, why it
matters and what it does not show, and the link. No result label ("supported", "confirmed, narrower ..."), protocol
wording or version history: those stay in the page's methods layer. Nothing is reworded; a field that fails the plain-
language check (plain_errors) is left out of the email, and a chart caption that repeats the finding is dropped.

Nothing is sent unless every one of these holds:
  1. DISTRIBUTION_ENABLED and EMAIL_ENABLED are "true", and BUTTONDOWN_API_KEY is set.
  2. Each item's page arrived on main through a pull request merged by someone in DISTRIBUTION_APPROVERS (the same
     approval rule as every post: publish.py approval()). An item that fails it is left out and the run fails.
  3. The email passes the playbook's wording rules (no forbidden claims, addresses, transaction ids) and the plain-language
     check: no technical term or process wording (tools/plain_words.py, the same list as the page top) and no sentence
     over MAX_SENTENCE_WORDS words. The release check (check 27) runs the same test on each study's email fields, so a
     study that fails it is caught before release, not on a Monday.
Layout (founder, December 20, 2026, after the simulated-reader test of the email journey; record in project files
audits/notes-email-journey-audit-2026-12-20.md): the subject is the lead study's reader question, not a count; with two
or more studies a short menu of their questions opens the email; studies run in reader-appeal order where
distribution/digest-order.txt lists them (one slug a line, most appealing first), newest first otherwise, because
subscribers read fewer than two items; "Why it matters" is the study's why_it_matters line, else the first sentence of its for_you field when that stands alone,
with why_it_matters as the fallback; a chart caption that is only a chart title is dropped; the footer says where the
data, method and citation are, points newcomers to Start here and the glossary, and repeats the Monday promise
(EMAIL_PROMISE, one sentence shared with the sign-up box and the welcome email).
State: <state>/digest/sent.json (items already sent) and <state>/digest/<YYYY-MM-DD>.md (each email as sent), on the
distribution-log branch.
"""
import argparse, datetime as dt, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..'))
import postqueue as q  # noqa: E402
from plain_words import AUDIT_WORDING, EMAIL_TRIP_RE, PLAIN_TOP_RE  # noqa: E402

SITE = q.SITE
WINDOW_DAYS = 14
LABEL = {'study': 'Study', 'methods-note': 'Methods note'}
MAX_SENTENCE_WORDS = 35
# One sentence, at most this many words, for the two supporting fields (founder, December 20, 2026: every phrase that
# cost a simulated subscriber most sat in a long why_it_matters or does_not_show). Advisory until release check 27 uses it.
MAX_SUPPORT_WORDS = 25
SUPPORT_FIELDS = ('why_it_matters', 'does_not_show')
MAX_SUBJECT = 60               # subject line limit: inboxes show about 30 to 40 characters, so the lead reader question comes
#                                first and the whole subject stays short (founder, Dec 28, 2026). A longer question gives way to the
#                                study's title; "plus N more findings" is not in the subject (the email body lists every study).
ONE_LEAD = 'One new study this week from The Economic Node.'
FOOTER_START = 'New here? Start with a question'    # reader_text() cuts the email footer here
ORDER_FILE = os.path.join('distribution', 'digest-order.txt')
# What a subscriber is promised, in one sentence. The sign-up box and the welcome email say the same thing; once
# site.json carries it (newsletter.email_promise) every one of them reads it from there.
EMAIL_PROMISE = (json.load(open(os.path.join(q.ROOT, 'site.json'), encoding='utf-8')).get('newsletter') or {}).get(
    'email_promise') or "One short email every Monday with that week's new Bitcoin research."
# Result labels from study.json finding_type / outcome ("supported (gradient ...)", "Confirmed, narrower than first stated").
RESULT_LABEL = re.compile(r'\bconfirmed, narrower|\b(?:not )?supported \(|\bnull result\b|\bpredictions held\b', re.I)
# The study.json fields that go into the email, in order (founder, December 14, 2026). The release check tests the same.
EMAIL_FIELDS = ('reader_question', 'finding_sentence', 'why_it_matters', 'does_not_show')


def plain_errors(text):
    """Why a piece of reader-facing email text is not plain: technical terms and process wording (the list the page top
    uses, tools/plain_words.py) and sentences over MAX_SENTENCE_WORDS words. Empty when plain."""
    paras = [re.sub(r'\s+', ' ', x).strip() for x in re.split(r'\n\s*\n', (text or '').replace('*', ''))]
    t = ' '.join(paras)
    E = [f'technical term "{w}"' for w in sorted({m.group(0).lower() for m in PLAIN_TOP_RE.finditer(t)})]
    E += [f'process wording "{w}"' for w in sorted({m.group(0).lower() for m in AUDIT_WORDING.finditer(t)})]
    E += [f'result label "{m.group(0)}"' for m in RESULT_LABEL.finditer(t)]
    for sent in (x for para in paras for x in re.split(r'(?<=[.!?])\s+(?=[A-Z])', para)):
        if len(sent.split()) > MAX_SENTENCE_WORDS:
            E.append(f'sentence of {len(sent.split())} words (limit {MAX_SENTENCE_WORDS}): "{sent[:50]}…"')
    return E


def study_email_errors(sj):
    """Release check 27: each study.json field the digest uses must be plain (reader_question and finding_sentence required)."""
    E = [f'{k} missing: the email digest needs it' for k in ('reader_question', 'finding_sentence') if not (sj.get(k) or '').strip()]
    for k in EMAIL_FIELDS:
        E += [f'{k}: {e}' for e in plain_errors(sj.get(k))]
    return E


def sentences(text):
    return [x for x in re.split(r'(?<=[.!?])\s+(?=[A-Z"“])', re.sub(r'\s+', ' ', text or '').strip()) if x]


def study_email_warnings(sj):
    """Advisory: the two supporting fields should each be one sentence of at most MAX_SUPPORT_WORDS words, and no
    email field should carry a phrase from plain_words.EMAIL_TRIP_PHRASES."""
    W = []
    for k in SUPPORT_FIELDS:
        ss = sentences(sj.get(k))
        if len(ss) > 1:
            W.append(f'{k}: {len(ss)} sentences; the email works best with one')
        W += [f'{k}: sentence of {len(x.split())} words (aim for {MAX_SUPPORT_WORDS} or fewer)' for x in ss
              if len(x.split()) > MAX_SUPPORT_WORDS]
    # Phrases simulated subscribers could not picture, in any field the email copies (finding_sentence included).
    for k in EMAIL_FIELDS + ('for_you',):
        first = (sentences(sj.get(k)) or [''])[0] if k == 'for_you' else (sj.get(k) or '')
        W += [f'{k}: "{w}" tripped simulated subscribers; say it in everyday words'
              for w in sorted({m.group(0).lower() for m in EMAIL_TRIP_RE.finditer(first)})]
    return W


# A sentence that only announces what the next ones say ("two things set the fee."): complete grammar, half a thought.
ANNOUNCES_RE = re.compile(r'\b(?:one|two|three|four|five|a few|several|these|the following) (?:\w+ )?'
                          r'(?:things?|reasons?|points?|questions?|ways?|steps?|facts?)(?: [\w\']+){0,4}[.:]$|:$', re.I)


def for_you_line(sj):
    """The first sentence of the study's "What this means for you" text, when it is plain and does not lean on the
    sentences after it; else None. Used only when the study's why_it_matters line cannot be (compose)."""
    ss = sentences(sj.get('for_you'))
    # A very short first piece is a cut at an abbreviation ("In the U.S."), not a sentence.
    return (ss[0] if ss and len(ss[0].split()) >= 6 and not plain_errors(ss[0]) and not ANNOUNCES_RE.search(ss[0]) else None)


def limit_line(text):
    """The study's published limit under its label. Some studies publish it as the end of the page's own line ("who owns the
    small coins, or who bore the fees."): then the label opens the sentence, so the email shows a whole thought. The
    published words themselves never change."""
    return f'**This study doesn\'t show** {text}' if text[:1].islower() else f"**What it doesn't show.** {text}"


SITE_JSON = os.path.join(q.ROOT, 'site.json')
REPLY_LINE = ('Our studies can start with your question. If something about money keeps coming back to you, '
              'reply to this email: a person reads each reply, and Bitcoin data may help answer it.')
SIGN_OFF = ['Thanks for reading,', 'The editor, The Economic Node']


# Reasons that name a kind of change, not a mistake: "Error corrected." tells a reader nothing (founder, Dec 30, 2026).
GENERIC_WHY_RE = re.compile(r'^(?:errors? corrected|wording\b.* brought in line|accuracy|editorial|new information|pre-publication|'
                            r'first publication|disclosure|corrections?\b)', re.I)


def corrected(sj, published):
    """True when the study's record holds a correction made after it came out on `published` (ISO day): the email then
    links to that record. On the day itself only an entry listed after "First published" counts."""
    log = sj.get('changelog') or []
    first = next((k for k, c in enumerate(log) if (c.get('text') or '').lower().startswith('first published')), None)
    return any(c.get('type') == 'correction' and ((c.get('date') or '') > published
               or (c.get('date') == published and first is not None and k > first)) for k, c in enumerate(log))


def got_wrong(sj):
    """One plain sentence from the study's own corrections record (study.json changelog, type "correction"), or None.
    Read from the record only, never written for the email: the newest correction whose reason (or text) says what was
    wrong, is plain, one sentence and short enough. Most records are technical, so the line is usually absent; the link
    to the study's corrections (corrected) is there either way."""
    for c in sorted((c for c in (sj.get('changelog') or []) if c.get('type') == 'correction'), key=lambda c: c.get('date') or '', reverse=True):
        for f in ('why', 'text'):
            t = re.sub(r'\s+', ' ', c.get(f) or '').strip()
            if t and not GENERIC_WHY_RE.search(t) and len(t.split()) <= 30 and len(sentences(t)) == 1 and not plain_errors(t):
                return t
    return None


def next_question(exclude_slugs, root=None):
    """The next booked release's reader question (the question only, never a result), or None. Same source as the
    sign-up box in the study pages (tools/chartbook.py releases)."""
    try:                       # an optional line: a bad booking or import problem must never stop the Monday send
        import chartbook
        for r in chartbook.releases(root or q.ROOT):
            qn = (r.get('question') or '').strip()
            if r['slug'] not in exclude_slugs and qn and not plain_errors(qn):
                return qn
    except Exception as e:     # noqa: BLE001
        print(f'  note: no next question in the email ({type(e).__name__}: {e})', file=sys.stderr)
    return None


def title_only(caption):
    """True for a caption that is a chart title, not a sentence: short and without a closing full stop."""
    c = (caption or '').strip()
    return bool(c) and len(c.split()) <= 6 and not c.endswith(('.', '?', '!'))


def appeal_order(items, root=None):
    """Reader-appeal order: slugs listed in distribution/digest-order.txt first, in that order; the rest newest first."""
    p = os.path.join(root or q.ROOT, ORDER_FILE)
    listed = ([l.strip() for l in open(p, encoding='utf-8') if l.strip() and not l.startswith('#')] if os.path.isfile(p) else [])
    rank = {slug: i for i, slug in enumerate(listed)}
    rest = sorted(items, key=lambda x: (x['date'], x['id']), reverse=True)
    return sorted(rest, key=lambda x: rank.get(x.get('slug'), len(rank)))


def subject_line(items):
    """The lead study's reader question when it is plain and at most MAX_SUBJECT characters, else its title. The subject
    is checked like the body: plain words (plain_errors) and the playbook's hard rules (check_text) in main()."""
    lead = items[0]
    qn = (lead.get('question') or '').strip()
    return qn if qn and len(qn) <= MAX_SUBJECT and not plain_errors(qn) else lead['title']


def _words(s):
    return set(re.findall(r'[a-z0-9]+', (s or '').lower()))


def repeats(a, b, share=0.6):
    """True when most of the words of a already appear in b (a chart caption that restates the finding)."""
    wa = _words(a)
    return bool(wa) and len(wa & _words(b)) / len(wa) >= share


def major(version):
    try:
        return int(float(str(version).split('.')[0]))
    except (TypeError, ValueError):
        return 1


def long_date(iso):
    d = dt.date.fromisoformat(iso)
    return f'{d:%B} {d.day}, {d.year}'


def publications(root=None):
    """Every published study and methods note: dicts with id, kind, title, date, url, file and the text
    fields the email uses."""
    root = root or q.ROOT
    out = []
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    for s in reg.get('studies', []):
        if not (s.get('published') and s.get('date')):
            continue
        p = os.path.join(root, 'studies', s['slug'], 'study.json')
        sj = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
        kind = s.get('kind') or 'study'
        url = f'{SITE}/research/{s["slug"]}/'
        kc = sj.get('key_chart') or {}
        out.append({'id': f'{kind}:{s["slug"]}:v{s.get("version") or sj.get("version") or 1}', 'kind': kind, 'title': s['title'],
                    'date': s['date'], 'version': s.get('version') or sj.get('version'), 'url': url,
                    'file': os.path.join('studies', s['slug']), 'slug': s['slug'], 'question': sj.get('reader_question'),
                    'for_you': for_you_line(sj),
                    'got_wrong': got_wrong(sj) if kind == 'study' else None, 'corrected': kind == 'study' and corrected(sj, s['date']),
                    'short_answer': sj.get('short_answer') or s.get('summary'),
                    'finding': sj.get('finding_sentence'), 'why': sj.get('why_it_matters'),
                    'limitation': sj.get('does_not_show') or (sj.get('limitations') or [None])[0],
                    'chart': ({'url': f'{url}outputs/{kc["file"]}', 'alt': kc.get('alt', ''), 'caption': kc.get('caption', '')}
                              if kc.get('file') else None)})
    # Methods notes are reference pages on the site only: never in the email digest or social posts (founder, Dec 12, 2026).
    return sorted(out, key=lambda x: (x['date'], x['id']))


def due(pubs, sent, today):
    start = today - dt.timedelta(days=WINDOW_DAYS)
    return [p for p in pubs if p['id'] not in sent and start <= dt.date.fromisoformat(p['date']) <= today]


def compose(items, today, next_q=None, email=False):
    """(subject, Markdown body). Only published fields, in a fixed layout."""
    items = appeal_order(items)
    subject = subject_line(items)
    L = [f'*{q.PROMISE}*', ''] if q.PROMISE else []
    # The promise line opens every digest (founder decision, December 10, 2026); voice rules: distribution/VOICE.md.
    if len(items) == 1:
        L += [ONE_LEAD, '']
    else:
        L += [f'{len(items)} new studies this week from The Economic Node. Each is one question and one answer:', '']
        L += [f'{i}. {it.get("question") if it.get("question") and not plain_errors(it["question"]) else it["title"]}'
              for i, it in enumerate(items, 1)] + ['']
    byline = 'By The Economic Node.'
    for it in items:
        L += ['---', '']
        L += [f'## [{it["title"]}]({it["url"]})', '']
        # Plain dateline: "New study" or "Updated study" (a new major version), no version numbers (founder, Dec 14, 2026).
        label = LABEL.get(it['kind'], it['kind'])
        state = f'Updated {label.lower()}' if major(it.get('version')) >= 2 else f'New {label.lower()}'
        L += [f'*{state}, {long_date(it["date"])}. {byline}*', '']
        if it['kind'] == 'methods-note':
            L += [it['description'], '', 'A methodological explanation, not an empirical finding.', '']
        else:
            # Founder decision, December 10, 2026: each new study carries the central finding, one chart, why it matters
            # and what it doesn't show, inside the weekly digest (no separate email, no new schedule).
            # Founder, December 14, 2026: only the plain fields from the top of the page; no result label, no protocol
            # question. A field that is not plain is left out (the release check stops that before release).
            def plain(x):
                return x if x and not plain_errors(x) else None
            finding = it.get('finding') or it.get('short_answer')
            if plain(it.get('question')):
                L += [f'**The question.** {it["question"]}', '']
            if finding:
                L += [f'**What we found.** {finding}', '']
            if it.get('chart'):
                L += [f'![{it["chart"]["alt"]}]({it["chart"]["url"]})', '']
                cap = it['chart'].get('caption')
                if plain(cap) and not repeats(cap, finding) and not title_only(cap):
                    L += [f'*{cap}*', '']
            # Whole, standalone thoughts only (founder, Dec 30, 2026): the study's one-line "why it matters" was written to
            # stand alone; the first sentence of the longer "what this means for you" text often was not.
            # One that only says the finding again gives way to it.
            if plain(it.get('why')) and not (it.get('for_you') and repeats(it['why'], finding)):
                L += [f'**Why it matters.** {it["why"]}', '']
            elif it.get('for_you'):
                L += [f'**What this means for you.** {it["for_you"]}', '']
            if plain(it.get('limitation')):
                L += [limit_line(it['limitation']), '']
            if email and it.get('got_wrong'):
                L += [f'**What we got wrong along the way.** {it["got_wrong"]}', '']
            if email and it.get('corrected'):
                L += [f'We have corrected this study since it first came out. [What changed, and why]({SITE}/corrections/#{it["slug"]})', '']
        L += [f'[Read the {LABEL.get(it["kind"], "page").split(" (")[0].lower()}]({it["url"]})', '']
    if email:
        # Warmth and return levers (founder approval, December 20, 2026): next Monday's question, a reply path that is
        # true (a person reads every reply), and an unnamed editor's sign-off. Only in the email.
        L += ['---', '']
        if next_q:
            L += [f'**Coming up:** {next_q}', '']
        L += [REPLY_LINE, ''] + SIGN_OFF + ['']
    L += ['---', '', f'{FOOTER_START}: {SITE}/reading-paths/. A word you do not know: {SITE}/glossary/.', '',
          f'Everything we publish: {SITE}/research/. Text and charts CC BY 4.0. Research, not financial advice.', '',
          f'You get this because you subscribed at {SITE}/subscribe/. {EMAIL_PROMISE}']
    return subject, '\n'.join(L) + '\n'


def check_text(text):
    """The playbook's hard wording rules (postqueue.FORBIDDEN and the identifier patterns)."""
    E = []
    stripped = q.URL_RE.sub(' ', text)
    for pat, why in q.FORBIDDEN:
        E += [f'"{m.group(0)}": {why}' for m in re.finditer(pat, stripped, re.I)]
    for rx, why in ((q.ADDRESS_RE, 'looks like a Bitcoin address'), (q.XPUB_RE, 'looks like an extended public key'),
                    (q.HEX64_RE, '64 hex characters could be a transaction id'), (q.IPV4_RE, 'looks like an IP address')):
        E += [f'"{m.group(0)[:16]}": {why}' for m in rx.finditer(stripped)]
    return E


def reader_text(body):
    """The email text a reader reads, for the plain-language check: without links, image alt text (screen readers
    describe the chart in its own terms), titles (the published page titles) and the fixed footer."""
    t = body.split(f'\n---\n\n{FOOTER_START}')[0]
    t = '\n'.join(l for l in t.splitlines() if not l.startswith(('## ', '![', '[Read the')) and not re.match(r'\d+\. ', l))   # menu lines repeat below
    return q.URL_RE.sub(' ', t)


def voice_warnings(text):
    """Advisory wording notes (postqueue.CAUTION, which carries the voice guide's patterns, distribution/VOICE.md).
    Never blocks: the digest is built from published fields only."""
    stripped = q.URL_RE.sub(' ', re.sub(r'!\[[^\]]*\]', ' ', text))
    return sorted({f'"{m.group(0)}": {why}' for pat, why in q.CAUTION for m in re.finditer(pat, stripped, re.I)
                   if 'payments' not in why})


def main(argv, approval=None, send=None, today=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--state')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--preview', action='store_true')
    a = ap.parse_args(argv)
    today = today or dt.datetime.now(dt.timezone.utc).date()
    if a.preview:
        items = due(publications(), {}, today)
        if not items:
            print('No publications in the window: no email would be sent.')
            return 0
        subject, body = compose(items, today, next_q=next_question({i['slug'] for i in items}), email=True)
        print(f'Subject: {subject}\n\n{body}')
        for w in voice_warnings(subject + body):
            print(f'  warn  {w}')
        pe = plain_errors(reader_text(body))
        for e in pe:
            print(f'  FAIL  not plain: {e}')
        for it in items:
            p = os.path.join(q.ROOT, it['file'], 'study.json')
            for w in (study_email_warnings(json.load(open(p, encoding='utf-8'))) if os.path.isfile(p) else []):
                print(f'  warn  {it["slug"]}: {w}')
        return 0 if not check_text(subject + body) and not pe else 1
    if not a.state:
        ap.error('--state is required (or use --preview)')
    path = os.path.join(a.state, 'digest', 'sent.json')
    sent = json.load(open(path)) if os.path.isfile(path) else {}
    on = all(os.environ.get(v, '').strip().lower() == 'true' for v in ('DISTRIBUTION_ENABLED', 'EMAIL_ENABLED'))
    dry = a.dry_run or not on or not os.environ.get('BUTTONDOWN_API_KEY', '').strip()
    if dry and not a.dry_run:
        print('DISTRIBUTION_ENABLED or EMAIL_ENABLED is not "true", or BUTTONDOWN_API_KEY is missing: dry run only.')
    items, ok = [], True
    for it in due(publications(), sent, today):
        if not dry:
            if approval is None:
                from publish import approval as _approval
                approval = _approval
            good, why = approval(os.path.join(q.ROOT, it['file']))
            if not good:
                print(f'[{it["id"]}] left out: not approved ({why})')
                ok = False
                continue
        items.append(it)
    if not items:
        print('No new publications this week: no email sent.')
        return 0 if ok else 1
    subject, body = compose(items, today, next_q=next_question({i['slug'] for i in items}), email=True)
    errs = check_text(subject + body) + [f'not plain: {e}' for e in plain_errors(reader_text(body))]
    errs += [f'subject not plain: {e}' for e in plain_errors(subject)]
    if len(subject) > MAX_SUBJECT:
        print(f'Note: subject is {len(subject)} characters (limit {MAX_SUBJECT} is advisory): inboxes cut it off.')
    if errs:
        print('Refused, wording rules:\n  ' + '\n  '.join(errs))
        return 1
    if dry:
        print(f'Would send to subscribers:\n\nSubject: {subject}\n\n{body}')
        return 0 if ok else 1
    if send is None:
        import platforms as P
        send = P.send_email
    rec = send(subject, body, f'digest-{today}')
    for it in items:
        sent[it['id']] = {'date': today.isoformat(), 'email': rec.get('url'), 'id': rec.get('id')}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(sent, open(path, 'w'), indent=2)
    open(os.path.join(a.state, 'digest', f'{today}.md'), 'w', encoding='utf-8').write(f'Subject: {subject}\n\n{body}')
    print(f'Sent the weekly digest ({len(items)} item(s)): {rec.get("url")}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

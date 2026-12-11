#!/usr/bin/env python3
"""
digest.py: the weekly email to newsletter subscribers. One email a week that lists the week's new publications
(studies, research notes, methods notes; at most four a week at the current pace), sent only in a week with at least
one. It replaced the per-study email (founder decision, December 10, 2026).

  python3 tools/distribute/digest.py --state <dir>             send (the weekly Action runs this, Mondays 13:30 UTC)
  python3 tools/distribute/digest.py --state <dir> --dry-run   print the email; send nothing
  python3 tools/distribute/digest.py --preview                 print what next week's email would hold if sent now

What goes in: every publication on main that has not been in an earlier digest and whose date is within the last
WINDOW_DAYS days (so one merged late in a week goes out the following week, and nothing is ever sent twice). Each item is
built only from its published files: title, type, version and date, the question, the short answer and the first
limitation (study.json), the key chart (the register thumbnail, already on the site) and the link. A methods note gets
its published description. Nothing is reworded.

Nothing is sent unless every one of these holds:
  1. DISTRIBUTION_ENABLED and EMAIL_ENABLED are "true", and BUTTONDOWN_API_KEY is set.
  2. Each item's page arrived on main through a pull request merged by someone in DISTRIBUTION_APPROVERS (the same
     approval rule as every post: publish.py approval()). An item that fails it is left out and the run fails.
  3. The email passes the playbook's wording rules (no forbidden claims, addresses, transaction ids).
State: <state>/digest/sent.json (items already sent) and <state>/digest/<YYYY-MM-DD>.md (each email as sent), on the
distribution-log branch.
"""
import argparse, datetime as dt, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import postqueue as q  # noqa: E402

SITE = q.SITE
WINDOW_DAYS = 14
LABEL = {'study': 'Study', 'research-note': 'Research note (preliminary)', 'methods-note': 'Methods note'}
RESULT = {'confirmed': 'Confirmed', 'confirmed-narrower': 'Confirmed, narrower than first stated', 'null': 'Null result',
          'inconclusive': 'Inconclusive'}


def long_date(iso):
    d = dt.date.fromisoformat(iso)
    return f'{d:%B} {d.day}, {d.year}'


def publications(root=None):
    """Every published study, research note and methods note: dicts with id, kind, title, date, url, file and the text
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
                    'file': os.path.join('studies', s['slug']), 'question': sj.get('question'),
                    'short_answer': sj.get('short_answer') or s.get('summary'), 'finding_type': sj.get('finding_type'),
                    'finding': sj.get('finding_sentence'), 'why': sj.get('why_it_matters'),
                    'limitation': sj.get('does_not_show') or (sj.get('limitations') or [None])[0],
                    'chart': ({'url': f'{url}outputs/{kc["file"]}', 'alt': kc.get('alt', ''), 'caption': kc.get('caption', '')}
                              if kc.get('file') else None)})
    notes = os.path.join(root, 'content', 'methods-notes')
    for fn in sorted(os.listdir(notes)) if os.path.isdir(notes) else []:
        if not fn.endswith('.html'):
            continue
        m = re.match(r'<!--(\{.*?\})-->\n', open(os.path.join(notes, fn), encoding='utf-8').read(), re.S)
        meta = json.loads(m.group(1)) if m else {}
        if meta.get('kind') != 'methods-note' or meta.get('noindex') or not meta.get('date'):
            continue
        slug = meta['path'].strip('/').split('/')[-1]
        out.append({'id': f'methods-note:{slug}:{meta["date"]}', 'kind': 'methods-note', 'title': meta['title'],
                    'date': meta['date'], 'url': SITE + meta['path'], 'file': os.path.join('content', 'methods-notes', fn),
                    'description': meta.get('description', '')})
    return sorted(out, key=lambda x: (x['date'], x['id']))


def due(pubs, sent, today):
    start = today - dt.timedelta(days=WINDOW_DAYS)
    return [p for p in pubs if p['id'] not in sent and start <= dt.date.fromisoformat(p['date']) <= today]


def compose(items, today):
    """(subject, Markdown body). Only published fields, in a fixed layout."""
    if len(items) == 1:
        subject = f'New from The Economic Node: {items[0]["title"]}'
    else:
        subject = f'The Economic Node this week: {len(items)} new publications'
    lead = "This week's new publication" if len(items) == 1 else "This week's new publications"
    # The promise line opens every digest (founder decision, December 10, 2026); voice rules: distribution/VOICE.md.
    L = ([f'*{q.PROMISE}*', ''] if q.PROMISE else []) + [f'{lead} from The Economic Node. Each item links to the full page.', '']
    byline = 'By The Economic Node.'
    for it in items:
        L += ['---', '', f'## [{it["title"]}]({it["url"]})', '']
        ver = f', version {it["version"]}' if it.get('version') else ''
        L += [f'*{LABEL.get(it["kind"], it["kind"])}{ver}, {long_date(it["date"])}. {byline}*', '']
        if it['kind'] == 'methods-note':
            L += [it['description'], '', 'A methodological explanation, not an empirical finding.', '']
        else:
            if it['kind'] == 'research-note':
                L += ['A preliminary research note: narrower and less tested than a study.', '']
            # Founder decision, December 10, 2026: each new study carries the central finding, one chart, why it matters
            # and what it doesn't show, inside the weekly digest (no separate email, no new schedule).
            if it.get('question'):
                L += [f'**Question.** {it["question"]}', '']
            if it.get('finding') or it.get('short_answer'):
                L += [f'**The finding.** {it.get("finding") or it["short_answer"]}', '']
            if it.get('chart'):
                L += [f'![{it["chart"]["alt"]}]({it["chart"]["url"]})', '']
                if it['chart'].get('caption'):
                    L += [f'*{it["chart"]["caption"]}*', '']
            if it.get('why'):
                L += [f'**Why it matters.** {it["why"]}', '']
            if it.get('finding_type'):
                L += [f'**Result.** {RESULT.get(it["finding_type"], it["finding_type"])}.', '']
            if it.get('limitation'):
                L += [f'**What this does not show.** {it["limitation"]}', '']
        L += [f'[Read the {LABEL.get(it["kind"], "page").split(" (")[0].lower()}]({it["url"]})', '']
    L += ['---', '', f'Everything we publish is listed in the research register: {SITE}/research/. '
          'Text and charts CC BY 4.0. Research, not financial advice.', '',
          f'You get this because you subscribed at {SITE}/subscribe/. One email a week, only in weeks with something new.']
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
        subject, body = compose(items, today)
        print(f'Subject: {subject}\n\n{body}')
        for w in voice_warnings(subject + body):
            print(f'  warn  {w}')
        return 0 if not check_text(subject + body) else 1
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
    subject, body = compose(items, today)
    errs = check_text(subject + body)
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

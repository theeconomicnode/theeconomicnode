#!/usr/bin/env python3
"""
welcome.py: the one welcome email new newsletter subscribers get after they confirm (founder, December 17, 2026).

The founder chose a single short email that sends readers to Start here (/reading-paths/) instead of a sequence of
research summaries: "The website should be the place where readers explore the research; email should bring them
there." The text lives in distribution/welcome-email.md (first line "Subject: ...", then Markdown). Buttondown sends
it; the text is pasted into Buttondown's welcome email setting.

  python3 tools/distribute/welcome.py check                  wording checks (exit 1 on a failure)
  python3 tools/distribute/welcome.py preview <out.html>     an HTML preview for the founder
  python3 tools/distribute/welcome.py send --state <dir> [--dry-run]       send to new subscribers (the Action, every 30 min)
  python3 tools/distribute/welcome.py probe --state <dir>    send once to our own subscribed address, PROBE_TO (a test)

How it is sent (December 17, 2026): Buttondown's own welcome email is on, but its text can only be changed on the paid
Standard plan. So we send ours through the free API: the email is created once as an "imported" email (final, so
Buttondown lets it be sent to one subscriber, and an import never mails the list), then sent to each new subscriber
with POST /v1/subscribers/{id}/emails/{email_id}. Only subscribers who confirmed (type "regular") within the last
WINDOW_DAYS days are considered.
Who has had it (legal audit L-01, December 30, 2026): a dated mark (MARK) in the private notes of the subscriber's own
Buttondown record, written and read back BEFORE the email is sent. Nothing about a subscriber, not even an id, is
written to this public repository or its run logs. (Buttondown's metadata field would do too, but needs a paid plan.)
State on the distribution-log branch: <state>/welcome/email.json only (the Buttondown email id and a hash of the text
it was made from; a changed text makes a new one). An old <state>/welcome/sent.json is carried over into the marks once,
then deleted.
Switch: site.json newsletter.welcome_email = true (a file, since agents cannot set GitHub variables; founder yes,
December 17, 2026; DISTRIBUTION_ENABLED and BUTTONDOWN_API_KEY are needed too); otherwise a dry run.
Explorer link (founder, December 17, 2026): once the research explorer is live (tools/explorer.py live(), the same gate
as the page: the founder's go, at 20 published studies or later), load() adds EXPLORE_LINE under the reading-paths button. The text changes, so a new
welcome email is made by itself.

Checks: the main link goes to Start here (/reading-paths/); no link to the research explorer until it launches; the
playbook's wording rules (postqueue.FORBIDDEN, no addresses or ids; a phrase inside a plain denial such as "we won't
send price predictions" passes); never "founder" or a personal name; no chain wording
between studies (the reading-path rule); the weekly digest's plain-language test (no technical or process wording,
no sentence over 35 words).
"""
import argparse, datetime as dt, hashlib, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..'))
import postqueue as q  # noqa: E402
import reading_paths as rp  # noqa: E402
import explorer as EXPLORER  # noqa: E402
from digest import check_text, plain_errors  # noqa: E402

EMAIL = os.path.join(q.ROOT, 'distribution', 'welcome-email.md')
START = f'{q.SITE}/reading-paths/'
SAMPLE_SLUG = 'does-anyone-price-in-bitcoin'    # the published study whose own fields fill {{SAMPLE}}
EXPLORE_LINE = f'[Explore our findings visually]({q.SITE}/research/explore/)'


def explorer_live(root=None):
    reg = json.load(open(os.path.join(root or q.ROOT, 'studies.json'), encoding='utf-8'))
    return EXPLORER.live(sum(1 for x in reg['studies'] if x.get('published')))


def sample(root=None):
    """The shortest Monday email, quoted from a published study's own fields (never written here): its question, its
    one-sentence finding and what it doesn't show. A quote block, so the welcome email shows what a reader will get."""
    sj = json.load(open(os.path.join(root or q.ROOT, 'studies', SAMPLE_SLUG, 'study.json'), encoding='utf-8'))
    miss = [k for k in ('reader_question', 'finding_sentence', 'does_not_show') if not (sj.get(k) or '').strip()]
    if miss:
        raise ValueError(f'the welcome email sample study {SAMPLE_SLUG} has no {", ".join(miss)}: pick another SAMPLE_SLUG')
    parts = [sj['reader_question'], sj['finding_sentence'], "What it doesn't show: " + sj['does_not_show']]
    return '\n\n'.join('> ' + x.strip() for x in parts)


def load(path=EMAIL):
    """(subject, Markdown body)."""
    text = open(path, encoding='utf-8').read()
    first, _, body = text.partition('\n')
    if not first.startswith('Subject: '):
        raise ValueError('distribution/welcome-email.md must start with "Subject: "')
    body = body.strip() + '\n'
    if '{{SAMPLE}}' in body:
        body = body.replace('{{SAMPLE}}', sample())
    if explorer_live():
        button = f'[**Find a question to start with**]({START})'
        body = body.replace(button, f'{button}\n\n{EXPLORE_LINE}', 1)
    return first[len('Subject: '):].strip(), body


def check(subject=None, body=None):
    if subject is None:
        subject, body = load()
    # The playbook's rules, except where the sentence plainly denies the thing ("We won't ... price predictions").
    sents = re.split(r'(?<=[.!?])\s+', subject + '\n' + body)
    kept = ' '.join(x for x in sents if not re.search(r"\b(?:won't|will not|never)\b", x, re.I))
    E = list(check_text(kept))
    links = re.findall(r'\]\(([^)]+)\)', body)
    if START not in links:
        E.append(f'the email must link to Start here ({START})')
    if not explorer_live():
        E += [f'links to the research explorer before it launches: {u}' for u in links if '/explore' in u or '/map/' in u]
    if re.search(r'\bfounder\b', subject + body, re.I):
        E.append('public copy never says "founder" (use "a human editor" if needed)')
    E += [f'chain wording "{m.group(0)}" (reading-path rule)' for m in rp.CHAIN.finditer(body)]
    # The same plain-language test as the weekly digest (founder, December 20, 2026): the welcome is a newcomer's first email.
    E += [f'not plain: {e}' for e in plain_errors(re.sub(r'\]\([^)]+\)', ']', body))]
    return E


def _inline(t):
    t = html.escape(t)
    t = re.sub(r'\[\*\*([^\]]+)\*\*\]\(([^)]+)\)', r'<a class="btn" href="\2">\1</a>', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', t)
    return re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', t)


def preview(out):
    subject, body = load()
    paras = ''.join((f'<blockquote>{_inline(" ".join(b.splitlines())[2:])}</blockquote>' if b.startswith('> ') else f'<p>{_inline(" ".join(b.splitlines()))}</p>')
                    for b in body.strip().split('\n\n'))
    page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Welcome email preview</title>
<style>
:root{{color-scheme:light dark;--bg:#f4f2ee;--card:#fff;--ink:#1d1d1b;--mute:#6b6b66;--acc:#c2560c}}
@media (prefers-color-scheme:dark){{:root{{--bg:#151514;--card:#1f1f1d;--ink:#ecebe7;--mute:#a3a29c;--acc:#f0883e}}}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Georgia,"Source Serif 4",serif}}
header{{max-width:600px;margin:0 auto;padding:26px 18px 4px;font:15px/1.5 Inter,system-ui,sans-serif;color:var(--mute)}}
header b{{color:var(--ink);font-size:20px;display:block;margin-bottom:4px}}
.mail{{max-width:600px;margin:18px auto 40px;background:var(--card);border-top:4px solid var(--acc);padding:22px 28px;border-radius:4px}}
.meta{{font:13px/1.5 Inter,system-ui,sans-serif;color:var(--mute);margin:0}} h1{{font-size:24px;margin:6px 0 18px}}
blockquote{{margin:10px 0;padding:2px 0 2px 14px;border-left:3px solid var(--acc);color:var(--mute)}}
a{{color:var(--acc)}} a.btn{{display:inline-block;background:var(--acc);color:#fff;text-decoration:none;padding:10px 18px;border-radius:4px;font:600 16px Inter,system-ui,sans-serif}}
@media (max-width:520px){{.mail{{padding:18px 16px;margin:12px 8px 30px}} body{{font-size:16px}}}}
</style></head><body><header><b>Welcome email for new subscribers</b>
Sent once, right after someone confirms their subscription. Buttondown adds its unsubscribe link at the bottom.</header>
<section class="mail"><p class="meta">From: The Economic Node</p><h1>{html.escape(subject)}</h1>{paras}</section></body></html>'''
    open(out, 'w', encoding='utf-8').write(page)
    return out


API = 'https://api.buttondown.com/v1'
WINDOW_DAYS = 7
MARK = 'welcome email sent'      # in the subscriber's private notes
PROBE_TO = 'research@theeconomicnode.com'


def _h():
    return {'Authorization': f'Token {os.environ["BUTTONDOWN_API_KEY"].strip()}', 'X-API-Version': '2026-04-01'}


class Refused(RuntimeError):
    """Buttondown answered no (HTTP 4xx): the request certainly did nothing."""


def _private(text):
    """The run logs are public: no subscriber id or email address in an error message."""
    text = re.sub(r'(/subscribers/)[^/\s"]+', r'\1<id>', text)
    text = re.sub(r'\bsub_[A-Za-z0-9]+', '<id>', text)
    return re.sub(r'[^\s"\'<>:,]+@[^\s"\'<>,]+', '<address>', text)


def _req(method, url, **kw):
    import requests
    try:
        r = requests.request(method, url, headers=_h(), timeout=30, **kw)
    except requests.RequestException as e:      # its message holds the address asked for; `from None` keeps it out of the log
        raise RuntimeError(f'no answer to {method}: {_private(str(e))}') from None
    if r.status_code >= 400:
        raise (Refused if r.status_code < 500 else RuntimeError)(f'HTTP {r.status_code} from {method} {_private(url.split("?")[0])}: {_private(r.text[:400])}')
    return r.json() if r.text.strip() else {}


def subscribers(since):
    """Confirmed subscribers created on or after `since` (a date), as dicts with id, email_address, creation_date."""
    page, out = 1, []
    while page < 200:
        r = _req('GET', f'{API}/subscribers', params={'type': 'regular', 'date__start': since.isoformat(), 'page': page})
        rows = r.get('results') or []
        out += rows
        if not rows or not r.get('next'):
            return out
        page += 1
    return out


def _digest(subject, body):
    return hashlib.sha256((subject + '\n' + body).encode()).hexdigest()[:16]


def ensure_email(state, make=None):
    """The Buttondown email id for the current text, creating it (status "imported": final, never mailed) when the
    text changed or none exists. Returns (id, created)."""
    subject, body = load()
    path = os.path.join(state, 'welcome', 'email.json')
    rec = json.load(open(path)) if os.path.isfile(path) else {}
    if rec.get('hash') == _digest(subject, body) and rec.get('id'):
        return rec['id'], False
    make = make or (lambda s, b: _req('POST', f'{API}/emails', json={'subject': s, 'body': b, 'status': 'imported'}))
    r = make(subject, body)
    if r.get('status') not in (None, 'imported'):
        raise RuntimeError(f'Buttondown made the welcome email with status {r.get("status")!r}, not "imported": stopping')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump({'id': r['id'], 'hash': _digest(subject, body), 'created': dt.date.today().isoformat()}, open(path, 'w'), indent=2)
    return r['id'], True


def send_to(sub_id, email_id):
    _req('POST', f'{API}/subscribers/{sub_id}/emails/{email_id}')


def get_notes(sub_id):
    return _req('GET', f'{API}/subscribers/{sub_id}').get('notes') or ''


def set_notes(sub_id, notes):
    """Save the notes and return them as Buttondown now holds them."""
    return _req('PATCH', f'{API}/subscribers/{sub_id}', json={'notes': notes}).get('notes') or ''


def mark(sub_id, notes, today, save):
    """Write the mark into the subscriber's notes, keeping what is there. Stops the run if it did not stick: without
    the mark the next run would send the email again."""
    if MARK not in save(sub_id, '\n'.join(x for x in (notes, f'{MARK} {today.isoformat()}') if x)):
        raise RuntimeError('Buttondown did not keep the welcome mark in a subscriber\'s notes: nothing sent')


def run(state, dry, today=None, list_subs=None, send=None, make=None, notes=None, save=None):
    """Welcome every confirmed subscriber of the last WINDOW_DAYS days whose record has no mark yet."""
    today = today or dt.datetime.now(dt.timezone.utc).date()
    list_subs, send, notes, save = list_subs or subscribers, send or send_to, notes or get_notes, save or set_notes
    old = os.path.join(state, 'welcome', 'sent.json')
    done = set(json.load(open(old))) if os.path.isfile(old) else set()
    new, carried = [], 0
    for s in list_subs(today - dt.timedelta(days=WINDOW_DAYS)):
        had = notes(s['id'])
        if MARK in had:
            continue
        if s['id'] not in done:
            new.append((s['id'], had))
        else:
            carried += 1
            if not dry:
                mark(s['id'], had, today, save)
    if carried:
        print(f'{"Would carry" if dry else "Carried"} {carried} earlier welcome(s) over into the subscriber record.')
    if dry:
        print(f'Dry run: would welcome {len(new)} new subscriber(s).')
        return 0
    if os.path.isfile(old):
        os.remove(old)
        print('Deleted the old sent record.')
    if not new:
        print('No new subscribers to welcome.')
        return 0
    email_id, _ = ensure_email(state, make)
    for sub_id, had in new:
        mark(sub_id, had, today, save)      # first, so a failure partway never mails the same person twice
        try:
            send(sub_id, email_id)
        except Refused:
            save(sub_id, had)               # certainly not sent: the next run tries again
            raise
        except Exception as e:              # no clear answer: it may have gone out, so the mark stays (one missed email, never two)
            raise RuntimeError(f'A welcome email may not have gone out; it will not be sent again. {e}') from None
    print(f'Welcomed {len(new)} new subscriber(s).')
    return 0


def probe(state):
    """Send the welcome email once to our own subscribed address, to test the route end to end."""
    matches = [s for s in subscribers(dt.date(2000, 1, 1)) if s.get('email_address', '').lower() == PROBE_TO]
    if not matches:
        print(f'{PROBE_TO} is not a confirmed subscriber: nothing sent.')
        return 1
    email_id, created = ensure_email(state)
    print(f'Welcome email id {email_id} ({"created now" if created else "already existed"}).')
    send_to(matches[0]['id'], email_id)
    print(f'Sent the welcome email to {PROBE_TO} only.')
    return 0


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['check', 'preview', 'send', 'probe'])
    ap.add_argument('out', nargs='?')
    ap.add_argument('--state')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    if a.cmd in ('send', 'probe'):
        if not a.state:
            ap.error('--state is required')
        errs = check()
        if errs:
            print('Refused, the welcome email fails its checks:\n  ' + '\n  '.join(errs))
            return 1
        if not os.environ.get('BUTTONDOWN_API_KEY', '').strip():
            print('BUTTONDOWN_API_KEY is missing: nothing done.')
            return 0 if a.cmd == 'send' else 1
        if a.cmd == 'probe':
            return probe(a.state)
        site = json.load(open(os.path.join(q.ROOT, 'site.json'), encoding='utf-8'))
        on = (os.environ.get('DISTRIBUTION_ENABLED', '').strip().lower() == 'true'
              and (site.get('newsletter') or {}).get('welcome_email') is True)
        return run(a.state, a.dry_run or not on)
    if a.cmd == 'check':
        errs = check()
        print('\n'.join(f'FAIL  {e}' for e in errs) or 'OK  the welcome email passes')
        return 1 if errs else 0
    if not a.out:
        ap.error('preview needs an output path')
    print(preview(a.out))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

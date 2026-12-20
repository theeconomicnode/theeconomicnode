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
  python3 tools/distribute/welcome.py probe --state <dir> --to <address>   send once to one subscribed address (a test)

How it is sent (December 17, 2026): Buttondown's own welcome email is on, but its text can only be changed on the paid
Standard plan. So we send ours through the free API: the email is created once as an "imported" email (final, so
Buttondown lets it be sent to one subscriber, and an import never mails the list), then sent to each new subscriber
with POST /v1/subscribers/{id}/emails/{email_id}. On its first run the sender records every existing subscriber as
already welcomed, so nobody who subscribed before it was switched on gets it. Only subscribers who confirmed (type
"regular") within the last WINDOW_DAYS days are considered.
State on the distribution-log branch: <state>/welcome/email.json (the Buttondown email id and a hash of the text it
was made from; a changed text makes a new one) and <state>/welcome/sent.json (subscriber id -> date and how).
Switch: site.json newsletter.welcome_email = true (a file, since agents cannot set GitHub variables; founder yes,
December 17, 2026; DISTRIBUTION_ENABLED and BUTTONDOWN_API_KEY are needed too); otherwise a dry run.
Explorer link (founder, December 17, 2026): once the research explorer is live (tools/explorer.py live(), the same gate
as the page, 20 published studies), load() adds EXPLORE_LINE under the reading-paths button. The text changes, so a new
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
PROPOSED = os.path.join(q.ROOT, 'distribution', 'welcome-email-proposed.md')   # wording waiting for the founder's preview; not sent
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
        button = f'[**Explore the reading paths**]({START})'
        body = body.replace(button, f'{button}\n\n{EXPLORE_LINE}', 1)
    return first[len('Subject: '):].strip(), body


def check(subject=None, body=None, path=EMAIL):
    if subject is None:
        subject, body = load(path)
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


def preview(out, path=EMAIL):
    subject, body = load(path)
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


def _h():
    return {'Authorization': f'Token {os.environ["BUTTONDOWN_API_KEY"].strip()}', 'X-API-Version': '2026-04-01'}


def _req(method, url, **kw):
    import requests
    r = requests.request(method, url, headers=_h(), timeout=30, **kw)
    if r.status_code >= 400:
        raise RuntimeError(f'HTTP {r.status_code} from {method} {url.split("?")[0]}: {r.text[:400]}')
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


def run(state, dry, today=None, list_subs=None, send=None, make=None):
    """Welcome every confirmed subscriber not yet recorded. The first run only records who is already there."""
    today = today or dt.datetime.now(dt.timezone.utc).date()
    list_subs, send = list_subs or subscribers, send or send_to
    path = os.path.join(state, 'welcome', 'sent.json')
    first = not os.path.isfile(path)
    sent = {} if first else json.load(open(path))
    since = dt.date(2000, 1, 1) if first else today - dt.timedelta(days=WINDOW_DAYS)
    new = [s for s in list_subs(since) if s['id'] not in sent]
    if first:
        for s in new:
            sent[s['id']] = {'date': today.isoformat(), 'how': 'baseline: subscribed before the welcome email'}
        print(f'First run: recorded {len(new)} existing subscriber(s) as already welcomed; nobody was emailed.')
    elif not new:
        print('No new subscribers to welcome.')
        return 0
    elif dry:
        print(f'Dry run: would welcome {len(new)} new subscriber(s).')
        return 0
    else:
        email_id, _ = ensure_email(state, make)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        for s in new:
            send(s['id'], email_id)
            sent[s['id']] = {'date': today.isoformat(), 'how': 'welcome email', 'email': email_id}
            # Saved after every send, so a failure partway never mails the same person twice.
            json.dump(sent, open(path, 'w'), indent=2, sort_keys=True)
        print(f'Welcomed {len(new)} new subscriber(s).')
    if dry and first:
        print('(dry run: the baseline is not saved)')
        return 0
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(sent, open(path, 'w'), indent=2, sort_keys=True)
    return 0


def probe(state, to):
    """Send the welcome email once to one subscribed address, to test the route end to end."""
    matches = [s for s in subscribers(dt.date(2000, 1, 1)) if s.get('email_address', '').lower() == to.lower()]
    if not matches:
        print(f'{to} is not a confirmed subscriber: nothing sent.')
        return 1
    email_id, created = ensure_email(state)
    print(f'Welcome email id {email_id} ({"created now" if created else "already existed"}).')
    send_to(matches[0]['id'], email_id)
    print(f'Sent the welcome email to {to} only.')
    return 0


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['check', 'preview', 'send', 'probe'])
    ap.add_argument('out', nargs='?')
    ap.add_argument('--state')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--to')
    ap.add_argument('--proposed', action='store_true', help='check or preview the proposed wording (distribution/welcome-email-proposed.md), never send it')
    a = ap.parse_args(argv)
    path = PROPOSED if a.proposed else EMAIL
    if a.proposed and a.cmd in ('send', 'probe'):
        ap.error('the proposed wording is never sent; the founder approves it first, then it replaces welcome-email.md')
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
            if not a.to:
                ap.error('probe needs --to')
            return probe(a.state, a.to)
        site = json.load(open(os.path.join(q.ROOT, 'site.json'), encoding='utf-8'))
        on = (os.environ.get('DISTRIBUTION_ENABLED', '').strip().lower() == 'true'
              and (site.get('newsletter') or {}).get('welcome_email') is True)
        return run(a.state, a.dry_run or not on)
    if a.cmd == 'check':
        errs = check(path=path)
        print('\n'.join(f'FAIL  {e}' for e in errs) or 'OK  the welcome email passes')
        return 1 if errs else 0
    if not a.out:
        ap.error('preview needs an output path')
    print(preview(a.out, path))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

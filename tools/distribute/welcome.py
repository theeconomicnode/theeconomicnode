#!/usr/bin/env python3
"""
welcome.py: the welcome emails for new newsletter subscribers (founder decision, December 17, 2026).

Four short emails over a subscriber's first two weeks, each pointing to one reading path (/reading-paths/). The sequence
lives in distribution/welcome.toml (day, path, featured study, subject, hand-written opening). Everything else in an
email comes from published files: the path's question and intro from reading-paths.json, and the featured study's
finding, why it matters and what it doesn't show word for word from its study.json. The other published studies in the
path are listed by title with the path's own "why it is in this path" line. A study published later joins its path's
email by itself; a study that is only booked is left out.

  python3 tools/distribute/welcome.py check                  wording and data checks (exit 1 on a failure)
  python3 tools/distribute/welcome.py show                   print every email as it would be sent today
  python3 tools/distribute/welcome.py preview <out.html>     one HTML page with all emails, for the founder's review

Checks: the hand-written text never implies a chain between studies (reading_paths.CHAIN, the rule every path follows),
every email passes the digest's plain-language check (plain_words.py, sentence length) and the playbook's wording rules,
and every path and featured study exists and is published.

Sending is not built yet: it waits for the founder to approve the copy and choose how the emails are sent (Buttondown's
paid Automations add-on, or our own scheduler on the free plan).
"""
import argparse, datetime as dt, html, json, os, re, sys, tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..'))
import postqueue as q  # noqa: E402
import reading_paths as rp  # noqa: E402
from digest import plain_errors, check_text  # noqa: E402

ROOT = q.ROOT
SITE = q.SITE
SEQUENCE = os.path.join(ROOT, 'distribution', 'welcome.toml')
FOOTER = ('Text and charts CC BY 4.0. Research, not financial advice. '
          f'You get this because you subscribed at {SITE}/subscribe/.')


def load(path=SEQUENCE):
    return tomllib.load(open(path, 'rb')).get('email', [])


def _context(root=ROOT):
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    rel = os.path.join(root, 'distribution', 'releases.toml')
    booked = tomllib.load(open(rel, 'rb')).get('release', []) if os.path.isfile(rel) else []
    return {p['id']: (p, st) for p, st in rp.visible(root, reg, booked)}


def compose(em, paths, root=ROOT):
    """(subject, Markdown body) for one email of the sequence, from published files only."""
    p, st = paths[em['path']]
    pub = [x for x in st if x['kind'] == 'study']
    feat = next(x for x in pub if x['slug'] == em['feature'])
    sj = rp._study(root, feat['slug']) or {}
    url = f'{SITE}/reading-paths/#{p["id"]}'
    L = [em['opening'].strip(), '', f'## {p["question"]}', '', p['intro'], '',
         f'**One finding.** {feat["finding"]}', '']
    if sj.get('why_it_matters'):
        # The first sentence only, word for word: a short email, and later sentences can lean on terms the page defines.
        L += [f'**Why it matters.** {re.split(r"(?<=[.!?])\s+(?=[A-Z])", sj["why_it_matters"].strip())[0]}', '']
    if feat['limit']:
        L += [f"**What it doesn't show.** {feat['limit']}", '']
    L += [f'From the study [{feat["title"]}]({SITE}/research/{feat["slug"]}/).', '']
    others = [x for x in pub if x['slug'] != feat['slug']]
    if others:
        L += ['**Also on this question:**', '']
        L += [f'- [{x["title"]}]({SITE}/research/{x["slug"]}/). {x["why"]}' for x in others]
        L += ['']
    L += [f'[Read the whole reading path]({url})', '']
    if others:
        L += ['The studies are listed in a reading order we chose. Each one stands on its own.', '']
    if em.get('closing'):
        L += [em['closing'].strip(), '']
    L += ['---', '', FOOTER]
    return em['subject'], '\n'.join(L) + '\n'


def reader_text(body):
    """What the plain-language check reads: without titles, links and the fixed footer."""
    t = body.split('\n---\n')[0]
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', ' ', t)
    t = '\n'.join(l for l in t.splitlines() if not l.startswith(('## ', '- ')))
    return q.URL_RE.sub(' ', t)


def check(root=ROOT, seq=None):
    seq = load() if seq is None else seq
    E, paths = [], _context(root)
    days = [em.get('day') for em in seq]
    if days != sorted(days) or len(set(days)) != len(days):
        E.append('days must be different and in order')
    for i, em in enumerate(seq, 1):
        tag = f'email {i} (day {em.get("day")})'
        for k in ('day', 'path', 'feature', 'subject', 'opening'):
            if k not in em:
                E.append(f'{tag}: missing "{k}"')
        if em.get('path') not in paths:
            E.append(f'{tag}: path "{em.get("path")}" is not a reading path with a published study')
            continue
        if em.get('feature') not in {x['slug'] for x in paths[em['path']][1] if x['kind'] == 'study'}:
            E.append(f'{tag}: "{em.get("feature")}" is not a published study in path "{em["path"]}"')
            continue
        own = ' '.join(str(em.get(k, '')) for k in ('subject', 'opening', 'closing'))
        E += [f'{tag}: chain wording "{m.group(0)}" (reading-path rule)' for m in rp.CHAIN.finditer(own)]
        if re.search(r'\bfounder\b', own, re.I):
            E.append(f'{tag}: public copy says "a human editor", never "the founder"')
        subject, body = compose(em, paths, root)
        E += [f'{tag}: {e}' for e in check_text(subject + body)]
        E += [f'{tag}: not plain: {e}' for e in plain_errors(reader_text(body))]
    return E


def _md_html(md):
    """The small Markdown subset compose() writes, as HTML (for the preview page only; Buttondown renders the real one)."""
    e, out, ul = html.escape, [], False
    for block in md.strip().split('\n\n'):
        lines = block.splitlines()
        if all(l.startswith('- ') for l in lines):
            out.append('<ul>' + ''.join(f'<li>{_inline(l[2:])}</li>' for l in lines) + '</ul>')
        elif block.startswith('## '):
            out.append(f'<h2>{e(block[3:])}</h2>')
        elif block.strip() == '---':
            out.append('<hr>')
        else:
            out.append(f'<p>{_inline(" ".join(lines))}</p>')
    return '\n'.join(out)


def _inline(t):
    t = html.escape(t)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', t)
    return re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', t)


def preview(out, root=ROOT):
    paths, seq = _context(root), load()
    today = dt.date.today()
    cards = []
    for i, em in enumerate(seq, 1):
        s, b = compose(em, paths, root)
        when = 'Sent right after they confirm' if em['day'] == 0 else f'Day {em["day"]} after they confirm'
        words = len(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', b.split('\n---\n')[0]).split())
        cards.append(f'<section class="mail"><p class="meta">Email {i} of {len(seq)} · {when} · about {words} words</p>'
                     f'<p class="from">From: The Economic Node</p><h1>{html.escape(s)}</h1>{_md_html(b)}</section>')
    page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Welcome emails preview</title>
<style>
:root{{color-scheme:light dark;--bg:#f4f2ee;--card:#fff;--ink:#1d1d1b;--mute:#6b6b66;--rule:#e3e0da;--acc:#c2560c}}
@media (prefers-color-scheme:dark){{:root{{--bg:#151514;--card:#1f1f1d;--ink:#ecebe7;--mute:#a3a29c;--rule:#34332f;--acc:#f0883e}}}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Georgia,"Source Serif 4",serif}}
header{{max-width:640px;margin:0 auto;padding:28px 18px 8px;font-family:Inter,system-ui,sans-serif}}
header h1{{font-size:22px;margin:0 0 6px}} header p{{color:var(--mute);margin:4px 0;font-size:15px}}
.mail{{max-width:640px;margin:22px auto;background:var(--card);border-top:4px solid var(--acc);padding:22px 26px 18px;border-radius:4px}}
.mail h1{{font-size:24px;line-height:1.3;margin:6px 0 16px}} .mail h2{{font-size:19px;margin:22px 0 6px}}
.meta,.from{{font:13px/1.4 Inter,system-ui,sans-serif;color:var(--mute);margin:0}} .meta{{color:var(--acc);font-weight:600}}
a{{color:var(--acc)}} hr{{border:0;border-top:1px solid var(--rule);margin:20px 0 10px}}
.mail p:last-child{{font-size:13px;color:var(--mute);font-family:Inter,system-ui,sans-serif}}
@media (max-width:520px){{.mail{{padding:18px 16px;margin:14px 8px}} body{{font-size:16px}}}}
</style></head><body><header><h1>Welcome emails for new subscribers</h1>
<p>Preview of {len(seq)} emails, built {today:%B} {today.day}, {today.year} from the live reading paths and study pages.
Findings are quoted word for word from each study page.</p>
<p>Buttondown adds its own unsubscribe link at the bottom of each email.</p></header>
{"".join(cards)}</body></html>'''
    open(out, 'w', encoding='utf-8').write(page)
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['check', 'show', 'preview'])
    ap.add_argument('out', nargs='?')
    a = ap.parse_args(argv)
    if a.cmd == 'check':
        errs = check()
        print('\n'.join(f'FAIL  {e}' for e in errs) or f'OK  {len(load())} welcome emails pass')
        return 1 if errs else 0
    if a.cmd == 'show':
        paths = _context()
        for em in load():
            s, b = compose(em, paths)
            print(f'=== Day {em["day"]}\nSubject: {s}\n\n{b}')
        return 0
    if not a.out:
        ap.error('preview needs an output path')
    print(preview(a.out))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

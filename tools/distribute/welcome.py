#!/usr/bin/env python3
"""
welcome.py: the one welcome email new newsletter subscribers get after they confirm (founder, December 17, 2026).

The founder chose a single short email that sends readers to Start here (/reading-paths/) instead of a sequence of
research summaries: "The website should be the place where readers explore the research; email should bring them
there." The text lives in distribution/welcome-email.md (first line "Subject: ...", then Markdown). Buttondown sends
it; the text is pasted into Buttondown's welcome email setting.

  python3 tools/distribute/welcome.py check                  wording checks (exit 1 on a failure)
  python3 tools/distribute/welcome.py preview <out.html>     an HTML preview for the founder

Checks: the main link goes to Start here (/reading-paths/); no link to the research explorer until it launches; the
playbook's wording rules (postqueue.FORBIDDEN, no addresses or ids; a phrase inside a plain denial such as "we won't
send price predictions" passes); never "founder" or a personal name; no chain wording
between studies (the reading-path rule).
"""
import argparse, html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..'))
import postqueue as q  # noqa: E402
import reading_paths as rp  # noqa: E402
from digest import check_text  # noqa: E402

EMAIL = os.path.join(q.ROOT, 'distribution', 'welcome-email.md')
START = f'{q.SITE}/reading-paths/'


def load(path=EMAIL):
    """(subject, Markdown body)."""
    text = open(path, encoding='utf-8').read()
    first, _, body = text.partition('\n')
    if not first.startswith('Subject: '):
        raise ValueError('distribution/welcome-email.md must start with "Subject: "')
    return first[len('Subject: '):].strip(), body.strip() + '\n'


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
    E += [f'links to the research explorer before it launches: {u}' for u in links if '/explore' in u or '/map/' in u]
    if re.search(r'\bfounder\b', subject + body, re.I):
        E.append('public copy never says "founder" (use "a human editor" if needed)')
    E += [f'chain wording "{m.group(0)}" (reading-path rule)' for m in rp.CHAIN.finditer(body)]
    return E


def _inline(t):
    t = html.escape(t)
    t = re.sub(r'\[\*\*([^\]]+)\*\*\]\(([^)]+)\)', r'<a class="btn" href="\2">\1</a>', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', t)
    return re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', t)


def preview(out):
    subject, body = load()
    paras = ''.join(f'<p>{_inline(" ".join(b.splitlines()))}</p>' for b in body.strip().split('\n\n'))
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
a{{color:var(--acc)}} a.btn{{display:inline-block;background:var(--acc);color:#fff;text-decoration:none;padding:10px 18px;border-radius:4px;font:600 16px Inter,system-ui,sans-serif}}
@media (max-width:520px){{.mail{{padding:18px 16px;margin:12px 8px 30px}} body{{font-size:16px}}}}
</style></head><body><header><b>Welcome email for new subscribers</b>
Sent once, right after someone confirms their subscription. Buttondown adds its unsubscribe link at the bottom.</header>
<section class="mail"><p class="meta">From: The Economic Node</p><h1>{html.escape(subject)}</h1>{paras}</section></body></html>'''
    open(out, 'w', encoding='utf-8').write(page)
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['check', 'preview'])
    ap.add_argument('out', nargs='?')
    a = ap.parse_args(argv)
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

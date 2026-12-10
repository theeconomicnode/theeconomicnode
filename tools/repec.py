#!/usr/bin/env python3
"""
repec.py: our RePEc archive (IDEAS, EconPapers), built with the site. Standard library only.

RePEc is the index economists actually search (CHANNELS.md, row 3). It works by harvesting plain-text ReDIF templates
from a folder on our own site, so nothing is uploaded anywhere and every new publication is indexed on its own:

  /RePEc/<code>/<code>arch.redif         the archive (who we are, who maintains it)
  /RePEc/<code>/<code>seri.redif         one series: our studies and research notes
  /RePEc/<code>/wpaper/<code>-<id>.redif one template per published study or research note (never methods notes,
                                         which are not findings)
  index.html in each folder              a plain file listing, because GitHub Pages has no directory browsing and
                                         RePEc's harvester needs one (ideas.repec.org/t/httpserver.html)

<code> is the three-letter archive code RePEc assigns on registration (site.json repec.archive_code). Until it is
set, nothing is built. The registration email is drafted in RUNBOOK.md, "RePEc". Templates carry only published
register fields (title, summary, date, version, DOI, keywords); the author is the institution, never a person.

  python3 tools/repec.py --code xxx --out /tmp/repec   preview the files without building the site
"""
import argparse, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KINDS = ('study', 'research-note')
SERIES = 'wpaper'  # RePEc's conventional six-character name for a working paper series


def one_line(text):
    """ReDIF reads 'Word:' at the start of a line as a new field, so field values are kept on one line."""
    return re.sub(r'\s+', ' ', str(text or '')).strip()


def paper(code, base, s, sj):
    num = str(s['id'])
    kind = 'Research note' if s.get('kind') == 'research-note' else 'Study'
    abstract = one_line(sj.get('short_answer') or s.get('summary'))
    if sj.get('does_not_show'):
        abstract += ' What this does not show: ' + one_line(sj['does_not_show'])
    note = f'{kind}, version {s.get("version") or "1.0"}.' + (f' DOI: {s["doi"]}.' if s.get('doi') else '') \
        + ' Data (CC0), code (MIT) and the timestamped protocol are linked from the study page.'
    L = ['Template-Type: ReDIF-Paper 1.0',
         'Author-Name: The Economic Node',
         f'Title: {one_line(s["title"])}',
         f'Abstract: {abstract}',
         f'Creation-Date: {s["date"]}',
         f'File-URL: {base}/research/{s["slug"]}/',
         'File-Format: text/html',
         f'File-Function: Full text, {kind.lower()} version {s.get("version") or "1.0"}',
         f'Number: {num}',
         f'Note: {note}']
    if sj.get('keywords'):
        L.append('Keywords: ' + ', '.join(one_line(k) for k in sj['keywords']))
    L.append(f'Handle: RePEc:{code}:{SERIES}:{num}')
    return '\n'.join(L) + '\n'


def listing(title, names):
    items = ''.join(f'<li><a href="{html.escape(n)}">{html.escape(n)}</a></li>' for n in names)
    return (f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
            f'<title>{html.escape(title)}</title></head><body><h1>{html.escape(title)}</h1><ul>{items}</ul></body></html>\n')


def build(out_root, S, REG, code=None, root=ROOT):
    """Writes the archive under <out_root>/RePEc/<code>/. Returns the list of files written ([] when no code is set)."""
    code = (code or (S.get('repec') or {}).get('archive_code') or '').strip().lower()
    if not code:
        return []
    if not re.fullmatch(r'[a-z]{3}', code):
        raise ValueError(f'RePEc archive code must be three lowercase letters, not {code!r}')
    base, email = S['base_url'], S['contact_email']
    top = os.path.join(out_root, 'RePEc'); arch = os.path.join(top, code); ser = os.path.join(arch, SERIES)
    os.makedirs(ser, exist_ok=True)
    written = []

    def w(path, text):
        open(path, 'w', encoding='utf-8').write(text); written.append(path)

    w(os.path.join(arch, f'{code}arch.redif'), '\n'.join([
        'Template-Type: ReDIF-Archive 1.0',
        f'Handle: RePEc:{code}',
        f'Name: {S["name"]}',
        'Maintainer-Name: The Economic Node research team',
        f'Maintainer-Email: {email}',
        f'Description: {one_line(S["tagline"]).rstrip(".")}. Studies and research notes tested against timestamped '
        'protocols, published with open data and code.',
        f'URL: {base}/RePEc/{code}/',
        f'Homepage: {base}/']) + '\n')
    w(os.path.join(arch, f'{code}seri.redif'), '\n'.join([
        'Template-Type: ReDIF-Series 1.0',
        f'Name: {S["name"]} Studies and Research Notes',
        f'Provider-Name: {S["name"]}',
        f'Provider-Homepage: {base}/',
        'Maintainer-Name: The Economic Node research team',
        f'Maintainer-Email: {email}',
        'Description: Empirical studies and research notes on Bitcoin as an economic system, each tested against a '
        f'frozen, timestamped protocol. Full register: {base}/research/',
        'Type: ReDIF-Paper',
        f'Handle: RePEc:{code}:{SERIES}']) + '\n')
    names = []
    for s in REG['studies']:
        if not s.get('published') or (s.get('kind') or 'study') not in KINDS:
            continue
        f = os.path.join(root, 'studies', s['slug'], 'study.json')
        sj = json.load(open(f, encoding='utf-8')) if os.path.isfile(f) else {}
        name = f'{code}-{s["id"]}.redif'
        w(os.path.join(ser, name), paper(code, base, s, sj)); names.append(name)
    w(os.path.join(ser, 'index.html'), listing(f'RePEc:{code}:{SERIES}', sorted(names)))
    w(os.path.join(arch, 'index.html'), listing(f'RePEc:{code}', [f'{code}arch.redif', f'{code}seri.redif', f'{SERIES}/']))
    w(os.path.join(top, 'index.html'), listing('RePEc', [f'{code}/']))
    return written


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--code', required=True, help='three-letter archive code (preview)')
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    S = json.load(open(os.path.join(ROOT, 'site.json'))); REG = json.load(open(os.path.join(ROOT, 'studies.json')))
    for f in build(a.out, S, REG, code=a.code):
        print(os.path.relpath(f, a.out))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

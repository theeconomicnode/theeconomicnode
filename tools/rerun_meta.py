#!/usr/bin/env python3
"""
rerun_meta.py: the two files a stranger needs to rerun a study package without asking us anything. Generated from the
study's own study.json and its outputs/ folder, so they never disagree with the package:

  studies/<slug>/README.md       what the package holds and the one command that rebuilds every published table and chart
  studies/<slug>/codecheck.yml   the list of files that command must recreate (CODECHECK configuration, version 1.0:
                                 https://codecheck.org.uk/spec/config/1.0/), so an outside reproducibility check can start
                                 from the package as it is

  python3 tools/rerun_meta.py studies/<slug>           write both files
  python3 tools/rerun_meta.py --check studies/<slug>   fail if either is missing or out of date (release check runs this)
  python3 tools/rerun_meta.py --if-applies studies/<slug>   write both only for a package revised on or after
                                                       RERUN_FILES_FROM (the signing workflow runs this before it signs,
                                                       so no one has to remember the step)

Applies to every new study and to the next version of each live study: packages last revised before RERUN_FILES_FROM are
signed without these files and are not changed for this alone (adding a file means a new version and a new signature).
The files claim nothing new: the README repeats what CI already enforces (tools/rebuild_check.py runs code/rebuild.py
in a clean folder and compares with outputs/ byte for byte) and says plainly what a rerun does and does not check.
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zenodo_meta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, 'site.json')))
RERUN_FILES_FROM = '2026-12-30'
SPEC = 'https://codecheck.org.uk/spec/config/1.0/'


def applies(sj):
    """True for a package first published or last revised on or after RERUN_FILES_FROM."""
    return zenodo_meta.revision_date(sj) >= RERUN_FILES_FROM


def _y(s):
    return json.dumps(str(s), ensure_ascii=False)


def produced(d):
    """Every file under outputs/, relative to the study folder, sorted: exactly what rebuild_check compares."""
    out, base = [], os.path.join(d, 'outputs')
    for b, _, fs in os.walk(base):
        out += [os.path.relpath(os.path.join(b, f), d).replace(os.sep, '/') for f in fs]
    return sorted(out)


def _comments(sj):
    c = {}
    for ch in sj.get('charts') or []:
        if ch.get('file') and ch.get('caption'): c['outputs/' + ch['file']] = 'Chart: ' + ch['caption']
    return c


def codecheck(sj, d):
    notes = _comments(sj)
    lines = ['---', f'version: {SPEC}', 'manifest:']
    for f in produced(d):
        lines.append(f'  - file: {_y(f)}')
        kind = notes.get(f) or ('Published table' if f.endswith(('.csv', '.json')) else 'Published chart' if f.endswith('.svg') else '')
        if kind: lines.append(f'    comment: {_y(kind)}')
    lines += ['paper:', f'  title: {_y(sj["title"])}', '  authors:', f'    - name: {_y(S["name"])}']
    # The study page, not the DOI: the DOI is written into study.json after the signed package is deposited, and these
    # files must not go stale (and need a new signature) when it arrives. The page shows the DOI of every version.
    lines.append(f'  reference: {_y(S["base_url"].rstrip("/") + "/research/" + sj["slug"] + "/")}')
    return '\n'.join(lines) + '\n'


def readme(sj, d):
    url = S['base_url'].rstrip('/') + '/research/' + sj['slug'] + '/'
    files = produced(d)
    pins = os.path.exists(os.path.join(d, 'code', 'requirements.txt'))
    L = [f'# {sj["title"]} (v{sj["version"]})', '',
         f'A study by {S["name"]}. The page for readers, with the DOI of every version: {url}']
    L += ['', '## Rerun the published tables and charts', '',
          'From this folder:', '', '    mkdir -p /tmp/rerun && TZ=UTC SOURCE_DATE_EPOCH=0 python3 -I -B code/rebuild.py /tmp/rerun', '',
          f'This reads the files in `data/` and writes {len(files)} file{"" if len(files) == 1 else "s"} into `/tmp/rerun`, a folder outside the package '
          '(a file added inside the package would no longer match its signed list of files). '
          'Each one should be identical, byte for byte, to the file of the same name in `outputs/`:', '']
    L += [f'- `{f}`' for f in files]
    L += ['',
          ('It needs Python 3 and the packages pinned in `code/requirements.txt`.' if pins else
           'It needs Python 3 and nothing else: no packages to install and no internet connection.'),
          'This is how our own checks run it on every change to the site (`tools/rebuild_check.py` in the public repository).',
          'To compare the two folders: `diff -r outputs /tmp/rerun`. No output means every file matches.', '',
          '## What a rerun checks, and what it does not', '',
          'It checks that the published tables and charts follow from the data files in this package.',
          sj.get('rerun_first_step') or 'It does not repeat the first step, which read Bitcoin\'s full record on our own node to produce those data files. '
          'The code for that step is published with the study and the plan it followed is in `protocol/`; repeating it needs a Bitcoin full node.',
          'It does not check whether the method is the right one. The reviews in `reviews/` and our answers to them cover that.', '',
          '## What is in this folder', '',
          '- `study.json`: the study\'s details in one file (question, finding, limits, sources, versions).',
          '- `data/`: the data behind every published number, with column notes in `data/README.md`.',
          '- `code/`: the code. `rebuild.py` is the one to run.',
          '- `outputs/`: the published tables and charts.',
          '- `protocol/`: ' + (sj.get('rerun_plan_note') or 'the plan, fixed before the results were seen.'),
          '- `reviews/`: the reviews and our answers.',
          '- `codecheck.yml`: the list of files a rerun must recreate, for an outside reproducibility check.',
          '- `SHA256SUMS` and `SHA256SUMS.sig`: fingerprints of every file, and our signature on them.',
          '- `LICENSE.md`: text and charts CC BY 4.0, code MIT, data CC0 1.0.', '',
          f'Found a mismatch or an error? Tell us: {S["base_url"].rstrip("/")}/contact/', '']
    return '\n'.join(L)


def outputs(d):
    with open(os.path.join(d, 'study.json'), encoding='utf-8') as f:
        sj = json.load(f)
    return {'README.md': readme(sj, d), 'codecheck.yml': codecheck(sj, d)}


def check(d):
    """Returns a list of problems (empty when both files exist and match the package)."""
    bad = []
    try:
        want = outputs(d)
    except (KeyError, ValueError, OSError) as e:
        return [f'cannot build the rerun files from study.json: {e!r}']
    for name, text in want.items():
        p = os.path.join(d, name)
        if not os.path.exists(p): bad.append(f'{name} missing (run python3 tools/rerun_meta.py {d})')
        elif open(p, encoding='utf-8').read() != text: bad.append(f'{name} out of date (run python3 tools/rerun_meta.py {d})')
    return bad


def main(argv):
    if not argv or argv in (['--check'], ['--if-applies']): sys.exit(__doc__)
    if argv[0] == '--check':
        bad = check(argv[1].rstrip('/'))
        for b in bad: print('FAIL  ' + b)
        print('RERUN FILES ' + ('OK' if not bad else 'FAILED'))
        return 1 if bad else 0
    if argv[0] == '--if-applies':
        d = argv[1].rstrip('/')
        with open(os.path.join(d, 'study.json'), encoding='utf-8') as f:
            if not applies(json.load(f)):
                print(f'{d}: last revised before {RERUN_FILES_FROM}, left as signed')
                return 0
    else:
        d = argv[0].rstrip('/')
    for name, text in outputs(d).items():
        with open(os.path.join(d, name), 'w', encoding='utf-8') as f:
            f.write(text)
        print(f'wrote {os.path.join(d, name)}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

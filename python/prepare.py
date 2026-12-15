#!/usr/bin/env python3
"""
prepare.py: writes the release copy of the theeconomicnode package into <out>, ready for `python -m build`.

  python3 python/prepare.py <out>

Two things are filled in from studies.json, so a release needs no hand step (founder, December 15, 2026):
  version   <major>.<minor> of the committed __version__, then the number of published studies with data
            (each newly published study releases 0.1.N; change major or minor by hand only when the code changes)
  README    the list of published studies, each with its page and data, in place of <!-- studies -->,
            so the PyPI page links to every study
"""
import json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
def _read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def _write(p, text):
    with open(p, 'w', encoding='utf-8') as f:
        f.write(text)


SITE = json.loads(_read(os.path.join(ROOT, 'site.json')))['base_url']


def published(root=ROOT):
    reg = json.loads(_read(os.path.join(root, 'studies.json')))
    out = []
    for s in reg['studies']:
        d = os.path.join(root, 'studies', s['slug'], 'data')
        if s.get('published') and os.path.isdir(d) and any(f.endswith('.csv') for f in os.listdir(d)):
            out.append(s)
    return out


def studies_md(items):
    if not items:
        return ''
    lines = ['## Studies with data', '']
    for s in items:
        lines.append(f'- [{s["title"]}]({SITE}/research/{s["slug"]}/): `ten.load("{s["slug"]}")`')
    return '\n'.join(lines) + '\n'


def version(committed, n):
    major, minor = committed.split('.')[:2]
    return f'{major}.{minor}.{n}'


def prepare(out, root=ROOT):
    src = os.path.join(root, 'python')
    if os.path.exists(out):
        shutil.rmtree(out)
    shutil.copytree(src, out, ignore=shutil.ignore_patterns('__pycache__', '*.egg-info', 'build', 'dist', 'prepare.py'))
    shutil.copy(os.path.join(root, 'LICENSE'), os.path.join(out, 'LICENSE'))  # MIT, the code licence
    items = published(root)
    init = os.path.join(out, 'src', 'theeconomicnode', '__init__.py')
    text = _read(init)
    committed = re.search(r"__version__ = '([^']+)'", text).group(1)
    v = version(committed, len(items))
    _write(init, text.replace(f"__version__ = '{committed}'", f"__version__ = '{v}'"))
    readme = os.path.join(out, 'README.md')
    _write(readme, _read(readme).replace('<!-- studies -->', studies_md(items)))
    return v


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print(prepare(sys.argv[1]))

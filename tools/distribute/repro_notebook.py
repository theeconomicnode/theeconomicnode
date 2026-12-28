#!/usr/bin/env python3
"""
repro_notebook.py: one "reproduce this study" notebook per published study with data. Standard library only.

  python3 tools/distribute/repro_notebook.py write           write notebooks/<slug>.ipynb for every published study
  python3 tools/distribute/repro_notebook.py check           fail if a committed notebook is missing or out of date
  python3 tools/distribute/repro_notebook.py kaggle <slug> <dir>   write the Kaggle kernel folder (notebook + metadata)

Founder decisions, December 10, 2026: a notebook per dataset on Kaggle (pushed by datasets.py with the existing
Kaggle key), and an "Open in Colab" link as a pilot on study #1 (Colab opens the committed notebook straight from the
public repository; no Binder, no containers).

The notebook adds no analysis of its own. It loads the published CSV from our data API, shows what every column
means (from the study's datapackage.json), then fetches the study's own frozen code and data from the public
repository and runs code/rebuild.py, which recreates the published tables and charts. Every sentence in it comes from
study.json; the "what this does not show" line is carried at the top.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SITE = 'https://theeconomicnode.com'
REPO = 'theeconomicnode/theeconomicnode'
COLAB_PILOT = {'does-anyone-price-in-bitcoin'}   # founder decision, December 10, 2026: Colab link as a pilot on #1


def repo_data_file(root, slug):
    """A published table to open in the notebook when the study has no plain CSV on the data API (the confirmation-run
    studies keep gzipped CSVs, or a CSV in a subfolder; a study with JSON only still has no notebook): the first gzipped CSV or CSV in data/, else the first CSV in outputs/. None if none."""
    d = os.path.join(root, 'studies', slug)
    for folder in ('data', 'outputs'):
        found = []
        for dp, _, files in os.walk(os.path.join(d, folder)):
            found += [os.path.relpath(os.path.join(dp, f), d) for f in files if f.endswith(('.csv', '.csv.gz'))]
        if found:
            return sorted(found, key=lambda f: (f.count('/'), f))[0]
    return None


def published(root=ROOT):
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    out = []
    for s in reg['studies']:
        d = os.path.join(root, 'studies', s['slug'])
        if s.get('published') and os.path.isfile(os.path.join(d, 'code', 'rebuild.py')) and os.path.isdir(os.path.join(d, 'data')) \
                and (any(f.endswith('.csv') for f in os.listdir(os.path.join(d, 'data'))) or repo_data_file(root, s['slug'])):
            out.append(s)
    return out


def _md(*lines):
    return {'cell_type': 'markdown', 'metadata': {}, 'source': '\n'.join(lines)}


def _code(*lines):
    return {'cell_type': 'code', 'metadata': {}, 'execution_count': None, 'outputs': [], 'source': '\n'.join(lines)}


def colab_url(slug):
    return f'https://colab.research.google.com/github/{REPO}/blob/main/notebooks/{slug}.ipynb'


def build(root, entry):
    slug = entry['slug']
    sj = json.load(open(os.path.join(root, 'studies', slug, 'study.json'), encoding='utf-8'))
    url = f'{SITE}/research/{slug}/'
    major = 'v' + (str(sj.get('version') or entry.get('version') or '1').split('.')[0] or '1')
    csvs = sorted(f for f in os.listdir(os.path.join(root, 'studies', slug, 'data')) if f.endswith('.csv'))
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import reuse   # tools/reuse.py
    csvs = reuse.plain_first(root, slug, csvs)   # the first cell reads csvs[0] with plain pandas: a file with no '#' note lines
    raw = f'https://raw.githubusercontent.com/{REPO}/main/studies/{slug}/'
    fallback = None if csvs else repo_data_file(root, slug)   # no plain CSV on the data API: read the repository copy instead
    api = f'{SITE}/data/{slug}/{major}'
    head = [f'# Reproduce: {entry["title"]}', '',
            f'The data and frozen code behind the study [{entry["title"]}]({url}) by The Economic Node (version {sj.get("version")}). '
            'This notebook adds no analysis of its own: it loads the published data and reruns the study\'s own code, '
            'which recreates the published tables and charts.']
    if slug in COLAB_PILOT:
        head += ['', f'[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)]({colab_url(slug)})']
    if sj.get('finding_sentence') or sj.get('short_answer'):
        head += ['', f'**The finding:** {sj.get("finding_sentence") or sj.get("short_answer")}']
    if sj.get('does_not_show'):
        head += ['', f'**What this does not show:** {sj["does_not_show"]}']
    head += ['', 'Data CC0 1.0, code MIT, text CC BY 4.0. The study page has the methods and every limitation.']
    cells = [_md(*head),
             *([_md('## 1. Load the published data', '', f'From our static data API ({api}/), the same file as on the study page.'),
                _code('import pandas as pd', f'df = pd.read_csv("{api}/{csvs[0]}")', 'print(df.shape)', 'df.head()'),
                _md('## 2. What each column means', '', 'From the study\'s machine-readable data description (datapackage.json).'),
                _code('import json, urllib.request',
                      f'pkg = json.load(urllib.request.urlopen("{api}/datapackage.json"))',
                      'for res in pkg["resources"]:',
                      '    print(res["name"])',
                      '    for f in res["schema"]["fields"]:',
                      '        print(f"  {f[\'name\']} ({f[\'type\']}): {f.get(\'description\', \'\')}")')] if csvs else
               [_md('## 1. Load the published data', '', 'This study\'s tables are published in its repository folder (the same files as in the study '
                    f'download), not on the data API. Lines starting with `#` are notes, so the reader skips them.'),
                _code('import pandas as pd', f'df = pd.read_csv("{raw}{fallback}", comment="#")', 'print(df.shape)', 'df.head()'),
                *([_md('## 2. What each column means', '', 'The data folder\'s README describes every file and column.'),
                   _code('import urllib.request', f'print(urllib.request.urlopen("{raw}data/README.md").read().decode())')]
                  if os.path.isfile(os.path.join(root, 'studies', slug, 'data', 'README.md')) else [])]),
             _md('## 3. Rerun the study\'s own code', '',
                 'Fetches the study folder (data, frozen test script and rebuild script) from the public repository and runs '
                 '`code/rebuild.py`, which writes the published tables and charts. The results should match the study page.'),
             _code(f'!git clone --quiet --depth 1 --filter=blob:none --sparse https://github.com/{REPO}.git ten',
                   f'!cd ten && git sparse-checkout set studies/{slug}',
                   f'!python3 ten/studies/{slug}/code/rebuild.py rebuilt',
                   '!ls rebuilt')]
    key = sj.get('key_chart') or {}
    if key.get('file'):
        stem, ext = os.path.splitext(key['file'])
        show = [f'from IPython.display import SVG, display' if ext == '.svg' else 'from IPython.display import Image, display',
                f'display(SVG("rebuilt/{key["file"]}"))' if ext == '.svg' else f'display(Image("rebuilt/{key["file"]}"))']
        if os.path.isfile(os.path.join(root, 'studies', slug, 'outputs', stem + '.csv')):
            show += [f'pd.read_csv("rebuilt/{stem}.csv")']
        cells += [_md('## 4. The key chart, rebuilt', '', key.get('caption') or ''), _code(*show)]
    cells += [_md('## Cite', '', f'Citation files: [BibTeX]({url}cite.bib), [RIS]({url}cite.ris). Study page: {url}')]
    return {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                                         'language_info': {'name': 'python'}}, 'nbformat': 4, 'nbformat_minor': 5}


def text(nb):
    return json.dumps(nb, indent=1, ensure_ascii=False) + '\n'


def slugify(t):
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', t.lower())).strip('-')


def kaggle_folder(root, entry, out, user, dataset_slug):
    """The Kaggle kernel folder for one study. Returns the kernel's URL."""
    title = f'Reproduce: {entry["title"]}'[:50].rstrip()
    kid = f'{user}/{slugify(title)}'
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'notebook.ipynb'), 'w', encoding='utf-8').write(text(build(root, entry)))
    json.dump({'id': kid, 'title': title, 'code_file': 'notebook.ipynb', 'language': 'python', 'kernel_type': 'notebook',
               'is_private': False, 'enable_gpu': False, 'enable_internet': True,
               'dataset_sources': [f'{user}/{dataset_slug}'], 'competition_sources': [], 'kernel_sources': []},
              open(os.path.join(out, 'kernel-metadata.json'), 'w'), indent=1)
    return f'https://www.kaggle.com/code/{kid}'


def main(argv):
    if not argv or argv[0] not in ('write', 'check', 'kaggle'):
        sys.exit(__doc__)
    if argv[0] == 'kaggle':
        entry = next(s for s in published() if s['slug'] == argv[1])
        sys.path.insert(0, HERE)
        from datasets import mirror_slug
        print(kaggle_folder(ROOT, entry, argv[2], os.environ.get('KAGGLE_USERNAME', 'theeconomicnode'), mirror_slug(entry['slug'])))
        return 0
    bad = []
    for s in published():
        p = os.path.join(ROOT, 'notebooks', f'{s["slug"]}.ipynb')
        want = text(build(ROOT, s))
        if argv[0] == 'write':
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, 'w', encoding='utf-8').write(want)
            print(f'wrote {os.path.relpath(p, ROOT)}')
        elif not os.path.isfile(p) or open(p, encoding='utf-8').read() != want:
            bad.append(f'{os.path.relpath(p, ROOT)} missing or out of date: run python3 tools/distribute/repro_notebook.py write')
    for b in bad:
        print('FAIL ' + b)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

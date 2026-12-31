#!/usr/bin/env python3
"""
datasets.py: mirrors each published study's CC0 datasets to Kaggle and Hugging Face, with documentation and a link back.

  python3 tools/distribute/datasets.py --state <dir> [--dry-run]     upload new or changed datasets
  python3 tools/distribute/datasets.py --preview <slug> <out-dir>      write the upload folder for one study, upload nothing

Founder decision, December 10, 2026: the datasets also go where data people already work, starting after study #1.
Only genuinely useful, documented data: a study's aggregate CSV files in studies/<slug>/data/ (CC0 1.0), documented by
its data/README.md. Each mirror carries a dataset card built from study.json (question, short answer, what this does
not show, columns, citation) that names the study page as the canonical, authoritative version. Nothing else is
mirrored: no code, no drafts, no latest-data refreshes.

Runs only when all of these hold:
  DATASETS_ENABLED is "true" (repository variable; off until the founder's one-time setup, SETUP.md section 15)
  the platform's key is set: HF_TOKEN (+ variable HF_NAMESPACE) for Hugging Face, KAGGLE_API_TOKEN (+ variable
  KAGGLE_USERNAME) for Kaggle; a platform without its key is skipped
  the study is published in studies.json and arrived on main (the workflow runs on main only)
An upload happens once per change: state/datasets/<platform>.json keeps the sha256 of what was sent.
"""
import argparse, gzip, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SITE = 'https://theeconomicnode.com'
NAME = 'The Economic Node'
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import reuse as REUSE  # noqa: E402
PROMISE = json.load(open(os.path.join(ROOT, 'site.json'), encoding='utf-8')).get('promise', '')


def published(root=ROOT):
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    return [s for s in reg['studies'] if s.get('published') and s.get('slug')]


def study_files(root, slug):
    """The study's published tables, as paths inside its data/ folder (reuse.download_files decides which studies have any)."""
    return [f for f in REUSE.download_files(root, slug) if f.endswith(('.csv', '.csv.gz'))]


def mirror_name(f):
    """A mirror holds plain CSV files side by side: a packed table is unpacked and a subfolder dropped."""
    return re.sub(r'\.gz$', '', os.path.basename(f))


def open_table(path):
    return gzip.open(path, 'rb') if path.endswith('.gz') else open(path, 'rb')


def mirror_slug(slug):
    s = re.sub(r'[^a-z0-9-]+', '-', f'economic-node-{slug}'.lower()).strip('-')
    return s[:50].rstrip('-')


def csv_lines(root, slug):
    """One plain line per mirrored CSV: its name, size and column names (read from the file itself)."""
    out = []
    for f in study_files(root, slug):
        path = os.path.join(root, 'studies', slug, 'data', f)
        with io.TextIOWrapper(open_table(path), encoding='utf-8', errors='replace', newline='') as fh:
            head = next((line for line in fh if not line.startswith('#')), '').strip()      # '#' lines above the header are notes
            rows = sum(1 for _ in fh)
        out.append(f'- `{mirror_name(f)}`: {rows:,} rows. Columns: {head.replace(",", ", ")}.')
    return out


def subtitle(entry):
    """Kaggle subtitle (80 characters at most) that stands alone."""
    for pre in ('Free data (CC0) behind the study: ', 'Free data behind: '):
        t = pre + entry['title']
        if len(t) <= 80:
            return t
    return 'Free data (CC0) from a Bitcoin economics study by The Economic Node'


def card(root, entry):
    """The dataset card (Markdown), the same text on both platforms. Reads cold: what the data is and shows, what it
    does not show, what the files and columns mean, license and credit; the study's own technical notes come last."""
    slug = entry['slug']
    p = os.path.join(root, 'studies', slug, 'study.json')
    sj = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
    url = f'{SITE}/research/{slug}/'
    # the README of every folder a mirrored table comes from (the fees study keeps its main tables in data/p008/)
    readmes = [os.path.join(root, 'studies', slug, 'data', d, 'README.md') for d in dict.fromkeys([os.path.dirname(f) for f in study_files(root, slug)] + [''])]
    cols = '\n\n'.join(open(r, encoding='utf-8').read().strip() for r in readmes if os.path.isfile(r))
    caveat = sj.get('does_not_show') or (sj.get('limitations') or [None])[0]
    version = sj.get('version') or entry.get('version') or ''
    doi = sj.get('doi') or entry.get('doi')
    finding = sj.get('finding_sentence') or sj.get('short_answer')
    L = [f'# {entry["title"]}', '',
         f'Free data behind one study by {NAME}, an independent research project on Bitcoin as an economic system. '
         f'The tables hold totals, such as counts or averages per day or period, not records of single transactions. '
         f'**The study page is the full, authoritative version: {url}**', '']
    if finding:
        L += ['## What the data can show', '', finding, '']
    L += ["## What it doesn't show", '']
    if caveat:
        L += [caveat, '']
    L += ["The data counts coins and amounts recorded on Bitcoin's network. It does not identify people, companies or "
          "addresses, and it does not show payments or why anyone did anything.", '']
    L += ['## What each file and column means', '']
    lines = csv_lines(root, slug)
    if lines:
        L += ['Each file is one table. Its columns, in order:', ''] + lines + ['']
    if cols:
        L += ['The study\'s own column definitions follow. They were written for people who want to rerun the work, so '
              'they use the study\'s technical terms; the study page explains them in plain words.', '',
              '### Column definitions', '', re.sub(r'(?m)^#', '####', cols), '']
    m = [f'{k}: {sj[k]}' for k in ('unit', 'population', 'period') if sj.get(k)]
    if m or sj.get('question'):
        L += ["### Scope in the study's own technical terms", '']
        if sj.get('question'):
            L += [f'Question: {sj["question"]}', '']
        if m:
            L += ['; '.join(m) + '.', '']
    L += ['## License and credit', '', 'Data: CC0 1.0 (public domain dedication). Credit is appreciated, not required:', '',
          f'{NAME} ({str(entry.get("date", ""))[:4]}). {entry["title"]} (version {version}). {url}'
          + (f' https://doi.org/{doi}' if doi else ''), '',
          'This copy is updated automatically when the study is published or revised; if it differs from the study page, '
          'the study page is right.', '']
    # Conversion path (founder decision, December 10, 2026): a dataset visitor can always reach the study, the research
    # around it and the way to hear about the next finding.
    L += [f'## More from {NAME}', '', f'{PROMISE}', '',
          f'- The study, with its methods and limitations: {url}',
          f'- Related studies and findings: {SITE}/research/',
          f'- New findings by email or RSS: {SITE}/subscribe/', '']
    return '\n'.join(L)


def folder(root, entry, out):
    """Writes the upload folder: the CSV files, README.md (Hugging Face card) and dataset-metadata.json (Kaggle)."""
    os.makedirs(out, exist_ok=True)
    slug = entry['slug']
    paths = study_files(root, slug)
    files = [mirror_name(f) for f in paths]
    if len(set(files)) != len(files):
        raise ValueError(f'{slug}: two tables would have the same name on the mirrors: {files}')
    for f, name in zip(paths, files):
        with open_table(os.path.join(root, 'studies', slug, 'data', f)) as src, open(os.path.join(out, name), 'wb') as dst:
            shutil.copyfileobj(src, dst)
    text = card(root, entry)
    title = entry['title'] if len(entry['title']) <= 50 else entry['title'][:49].rstrip() + '…'
    configs = ''.join(f'- config_name: {json.dumps(os.path.splitext(f)[0])}\n  data_files: {json.dumps(f)}\n' for f in files)
    hf_front = ('---\nlicense: cc0-1.0\npretty_name: ' + json.dumps(entry['title'] + ' (study data)') + '\ntags:\n- bitcoin\n- economics\n'
                '- blockchain\n- open-data\n' + (f'configs:\n{configs}' if files else '') + '---\n\n')
    open(os.path.join(out, 'README.md'), 'w', encoding='utf-8').write(hf_front + text)
    meta = {'title': title if len(title) >= 6 else f'{title} data', 'subtitle': subtitle(entry),
            'id': f'{os.environ.get("KAGGLE_USERNAME", "<kaggle-user>")}/{mirror_slug(slug)}',
            'licenses': [{'name': 'CC0-1.0'}], 'description': text,
            'keywords': ['economics', 'finance', 'cryptocurrency'],
            'userSpecifiedSources': f'{NAME}, [{entry["title"]}]({SITE}/research/{slug}/)',
            'resources': [{'path': f, 'description': f'Data table from the study "{entry["title"]}": {SITE}/research/{slug}/'} for f in files]}
    json.dump(meta, open(os.path.join(out, 'dataset-metadata.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    return files


def digest(out):
    h = hashlib.sha256()
    for f in sorted(os.listdir(out)):
        if f == 'dataset-metadata.json':            # holds the Kaggle owner name; its description repeats README.md
            continue
        h.update(f.encode() + b'\0' + open(os.path.join(out, f), 'rb').read())
    return h.hexdigest()


def upload_hf(out, slug, env):
    from huggingface_hub import HfApi
    api = HfApi(token=env['HF_TOKEN'])
    repo = f'{env["HF_NAMESPACE"]}/{mirror_slug(slug)}'
    api.create_repo(repo, repo_type='dataset', exist_ok=True, private=False)
    api.upload_folder(folder_path=out, repo_id=repo, repo_type='dataset', allow_patterns=['*.csv', 'README.md'],
                      commit_message=f'Update from {SITE}/research/{slug}/')
    return f'https://huggingface.co/datasets/{repo}'


def upload_kaggle(out, slug, env, first):
    e = {**os.environ, 'KAGGLE_API_TOKEN': env['KAGGLE_API_TOKEN']}
    cmd = (['kaggle', 'datasets', 'create', '-p', out, '--public', '-q', '-r', 'skip'] if first else
           ['kaggle', 'datasets', 'version', '-p', out, '-m', f'Update from {SITE}/research/{slug}/', '-q', '-r', 'skip'])
    r = subprocess.run(cmd, env=e, capture_output=True, text=True)
    sys.stdout.write(r.stdout); sys.stderr.write(r.stderr)
    if r.returncode and first and 'already in use' in (r.stdout + r.stderr):
        # An earlier run created the dataset but its record was not saved: add a version to it instead of failing every run.
        cmd = ['kaggle', 'datasets', 'version', '-p', out, '-m', f'Update from {SITE}/research/{slug}/', '-q', '-r', 'skip']
        subprocess.run(cmd, check=True, env=e)
    elif r.returncode:
        raise subprocess.CalledProcessError(r.returncode, cmd)
    return f'https://www.kaggle.com/datasets/{env["KAGGLE_USERNAME"]}/{mirror_slug(slug)}'


def push_kaggle_notebook(out, slug, env):
    """The study's "reproduce" notebook as a public Kaggle notebook linked to its dataset (tools/distribute/repro_notebook.py)."""
    import repro_notebook as notebook
    entry = next(s for s in notebook.published(ROOT) if s['slug'] == slug)
    link = notebook.kaggle_folder(ROOT, entry, out, env['KAGGLE_USERNAME'], mirror_slug(slug))
    subprocess.run(['kaggle', 'kernels', 'push', '-p', out], check=True, env={**os.environ, 'KAGGLE_API_TOKEN': env['KAGGLE_API_TOKEN']})
    return link


PLATFORMS = {'huggingface': (('HF_TOKEN', 'HF_NAMESPACE'), upload_hf), 'kaggle': (('KAGGLE_API_TOKEN', 'KAGGLE_USERNAME'), None),
             'kaggle-notebook': (('KAGGLE_API_TOKEN', 'KAGGLE_USERNAME'), None)}


def run(state, env=os.environ, root=ROOT, dry=False, uploaders=None):
    """Returns [(platform, slug, action)]."""
    uploaders = uploaders or {'huggingface': upload_hf, 'kaggle': upload_kaggle, 'kaggle-notebook': push_kaggle_notebook}
    out = []
    if env.get('DATASETS_ENABLED', '').lower() != 'true' and not dry:
        return [('all', '-', 'DATASETS_ENABLED is not "true": nothing sent')]
    for platform, (keys, _) in PLATFORMS.items():
        if not all(env.get(k) for k in keys):
            out.append((platform, '-', f'skipped: {" and ".join(keys)} not set'))
            continue
        sp = os.path.join(state, 'datasets', f'{platform}.json')
        sent = json.load(open(sp)) if os.path.isfile(sp) else {}
        for entry in published(root):
            slug = entry['slug']
            if not study_files(root, slug):
                continue
            if platform == 'kaggle-notebook':
                import repro_notebook as notebook
                if not any(n['slug'] == slug for n in notebook.published(root)):
                    continue
            with tempfile.TemporaryDirectory() as d:
                try:
                    if platform == 'kaggle-notebook':
                        import repro_notebook as notebook
                        h = hashlib.sha256(notebook.text(notebook.build(root, entry)).encode()).hexdigest()
                    else:
                        folder(root, entry, d)
                        h = digest(d)
                except Exception as e:                  # one study that can't be packed never stops the others
                    out.append((platform, slug, f'failed: {type(e).__name__}: {e}'))
                    continue
                if sent.get(slug, {}).get('sha256') == h:
                    continue
                if dry:
                    out.append((platform, slug, 'would upload'))
                    continue
                try:
                    up = uploaders[platform]
                    link = up(d, slug, env, slug not in sent) if platform == 'kaggle' else up(d, slug, env)
                except Exception as e:                  # one failure never blocks the other platform or study
                    out.append((platform, slug, f'failed: {type(e).__name__}: {e}'))
                    continue
                sent[slug] = {'sha256': h, 'url': link}
                out.append((platform, slug, f'uploaded {link}'))
        if not dry:
            os.makedirs(os.path.dirname(sp), exist_ok=True)
            json.dump(sent, open(sp, 'w'), indent=2, sort_keys=True)
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--state')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--preview', nargs=2, metavar=('SLUG', 'OUT'))
    a = ap.parse_args(argv)
    if a.preview:
        entry = next((s for s in published() if s['slug'] == a.preview[0]), None)
        if not entry:
            sys.exit(f'{a.preview[0]} is not a published study')
        print('\n'.join(folder(ROOT, entry, a.preview[1])))
        return 0
    if not a.state:
        ap.error('--state is required')
    res = run(a.state, dry=a.dry_run)
    for platform, slug, what in res:
        print(f'{platform} {slug}: {what}')
    return 1 if any(w.startswith('failed') for _, _, w in res) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

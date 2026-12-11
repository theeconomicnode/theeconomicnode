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
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SITE = 'https://theeconomicnode.com'
NAME = 'The Economic Node'
PROMISE = json.load(open(os.path.join(ROOT, 'site.json'), encoding='utf-8')).get('promise', '')


def published(root=ROOT):
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    return [s for s in reg['studies'] if s.get('published') and s.get('slug')]


def study_files(root, slug):
    d = os.path.join(root, 'studies', slug, 'data')
    return sorted(f for f in os.listdir(d) if f.endswith('.csv')) if os.path.isdir(d) else []


def mirror_slug(slug):
    s = re.sub(r'[^a-z0-9-]+', '-', f'economic-node-{slug}'.lower()).strip('-')
    return s[:50].rstrip('-')


def card(root, entry):
    """The dataset card (Markdown), the same text on both platforms."""
    slug = entry['slug']
    p = os.path.join(root, 'studies', slug, 'study.json')
    sj = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
    url = f'{SITE}/research/{slug}/'
    readme = os.path.join(root, 'studies', slug, 'data', 'README.md')
    cols = open(readme, encoding='utf-8').read().strip() if os.path.isfile(readme) else ''
    caveat = sj.get('does_not_show') or (sj.get('limitations') or [None])[0]
    version = sj.get('version') or entry.get('version') or ''
    doi = sj.get('doi') or entry.get('doi')
    L = [f'# {entry["title"]}: data', '',
         f'Aggregate data from the study "{entry["title"]}" (version {version}) by {NAME}, an independent research project '
         f'on Bitcoin as an economic system. **The canonical version, with methods, limitations, code and reviews, is the '
         f'study page: {url}**', '']
    if sj.get('question'):
        L += ['## The question', '', sj['question'], '']
    if sj.get('short_answer'):
        L += ['## What the study found', '', sj.get('finding_sentence') or sj['short_answer'], '']
    if caveat:
        L += ['## What this does not show', '', caveat, '']
    m = [f'{k}: {sj[k]}' for k in ('unit', 'population', 'period') if sj.get(k)]
    if m:
        L += ['## What was measured', '', '; '.join(m) + '.', '']
    L += ['## Files', '']
    if cols:
        L += [re.sub(r'(?m)^#', '###', cols), '']
    else:
        L += [f'- {f}' for f in study_files(root, slug)] + ['']
    L += ['## Licence and credit', '', 'Data: CC0 1.0 (public domain dedication). Credit is appreciated, not required:', '',
          f'{NAME} ({str(entry.get("date", ""))[:4]}). {entry["title"]} (version {version}). {url}'
          + (f' https://doi.org/{doi}' if doi else ''), '',
          'Aggregates only: the data identifies no person, company or address. This copy is mirrored automatically when '
          'the study is published or revised; if it differs from the study page, the study page is right.', '']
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
    files = study_files(root, slug)
    for f in files:
        shutil.copy(os.path.join(root, 'studies', slug, 'data', f), os.path.join(out, f))
    text = card(root, entry)
    title = entry['title'] if len(entry['title']) <= 50 else entry['title'][:49].rstrip() + '…'
    configs = ''.join(f'- config_name: {json.dumps(os.path.splitext(f)[0])}\n  data_files: {json.dumps(f)}\n' for f in files)
    hf_front = ('---\nlicense: cc0-1.0\npretty_name: ' + json.dumps(entry['title']) + '\ntags:\n- bitcoin\n- economics\n'
                '- blockchain\n- open-data\n' + (f'configs:\n{configs}' if files else '') + '---\n\n')
    open(os.path.join(out, 'README.md'), 'w', encoding='utf-8').write(hf_front + text)
    sub = f'Aggregate Bitcoin data from {NAME} study, CC0'
    meta = {'title': title if len(title) >= 6 else f'{title} data', 'subtitle': sub[:80],
            'id': f'{os.environ.get("KAGGLE_USERNAME", "<kaggle-user>")}/{mirror_slug(slug)}',
            'licenses': [{'name': 'CC0-1.0'}], 'description': text,
            'keywords': ['economics', 'finance', 'cryptocurrency'],
            'userSpecifiedSources': f'{NAME}, [{entry["title"]}]({SITE}/research/{slug}/)',
            'resources': [{'path': f, 'description': f'Aggregate data from {SITE}/research/{slug}/'} for f in files]}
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
    subprocess.run(cmd, check=True, env=e)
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
                if platform == 'kaggle-notebook':
                    import repro_notebook as notebook
                    h = hashlib.sha256(notebook.text(notebook.build(root, entry)).encode()).hexdigest()
                else:
                    folder(root, entry, d)
                    h = digest(d)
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

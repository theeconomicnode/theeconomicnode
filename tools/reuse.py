#!/usr/bin/env python3
"""
reuse.py: files that put published studies and their data straight into the tools people already use. Built with the
site (build.py); every value comes from studies.json, study.json or a study's data/README.md, never written by hand.
Founder decision, December 10, 2026 (data-reuse batch, items 1, 2, 4 and 6).

  /research/<slug>/cite.bib              BibTeX for the study AND its dataset (so the data is citable on its own)
  /research/<slug>/cite.ris              the same in RIS (Zotero, Mendeley, EndNote)
  /data/<slug>/v<major>/datapackage.json Frictionless Data package: every column with its type and meaning (from the
                                         study's data/README.md), licence, source, version, update policy
  /data/<slug>/v<major>/README.md        the same in words, with copy-paste examples for Python, R and DuckDB SQL
  /data/<slug>/v<major>/<name>.parquet   the CSV as Parquet (DuckDB and pandas read it over HTTPS), when pyarrow is
                                         installed (the deploy installs it; a local build without it simply skips it)
  /data/charts.json                      machine-readable index of every reusable chart: image, SVG embed, HTML
                                         snippet, data, credit, licence and the study it belongs to. An index only:
                                         no gallery page (founder rejected chart showcases)
"""
import csv, json, os, re

CC0 = 'https://creativecommons.org/publicdomain/zero/1.0/'
CCBY = 'https://creativecommons.org/licenses/by/4.0/'
UPDATE_POLICY = ('Fixed at publication. A corrected or extended study is a new version: a new major version gets a new '
                 'path (/v2/), so a link to /v1/ never silently returns different data.')


def _sj(root, slug):
    p = os.path.join(root, 'studies', slug, 'study.json')
    return json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}


def _kind(entry):
    return 'Research note' if entry.get('kind') == 'research-note' else 'Study'


def _bib_escape(t):
    return re.sub(r'([&%$#_{}])', r'\\\1', str(t or ''))


def citation_files(root, site, entry, dest):
    """Writes cite.bib and cite.ris for one published study into dest. Returns their names."""
    sj = _sj(root, entry['slug'])
    url = f'{site["base_url"]}/research/{entry["slug"]}/'
    date = sj.get('date') or entry.get('date') or ''
    year, month = date[:4], date[5:7]
    version = str(sj.get('version') or entry.get('version') or '1.0')
    doi = sj.get('doi') or entry.get('doi')
    key = f'economicnode{entry["id"]}v{version.replace(".", "")}'
    abstract = sj.get('short_answer') or entry.get('summary') or ''
    kw = [k for k in sj.get('keywords') or []]
    data_url = f'{url}#data'
    bib = [f'@techreport{{{key},',
           '  author = {{The Economic Node}},',
           f'  title = {{{{{_bib_escape(entry["title"])}}}}},',
           '  institution = {The Economic Node},',
           f'  type = {{{_kind(entry)}}},',
           f'  number = {{{entry["id"]}}},',
           f'  year = {{{year}}},' + (f'\n  month = {{{int(month)}}},' if month else ''),
           f'  version = {{{version}}},',
           f'  url = {{{url}}},'] + ([f'  doi = {{{doi}}},'] if doi else []) + \
          ([f'  keywords = {{{_bib_escape(", ".join(kw))}}},'] if kw else []) + \
          [f'  abstract = {{{_bib_escape(abstract)}}},', f'  note = {{Version {version}. Data CC0 1.0, code MIT, text CC BY 4.0}}', '}', '',
           f'@misc{{{key}data,',
           '  author = {{The Economic Node}},',
           f'  title = {{{{Data for ``{_bib_escape(entry["title"])}\'\'}}}},',
           f'  year = {{{year}}},',
           f'  howpublished = {{Dataset, version {version}}},',
           f'  url = {{{data_url}}},'] + ([f'  doi = {{{doi}}},'] if doi else []) + \
          ['  note = {Aggregate data, CC0 1.0. ' + f'Underlies {_kind(entry).lower()} {_bib_escape(entry["title"])}' + '}', '}', '']
    ris = ['TY  - RPRT', 'AU  - The Economic Node', f'TI  - {entry["title"]}', f'PY  - {year}', f'DA  - {date.replace("-", "/")}',
           'PB  - The Economic Node', f'M3  - {_kind(entry)}', f'IS  - {entry["id"]}', f'ET  - {version}', f'UR  - {url}'] + \
          ([f'DO  - {doi}'] if doi else []) + [f'AB  - {abstract}'] + [f'KW  - {k}' for k in kw] + ['LA  - en', 'ER  - ', '',
           'TY  - DATA', 'AU  - The Economic Node', f'TI  - Data for "{entry["title"]}"', f'PY  - {year}', 'PB  - The Economic Node',
           f'ET  - {version}', f'UR  - {data_url}'] + ([f'DO  - {doi}'] if doi else []) + \
          ['N1  - Aggregate data, CC0 1.0.', 'ER  - ', '']
    os.makedirs(dest, exist_ok=True)
    open(os.path.join(dest, 'cite.bib'), 'w', encoding='utf-8').write('\n'.join(bib))
    open(os.path.join(dest, 'cite.ris'), 'w', encoding='utf-8', newline='\r\n').write('\n'.join(ris))
    return ['cite.bib', 'cite.ris']


def column_meanings(readme_text, filename, columns):
    """{column: meaning} from the '## <filename>' section's | Column | Meaning | table of a data/README.md. A row naming
    a range ('a_1 … a_9') applies to every column sharing that prefix."""
    m = re.search(r'^##\s+' + re.escape(filename) + r'\s*$(.*?)(?=^##\s|\Z)', readme_text, re.M | re.S)
    out = {}
    if not m:
        return out
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')] if line.strip().startswith('|') else []
        if len(cells) < 2 or cells[0].lower() in ('column', '') or set(cells[0]) <= set('-: '):
            continue
        name, meaning = cells[0].strip('`'), '|'.join(cells[1:]).strip()
        if '…' in name or '...' in name:
            first = re.split(r'\s*(?:…|\.\.\.)\s*', name)[0]
            prefix = re.sub(r'\d+$', '', first)
            for c in columns:
                if c.startswith(prefix) and c not in out:
                    out[c] = meaning
        else:
            for n in re.split(r'\s*,\s*', name):
                out[n.strip('` ')] = meaning
    return out


def _type(values):
    vals = [v for v in values if v != '']
    if not vals:
        return 'string'
    if all(re.fullmatch(r'-?\d+', v) for v in vals):
        return 'integer'
    if all(re.fullmatch(r'-?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?', v) for v in vals):
        return 'number'
    if all(re.fullmatch(r'\d{4}-\d{2}-\d{2}', v) for v in vals):
        return 'date'
    return 'string'


def examples(base_rel_url, stems):
    """Copy-paste snippets for the first file of a study's data."""
    s = stems[0]
    csv_url, pq_url = f'{base_rel_url}/{s}.csv', f'{base_rel_url}/{s}.parquet'
    return {
        'python': f'import pandas as pd\ndf = pd.read_csv("{csv_url}")\nprint(df.head())',
        'r': f'df <- read.csv("{csv_url}")\nhead(df)',
        'duckdb_sql': f"INSTALL httpfs; LOAD httpfs;\nSELECT * FROM read_csv_auto('{csv_url}') LIMIT 10;\n"
                      f"-- or, faster: SELECT * FROM read_parquet('{pq_url}') LIMIT 10;",
    }


def write_parquet(src_csv, out_path, fields):
    """CSV to Parquet with the package's types. Returns False when pyarrow is not installed."""
    try:
        import pyarrow as pa, pyarrow.csv as pc, pyarrow.parquet as pq
    except ImportError:
        return False
    types = {'integer': pa.int64(), 'number': pa.float64(), 'string': pa.string(), 'date': pa.date32()}
    t = pc.read_csv(src_csv, convert_options=pc.ConvertOptions(column_types={f['name']: types[f['type']] for f in fields}))
    pq.write_table(t, out_path, compression='zstd')
    return True


def data_package(root, site, entry, sj, rel, out, files, citation):
    """Writes datapackage.json, README.md and Parquet copies for one study's data folder. Returns {stem: parquet url}."""
    b = site['base_url']
    url = f'{b}/research/{entry["slug"]}/'
    readme_p = os.path.join(root, 'studies', entry['slug'], 'data', 'README.md')
    readme = open(readme_p, encoding='utf-8').read() if os.path.isfile(readme_p) else ''
    resources, parquet, words = [], {}, []
    for f in files:
        src = os.path.join(root, 'studies', entry['slug'], 'data', f)
        with open(src, newline='', encoding='utf-8') as fh:
            rows = list(csv.reader(fh))
        cols = rows[0] if rows else []
        sample = rows[1:5001]
        meanings = column_meanings(readme, f, cols)
        fields = [{'name': c, 'type': _type([r[i] for r in sample if i < len(r)]), **({'description': meanings[c]} if c in meanings else {})}
                  for i, c in enumerate(cols)]
        stem = os.path.splitext(f)[0]
        res = {'name': re.sub(r'[^a-z0-9._-]', '-', stem.lower()), 'path': f'{b}/{rel}/{f}', 'format': 'csv', 'mediatype': 'text/csv',
               'encoding': 'utf-8', 'schema': {'fields': fields}}
        if write_parquet(src, os.path.join(out, stem + '.parquet'), fields):
            parquet[stem] = f'{b}/{rel}/{stem}.parquet'
            res['x-parquet'] = parquet[stem]
        resources.append(res)
        words += [f'## {f}', '', f'{len(rows) - 1 if rows else 0} rows. CSV: {b}/{rel}/{f}' + (f'  \nParquet: {parquet[stem]}' if stem in parquet else ''), '',
                  '| Column | Type | Meaning |', '|---|---|---|'] + \
                 [f'| {x["name"]} | {x["type"]} | {x.get("description", "see the study page")} |' for x in fields] + ['']
    pkg = {'profile': 'tabular-data-package', 'name': f'economic-node-{entry["slug"]}'[:100], 'title': f'Data for "{entry["title"]}"',
           'description': (sj.get('short_answer') or entry.get('summary') or '') + (f' What this does not show: {sj["does_not_show"]}' if sj.get('does_not_show') else ''),
           'homepage': url, 'version': str(sj.get('version') or entry.get('version') or ''), 'created': sj.get('date') or entry.get('date'),
           'licenses': [{'name': 'CC0-1.0', 'path': CC0, 'title': 'CC0 1.0'}],
           'contributors': [{'title': 'The Economic Node', 'role': 'author', 'path': b + '/'}],
           'keywords': list(sj.get('keywords') or []), 'x-citation': citation, 'x-update-policy': UPDATE_POLICY,
           'x-coverage': {k: sj.get(k) for k in ('unit', 'population', 'period') if sj.get(k)}, 'resources': resources}
    if sj.get('doi'):
        pkg['id'] = f'https://doi.org/{sj["doi"]}'
    json.dump({k: v for k, v in pkg.items() if v not in (None, '', [], {})}, open(os.path.join(out, 'datapackage.json'), 'w', encoding='utf-8'),
              indent=2, ensure_ascii=False)
    ex = examples(f'{b}/{rel}', [os.path.splitext(f)[0] for f in files])
    doc = [f'# Data for "{entry["title"]}"', '', f'Version {pkg["version"]}, CC0 1.0. The study, with its methods and every limitation: {url}', '',
           f'Coverage: ' + '; '.join(f'{k}: {v}' for k, v in pkg.get('x-coverage', {}).items()) + '.', '', f'Update policy: {UPDATE_POLICY}', '',
           f'Cite: {citation}', '', 'Machine-readable description (Frictionless Data): datapackage.json in this folder.', ''] + \
          (nb_lines(root, entry['slug'])) + words + \
          ['## Examples', '', '### Python', '', '```python', ex['python'], '```', '', '### R', '', '```r', ex['r'], '```', '',
           '### DuckDB SQL', '', '```sql', ex['duckdb_sql'], '```', '']
    open(os.path.join(out, 'README.md'), 'w', encoding='utf-8').write('\n'.join(doc))
    return parquet, ex


def nb_lines(root, slug):
    """Where to run the study's "reproduce" notebook (tools/distribute/repro_notebook.py), when it has one."""
    if not os.path.isfile(os.path.join(root, 'notebooks', f'{slug}.ipynb')):
        return []
    gh = f'https://github.com/theeconomicnode/theeconomicnode/blob/main/notebooks/{slug}.ipynb'
    L = [f'Reproduce it in a notebook: {gh}']
    try:
        import sys
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'distribute'))
        import repro_notebook
        if slug in repro_notebook.COLAB_PILOT:
            L.append(f'Open in Colab: {repro_notebook.colab_url(slug)}')
    except ImportError:
        pass
    return L + ['']


def charts_index(root, site, reg, embed_charts, chart_stem):
    """The machine-readable index of reusable charts, /data/charts.json."""
    b = site['base_url']
    items = []
    for s in reg['studies']:
        if not s.get('published'):
            continue
        sj = _sj(root, s['slug'])
        url = f'{b}/research/{s["slug"]}/'
        for c in embed_charts(sj):
            if not os.path.isfile(os.path.join(root, 'studies', s['slug'], 'outputs', c['file'])):
                continue
            stem = chart_stem(c['file'])
            csv_name = os.path.splitext(c['file'])[0] + '.csv'
            has_csv = os.path.isfile(os.path.join(root, 'studies', s['slug'], 'outputs', csv_name))
            items.append({k: v for k, v in {
                'study': url, 'studyTitle': s['title'], 'version': str(sj.get('version') or s.get('version') or ''),
                'caption': c.get('caption'), 'alt': c.get('alt'),
                'image': f'{url}outputs/{c["file"]}', 'embedSvg': f'{url}embed/{stem}.svg', 'embedHtml': f'{url}embed/{stem}-embed.txt',
                'figure': f'{url}#{c["figure"]}' if c.get('figure') else None,
                'data': f'{url}outputs/{csv_name}' if has_csv else f'{url}#data',
                'credit': f'Source: The Economic Node, "{s["title"]}" ({sj.get("period") or s.get("date")}). CC BY 4.0',
                'license': CCBY, 'reusePackage': f'{url}press.md', 'doesNotShow': sj.get('does_not_show')}.items() if v}
            )
    return {'name': site['name'] + ' reusable charts', 'description': 'Every chart from our published studies that may be '
            'reused under CC BY 4.0, with its image, an SVG with the credit drawn in, an HTML embed snippet, its data and the '
            'study it comes from. Keep the credit and the link; the study page carries the limitations.',
            'license': CCBY, 'charts': items}

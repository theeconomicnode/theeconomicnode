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
import corpus as CORPUS

CC0 = 'https://creativecommons.org/publicdomain/zero/1.0/'
CCBY = 'https://creativecommons.org/licenses/by/4.0/'
UPDATE_POLICY = ('Fixed at publication. A corrected or extended study is a new version: a new major version gets a new '
                 'path (/v2/), so a link to /v1/ never silently returns different data.')


def _sj(root, slug):
    p = os.path.join(root, 'studies', slug, 'study.json')
    return json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}


def _kind(entry):
    return 'Study'


def _bib_escape(t):
    return re.sub(r'([&%$#_{}])', r'\\\1', str(t or ''))


def bibtex_text(root, site, entry):
    """The study's own BibTeX record (the first record of cite.bib), shown in the materials layer."""
    return _cite_records(root, site, entry)[0].rstrip()


def citation_files(root, site, entry, dest):
    """Writes cite.bib and cite.ris for one published study into dest. Returns their names."""
    _, bib, ris = _cite_records(root, site, entry)
    os.makedirs(dest, exist_ok=True)
    open(os.path.join(dest, 'cite.bib'), 'w', encoding='utf-8').write('\n'.join(bib))
    open(os.path.join(dest, 'cite.ris'), 'w', encoding='utf-8', newline='\r\n').write('\n'.join(ris))
    return ['cite.bib', 'cite.ris']


def _cite_records(root, site, entry):
    """(first BibTeX record, all BibTeX lines, all RIS lines) of one published study."""
    sj = _sj(root, entry['slug'])
    url = f'{site["base_url"]}/research/{entry["slug"]}/'
    date = sj.get('date') or entry.get('date') or ''
    year, month = date[:4], date[5:7]
    version = str(sj.get('version') or entry.get('version') or '1.0')
    doi = sj.get('doi') or entry.get('doi')
    key = f'economicnode{entry["id"]}v{version.replace(".", "")}'
    abstract = sj.get('short_answer') or entry.get('summary') or ''
    kw = [k for k in sj.get('keywords') or []]
    data_url = f'{url}materials/#data'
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
    return '\n'.join(bib[:next((i for i, l in enumerate(bib) if l == ''), len(bib))]), bib, ris


def readme_section(readme_text, filename):
    """The text under a file's heading ('## name.csv' or deeper), up to the next heading of the same or a higher level."""
    m = re.search(r'^(##+)\s+' + re.escape(os.path.basename(filename)) + r'(?![\w.]).*?$', readme_text, re.M)
    if not m:
        return ''
    rest = readme_text[m.end():]
    end = re.search(r'^#{2,%d}\s' % len(m.group(1)), rest, re.M)
    return rest[:end.start()] if end else rest


def column_meanings(readme_text, filename, columns):
    """{column: meaning} from the '## <filename>' section's | Column | Meaning | table of a data/README.md. A row naming
    a range ('a_1 … a_9') applies to every column sharing that prefix."""
    out = {}
    for line in readme_section(readme_text, filename).splitlines():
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


def file_readme(root, slug, f):
    """The README that describes a data file: the one in its own folder, else the data folder's."""
    d = os.path.join(root, 'studies', slug, 'data')
    for p in (os.path.join(d, os.path.dirname(f), 'README.md'), os.path.join(d, 'README.md')):
        if os.path.isfile(p):
            return open(p, encoding='utf-8').read()
    return ''


def file_note(readme_text, filename):
    """What a data README says about a file in words: the bullet that starts with its name, or the text under its heading
    (without tables). '' when it says nothing."""
    name = os.path.basename(filename)
    m = re.search(r'^- `' + re.escape(name) + r'`(.*?)(?=^- |^\s*$|^#|\Z)', readme_text, re.M | re.S)
    if m:
        return re.sub(r'^(?:\s*,\s*`[^`]+`)+', '', ' '.join(m.group(1).split())).lstrip(':,; ')   # a bullet may name several files
    return ' '.join(l.strip() for l in readme_section(readme_text, name).splitlines() if l.strip() and not l.lstrip().startswith(('|', '#')))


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
    return {**spreadsheet_examples(csv_url),
        'python': f'import pandas as pd\ndf = pd.read_csv("{csv_url}")\nprint(df.head())',
        'r': f'df <- read.csv("{csv_url}")\nhead(df)',
        'duckdb_sql': f"INSTALL httpfs; LOAD httpfs;\nSELECT * FROM read_csv_auto('{csv_url}') LIMIT 10;\n"
                      f"-- or, faster: SELECT * FROM read_parquet('{pq_url}') LIMIT 10;",
    }


def comment_lines(src_csv):
    """How many lines at the top of a CSV start with '#': notes a data file may carry above its header row (its data
    README says so). Every reader here skips them, so the header is the first line that is not a note."""
    n = 0
    with open(src_csv, encoding='utf-8') as fh:
        for line in fh:
            if not line.startswith('#'):
                break
            n += 1
    return n


def plain_first(root, slug, files):
    """The data files with those that have no '#' note lines first: copy-paste examples and the notebook open the first
    file with a plain reader, so it should be one whose first line is its header."""
    return sorted(files, key=lambda f: bool(comment_lines(os.path.join(root, 'studies', slug, 'data', f))))


def csv_rows(src_csv):
    """Rows of a CSV, header first, without the '#' note lines above the header."""
    import itertools
    with open(src_csv, newline='', encoding='utf-8') as fh:
        return list(csv.reader(itertools.dropwhile(lambda line: line.startswith('#'), fh)))   # notes go before parsing: a quote in one cannot swallow rows


def write_parquet(src_csv, out_path, fields):
    """CSV to Parquet with the package's types. Returns False when pyarrow is not installed."""
    try:
        import pyarrow as pa, pyarrow.csv as pc, pyarrow.parquet as pq
    except ImportError:
        return False
    types = {'integer': pa.int64(), 'number': pa.float64(), 'string': pa.string(), 'date': pa.date32()}
    t = pc.read_csv(src_csv, read_options=pc.ReadOptions(skip_rows=comment_lines(src_csv)),
                    convert_options=pc.ConvertOptions(column_types={f['name']: types[f['type']] for f in fields}))
    pq.write_table(t, out_path, compression='zstd')
    return True


def data_package(root, site, entry, sj, rel, out, files, citation):
    """Writes datapackage.json, README.md and Parquet copies for one study's data folder. Returns {stem: parquet url}."""
    b = site['base_url']
    url = f'{b}/research/{entry["slug"]}/'
    resources, parquet, words = [], {}, []
    for f in files:
        src = os.path.join(root, 'studies', entry['slug'], 'data', f)
        rows = csv_rows(src)
        cols = rows[0] if rows else []
        sample = rows[1:5001]
        readme = file_readme(root, entry['slug'], f)
        meanings, note = column_meanings(readme, os.path.basename(f), cols), file_note(readme, f)
        fields = [{'name': c, 'type': _type([r[i] for r in sample if i < len(r)]), **({'description': meanings[c]} if c in meanings else {})}
                  for i, c in enumerate(cols)]
        stem = os.path.splitext(f)[0]
        os.makedirs(os.path.dirname(os.path.join(out, stem)), exist_ok=True)
        res = {'name': re.sub(r'[^a-z0-9._-]', '-', stem.lower()), 'path': f'{b}/{rel}/{f}', **({'description': note} if note else {}), 'format': 'csv', 'mediatype': 'text/csv',
               'encoding': 'utf-8', 'schema': {'fields': fields}}
        if comment_lines(src):
            res['dialect'] = {'commentChar': '#'}   # Frictionless CSV dialect: lines that start with '#' are notes, not rows
        if write_parquet(src, os.path.join(out, stem + '.parquet'), fields):
            parquet[stem] = f'{b}/{rel}/{stem}.parquet'
            res['x-parquet'] = parquet[stem]
        resources.append(res)
        words += [f'## {f}', '', f'{len(rows) - 1 if rows else 0} rows. CSV: {b}/{rel}/{f}' + (f'  \nParquet: {parquet[stem]}' if stem in parquet else ''), ''] + \
                 ([f'About this file: {note}', ''] if note else []) + \
                 ([f'The first {"line starts" if comment_lines(src) == 1 else f"{comment_lines(src)} lines start"} with # and is a note, not the header: skip it when you load the file (pandas: comment="#").', ''] if comment_lines(src) else []) + \
                 ['| Column | Type | Meaning |', '|---|---|---|'] + \
                 [f'| {x["name"]} | {x["type"]} | {x.get("description", "see the note above" if note else "see the study page")} |' for x in fields] + ['']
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
    ex = examples(f'{b}/{rel}', [os.path.splitext(f)[0] for f in plain_first(root, entry['slug'], files)])
    doc = [f'# Data for "{entry["title"]}"', '', f'Version {pkg["version"]}, CC0 1.0. The study, with its methods and every limitation: {url}', '',
           f'Coverage: ' + '; '.join(f'{k}: {v}' for k, v in pkg.get('x-coverage', {}).items()) + '.', '', f'Update policy: {UPDATE_POLICY}', '',
           f'Cite: {citation}', '', 'Machine-readable description (Frictionless Data): datapackage.json in this folder.', ''] + \
          (nb_lines(root, entry['slug'])) + words + \
          ['## Examples', '', '### Python', '', '```python', ex['python'], '```', '',
           'Or with our package (https://pypi.org/project/theeconomicnode/):', '', '```python',
           f'# pip install theeconomicnode\nimport theeconomicnode as ten\ndf = ten.load("{entry["slug"]}")', '```', '', '### R', '', '```r', ex['r'], '```', '',
           '### DuckDB SQL', '', '```sql', ex['duckdb_sql'], '```', '',
           '### Google Sheets', '', 'Paste into cell A1 (large files can exceed Sheets\' import limits; use Python, R or DuckDB for those):', '',
           '```', ex['google_sheets'], '```', '', '### Excel (Power Query)', '', 'Data → Get Data → From Other Sources → Blank Query → Advanced Editor:', '',
           '```', ex['excel_power_query'], '```', '']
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
                'data': f'{url}outputs/{csv_name}' if has_csv else f'{url}materials/#data',
                'credit': f'Source: The Economic Node, "{s["title"]}" ({sj.get("period") or s.get("date")}). CC BY 4.0',
                'license': CCBY, 'reusePackage': f'{url}press.md', 'doesNotShow': sj.get('does_not_show')}.items() if v}
            )
    return {'name': site['name'] + ' reusable charts', 'description': 'Every chart from our published studies that may be '
            'reused under CC BY 4.0, with its image, an SVG with the credit drawn in, an HTML embed snippet, its data and the '
            'study it comes from. Keep the credit and the link; the study page carries the limitations.',
            'license': CCBY, 'charts': items}


# ---------- finding card, facts file, badge (founder decision, December 10, 2026, later batch) ----------

def _wrap(text, width):
    words, lines, cur = str(text or '').split(), [], ''
    for w in words:
        if len(cur) + len(w) + 1 > width and cur:
            lines.append(cur); cur = w
        else:
            cur = f'{cur} {w}'.strip()
    return lines + ([cur] if cur else [])


def finding_card(root, site, entry, dest):
    """A static, versioned SVG card of the study's data discovery (number, sentence, caveat, link, credit), with an HTML
    snippet beside it: embed/finding-v<version>.svg and embed/finding-v<version>-embed.txt. A new version of the study
    gets a new file; a published card never changes (no self-updating charts). Returns (svg url, snippet url) or None."""
    import html as H
    sj = _sj(root, entry['slug'])
    disc = sj.get('discovery') or {}
    if not disc.get('number') or not disc.get('sentence'):
        return None
    e = H.escape
    url = f'{site["base_url"]}/research/{entry["slug"]}/'
    version = str(sj.get('version') or entry.get('version') or '1.0')
    caveat = sj.get('does_not_show') or (sj.get('limitations') or [''])[0]
    credit = f'Source: The Economic Node, "{entry["title"]}" (version {version}, {sj.get("date") or entry.get("date")}). CC BY 4.0'
    sent, cav = _wrap(disc['sentence'], 58), _wrap('What this does not show: ' + caveat, 80)
    W, y = 1200, 150
    parts = [f'<text x="56" y="70" font-family="Inter,Arial,sans-serif" font-size="20" letter-spacing="2" fill="#5b5b5b">THE ECONOMIC NODE · DATA DISCOVERY</text>',
             f'<text x="56" y="{y}" font-family="Source Serif 4,Georgia,serif" font-size="72" font-weight="600" fill="#191919">{e(disc["number"])}</text>']
    y += 70
    for l in sent:
        parts.append(f'<text x="56" y="{y}" font-family="Source Serif 4,Georgia,serif" font-size="34" fill="#191919">{e(l)}</text>'); y += 46
    y += 18
    for l in cav:
        parts.append(f'<text x="56" y="{y}" font-family="Inter,Arial,sans-serif" font-size="22" fill="#5b5b5b">{e(l)}</text>'); y += 30
    y += 34
    parts.append(f'<rect y="{y - 30}" width="{W}" height="3" fill="#f7931a"/>')
    parts.append(f'<text x="56" y="{y + 10}" font-family="Inter,Arial,sans-serif" font-size="20" fill="#191919">{e(credit)}</text>')
    parts.append(f'<text x="56" y="{y + 42}" font-family="Inter,Arial,sans-serif" font-size="20" fill="#1f5fae">{e(url.replace("https://", ""))} · methods, data and limitations</text>')
    H_ = y + 72
    alt = f'{disc["number"]}. {disc["sentence"]} What this does not show: {caveat} {credit}.'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H_}" viewBox="0 0 {W} {H_}" role="img" aria-label="{e(alt)}">'
           f'<title>{e(disc["sentence"])}</title><desc>{e(alt)} {url}</desc><rect width="100%" height="100%" fill="#ffffff"/>'
           + ''.join(parts) + '</svg>\n')
    os.makedirs(os.path.join(dest, 'embed'), exist_ok=True)
    name = f'finding-v{version}'
    open(os.path.join(dest, 'embed', name + '.svg'), 'w', encoding='utf-8').write(svg)
    img = f'{url}embed/{name}.svg'
    snippet = (f'<figure style="margin:0;max-width:{W}px"><a href="{url}"><img src="{img}" alt="{e(alt)}" width="{W}" height="{H_}" '
               f'style="max-width:100%;height:auto" loading="lazy"></a><figcaption>Source: <a href="{url}">The Economic Node, '
               f'&quot;{e(entry["title"])}&quot;</a> (version {e(version)}), <a href="{CCBY}">CC BY 4.0</a>.</figcaption></figure>')
    open(os.path.join(dest, 'embed', name + '-embed.txt'), 'w', encoding='utf-8').write(snippet + '\n')
    return img, f'{url}embed/{name}-embed.txt'


def _reg(root):
    return json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))


STATUS_BY_RELATION = {'replicates': 'replicated', 'qualifies': 'qualified', 'contradicts': 'contradicted'}


def finding_citation(entry, sj, fid, url):
    """A stable citation for one finding: the study, its version and the finding's permanent id and anchor. A DOI per
    finding is added (study.json findings[].doi) once Zenodo deposits are connected."""
    return (f'The Economic Node ({str(entry.get("date") or "")[:4]}). {entry["title"]}, finding {fid} '
            f'(version {sj.get("version") or entry.get("version")}). {url}#finding-{fid}')


def finding_statuses(root, reg, slug):
    """The study's findings with their current public status. The study's own status stands unless a later published
    study declares that it replicates, qualifies or contradicts the finding (study.json related[].findings): then the
    status follows the latest such study, and the original report is never rewritten."""
    sj = _sj(root, slug)
    me = next((x for x in reg.get('studies', []) if x['slug'] == slug), {'slug': slug})
    out = []
    for f in sj.get('findings') or []:
        later = []
        for x in reg.get('studies', []):
            if not x.get('published') or x['slug'] == slug: continue
            for r in _sj(root, x['slug']).get('related') or []:
                if (isinstance(r, dict) and str(r.get('study')) in (str(me.get('id')), slug)
                        and r.get('relation') in STATUS_BY_RELATION and f['id'] in (r.get('findings') or [])):
                    later.append((x.get('date', ''), STATUS_BY_RELATION[r['relation']], x))
        later.sort(key=lambda t: t[0])
        status = later[-1][1] if later else f.get('status', 'supported')
        out.append(dict(f, status=status, by=[{'slug': x['slug'], 'title': x['title'], 'status': st} for _, st, x in later]))
    return out


# Wording: founder, December 12, 2026. A prediction fixed in advance does not by itself mean the test was blind to
# earlier exploration; each study states that separately.
EVIDENCE = {'confirmatory': 'a pre-specified check: tested against a prediction and decision rules fixed before the run. Not a held-out '
                            'confirmation unless the study says its data were held out',
            'exploratory': 'noticed or investigated without that prior confirmation design',
            'interpretive': 'a reading of what the results mean; not itself a statistical test'}


def measure_definitions(root, ids, base='https://theeconomicnode.com'):
    """The current definition of each shared measure a study reports (measures.json), so a reader or an assistant gets
    the exact TEN definition next to the finding instead of guessing what "round in dollars" means."""
    p = os.path.join(root, 'measures.json')
    if not ids or not os.path.isfile(p): return None
    by = {m['id']: m for m in json.load(open(p, encoding='utf-8')).get('measures') or []}
    out = []
    for i in ids:
        m = by.get(i)
        if not m: continue
        cur = m['versions'][-1]
        out.append({k: v for k, v in {'id': i, 'name': m.get('name'), 'version': cur.get('version'), 'unit': m.get('unit'),
                    'definition': cur.get('definition'), 'url': f'{base}/methods/measures/#{i}'}.items() if v})
    return out or None


def method_summary(sj, url):
    """How the result was reached, in fields rather than prose: outcome, protocol and its timestamp, data source."""
    pr, pv = sj.get('protocol') or {}, sj.get('provenance') or {}
    m = {'outcome': sj.get('outcome'), 'claimType': sj.get('claim_type'),
         'protocol': f'{url}protocol/protocol.md' if pr.get('file') and url else None,
         'protocolTimestamped': pr.get('timestamped_utc'), 'protocolSha256': pr.get('sha256'),
         'protocolTimestampCovers': f'{url}{pr["manifest"]}' if pr.get('manifest') and url else None,      # a list that holds the plan's fingerprint
         'amendment': f'{url}{pr["amendment"]["file"]}' if (pr.get('amendment') or {}).get('file') and url else None,
         'blockRange': pv.get('block_range'), 'dataSource': 'Bitcoin Core full node (public ledger), aggregates only' if pv.get('core_version') else None,
         'evidenceKinds': EVIDENCE}
    m = {k: v for k, v in m.items() if v not in (None, '', [], {})}
    return m if len(m) > 1 else None


def facts(root, site, entry, record):
    """The study's facts file, /data/<slug>/facts.json: what an assistant, a journalist or a fact-checker needs to state the
    finding correctly, every value word for word from the published study."""
    sj = _sj(root, entry['slug'])
    disc = sj.get('discovery') or {}
    # No internal study number: those never go on public pages or files (founder, Dec 14, 2026; site audit, Dec 17).
    f = {'title': entry['title'], 'type': record.get('genre'),
         'version': record.get('version'), 'published': record.get('datePublished'), 'updated': record.get('dateModified'),
         'question': sj.get('question'), 'finding': sj.get('finding_sentence') or sj.get('short_answer'),
         'shortAnswer': sj.get('short_answer'), 'keyNumber': ({'number': disc.get('number'), 'sentence': disc.get('sentence')} if disc else None),
         'population': sj.get('population'), 'period': sj.get('period'), 'measurement': sj.get('unit'),
         'claimType': sj.get('claim_type'), 'outcome': sj.get('outcome') or sj.get('finding_type'),
         'doesNotShow': sj.get('does_not_show') or (sj.get('limitations') or [None])[0], 'limitations': sj.get('limitations'),
         'findings': [{'id': f['id'], 'text': f['text'], 'kind': f.get('kind'), 'status': f['status'],
                       'evidence': (f.get('basis') or {}).get('evidence'), 'test': (f.get('basis') or {}).get('test'),
                       'evidenceStatus': CORPUS.evidence_status(sj, f),
                       'url': f'{record.get("url")}#finding-{f["id"]}', 'statusFrom': [b['slug'] for b in f['by']] or None,
                       'cite': finding_citation(entry, sj, f['id'], record.get('url')), 'doi': f.get('doi')}
                      for f in finding_statuses(root, _reg(root), entry['slug'])] or None,
         'whatItAdds': sj.get('what_it_adds'),
         'measures': measure_definitions(root, sj.get('measures'), site['base_url']),
         'method': method_summary(sj, record.get('url')),
         'related': record.get('related'), 'connections': record.get('connections'),
         'source': record.get('url'), 'citation': record.get('citation'), 'doi': sj.get('doi'), 'data': record.get('dataApi'),
         'license': CCBY, 'note': 'Every value is quoted from the published study. State the finding with its population, period '
         'and "does not show" line, and keep confirmatory findings apart from exploratory ones and from interpretations '
         '(findings[].evidence); the study page is authoritative.'}
    return {k: v for k, v in f.items() if v not in (None, '', [], {})}


BADGE_PATH = '/badge/data-the-economic-node.svg'


def badge_svg():
    """A static 'data | The Economic Node' badge in the usual GitHub README style (one file for every study)."""
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="168" height="20" role="img" aria-label="data: The Economic Node">'
            '<title>data: The Economic Node</title><linearGradient id="s" x2="0" y2="100%"><stop offset="0" stop-color="#bbb" stop-opacity=".1"/>'
            '<stop offset="1" stop-opacity=".1"/></linearGradient><clipPath id="r"><rect width="168" height="20" rx="3" fill="#fff"/></clipPath>'
            '<g clip-path="url(#r)"><rect width="37" height="20" fill="#555"/><rect x="37" width="131" height="20" fill="#f7931a"/>'
            '<rect width="168" height="20" fill="url(#s)"/></g><g fill="#fff" text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" '
            'font-size="11"><text x="18.5" y="14">data</text><text x="101.5" y="14">The Economic Node</text></g></svg>\n')


def badge_markdown(site, entry, version=None):
    url = f'{site["base_url"]}/research/{entry["slug"]}/'
    img = site['base_url'] + (version_badge_path(entry, version) if version else BADGE_PATH)
    return (f'[![Data: The Economic Node]({img})]({url})',
            f'<a href="{url}"><img src="{img}" alt="Data: The Economic Node" height="20"></a>')


def version_badge_svg(version):
    """'data | The Economic Node vX' badge for one dataset version (static; a new version gets a new file)."""
    right = f'The Economic Node v{version}'
    rw = int(len(right) * 6.6) + 12
    w = 37 + rw
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="20" role="img" aria-label="data: {right}">'
            f'<title>data: {right}</title><linearGradient id="s" x2="0" y2="100%"><stop offset="0" stop-color="#bbb" stop-opacity=".1"/>'
            f'<stop offset="1" stop-opacity=".1"/></linearGradient><clipPath id="r"><rect width="{w}" height="20" rx="3" fill="#fff"/></clipPath>'
            f'<g clip-path="url(#r)"><rect width="37" height="20" fill="#555"/><rect x="37" width="{rw}" height="20" fill="#f7931a"/>'
            f'<rect width="{w}" height="20" fill="url(#s)"/></g><g fill="#fff" text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" '
            f'font-size="11"><text x="18.5" y="14">data</text><text x="{37 + rw / 2}" y="14">{right}</text></g></svg>\n')


def version_badge_path(entry, version):
    return f'/badge/{entry["slug"]}-v{version}.svg'


def text_citations(site, entry, sj):
    """APA 7 (publisher omitted because it is the author, per APA 7) and Chicago (author-date) text citations, from the register's fields."""
    url = f'{site["base_url"]}/research/{entry["slug"]}/'
    year = (sj.get('date') or entry.get('date') or '')[:4]
    version = str(sj.get('version') or entry.get('version') or '1.0')
    doi = sj.get('doi') or entry.get('doi')
    link = f'https://doi.org/{doi}' if doi else url
    kind = _kind(entry)
    apa = f'The Economic Node. ({year}). {entry["title"]} (Version {version}) [{kind}]. {link}'
    t = entry['title'] if entry['title'][-1:] in '?!.' else entry['title'] + '.'
    chicago = f'The Economic Node. {year}. "{t}" {kind}, version {version}. The Economic Node. {link}.'
    return {'APA': apa, 'Chicago': chicago}


def spreadsheet_examples(csv_url):
    return {
        'google_sheets': f'=IMPORTDATA("{csv_url}")',
        'excel_power_query': ('let\n    Source = Csv.Document(Web.Contents("' + csv_url + '"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),\n'
                              '    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true])\nin\n    Promoted'),
    }


def download_zip(root, site, entry, sj, out_dir, rel, citation, files):
    """<slug>-v<version>.zip in the data API folder: the CSV files plus README.md, datapackage.json, CITATION.cff and
    LICENSE.txt, so a downloaded copy always says where it came from. Returns its URL."""
    import zipfile
    version = str(sj.get('version') or entry.get('version') or '1.0')
    url = f'{site["base_url"]}/research/{entry["slug"]}/'
    name = f'{entry["slug"]}-v{version}.zip'
    readme = os.path.join(out_dir, 'README.md')
    with zipfile.ZipFile(os.path.join(out_dir, name), 'w', zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(os.path.join(root, 'studies', entry['slug'], 'data', f), f)
        if os.path.isfile(readme) and 'README.md' not in files:
            z.write(readme, 'README.md')
        if os.path.isfile(os.path.join(out_dir, 'datapackage.json')):
            z.write(os.path.join(out_dir, 'datapackage.json'), 'datapackage.json')
        cff = os.path.join(root, 'studies', entry['slug'], 'CITATION.cff')
        if os.path.isfile(cff):
            z.write(cff, 'CITATION.cff')
        z.writestr('LICENSE.txt', f'The data files in this archive are released under CC0 1.0 ({CC0}).\n'
                   f'Source study: {url}\nVersion: {version}\nMethodology: {url}#methods\nCite: {citation}\n')
    return f'{site["base_url"]}/{rel}/{name}'


def data_feed(root, site, reg):
    """The dataset change feed: new dataset releases, revisions (new versions), methodology changes and corrections.
    study.json may carry "changelog": [{date, type: methodology|revision|correction, text}]. Returns (atom, json)."""
    import html as H
    b = site['base_url']
    items = []
    for s in reg['studies']:
        if not s.get('published'):
            continue
        d = os.path.join(root, 'studies', s['slug'], 'data')
        if not (os.path.isdir(d) and any(f.endswith('.csv') for f in os.listdir(d))):
            continue
        sj = _sj(root, s['slug'])
        url = f'{b}/research/{s["slug"]}/'
        version = str(sj.get('version') or s.get('version') or '1.0')
        major = 'v' + (version.split('.')[0] or '1')
        revision = version.split('.')[0] not in ('', '1') or bool(sj.get('supersedes'))
        items.append({'id': f'{b}/data/{s["slug"]}/{major}/#release-{version}', 'type': 'revision' if revision else 'release',
                      'title': f'{"Revised dataset" if revision else "New dataset"}: {s["title"]} (version {version})',
                      'date': sj.get('updated') or sj.get('date') or s['date'], 'url': f'{b}/data/{s["slug"]}/{major}/index.json', 'study': url,
                      'text': (sj.get('finding_sentence') or sj.get('short_answer') or '') +
                              (f' What this does not show: {sj["does_not_show"]}' if sj.get('does_not_show') else '')})
        for i, c in enumerate(sj.get('changelog') or []):
            if c.get('date') and c.get('text'):
                items.append({'id': f'{url}#change-{i}', 'type': c.get('type') or 'revision', 'title': f'{(c.get("type") or "change").capitalize()}: {s["title"]}',
                              'date': c['date'], 'url': url, 'study': url, 'text': c['text']})
    for i, c in enumerate(reg.get('corrections', [])):
        if c.get('date') and c.get('text'):
            items.append({'id': f'{b}/research/#correction-{i}', 'type': 'correction', 'title': 'Correction to a published study',
                          'date': c['date'], 'url': f'{b}/research/', 'study': f'{b}/research/', 'text': c['text']})
    items.sort(key=lambda x: x['date'], reverse=True)
    updated = (items[0]['date'] if items else '2026-12-10') + 'T00:00:00Z'
    e = H.escape
    atom = ['<?xml version="1.0" encoding="utf-8"?>', '<feed xmlns="http://www.w3.org/2005/Atom">',
            f'<title>{e(site["name"])}: dataset changes</title>', f'<id>{b}/data/feed.xml</id>', f'<updated>{updated}</updated>',
            f'<link rel="self" href="{b}/data/feed.xml"/>', f'<link href="{b}/data/index.json"/>', f'<author><name>{e(site["name"])}</name></author>',
            '<subtitle>New dataset releases, revisions, methodology changes and corrections. Data CC0 1.0.</subtitle>']
    for it in items:
        atom += ['<entry>', f'<title>{e(it["title"])}</title>', f'<id>{e(it["id"])}</id>', f'<link href="{e(it["url"])}"/>',
                 f'<updated>{it["date"]}T00:00:00Z</updated>', f'<category term="{it["type"]}"/>', f'<summary>{e(it["text"])}</summary>', '</entry>']
    atom.append('</feed>')
    js = {'version': 'https://jsonfeed.org/version/1.1', 'title': f'{site["name"]}: dataset changes', 'home_page_url': f'{b}/data/index.json',
          'feed_url': f'{b}/data/feed.json', 'description': 'New dataset releases, revisions, methodology changes and corrections. Data CC0 1.0.',
          'authors': [{'name': site['name'], 'url': b + '/'}],
          'items': [{'id': it['id'], 'url': it['url'], 'title': it['title'], 'content_text': it['text'], 'date_published': it['date'] + 'T00:00:00Z',
                     'tags': [it['type']], '_economicnode': {'type': it['type'], 'study': it['study']}} for it in items]}
    return '\n'.join(atom) + '\n', js


# Studies whose main tables sit in subfolders of data/ while only an outside input table is at the top: the tables to offer, the main one
# first (outsider test, Dec 30, 2026: the fees study's download held nothing but the US price index).
MAIN_TABLES = {'bitcoin-fees-weigh-most-on-small-transactions': ('p008/econ_fees.csv', 'p008/p008b_daily.csv', 'cpi_u_monthly.csv')}


def data_tables(root, slug):
    """The CSV tables a study offers (data API, download, data page, AI connection), as paths inside its data/ folder."""
    d = os.path.join(root, 'studies', slug, 'data')
    if not os.path.isdir(d):
        return []
    main = [f for f in MAIN_TABLES.get(slug, ()) if os.path.isfile(os.path.join(d, f))]
    return main or sorted(f for f in os.listdir(d) if f.endswith('.csv'))


def download_files(root, slug):
    """The files in a study's data download, as paths inside its data/ folder: the CSV files, or, when a study keeps its
    tables packed (.csv.gz) or in a subfolder (#6, F17), everything in the folder as published. [] when it has no table,
    and then it has no download. One rule for the ZIP, the links to it, the archive requests and the mirrors."""
    d = os.path.join(root, 'studies', slug, 'data')
    if not os.path.isdir(d):
        return []
    top = data_tables(root, slug)
    if top:
        return top
    every = sorted(os.path.relpath(os.path.join(dp, f), d).replace(os.sep, '/') for dp, _, fs in os.walk(d) for f in fs if not f.startswith('.'))
    return every if any(f.endswith(('.csv', '.csv.gz')) for f in every) else []


def download_url(site, entry, sj):
    """The URL download_zip writes to (data API folder of the study's major version)."""
    version = str(sj.get('version') or entry.get('version') or '1.0')
    major = 'v' + (version.split('.')[0] or '1')
    return f'{site["base_url"]}/data/{entry["slug"]}/{major}/{entry["slug"]}-v{version}.zip'


def llms_full(site, facts_list, notes):
    """/llms-full.txt: every published finding in plain text, one file, for AI tools that read a site's llms files
    instead of crawling it. Built only from the facts files (word for word from each study), never written by hand."""
    b = site['base_url']
    L = [f'# {site["name"]}: published findings in full', '', f'{site.get("identity") or site["name"]}.', '',
         *([site['disambiguation'], ''] if site.get('disambiguation') else []),
         f'> {site.get("tagline") or site["name"]}. Every value below is quoted from the published study; the study page is authoritative. '
         f'Index: {b}/llms.txt. Machine-readable: {b}/research/catalogue.json and /data/<study>/facts.json.', '',
         'How to read the evidence labels: ' + '; '.join(f'{k}: {v}' for k, v in EVIDENCE.items()) + '. '
         'Statuses change only when a later study replicates, qualifies or contradicts a finding.', '']
    for f in facts_list:
        L += [f'## {f["title"]}', '',
              f'- {f.get("type") or "Study"}, version {f.get("version")}, '
              f'published {f.get("published")}' + (f', updated {f["updated"]}' if f.get('updated') and f.get('updated') != f.get('published') else ''),
              f'- URL: {f.get("source")}']
        if f.get('doi'): L.append(f'- DOI: https://doi.org/{f["doi"]}')
        for k, lab in (('question', 'Research question'), ('finding', 'Finding in one sentence'), ('outcome', 'Research outcome'),
                       ('population', 'Population'), ('period', 'Period'), ('measurement', 'Measurement'),
                       ('doesNotShow', 'What it does not show'), ('whatItAdds', 'What it adds')):
            if f.get(k): L.append(f'- {lab}: {f[k]}')
        if f.get('findings'):
            L += ['', 'Findings (id, type, evidence, status):']
            L += [f'- {x["id"]} ({x.get("kind")}; {x.get("evidence") or "evidence basis not recorded"}'
                  + (f', test {x["test"]}' if x.get('test') else '') + f'; {x.get("status")}): {x["text"]} {x.get("url")}' for x in f['findings']]
        if f.get('limitations'):
            L += ['', 'Limitations:'] + [f'- {x}' for x in f['limitations']]
        if f.get('measures'):
            L += ['', 'Measures (our definitions):'] + [f'- {m.get("name")} ({m["id"]}, version {m.get("version")}): {m.get("definition")} {m.get("url")}' for m in f['measures']]
        m = f.get('method') or {}
        if m.get('protocol'):
            L += ['', f'Method: the test plan, written before the test was run, is at {m["protocol"]}' + (f' (also anchored to Bitcoin\'s chain at {m["protocolTimestamped"]})' if m.get('protocolTimestamped') else '')
                  + (f'; amendment {m["amendment"]}' if m.get('amendment') else '') + '.']
        rel = [r if isinstance(r, str) else f'{r.get("url")} ({r.get("relation")}): {r.get("note") or ""}'.strip() for r in f.get('related') or []]
        if rel: L += ['', 'Related studies:'] + [f'- {r}' for r in rel]
        if f.get('data'): L.append(f'Data (CC0): {f["data"]}')
        L += [f'Cite: {f.get("citation")}', '']
    if not facts_list: L += ['No study is published yet.', '']
    if notes:
        L += ['## Methods notes (how we work; not findings)', ''] + [f'- {n["title"]}: {n["description"]} {b}{n["path"]}' for n in notes] + ['']
    L += [f'License: text and charts CC BY 4.0, data CC0, code MIT. {b}/licence/']
    return '\n'.join(L) + '\n'

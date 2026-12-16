#!/usr/bin/env python3
"""
datawrapper.py: puts our published charts on Datawrapper, so journalists can reuse them (founder, Dec 15, 2026).

  python3 tools/distribute/datawrapper.py check                      check every spec (no network)
  python3 tools/distribute/datawrapper.py sync --state <dir> [--dry-run]   create or update the charts

Each published study may have distribution/datawrapper/<slug>.toml with one [[chart]] per chart that has its own data
file (studies/<slug>/outputs/<name>.csv, the same file the page offers for download):

  [[chart]]
  file = "trend.svg"                 # the chart on the study page (its caption becomes the description)
  type = "d3-lines"                  # a Datawrapper chart type
  title = "..."                      # short headline, every word true on the page
  columns = ["year", "pct_..."]      # the CSV columns to show, first one is the axis or label column
  labels = ["Year", "..."]           # what each column is called on the chart
  notes = "..."                      # optional: e.g. that the last year is partial

A chart drawn from a bigger published file (JSON) instead names that file and picks the values the page draws:

  source = "outputs/series.json"     # a published file of the study (outputs/ or data/)
  rows = ["2012", "2013"]            # keys, one table row each ({row} in a column path) ...
  row_labels = ["2012", "2013"]      #   ... optional: what each row is called (default: the key)
  rows = "sensitivity.specs"         # ... or a list in the file: one row per element, paths relative to it
  columns = ["{label}", "value_all.{row}.A"]   # dotted paths; "@data/x.json:path" reads another published file;
                                     #   a list step "k=v&k2=v2" picks the one element matching those fields
  value_labels = {primary6 = "..."}  # optional: words for coded text values
  scale = 100                        # optional: multiply numbers (shares as percent); digits = 3 decimals by default;
                                     #   either may be a list, one per column
  rows = [{key = "2026", label = "2026*", columns = [...]}]   # a row may name its own column paths
  blank = ["path.of.a.value"]        # optional: values the page leaves out (say why in notes) are left empty

The data uploaded is exactly those published values (only scaled and rounded as stated); nothing is computed here. Every chart carries the
study as its source, the credit "The Economic Node" and the CC BY 4.0 licence. Records (chart id, public URL, a hash of
what was sent) live on the distribution-log branch under datawrapper/, so a chart is created once and updated only when
its data or text change. Datawrapper's River has no API, and the founder chose not to add charts there by hand (Dec 15,
2026), so the charts are public Datawrapper pages with "Get the data", image download and embed code.

Switch: the secret DATAWRAPPER_TOKEN (no token: nothing runs). Off: variable DATAWRAPPER_ENABLED=false.
"""
import argparse, csv, hashlib, io, json, os, re, sys, tomllib, urllib.error, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postqueue as q

SPECS = os.path.join(q.ROOT, 'distribution', 'datawrapper')
API = 'https://api.datawrapper.de/v3'
TYPES = {'d3-lines', 'd3-bars', 'd3-bars-split', 'd3-bars-grouped', 'grouped-column-chart', 'column-chart',
         'd3-dot-plot', 'd3-area', 'tables'}
CREDIT = 'The Economic Node'
LICENCE = 'CC BY 4.0'


def published():
    with open(os.path.join(q.ROOT, 'studies.json')) as f:
        reg = json.load(f)
    return {s['slug']: s for s in (reg['studies'] if isinstance(reg, dict) else reg) if s.get('published')}


def study_json(slug):
    with open(os.path.join(q.ROOT, 'studies', slug, 'study.json')) as f:
        return json.load(f)


def load_specs():
    out = {}
    if not os.path.isdir(SPECS):
        return out
    for fn in sorted(os.listdir(SPECS)):
        if fn.endswith('.toml'):
            with open(os.path.join(SPECS, fn), 'rb') as f:
                out[fn[:-5]] = tomllib.load(f).get('chart', [])
    return out


class SpecError(Exception):
    pass


def _load_source(slug, rel, cache):
    rel = rel.strip('/')
    if not (rel.startswith('outputs/') or rel.startswith('data/')) or '..' in rel.split('/'):
        raise SpecError(f'source {rel} must be a published file under outputs/ or data/')
    if rel not in cache:
        path = os.path.join(q.ROOT, 'studies', slug, rel)
        if not os.path.isfile(path):
            raise SpecError(f'no published file {rel}')
        with open(path, encoding='utf-8') as f:
            cache[rel] = json.load(f)
    return cache[rel]


def _walk(obj, path):
    for step in [p for p in path.split('.') if p != ''] if path else []:
        if isinstance(obj, list):
            if '=' in step:
                want = dict(kv.split('=', 1) for kv in step.split('&'))
                hits = [e for e in obj if isinstance(e, dict) and all(str(e.get(k)) == v for k, v in want.items())]
                if len(hits) != 1:
                    raise SpecError(f'{path}: {len(hits)} elements match {step}')
                obj = hits[0]
            elif step.isdigit() and int(step) < len(obj):
                obj = obj[int(step)]
            else:
                raise SpecError(f'{path}: no element {step}')
        elif isinstance(obj, dict) and step in obj:
            obj = obj[step]
        else:
            raise SpecError(f'{path}: no key {step}')
    if isinstance(obj, (dict, list)) or obj is None:
        raise SpecError(f'{path}: not a single value')
    return obj


def _per_col(chart, key, i, default):
    v = chart.get(key, default)
    return v[i] if isinstance(v, list) else v


def _cell(v, chart, i):
    if isinstance(v, bool):
        return str(v).lower()
    if isinstance(v, (int, float)):
        v = v * _per_col(chart, 'scale', i, 1)
        return f'{v:.{_per_col(chart, "digits", i, 3)}f}'
    return chart.get('value_labels', {}).get(v, v)


def json_rows(slug, chart):
    """Rows of a chart drawn from a published JSON file: the values at the listed paths, nothing derived."""
    cache = {}
    src = _load_source(slug, chart['source'], cache)
    out = []
    if isinstance(chart.get('rows'), str):
        items = _walk_list(src, chart['rows'])
        for el in items:
            out.append([_cell(_walk(el, c), chart, i) for i, c in enumerate(chart['columns'])])
        return out
    rows = chart.get('rows', [])
    if not rows:
        raise SpecError('rows missing')
    names = chart.get('row_labels', [r.get('label', r.get('key')) if isinstance(r, dict) else str(r) for r in rows])
    if len(names) != len(rows):
        raise SpecError('row_labels and rows must match')
    blank = set(chart.get('blank', []))
    for r, name in zip(rows, names):
        key, cols = (str(r['key']), r['columns']) if isinstance(r, dict) else (str(r), chart['columns'])
        if len(cols) != len(chart['columns']):
            raise SpecError(f'row {key}: needs {len(chart["columns"])} columns')
        row = []
        for i, c in enumerate(cols):
            if c == '{label}':
                row.append(name)
                continue
            obj, path = src, c
            if c.startswith('@'):
                rel, path = c[1:].split(':', 1)
                obj = _load_source(slug, rel, cache)
            path = path.replace('{row}', key)
            v = _walk(obj, path)          # always resolved, so a blanked cell still points at a real value
            row.append('' if path in blank else _cell(v, chart, i))
        out.append(row)
    return out


def _walk_list(src, path):
    obj = src
    for step in path.split('.'):
        if not isinstance(obj, dict) or step not in obj:
            raise SpecError(f'{path}: no key {step}')
        obj = obj[step]
    if not isinstance(obj, list) or not obj:
        raise SpecError(f'{path}: not a list')
    return obj


def chart_csv(slug, chart):
    """The chart's data: exactly the listed columns of its published CSV (or values of its published JSON file),
    with the labels as header."""
    if 'source' in chart:
        out = io.StringIO()
        w = csv.writer(out, lineterminator='\n')
        w.writerow(chart['labels'])
        w.writerows(json_rows(slug, chart))
        return out.getvalue()
    path = os.path.join(q.ROOT, 'studies', slug, 'outputs', os.path.splitext(chart['file'])[0] + '.csv')
    with open(path, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    out = io.StringIO()
    w = csv.writer(out, lineterminator='\n')
    w.writerow(chart['labels'])
    for r in rows:
        w.writerow([r[c] for c in chart['columns']])
    return out.getvalue()


def check_chart(slug, chart, sj):
    E = []
    for k in ('file', 'type', 'title', 'columns', 'labels'):
        if k not in chart:
            E.append(f'{chart.get("file", "?")}: missing {k}')
    if E:
        return E
    if chart['type'] not in TYPES:
        E.append(f'{chart["file"]}: type {chart["type"]} is not one we use ({", ".join(sorted(TYPES))})')
    if len(chart['columns']) != len(chart['labels']) or len(chart['columns']) < 2:
        E.append(f'{chart["file"]}: columns and labels must match, at least two')
    if chart['file'] not in {c['file'] for c in sj.get('charts', [])}:
        E.append(f'{chart["file"]}: not a chart on the study page')
    path = os.path.join(q.ROOT, 'studies', slug, 'outputs', os.path.splitext(chart['file'])[0] + '.csv')
    if 'source' in chart:
        try:
            json_rows(slug, chart)
        except (SpecError, ValueError) as e:
            E.append(f'{chart["file"]}: {e}')
    elif not os.path.isfile(path):
        E.append(f'{chart["file"]}: no published data file {os.path.basename(path)}')
    else:
        with open(path, newline='', encoding='utf-8') as f:
            head = next(csv.reader(f), [])
        E += [f'{chart["file"]}: column {c} is not in the data' for c in chart['columns'] if c not in head]
    for text in (chart['title'], chart.get('notes', '')):
        stripped = q.URL_RE.sub(' ', text)
        for pat, why in q.FORBIDDEN:
            if re.search(pat, stripped, re.I):
                E.append(f'{chart["file"]}: wording: {why}')
    return E


def check():
    pub, errs = published(), []
    for slug, charts in load_specs().items():
        if slug not in pub:
            errs.append(f'{slug}: not a published study')
            continue
        sj = study_json(slug)
        for c in charts:
            errs += [f'{slug}: {e}' for e in check_chart(slug, c, sj)]
    for e in errs:
        print('ERROR', e)
    print(f'datawrapper: {sum(len(v) for v in load_specs().values())} chart spec(s), {"FAILED" if errs else "ok"}')
    return 1 if errs else 0


def payload(slug, chart, sj, site_base):
    caption = next(c for c in sj['charts'] if c['file'] == chart['file']).get('caption', '')
    url = f'{site_base}/research/{slug}/'
    meta = {'describe': {'intro': caption, 'source-name': f'{CREDIT}, "{sj["title"]}" ({LICENCE})',
                         'source-url': url, 'byline': CREDIT},
            'annotate': {'notes': chart.get('notes', '')},
            'publish': {'blocks': {'get-the-data': True, 'download-image': True, 'embed': True}}}
    return {'title': chart['title'], 'type': chart['type'], 'metadata': meta}, chart_csv(slug, chart)


def call(method, path, token, body=None, ctype='application/json'):
    data = None if body is None else (body.encode() if isinstance(body, str) else json.dumps(body).encode())
    req = urllib.request.Request(API + path, data=data, method=method,
                                 headers={'Authorization': f'Bearer {token}', 'Content-Type': ctype})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            txt = r.read().decode()
            return json.loads(txt) if txt.strip() else {}
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'{method} {path}: HTTP {e.code} {e.read()[:300]!r}')


def sync(state, dry_run=False):
    token = os.environ.get('DATAWRAPPER_TOKEN', '').strip()
    if os.environ.get('DATAWRAPPER_ENABLED', '').strip().lower() == 'false':
        print('DATAWRAPPER_ENABLED is false: nothing done.')
        return 0
    if not token and not dry_run:
        print('No DATAWRAPPER_TOKEN: nothing done.')
        return 0
    with open(os.path.join(q.ROOT, 'site.json')) as f:
        base = json.load(f)['base_url'].rstrip('/')
    pub, failed = published(), 0
    for slug, charts in load_specs().items():
        if slug not in pub:
            continue
        sj = study_json(slug)
        for chart in charts:
            if check_chart(slug, chart, sj):
                print(f'[{slug}/{chart.get("file")}] spec has errors: skipped (run check)')
                failed += 1
                continue
            meta, data = payload(slug, chart, sj, base)
            digest = hashlib.sha256(json.dumps([meta, data], sort_keys=True).encode()).hexdigest()
            rec_path = os.path.join(state, 'datawrapper', slug, os.path.splitext(chart['file'])[0] + '.json')
            rec = json.load(open(rec_path)) if os.path.isfile(rec_path) else {}
            if rec.get('sha256') == digest:
                continue
            action = 'update' if rec.get('id') else 'create'
            if dry_run:
                print(f'[{slug}/{chart["file"]}] would {action}')
                continue
            try:
                cid = rec.get('id') or call('POST', '/charts', token, {'title': meta['title'], 'type': meta['type']})['id']
                call('PATCH', f'/charts/{cid}', token, meta)
                call('PUT', f'/charts/{cid}/data', token, data, 'text/csv')
                pubd = call('POST', f'/charts/{cid}/publish', token)
                public = (pubd.get('data') or {}).get('publicUrl') or pubd.get('url') or rec.get('public_url', '')
            except Exception as e:
                print(f'[{slug}/{chart["file"]}] FAILED: {e}')
                failed += 1
                continue
            os.makedirs(os.path.dirname(rec_path), exist_ok=True)
            with open(rec_path, 'w') as f:
                json.dump({'id': cid, 'public_url': public, 'sha256': digest, 'study': slug, 'file': chart['file']}, f, indent=1)
                f.write('\n')
            print(f'[{slug}/{chart["file"]}] {action}d: {public}')
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('command', choices=['check', 'sync'])
    ap.add_argument('--state')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    if a.command == 'check':
        return check()
    return sync(a.state or 'state', a.dry_run)


if __name__ == '__main__':
    sys.exit(main())

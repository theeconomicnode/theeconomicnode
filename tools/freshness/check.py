#!/usr/bin/env python3
"""
check.py: the weekly freshness check for published studies. It reruns each study's FROZEN analysis code, unchanged and
hash-checked, on the scan-2 tables extended with the weekly refresh through the last complete UTC week, and compares
every headline number its protocol names with the published value, against the protocol's own freshness tolerance.

Published charts and results never change because of this check (founder decision, December 10, 2026). The check only
detects. When a number moves beyond its tolerance, or an outcome class changes, the founder is alerted that the study
may need reassessment; an updated chart or a new version is published only after review, through a pull request the
founder merges.

  python3 tools/freshness/check.py --research ../research [studies/<slug> ...] [--report FILE] [--json FILE]
      Check every published study with a "freshness" block (or the ones named). Writes nothing into the site.
      Exit 0: all within tolerance (or nothing new to check). 2: reassessment needed. 1: error.

  python3 tools/freshness/check.py --research ../research --apply studies/<slug>
      For a pull request that someone will review: the publication of a study (pipeline-plan: data current within a
      week) or a reviewed revision. Writes the refreshed aggregates and status into studies/<slug>/data/latest/ and
      regenerates outputs/ with the study's code/rebuild.py. Never run unattended.

--research is a checkout of the private repository theeconomicnode/research. In check mode nothing from it is
written anywhere except the report. In --apply mode only what a study package already publishes leaves it: the
aggregates the study's own export script writes, the headline numbers, and the dates and block heights of the data.

Steps (contract: tools/freshness/README.md):
  1. Chain the data: data/scan2/ then every data/refresh/<date>/ whose block range starts right after the previous one
     ends (a gap or overlap stops the chain there and is reported). Every SHA256SUMS is checked.
  2. Merge the tables the study needs by summing every metric over its key (every scan value is a sum, so a UTC day
     split between two runs adds up exactly). The newest block's day is partial and never used: the data end on the
     last Sunday before it ("data through").
  3. Run the frozen script, byte-identical to the hash in study.json, in an isolated interpreter with a scrubbed
     environment.
  4. Compare each headline number and outcome class with the study's published confirmatory results.
"""
import argparse, csv, datetime as dt, glob, hashlib, json, os, re, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Key columns of every econ_scan.py table (research repo scan2-schema.md); every other column is a summed metric.
KEYS = {
    'econ_hourly': ('day', 'hour', 'size'), 'econ_shape': ('day', 'shape', 'size'), 'econ_fees': ('day', 'size'),
    'econ_coins': ('day', 'band'), 'econ_lead3': ('month', 'lead3'), 'econ_feehour': ('day', 'hour'),
    'econ_script': ('month', 'kind'), 'econ_block': ('day',), 'econ_vintage': ('month', 'created_height'),
    'econ_ln': ('month', 'kind'), 'econ_dust': ('day',), 'econ_large': ('day',), 'econ_feeint': ('month', 'feerate'),
    'econ_policy': ('month', 'kind'),
}
# Not aggregates: refuse an export that contains any of these.
LEAK = [(r'\b[0-9a-fA-F]{32,}\b', 'long hex string (txid, hash or key)'),
        (r'\b(bc1[ac-hj-np-z02-9]{11,71}|[13][a-km-zA-HJ-NP-Z1-9]{25,34})\b', 'Bitcoin address'),
        (r'\b(?:\d{1,3}\.){3}\d{1,3}\b', 'IP address'), (r'/home/|osuser|\.scanner_rpc|rpcpassword', 'machine detail'),
        (r'[xyzt]pub[1-9A-HJ-NP-Za-km-z]{20,}', 'extended key')]
MAX_EXPORT_BYTES = 5_000_000


class Fail(Exception):
    pass


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def check_sums(folder):
    """Every file listed in SHA256SUMS must match. A folder without SHA256SUMS is refused."""
    p = os.path.join(folder, 'SHA256SUMS')
    if not os.path.isfile(p):
        raise Fail(f'{os.path.basename(folder)}: no SHA256SUMS')
    for line in open(p, encoding='utf-8').read().splitlines():
        if not line.strip():
            continue
        want, name = line.split(None, 1)
        name = name.lstrip('*').strip()
        f = os.path.join(folder, name)
        if os.path.isfile(f) and sha256(f) != want:
            raise Fail(f'{os.path.basename(folder)}/{name}: sha256 does not match SHA256SUMS')


def chain(research):
    """[(label, folder, start, end)] from scan 2 through every contiguous weekly refresh; plus notes on what was skipped."""
    base = os.path.join(research, 'data', 'scan2')
    info = json.load(open(os.path.join(base, 'run_info.json')))
    check_sums(base)
    runs, notes = [('scan2', base, int(info['start']), int(info['end']))], []
    for folder in sorted(glob.glob(os.path.join(research, 'data', 'refresh', '*', ''))):
        folder = folder.rstrip('/')
        label = 'refresh/' + os.path.basename(folder)
        ri = os.path.join(folder, 'run_info.json')
        if not os.path.isfile(ri):
            notes.append(f'{label}: no run_info.json (skipped; incomplete push?)')
            continue
        r = json.load(open(ri))
        if int(r.get('every', 1)) != 1:
            notes.append(f'{label}: every={r.get("every")} is not a full scan (skipped)')
            continue
        if int(r['start']) != runs[-1][3] + 1:
            notes.append(f'{label}: starts at block {r["start"]}, expected {runs[-1][3] + 1}. Chain stopped here; '
                         'this and later refresh folders are not used until the gap or overlap is fixed.')
            break
        check_sums(folder)
        runs.append((label, folder, int(r['start']), int(r['end'])))
    return runs, notes


def read_table(path, keys):
    with open(path, newline='', encoding='utf-8') as f:
        rd = csv.DictReader(f)
        cols = rd.fieldnames or []
        missing = [k for k in keys if k not in cols]
        if missing:
            raise Fail(f'{path}: missing key column(s) {missing}')
        for row in rd:
            yield cols, row


def merge(table, runs, out_dir):
    """Sums every metric over the table's key across all runs and writes the table in econ_scan.py's own layout."""
    keys = KEYS[table]
    acc, metrics = {}, set()
    for label, folder, _, _ in runs:
        p = os.path.join(folder, table + '.csv')
        if not os.path.isfile(p):
            if label == 'scan2':
                raise Fail(f'scan2 has no {table}.csv')
            continue  # a short refresh can lack rows for a table; nothing to add
        for cols, row in read_table(p, keys):
            k = tuple(row[c] for c in keys)
            d = acc.setdefault(k, {})
            for c in cols:
                if c in keys:
                    continue
                metrics.add(c)
                v = row[c]
                d[c] = d.get(c, 0) + (int(v) if re.fullmatch(r'-?\d+', v) else float(v))
    mcols = sorted(metrics)
    with open(os.path.join(out_dir, table + '.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(list(keys) + mcols)
        for k in sorted(acc, key=sort_key):
            w.writerow(list(k) + [acc[k].get(c, 0) for c in mcols])


def sort_key(k):
    return tuple((0, int(x), '') if re.fullmatch(r'\d+', x) else (1, 0, x) for x in k)


def last_block_day(runs):
    """The UTC day of the newest block in the chain: the last day in the newest run's econ_block.csv."""
    p = os.path.join(runs[-1][1], 'econ_block.csv')
    days = [row['day'] for _, row in read_table(p, ('day',))]
    if not days:
        raise Fail(f'{runs[-1][0]}: econ_block.csv is empty')
    return dt.date.fromisoformat(max(days))


def data_through(runs):
    """Last Sunday on or before the last COMPLETE day (the newest block's day is partial)."""
    last_complete = last_block_day(runs) - dt.timedelta(days=1)
    return last_complete - dt.timedelta(days=(last_complete.weekday() + 1) % 7)


def get_path(obj, path):
    for part in path.split('.'):
        if isinstance(obj, list):
            obj = obj[int(part)]
        elif isinstance(obj, dict) and part in obj:
            obj = obj[part]
        else:
            raise Fail(f'results have no "{path}" (stopped at "{part}")')
    return obj


def compare(h, frozen, fresh):
    tol = h['tolerance']
    out = {'name': h['name'], 'label': h['label'], 'protocol': h.get('protocol', ''), 'published': frozen,
           'latest': fresh, 'tolerance': tol}
    if not isinstance(frozen, (int, float)) or not isinstance(fresh, (int, float)):
        out.update(within=False, note='not a number')
        return out
    diff = fresh - frozen
    if 'relative' in tol:
        rel = diff / abs(frozen) if frozen else (0.0 if diff == 0 else float('inf'))
        out['change_relative'] = round(rel, 6)
        out['within'] = abs(rel) <= tol['relative']
    elif 'absolute' in tol:
        out['change_absolute'] = round(diff, 12)
        out['within'] = abs(diff) <= tol['absolute']
    else:
        raise Fail(f'headline {h["name"]}: tolerance needs "relative" or "absolute"')
    return out


def scrubbed_env():
    keep = {'PATH': os.environ.get('PATH', '/usr/bin:/bin'), 'PYTHONHASHSEED': '0', 'TZ': 'UTC', 'LC_ALL': 'C.UTF-8',
            'SOURCE_DATE_EPOCH': '0'}
    return keep  # no proxies, tokens or home directory: the frozen code needs none of them


def fill(args, values):
    return [str(a).format(**values) for a in args]


def scan_text(path, allow=()):
    hits = []
    for root, _, fs in os.walk(path):
        for f in fs:
            p = os.path.join(root, f)
            t = open(p, encoding='utf-8', errors='ignore').read()
            for pat, what in LEAK:
                for m in re.finditer(pat, t):
                    if m.group(0).lower() in allow:
                        continue  # a hash the study itself publishes (protocol, script, data files)
                    hits.append(f'{os.path.relpath(p, path)}: {what} "{m.group(0)[:16]}"')
                    break
    return hits


def dir_size(path):
    return sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(path) for f in fs)


def check_study(study_dir, research, runs, work, apply=False):
    sj = json.load(open(os.path.join(study_dir, 'study.json'), encoding='utf-8'))
    fr = sj['freshness']
    slug = sj['slug']
    frozen = fr['frozen']
    through = data_through(runs)
    base = {'slug': slug, 'title': sj['title'], 'version': sj.get('version')}
    if through <= dt.date.fromisoformat(frozen['end_day']):
        return dict(base, skipped=f'no complete week after the frozen range yet (data would end {through}, '
                    f'frozen range ends {frozen["end_day"]})')

    # 1-2. merged tables
    tmp = tempfile.mkdtemp(dir=work, prefix=slug + '-')
    econ = os.path.join(tmp, 'econ')
    os.makedirs(econ)
    for t in fr['tables']:
        if t not in KEYS:
            raise Fail(f'{slug}: unknown table {t}')
        merge(t, runs, econ)
    price = os.path.join(research, 'data', 'prices', 'price_close.json')
    for _, folder, _, _ in reversed(runs[1:]):
        if os.path.isfile(os.path.join(folder, 'price_close.json')):
            price = os.path.join(folder, 'price_close.json')
            break

    # 3. the frozen script, unchanged
    script = os.path.join(study_dir, fr['script'])
    got = sha256(script)
    if got != fr['script_sha256']:
        raise Fail(f'{slug}: {fr["script"]} sha256 {got[:12]}… is not the frozen {fr["script_sha256"][:12]}…; '
                   'the frozen code may never change (an amendment is a new, timestamped file)')
    out_json = os.path.join(tmp, 'results.json')
    vals = {'DIR': econ, 'END_DAY': through.isoformat(), 'END_HEIGHT': runs[-1][3], 'OUT': out_json, 'PRICE': price,
            'TMP': tmp}
    r = subprocess.run([sys.executable, '-I', script] + fill(fr['args'], vals), cwd=tmp, env=scrubbed_env(),
                       capture_output=True, text=True, timeout=3600)
    if r.returncode != 0:
        raise Fail(f'{slug}: frozen script failed ({r.returncode}): {r.stderr.strip()[-800:]}')
    fresh = json.load(open(out_json))
    published = json.load(open(os.path.join(study_dir, frozen['results'])))

    # 4. tolerance and outcome classes
    heads = [compare(h, get_path(published, h['path']), get_path(fresh, h['path'])) for h in fr['headline']]
    outs = []
    for o in fr.get('outcomes', []):
        a, b = get_path(published, o['path']), get_path(fresh, o['path'])
        outs.append({'name': o['name'], 'label': o.get('label', o['name']), 'published': a, 'latest': b, 'unchanged': a == b})
    status = {'data_through': through.isoformat(), 'block_start': runs[0][2], 'block_end': runs[-1][3],
              'frozen_end_day': frozen['end_day'], 'frozen_end_height': frozen['end_height'],
              'runs': [{'data': lab, 'start': s, 'end': e} for lab, _, s, e in runs],
              'script': fr['script'], 'script_sha256': got, 'headline': heads, 'outcomes': outs,
              'within_tolerance': all(h['within'] for h in heads) and all(o['unchanged'] for o in outs)}
    if apply:
        write_latest(study_dir, sj, fr, fresh, published, status, vals, tmp)
    shutil.rmtree(tmp, ignore_errors=True)
    return dict(base, status=status)


def write_latest(study_dir, sj, fr, fresh, published, status, vals, tmp):
    """--apply only: the refreshed aggregates, for a pull request someone reviews."""
    slug = sj['slug']
    stage = os.path.join(tmp, 'latest')
    os.makedirs(stage)
    with open(os.path.join(stage, 'results.json'), 'w', encoding='utf-8') as f:
        json.dump({k: v for k, v in fresh.items() if k != 'run_utc'}, f, indent=1, sort_keys=True, default=str)
        f.write('\n')
    if fr.get('export'):
        vals = dict(vals, RESULTS=vals['OUT'], LATEST=stage)
        args = fr.get('export_args', ['--dir', '{DIR}', '--results', '{RESULTS}', '--end-day', '{END_DAY}', '--out', '{LATEST}'])
        r = subprocess.run([sys.executable, '-I', os.path.join(study_dir, fr['export'])] + fill(args, vals), cwd=tmp,
                           env=scrubbed_env(), capture_output=True, text=True, timeout=1800)
        if r.returncode != 0:
            raise Fail(f'{slug}: export script failed: {r.stderr.strip()[-800:]}')
    with open(os.path.join(stage, 'status.json'), 'w', encoding='utf-8') as f:
        json.dump(status, f, indent=1, sort_keys=True)
        f.write('\n')
    allow = {h.lower() for h in re.findall(r'[0-9a-fA-F]{32,}', json.dumps(sj) + json.dumps(published))}
    hits = scan_text(stage, allow)
    if hits:
        raise Fail(f'{slug}: refreshed output is not purely aggregate, nothing written:\n  ' + '\n  '.join(hits[:10]))
    if dir_size(stage) > MAX_EXPORT_BYTES:
        raise Fail(f'{slug}: refreshed output is {dir_size(stage):,} bytes (limit {MAX_EXPORT_BYTES:,})')
    dest = os.path.join(study_dir, 'data', 'latest')
    if os.path.isdir(dest):
        shutil.rmtree(dest)
    shutil.copytree(stage, dest)
    rebuild_outputs(study_dir)


def rebuild_outputs(study_dir):
    """outputs/ is only ever written by code/rebuild.py (tools/STUDY-PACKAGE.md); regenerate it the way CI checks it."""
    with tempfile.TemporaryDirectory() as t:
        out = os.path.join(t, 'out')
        os.makedirs(out)
        r = subprocess.run([sys.executable, '-I', os.path.join(study_dir, 'code', 'rebuild.py'), out],
                           cwd=study_dir, env=scrubbed_env(), capture_output=True, text=True, timeout=1800)
        if r.returncode != 0:
            raise Fail(f'{study_dir}: code/rebuild.py failed: {r.stderr.strip()[-800:]}')
        dest = os.path.join(study_dir, 'outputs')
        if os.path.isdir(dest):
            shutil.rmtree(dest)
        shutil.copytree(out, dest)


def studies_to_check(targets):
    reg = {s['slug']: s for s in json.load(open(os.path.join(ROOT, 'studies.json')))['studies']}
    dirs = targets or sorted(glob.glob(os.path.join(ROOT, 'studies', '*', '')))
    out = []
    for d in dirs:
        d = d.rstrip('/')
        p = os.path.join(d, 'study.json')
        if not os.path.isfile(p):
            continue
        sj = json.load(open(p, encoding='utf-8'))
        if 'freshness' not in sj:
            if targets:
                raise Fail(f'{d}: study.json has no "freshness" block')
            continue
        if not targets and not (reg.get(sj['slug']) or {}).get('published'):
            continue  # weekly run: published studies only; a study being prepared is checked by naming it
        out.append(d)
    return out


def fmt_num(v):
    return f'{v:.4g}' if isinstance(v, float) else str(v)


def report_md(results, notes, through):
    flagged = [r for r in results if r.get('status') and not r['status']['within_tolerance']]
    errors = [r for r in results if r.get('error')]
    L = [f'# Freshness check, data through {through}', '']
    if flagged:
        L += ['**Reassessment needed:** ' + ', '.join(r['title'] for r in flagged) + '. A headline number moved beyond '
              'the tolerance its protocol set, or an outcome class changed. Nothing on the site has changed. Next: the '
              'research lead reviews the study through the pipeline (what moved, why, whether it is a data artefact) and '
              'recommends to the founder whether a reviewed new version or a revised chart is needed.', '']
    elif errors:
        L += ['**The check could not run for every study** (see errors below). Nothing on the site has changed.', '']
    else:
        L += ['All published studies with a freshness block are within their protocols\' tolerances. Nothing to do.', '']
    for r in results:
        L.append(f'## {r["title"]}' + (f' (v{r["version"]})' if r.get('version') else ''))
        if r.get('skipped'):
            L += [f'Not checked: {r["skipped"]}.', '']
            continue
        if r.get('error'):
            L += [f'**Error:** {r["error"]}', '']
            continue
        s = r['status']
        L += [f'Data through {s["data_through"]} (blocks {s["block_start"]:,}–{s["block_end"]:,}); the published result '
              f'uses data through {s["frozen_end_day"]} (block {s["frozen_end_height"]:,}).', '',
              '| Headline number | Published | Latest | Change | Tolerance | |', '|---|---|---|---|---|---|']
        for h in s['headline']:
            ch = h.get('change_relative')
            ch = f'{ch:+.1%}' if ch is not None else fmt_num(h.get('change_absolute', ''))
            tol = h['tolerance']
            tol = f'±{tol["relative"]:.0%}' if 'relative' in tol else f'±{tol["absolute"]}'
            L.append(f'| {h["label"]} | {fmt_num(h["published"])} | {fmt_num(h["latest"])} | {ch} | {tol} | '
                     f'{"within" if h["within"] else "**BEYOND**"} |')
        for o in s['outcomes']:
            L.append(f'| Outcome: {o["label"]} | {o["published"]} | {o["latest"]} | | must not change | '
                     f'{"unchanged" if o["unchanged"] else "**CHANGED**"} |')
        L.append('')
    if notes:
        L += ['## Data notes', ''] + [f'- {n}' for n in notes] + ['']
    return '\n'.join(L) + '\n'


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('studies', nargs='*')
    ap.add_argument('--research', required=True, help='checkout of theeconomicnode/research')
    ap.add_argument('--report', help='write the Markdown report here')
    ap.add_argument('--json', help='write the machine-readable result here')
    ap.add_argument('--apply', action='store_true', help='write data/latest/ into the named study (reviewed PR only)')
    a = ap.parse_args(argv)
    if a.apply and len(a.studies) != 1:
        sys.exit('--apply takes exactly one study folder')
    try:
        dirs = studies_to_check([os.path.abspath(s) for s in a.studies])
        if not dirs:
            msg = 'No published study has a "freshness" block yet. Nothing to check.'
            print(msg)
            if a.report:
                open(a.report, 'w').write(msg + '\n')
            if a.json:
                json.dump({'reassessment_needed': [], 'errors': [], 'studies': []}, open(a.json, 'w'), indent=1)
            return 0
        runs, notes = chain(a.research)
        through = data_through(runs)
    except Fail as e:
        print('ERROR:', e, file=sys.stderr)
        return 1
    print('Data chain: ' + ', '.join(f'{lab} {s}-{e}' for lab, _, s, e in runs) + f'; data through {through}')
    stale = (dt.date.today() - through).days > 14
    if stale:
        notes.append(f'The newest data end {through}, more than 14 days ago: the weekly refresh on the PC seems to have '
                     'stopped (node and scans thread).')
    for n in notes:
        print('note:', n)
    results = []
    with tempfile.TemporaryDirectory() as work:
        for d in dirs:
            try:
                results.append(check_study(d, a.research, runs, work, apply=a.apply))
            except Fail as e:
                results.append({'slug': os.path.basename(d), 'title': os.path.basename(d), 'error': str(e)})
    for r in results:
        print(r['slug'] + ': ' + (r.get('skipped') or r.get('error') or
              ('within tolerance' if r['status']['within_tolerance'] else 'REASSESSMENT NEEDED')))
    flagged = [r['slug'] for r in results if r.get('status') and not r['status']['within_tolerance']]
    errors = [r['slug'] for r in results if r.get('error')]
    if a.report:
        open(a.report, 'w', encoding='utf-8').write(report_md(results, notes, through))
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as f:
            json.dump({'data_through': through.isoformat(), 'refresh_stale': stale, 'reassessment_needed': flagged, 'errors': errors,
                       'notes': notes, 'studies': results}, f, indent=1, sort_keys=True)
    if flagged:
        return 2
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

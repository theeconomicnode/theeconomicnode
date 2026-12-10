#!/usr/bin/env python3
"""
ledger_check.py: checks the public protocol ledger (protocol-ledger/). Read-only, except `add`.

  python3 tools/ledger_check.py                     format, proofs and hashes (no network)
  python3 tools/ledger_check.py --online            also verify every proof against the Bitcoin block it names,
                                                    using two independent public block explorers
  python3 tools/ledger_check.py --base origin/main  also check that the ledger was only appended to
  python3 tools/ledger_check.py add <file.ots> --submitted 2026-12-09T14:27Z
                                                    copy an upgraded proof in and append its row

The ledger lists only a protocol's SHA-256, its OpenTimestamps proof and dates: never a title, study number or
status (decision #82). An entry is added only once its proof carries a Bitcoin block attestation, so every listed
entry is independently timestamped; pending proofs stay off the ledger. Rows are never edited, reordered or removed,
and a listed proof file never changes.

Columns of ledger.csv:
  sha256          SHA-256 of the frozen file (a protocol, an amendment or a manifest of several files)
  submitted_utc   when the proof was submitted to the OpenTimestamps calendars, from our freeze record
  proof           path of the proof, proofs/<sha256>.ots
  bitcoin_block   height of the earliest Bitcoin block that attests the hash
  block_time_utc  that block's timestamp (the independent date: the hash existed no later than this)
"""
import csv, io, json, os, re, shutil, subprocess, sys, urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER_DIR = os.path.join(ROOT, 'protocol-ledger')
LEDGER = os.path.join(LEDGER_DIR, 'ledger.csv')
COLS = ['sha256', 'submitted_utc', 'proof', 'bitcoin_block', 'block_time_utc']
EXPLORERS = ['https://mempool.space/api', 'https://blockstream.info/api']
UTC = re.compile(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}Z$')


def read_proof(path):
    """Returns (file_digest_hex, [(height, merkle_root_hex_as_explorers_show_it), ...]) from an .ots file."""
    from opentimestamps.core.notary import BitcoinBlockHeaderAttestation
    from opentimestamps.core.op import OpSHA256
    from opentimestamps.core.serialize import StreamDeserializationContext
    from opentimestamps.core.timestamp import DetachedTimestampFile
    with open(path, 'rb') as f:
        dtf = DetachedTimestampFile.deserialize(StreamDeserializationContext(f))
    if not isinstance(dtf.file_hash_op, OpSHA256):
        raise ValueError('proof does not commit to a SHA-256 file hash')
    atts = sorted((a.height, msg[::-1].hex()) for msg, a in dtf.timestamp.all_attestations()
                  if isinstance(a, BitcoinBlockHeaderAttestation))
    return dtf.file_digest.hex(), atts


def _get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'ledger-check'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode()


def fetch_block(height, get=_get):
    """Block (merkle_root, time) at a height from each explorer; requires at least one answer and full agreement."""
    seen = {}
    for base in EXPLORERS:
        try:
            h = get(f'{base}/block-height/{height}').strip()
            b = json.loads(get(f'{base}/block/{h}'))
            seen[base] = (b['merkle_root'], int(b['timestamp']))
        except Exception as e:  # one explorer down is tolerated; disagreement is not
            print(f'      note: {base} unavailable for block {height} ({type(e).__name__})')
    if not seen:
        raise RuntimeError(f'no explorer answered for block {height}')
    if len(set(seen.values())) > 1:
        raise RuntimeError(f'explorers disagree about block {height}: {seen}')
    return next(iter(seen.values()))


def utc(ts):
    return datetime.fromtimestamp(ts, timezone.utc).strftime('%Y-%m-%dT%H:%MZ')


def load(text=None):
    text = open(LEDGER, encoding='utf-8').read() if text is None else text
    rows = list(csv.reader(io.StringIO(text)))
    return rows[0] if rows else [], rows[1:]


def check(online=False, base=None, get=_get):
    bad = []
    header, rows = load()
    if header != COLS:
        return [f'ledger.csv header must be: {",".join(COLS)}']
    seen = set()
    for i, r in enumerate(rows, 2):
        if len(r) != len(COLS):
            bad.append(f'line {i}: {len(r)} columns, expected {len(COLS)}')
            continue
        row = dict(zip(COLS, r))
        sha = row['sha256']
        where = f'line {i} ({sha[:12]}…)'
        if not re.fullmatch(r'[0-9a-f]{64}', sha):
            bad.append(f'{where}: sha256 must be 64 lowercase hex characters')
            continue
        if sha in seen:
            bad.append(f'{where}: duplicate entry')
        seen.add(sha)
        if not UTC.match(row['submitted_utc']):
            bad.append(f'{where}: submitted_utc must look like 2026-12-09T14:27Z')
        if row['proof'] != f'proofs/{sha}.ots':
            bad.append(f'{where}: proof must be proofs/{sha}.ots')
            continue
        path = os.path.join(LEDGER_DIR, row['proof'])
        if not os.path.exists(path):
            bad.append(f'{where}: proof file missing')
            continue
        try:
            digest, atts = read_proof(path)
        except Exception as e:
            bad.append(f'{where}: proof unreadable: {e}')
            continue
        if digest != sha:
            bad.append(f'{where}: proof is for a different file ({digest[:12]}…)')
        if not atts:
            bad.append(f'{where}: proof has no Bitcoin attestation yet (run ots upgrade; pending proofs stay off the ledger)')
            continue
        height, root = atts[0]
        if row['bitcoin_block'] != str(height):
            bad.append(f'{where}: bitcoin_block should be {height}, the earliest attesting block in the proof')
        if online:
            try:
                mr, ts = fetch_block(height, get)
            except Exception as e:
                bad.append(f'{where}: could not verify: {e}')
                continue
            if mr != root:
                bad.append(f'{where}: proof does NOT match block {height} (merkle root {mr[:12]}…, proof {root[:12]}…)')
            elif row['block_time_utc'] != utc(ts):
                bad.append(f'{where}: block_time_utc should be {utc(ts)} (block {height})')
            else:
                print(f'  verified  {sha[:12]}…  block {height}  {utc(ts)}')
        if row['block_time_utc'] and not UTC.match(row['block_time_utc']):
            bad.append(f'{where}: block_time_utc must look like 2026-12-09T15:02Z')
        if not row['block_time_utc'] and not online:
            bad.append(f'{where}: block_time_utc empty (run with --online to see the value)')
    if base:
        bad += append_only(base, rows)
    return bad


def append_only(base, rows):
    rel = os.path.relpath(LEDGER, ROOT)
    r = subprocess.run(['git', 'show', f'{base}:{rel}'], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        return []  # ledger is new on this branch
    _, old = load(r.stdout)
    if rows[:len(old)] != old:
        return ['ledger.csv: existing rows were edited, reordered or removed; the ledger is append-only']
    bad = []
    for row in old:
        p = os.path.join(os.path.relpath(LEDGER_DIR, ROOT), row[2])
        if subprocess.run(['git', 'diff', '--quiet', base, '--', p], cwd=ROOT).returncode:
            bad.append(f'{p}: a listed proof was changed; listed proofs never change')
    return bad


def add(proof, submitted):
    if not UTC.match(submitted):
        sys.exit('--submitted must look like 2026-12-09T14:27Z (UTC)')
    digest, atts = read_proof(proof)
    if not atts:
        sys.exit('This proof has no Bitcoin attestation yet. Run `ots upgrade` on it later; pending proofs stay off the ledger.')
    _, rows = load()
    if any(r[0] == digest for r in rows):
        sys.exit(f'{digest} is already on the ledger')
    dest = os.path.join(LEDGER_DIR, 'proofs', f'{digest}.ots')
    shutil.copyfile(proof, dest)
    with open(LEDGER, 'a', encoding='utf-8', newline='') as f:
        csv.writer(f, lineterminator='\n').writerow([digest, submitted, f'proofs/{digest}.ots', atts[0][0], ''])
    print(f'Added {digest} (block {atts[0][0]}). Run with --online, or let CI do it, to fill block_time_utc.')


def main(argv):
    if argv[:1] == ['add']:
        if len(argv) != 4 or argv[2] != '--submitted':
            sys.exit(__doc__)
        return add(argv[1], argv[3])
    base = argv[argv.index('--base') + 1] if '--base' in argv else None
    bad = check(online='--online' in argv, base=base)
    _, rows = load()
    for b in bad:
        print('FAIL  ' + b)
    print(f'\nLEDGER CHECK {"PASSED" if not bad else "FAILED"} ({len(rows)} entr{"y" if len(rows) == 1 else "ies"}, {len(bad)} problem(s))')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

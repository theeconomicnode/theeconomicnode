#!/usr/bin/env python3
"""collect013_odd.py: #13 CONFIRMATION collection (protocol P013-protocol.md). explore/p013/code/collect013.py with ONE
change: it keeps the CONFIRMATION half (plain SHA-256 of the script with an ODD first byte) instead of the exploration
half. Everything else is unchanged; the original docstring follows.
collect013.py: #13 EXPLORATION collection (spec explore/p013/SPEC.md, approved Dec 12, 2026).
Reads every block's outputs (getblock verbosity 2) and keeps, for receiving scripts in the EXPLORATION half only
(plain SHA-256 of the script with an even first byte), one binary record per payment:
  key (8 bytes = HMAC-SHA256(salt, script)[:8]) | block time (uint32) | sats (uint64) | type code (uint8)
written to <work>/parts/<batch>/<bucket>.bin, bucket = key[0] (256 buckets), so series can be assembled bucket by bucket.
Skipped: coinbase outputs, outputs of 1,000 sats or less, OP_RETURN, outputs of a transaction that pays the same script
twice (counted). The salt lives in <work>/SALT (0600) for the run only; series013.py deletes it and all records.
Restartable: finished 2,000-block batches (DONE marker) are skipped.
  python3 -I collect013.py --cookie ~/btc/.scanner_rpc --start 1 --end <tip-6> --workers 3 --work ~/p013
"""
import argparse, base64, collections, hashlib, hmac, json, multiprocessing as mp, os, shutil, struct, sys, time, urllib.error, urllib.request

REC = struct.Struct('<8sIQB')
TYPES = {'pubkeyhash': 1, 'scripthash': 2, 'witness_v0_keyhash': 3, 'witness_v0_scripthash': 4, 'witness_v1_taproot': 5,
         'pubkey': 6, 'multisig': 7}

def confirmation_half(script):
    return hashlib.sha256(script).digest()[0] % 2 == 1   # ODD first byte = the sealed confirmation half; never written

class RPC:
    def __init__(self, url, cookie):
        user, password = open(os.path.expanduser(cookie)).read().strip().split(':', 1)
        self.url, self.auth = url, 'Basic ' + base64.b64encode(f'{user}:{password}'.encode()).decode()
    def call(self, method, *params):
        req = urllib.request.Request(self.url, data=json.dumps({'jsonrpc': '1.0', 'id': 'p13', 'method': method, 'params': list(params)}).encode(),
                                     headers={'Content-Type': 'application/json', 'Authorization': self.auth})
        for attempt in range(5):
            try:
                with urllib.request.urlopen(req, timeout=600) as r:
                    j = json.loads(r.read())
                if j.get('error'): raise RuntimeError(j['error'])
                return j['result']
            except urllib.error.HTTPError as e:
                if e.code in (401, 403): sys.exit(f'RPC refused {method} (HTTP {e.code})')
                if attempt == 4: raise
                time.sleep(2 ** attempt)
            except Exception:
                if attempt == 4: raise
                time.sleep(2 ** attempt)

def add_block(blk, salt, files, seen):
    t = blk['time']
    for pos, tx in enumerate(blk['tx']):
        if pos == 0: continue
        outs = []
        for o in tx['vout']:
            spk = o['scriptPubKey']
            if spk.get('type') == 'nulldata': continue
            outs.append((bytes.fromhex(spk['hex']), int(round(o['value'] * 1e8)), TYPES.get(spk.get('type'), 0)))
        cnt = collections.Counter(s for s, _, _ in outs)
        for s, v, ty in outs:
            if v <= 1000: seen['small'] += 1; continue
            if cnt[s] > 1: seen['same_script_twice'] += 1; continue
            if not confirmation_half(s): seen['other_half'] += 1; continue
            k = hmac.new(salt, s, hashlib.sha256).digest()[:8]
            files[k[0]].append(REC.pack(k, t, v, ty)); seen['kept'] += 1

def worker(args):
    b0, heights, opt = args
    d = os.path.join(opt['work'], 'parts', f'{b0:07d}')
    if os.path.exists(os.path.join(d, 'DONE')): return b0
    salt = open(os.path.join(opt['work'], 'SALT'), 'rb').read()
    rpc = RPC(opt['rpc'], opt['cookie']); files = collections.defaultdict(list); seen = collections.Counter()
    for h in heights:
        add_block(rpc.call('getblock', rpc.call('getblockhash', h), 2), salt, files, seen)
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    for b, recs in files.items():
        with open(os.path.join(d, f'{b:03d}.bin'), 'wb') as f: f.write(b''.join(recs))
    json.dump(dict(seen), open(os.path.join(d, 'DONE'), 'w'))
    return b0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rpc', default='http://127.0.0.1:8332'); ap.add_argument('--cookie', required=True)
    ap.add_argument('--work', required=True); ap.add_argument('--start', type=int, required=True); ap.add_argument('--end', type=int, required=True)
    ap.add_argument('--workers', type=int, default=3); o = ap.parse_args()
    os.makedirs(os.path.join(o.work, 'parts'), exist_ok=True)
    sp = os.path.join(o.work, 'SALT')
    if not os.path.exists(sp):
        fd = os.open(sp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600); os.write(fd, os.urandom(32)); os.close(fd)
    opt = {'rpc': o.rpc, 'cookie': o.cookie, 'work': o.work}
    hs = list(range(o.start, o.end + 1)); jobs = [(hs[i], hs[i:i + 2000], opt) for i in range(0, len(hs), 2000)]
    todo = [j for j in jobs if not os.path.exists(os.path.join(o.work, 'parts', f'{j[0]:07d}', 'DONE'))]
    print(f'{len(jobs)} batches, {len(todo)} to do', flush=True)
    with mp.Pool(o.workers) as pool:
        for i, _ in enumerate(pool.imap_unordered(worker, todo), 1):
            if i % 5 == 0 or i == len(todo): print(f'  {i}/{len(todo)} batches done', flush=True)
    print('collection done', flush=True)

if __name__ == '__main__':
    main()

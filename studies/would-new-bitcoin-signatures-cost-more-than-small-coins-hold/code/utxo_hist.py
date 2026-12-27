#!/usr/bin/env python3
"""
utxo_hist.py: histogram of the unspent coin set from a Bitcoin Core `dumptxoutset` file (#159).
The Economic Node. AGGREGATES ONLY: writes counts and value by output type and value band. No txids, scripts or addresses.
Pure Python 3 standard library.

Usage: python3 -I utxo_hist.py --dump utxo.dat --out utxo_hist.csv
Writes utxo_hist.csv (type, band_lo_sats, band_hi_sats, n, sats) and utxo_hist.json (base block hash, coin count, totals).
Bands: 20 per decade, [10^(k/20), 10^((k+1)/20)) sats, k = 0..319; zero-value coins as their own row.
Self-check: the number of coins parsed must equal the count in the file header.
"""
import argparse, collections, json, math, mmap, sys

MAGIC = b'utxo\xff'


class R:
    def __init__(self, m):
        self.m, self.i = m, 0

    def take(self, n):
        b = self.m[self.i:self.i + n]
        if len(b) != n:
            raise EOFError
        self.i += n
        return b

    def u8(self):
        b = self.m[self.i]; self.i += 1; return b

    def compact(self):
        b = self.u8()
        if b < 253: return b
        n = {253: 2, 254: 4, 255: 8}[b]
        return int.from_bytes(self.take(n), 'little')

    def varint(self):        # Bitcoin Core VARINT (MSB base-128, +1 per continuation)
        n = 0
        while True:
            b = self.u8()
            n = (n << 7) | (b & 0x7f)
            if b & 0x80:
                n += 1
            else:
                return n


def decompress_amount(x):
    if x == 0:
        return 0
    x -= 1
    e = x % 10; x //= 10
    if e < 9:
        d = x % 9 + 1; x //= 9; n = x * 10 + d
    else:
        n = x + 1
    return n * 10 ** e


def script_type(r):
    size = r.varint()
    if size == 0: r.i += 20; return 'p2pkh'
    if size == 1: r.i += 20; return 'p2sh'
    if size in (2, 3, 4, 5): r.i += 32; return 'p2pk'
    ln = size - 6
    s = r.take(ln)
    if ln == 22 and s[0] == 0 and s[1] == 20: return 'p2wpkh'
    if ln == 34 and s[0] == 0 and s[1] == 32: return 'p2wsh'
    if ln == 34 and s[0] == 0x51 and s[1] == 32: return 'p2tr'
    if ln == 4 and s[0] == 0x51 and s[1] == 2: return 'p2a'      # pay-to-anchor
    if ln >= 1 and s[0] == 0x6a: return 'op_return'
    if 1 <= ln <= 5 and s[-1] == 0xae: return 'multisig'
    return 'other'


def band(v):
    if v <= 0: return -1
    return min(319, int(math.floor(math.log10(v) * 20 + 1e-9)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dump', required=True); ap.add_argument('--out', required=True)
    o = ap.parse_args()
    with open(o.dump, 'rb') as f:
        m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
        r = R(m)
        if r.take(5) != MAGIC:
            sys.exit('not a dumptxoutset file (magic bytes)')
        version = int.from_bytes(r.take(2), 'little')
        net = r.take(4).hex()
        base = r.take(32)[::-1].hex()
        count = int.from_bytes(r.take(8), 'little')
        hist = collections.Counter(); val = collections.Counter()
        parsed = total = 0
        while parsed < count:
            r.i += 32                       # txid: skipped, never stored
            n = r.compact()
            for _ in range(n):
                r.compact()                 # vout index
                r.varint()                  # height*2 + coinbase
                v = decompress_amount(r.varint())
                t = script_type(r)
                k = (t, band(v))
                hist[k] += 1; val[k] += v
                parsed += 1; total += v
            if parsed % 10_000_000 < n:
                print(f'  {parsed:,} / {count:,} coins', flush=True)
        trailing = len(m) - r.i
    with open(o.out, 'w') as f:
        f.write('type,band_lo_sats,band_hi_sats,n,sats\n')
        for (t, b) in sorted(hist):
            lo = 0 if b < 0 else 10 ** (b / 20); hi = 0 if b < 0 else 10 ** ((b + 1) / 20)
            f.write(f'{t},{lo:.6g},{hi:.6g},{hist[(t, b)]},{val[(t, b)]}\n')
    info = {'snapshot_version': version, 'network_magic': net, 'base_block_hash': base, 'coins_in_header': count,
            'coins_parsed': parsed, 'total_sats': total, 'trailing_bytes': trailing, 'check_ok': parsed == count}
    json.dump(info, open(o.out.rsplit('.', 1)[0] + '.json', 'w'), indent=1)
    print(json.dumps(info))


if __name__ == '__main__':
    main()

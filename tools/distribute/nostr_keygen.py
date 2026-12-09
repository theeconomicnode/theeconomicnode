#!/usr/bin/env python3
"""
nostr_keygen.py: makes the Nostr key for The Economic Node's account. Run it once, on your own computer.

Standard library only, nothing to install. Writes the secret key (nsec) and public key (npub) to
~/nostr-theeconomicnode.txt, readable only by you, and prints the public key. It refuses to overwrite an existing
file. The secret key is the account: whoever holds it can post as The Economic Node, and it cannot be reset.
distribution/SETUP.md has the paste-ready command and what to do with the file afterwards.
"""
import os, secrets
P = 2**256 - 2**32 - 977
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
     0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)
def add(a, b):
    if a is None: return b
    if b is None: return a
    if a[0] == b[0] and (a[1] + b[1]) % P == 0: return None
    if a == b: l = 3 * a[0] * a[0] * pow(2 * a[1], -1, P) % P
    else: l = (b[1] - a[1]) * pow(b[0] - a[0], -1, P) % P
    x = (l * l - a[0] - b[0]) % P
    return (x, (l * (a[0] - x) - a[1]) % P)
def mul(k, pt):
    r = None
    while k:
        if k & 1: r = add(r, pt)
        pt = add(pt, pt); k >>= 1
    return r
B = 'qpzry9x8gf2tvdw0s3jn54khce6mua7l'
def pm(v):
    g = [0x3b6a57b2, 0x26508e6d, 0x1ea119fa, 0x3d4233dd, 0x2a1462b3]; c = 1
    for x in v:
        t = c >> 25; c = (c & 0x1ffffff) << 5 ^ x
        for i in range(5): c ^= g[i] if (t >> i) & 1 else 0
    return c
def enc(hrp, raw):
    a = b = 0; d = []
    for x in raw:
        a = a << 8 | x; b += 8
        while b >= 5: b -= 5; d.append(a >> b & 31)
    if b: d.append(a << (5 - b) & 31)
    h = [ord(x) >> 5 for x in hrp] + [0] + [ord(x) & 31 for x in hrp]
    p = pm(h + d + [0] * 6) ^ 1
    return hrp + '1' + ''.join(B[x] for x in d + [p >> 5 * (5 - i) & 31 for i in range(6)])
while True:
    k = secrets.randbelow(N)
    if k: break
nsec = enc('nsec', k.to_bytes(32, 'big'))
npub = enc('npub', mul(k, G)[0].to_bytes(32, 'big'))
path = os.path.expanduser('~/nostr-theeconomicnode.txt')
try:
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
except FileExistsError:
    raise SystemExit(f'{path} already exists: a key was made before. Nothing was changed.')
with os.fdopen(fd, 'w') as f:
    f.write(f'NOSTR_NSEC (secret, never share): {nsec}\nnpub (public): {npub}\n')
print(f'Done. Public key (safe to share): {npub}')
print(f'Secret key saved to {path}, readable only by you.')

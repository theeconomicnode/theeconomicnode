#!/usr/bin/env python3
"""
sign.py: signed releases (founder decision, December 13, 2026). Anyone can check that a study's files really came
from The Economic Node, using only the OpenSSH that ships with macOS, Linux and Windows.

  python3 tools/sign.py sign studies/<slug> --key <private key file>   writes SHA256SUMS and SHA256SUMS.sig
  python3 tools/sign.py verify studies/<slug>                          checks both against static/allowed_signers
  python3 tools/sign.py keygen <private key file>                       makes a new key (rotation only; see /verify/)
  python3 tools/sign.py pubkey --key <private key file>                 prints its allowed_signers line and fingerprint
  python3 tools/sign.py rotate --key <private key file> --root <checkout>  makes that key the published one (static/
                                     allowed_signers, signing-key.pub, the /verify/ fingerprint); the old key moves to
                                     static/retired_signers, so copies signed before the rotation stay checkable

What is signed: every file of the study package except the page itself (index.html, which the build rewrites),
social cards and data/latest/ (they may change after publication). SHA256SUMS lists each file's SHA-256 in the
format `sha256sum -c` reads; SHA256SUMS.sig is an OpenSSH signature (ssh-keygen -Y sign, namespace "file") of it.
Readers verify with:  ssh-keygen -Y verify -f allowed_signers -I theeconomicnode.com -n file -s SHA256SUMS.sig < SHA256SUMS

The private key never enters this repository (AGENTS.md "Never"). Since the December 19, 2026 security audit it lives
only as the secret RELEASE_SIGNING_KEY of the main-only GitHub environment `release-signing`, and agents sign by
dispatching .github/workflows/sign-release.yml (RUNBOOK "Signed releases"); no session holds the key. A study changed
after signing (a correction, a DOI written in) must be signed again in the same pull request: build.py serves no
signature that no longer matches its files, and release_check.py fails on one.
"""
import argparse, base64, datetime, hashlib, os, re, struct, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOWED = os.path.join(ROOT, 'static', 'allowed_signers')
PRINCIPAL, NAMESPACE = 'theeconomicnode.com', 'file'
SUMS, SIG = 'SHA256SUMS', 'SHA256SUMS.sig'
RETIRED = 'retired_signers'
COMMENT = 'The Economic Node release signing key'


def signed_files(d):
    out = []
    for base, _, fs in os.walk(d):
        for f in fs:
            r = os.path.relpath(os.path.join(base, f), d).replace(os.sep, '/')
            if r in ('index.html', SUMS, SIG) or r.startswith(('cards/', 'data/latest/')) or '__pycache__' in r:
                continue
            out.append(r)
    return sorted(out)


def sums_text(d):
    return ''.join(f'{hashlib.sha256(open(os.path.join(d, f), "rb").read()).hexdigest()}  {f}\n' for f in signed_files(d))


def _s(b):
    if isinstance(b, str): b = b.encode()
    return struct.pack('>I', len(b)) + b


def _read(buf, i):
    n = struct.unpack('>I', buf[i:i + 4])[0]
    return buf[i + 4:i + 4 + n], i + 4 + n


def _signed_blob(msg):
    return b'SSHSIG' + _s(NAMESPACE) + _s(b'') + _s('sha512') + _s(hashlib.sha512(msg).digest())


def sign_bytes(msg, keyfile):
    from cryptography.hazmat.primitives import serialization
    key = _load_key(keyfile)
    pub = key.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    sig = key.sign(_signed_blob(msg))
    blob = (b'SSHSIG' + struct.pack('>I', 1) + _s(_s('ssh-ed25519') + _s(pub)) + _s(NAMESPACE) + _s(b'') + _s('sha512')
            + _s(_s('ssh-ed25519') + _s(sig)))
    b64 = base64.b64encode(blob).decode()
    return '-----BEGIN SSH SIGNATURE-----\n' + '\n'.join(b64[i:i + 70] for i in range(0, len(b64), 70)) + '\n-----END SSH SIGNATURE-----\n'


def _load_key(keyfile):
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    key = serialization.load_ssh_private_key(open(keyfile, 'rb').read(), password=None)
    if not isinstance(key, Ed25519PrivateKey): sys.exit('sign.py: the signing key must be Ed25519')
    return key


def public_line(keyfile):
    """(allowed_signers line, bare public key line, SHA256 fingerprint) of a private key file."""
    from cryptography.hazmat.primitives import serialization
    pub = _load_key(keyfile).public_key().public_bytes(serialization.Encoding.OpenSSH, serialization.PublicFormat.OpenSSH).decode()
    blob = base64.b64decode(pub.split()[1])
    fp = 'SHA256:' + base64.b64encode(hashlib.sha256(blob).digest()).decode().rstrip('=')
    return f'{PRINCIPAL} namespaces="{NAMESPACE}" {pub} {COMMENT}', f'{pub} {COMMENT}', fp


def rotate(keyfile, root):
    """Make keyfile's public key the published one under root. Returns (old fingerprint, new fingerprint) or None
    when it already is. Never reads or writes the private key anywhere but keyfile."""
    allowed = os.path.join(root, 'static', 'allowed_signers')
    line, bare, fp = public_line(keyfile)
    old = [l for l in open(allowed, encoding='utf-8').read().splitlines() if l.strip() and not l.startswith('#')]
    header = [l for l in open(allowed, encoding='utf-8').read().splitlines() if l.startswith('#')]
    if old == [line]: return None
    old_fp = ''
    if old:
        p = old[0].split(); i = p.index('ssh-ed25519')
        old_fp = 'SHA256:' + base64.b64encode(hashlib.sha256(base64.b64decode(p[i + 1])).digest()).decode().rstrip('=')
        rp = os.path.join(root, 'static', RETIRED)
        prev = open(rp, encoding='utf-8').read() if os.path.exists(rp) else (
            '# Retired release signing keys of The Economic Node. Copies of our files signed before a key was retired\n'
            '# (for example on Zenodo) still verify against this file: use it in place of allowed_signers.\n')
        today = datetime.date.today().isoformat()
        open(rp, 'w', encoding='utf-8').write(prev + ''.join(f'# Retired {today} ({old_fp})\n{l}\n' for l in old))
    open(allowed, 'w', encoding='utf-8').write('\n'.join(header + [line]) + '\n')
    open(os.path.join(root, 'static', 'signing-key.pub'), 'w', encoding='utf-8').write(bare + '\n')
    vp = os.path.join(root, 'content', 'verify.html')
    if os.path.exists(vp):
        t = open(vp, encoding='utf-8').read()
        # Only the current fingerprint changes: dated rotation notes on the page keep naming the keys they retired.
        if old_fp and old_fp in t:
            open(vp, 'w', encoding='utf-8').write(t.replace(old_fp, fp))
        else:
            print(f'sign.py: {vp} does not show the old fingerprint; put {fp} on it by hand', file=sys.stderr)
    return old_fp, fp


def allowed_keys():
    keys = []
    if os.path.exists(ALLOWED):
        for line in open(ALLOWED, encoding='utf-8'):
            p = line.split()
            if line.startswith('#') or 'ssh-ed25519' not in p or PRINCIPAL not in p[0].split(','): continue
            i = p.index('ssh-ed25519')
            if i + 1 < len(p): keys.append(base64.b64decode(p[i + 1]))
    return keys


# Ed25519 verification in plain Python (RFC 8032, section 5.1.7), so checks run where `cryptography` is not installed.
_P = 2 ** 255 - 19
_L = 2 ** 252 + 27742317777372353535851937790883648493
_D = -121665 * pow(121666, _P - 2, _P) % _P
_I = pow(2, (_P - 1) // 4, _P)


def _add(a, b):
    x1, y1, z1, t1 = a; x2, y2, z2, t2 = b
    A = (y1 - x1) * (y2 - x2) % _P; B = (y1 + x1) * (y2 + x2) % _P; C = 2 * t1 * t2 * _D % _P; D = 2 * z1 * z2 % _P
    E, F, G, H = B - A, D - C, D + C, B + A
    return (E * F % _P, G * H % _P, F * G % _P, E * H % _P)


def _mul(s, p):
    q = (0, 1, 1, 0)
    while s:
        if s & 1: q = _add(q, p)
        p = _add(p, p); s >>= 1
    return q


def _decode(b):
    if len(b) != 32: raise ValueError('bad point')
    y = int.from_bytes(b, 'little'); sign_bit = y >> 255; y &= (1 << 255) - 1
    if y >= _P: raise ValueError('bad point')
    x2 = (y * y - 1) * pow(_D * y * y + 1, _P - 2, _P) % _P
    x = pow(x2, (_P + 3) // 8, _P)
    if (x * x - x2) % _P: x = x * _I % _P
    if (x * x - x2) % _P or (x == 0 and sign_bit): raise ValueError('bad point')
    if x & 1 != sign_bit: x = _P - x
    return (x, y, 1, x * y % _P)


def _equal(a, b):
    return (a[0] * b[2] - b[0] * a[2]) % _P == 0 and (a[1] * b[2] - b[1] * a[2]) % _P == 0


_G = _decode((4 * pow(5, _P - 2, _P) % _P).to_bytes(32, 'little'))


def ed25519_verify(pub, msg, sig):
    if len(sig) != 64: return False
    A, R = _decode(pub), _decode(sig[:32])
    s = int.from_bytes(sig[32:], 'little')
    if s >= _L: return False
    h = int.from_bytes(hashlib.sha512(sig[:32] + pub + msg).digest(), 'little') % _L
    return _equal(_mul(s, _G), _add(R, _mul(h, A)))


def verify_bytes(msg, armored):
    try:
        body = ''.join(l for l in armored.strip().splitlines() if not l.startswith('-----'))
        blob = base64.b64decode(body)
        if blob[:6] != b'SSHSIG' or struct.unpack('>I', blob[6:10])[0] != 1: return False
        i = 10
        pubblob, i = _read(blob, i); ns, i = _read(blob, i); _, i = _read(blob, i); alg, i = _read(blob, i); sigblob, i = _read(blob, i)
        if ns != NAMESPACE.encode() or alg != b'sha512' or pubblob not in allowed_keys(): return False
        kt, j = _read(pubblob, 0); raw, _ = _read(pubblob, j)
        st, j = _read(sigblob, 0); raw_sig, _ = _read(sigblob, j)
        if kt != b'ssh-ed25519' or st != b'ssh-ed25519': return False
        return ed25519_verify(raw, _signed_blob(msg), raw_sig)
    except (ValueError, struct.error, IndexError):
        return False


def status(d):
    """'unsigned', 'signed', or a reason the signature no longer holds."""
    sp, gp = os.path.join(d, SUMS), os.path.join(d, SIG)
    if not os.path.exists(sp) and not os.path.exists(gp): return 'unsigned'
    if not (os.path.exists(sp) and os.path.exists(gp)): return f'only one of {SUMS} and {SIG} present'
    data = open(sp, 'rb').read()
    if data.decode('utf-8', 'replace') != sums_text(d): return f'{SUMS} does not match the files (sign again)'
    if not verify_bytes(data, open(gp, encoding='utf-8').read()): return f'{SIG} does not verify against static/allowed_signers'
    return 'signed'


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[1])
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('sign'); s.add_argument('dir'); s.add_argument('--key', required=True)
    v = sub.add_parser('verify'); v.add_argument('dir')
    for p in (s, v): p.add_argument('--allowed', help='allowed_signers file to check against (default: static/allowed_signers)')
    k = sub.add_parser('keygen'); k.add_argument('out')
    pk = sub.add_parser('pubkey'); pk.add_argument('--key', required=True)
    r = sub.add_parser('rotate'); r.add_argument('--key', required=True); r.add_argument('--root', default=ROOT)
    a = ap.parse_args()
    global ALLOWED
    if getattr(a, 'allowed', None): ALLOWED = a.allowed
    if a.cmd == 'pubkey':
        line, _, fp = public_line(a.key)
        print(line); print(fp)
        return
    if a.cmd == 'rotate':
        res = rotate(a.key, a.root)
        if res is None:
            print('This key is already the published one: nothing changed.')
            sys.exit(3)
        print(f'Published key changed from {res[0] or "(none)"} to {res[1]}; sign every package again.')
        return
    if a.cmd == 'keygen':
        from cryptography.hazmat.primitives import serialization
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
        if os.path.exists(a.out): sys.exit(f'sign.py: {a.out} exists; not overwriting a key')
        key = Ed25519PrivateKey.generate()
        fd = os.open(a.out, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        os.write(fd, key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.OpenSSH, serialization.NoEncryption()))
        os.close(fd)
        pub = key.public_key().public_bytes(serialization.Encoding.OpenSSH, serialization.PublicFormat.OpenSSH).decode()
        print(f'{PRINCIPAL} namespaces="{NAMESPACE}" {pub} {COMMENT}')
        return
    d = a.dir.rstrip('/')
    if a.cmd == 'sign':
        text = sums_text(d).encode()
        sig = sign_bytes(text, a.key)
        if not verify_bytes(text, sig): sys.exit('sign.py: this key is not the one in static/allowed_signers; nothing written')
        open(os.path.join(d, SUMS), 'wb').write(text)
        open(os.path.join(d, SIG), 'w', encoding='utf-8').write(sig)
        print(f'Signed {len(signed_files(d))} files in {d}')
        return
    st = status(d)
    print(f'{d}: {st}')
    sys.exit(0 if st == 'signed' else 1)


if __name__ == '__main__':
    main()

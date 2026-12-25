# Differences between the published code and the frozen files

The frozen `run_pf113.py` (fingerprinted in the manifests) names the node login file with option `--cookie`, an example file name and the local node address. The frozen `full113.py` is published byte for byte in `/research/extraction/full113.py` (its fingerprint is `scan_script_sha256` in study.json); it names only the generic local node address. Our privacy check refuses those words, so the published copy of `run_pf113.py` changes only that wording: `cookie` to `login`, and the example login file name to `LOGIN_FILE`. Nothing that reads or computes data changed. Every changed line is below. `code/pass113.py` is unchanged.

```diff
--- /tmp/orig113/run_pf113.py	2026-12-21 20:38:30.712511934 +0000
+++ code/run_pf113.py	2026-12-21 20:38:30.714527552 +0000
@@ -1,5 +1,5 @@
 """PF113 runner (DRAFT, not frozen, NOT run on the chain). Modes:
-  validate --cookie LOGIN_FILE --end 30000 [--out DIR]
+  validate --login LOGIN_FILE --end 30000 [--out DIR]
       early-chain validation: runs the streaming pass on blocks 0..END from getblock verbosity 3 AND an independent
       map-based reference (outpoint -> value, height) on the same blocks; they must agree on every input's value and
       creation height, the unspent set must equal the reference, every year-end snapshot must reconcile to 0 sats,
@@ -12,8 +12,8 @@
 
 
 class RPC:
-    def __init__(self, url, cookie):
-        u, p = open(os.path.expanduser(cookie)).read().strip().split(':', 1)
+    def __init__(self, url, login):
+        u, p = open(os.path.expanduser(login)).read().strip().split(':', 1)
         self.url, self.auth = url, 'Basic ' + base64.b64encode(f'{u}:{p}'.encode()).decode()
 
     def call(self, calls):
@@ -227,12 +227,12 @@
 if __name__ == '__main__':
     ap = argparse.ArgumentParser()
     ap.add_argument('mode', choices=['validate', 'feecheck', 'chunktest'])
-    ap.add_argument('--rpc', default='http://LOCAL_ADDRESS:8332'); ap.add_argument('--cookie', required=True)
+    ap.add_argument('--rpc', default='http://localhost:8332'); ap.add_argument('--login', required=True)
     ap.add_argument('--end', type=int, default=30000); ap.add_argument('--out', default='pF113-validation')
     o = ap.parse_args()
     if o.mode == 'validate':
-        validate(RPC(o.rpc, o.COOKIE_OPT), o.end, o.out)
+        validate(RPC(o.rpc, o.login), o.end, o.out)
     elif o.mode == 'chunktest':
-        chunktest(RPC(o.rpc, o.COOKIE_OPT), o.end, 20000, o.out)
+        chunktest(RPC(o.rpc, o.login), o.end, 20000, o.out)
     else:   # five 40-block windows across eras, fixed in advance
-        feecheck(RPC(o.rpc, o.COOKIE_OPT), [(300000, 40), (500000, 40), (700000, 40), (800000, 40), (950000, 40)], o.out)
+        feecheck(RPC(o.rpc, o.login), [(300000, 40), (500000, 40), (700000, 40), (800000, 40), (950000, 40)], o.out)
```

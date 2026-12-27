# Published code against the frozen files

The frozen manifest (`MANIFEST-2026-12-10b.txt`) fingerprints four files: the protocol (`protocol.md`), `code/study159.py`,
`code/utxo_hist.py` and `code/pay_hist.py`. The first three are published byte for byte.

`code/pay_hist.py` differs from the frozen file in three strings only, all changed so that no node login detail is published:
the example login-file path in the usage line is replaced by `<read-only RPC login file>`, the default node address (the loopback
number form) is written `http://localhost:8332`, and the read of the login option from the parsed options is written as a dictionary lookup, which is the same value.
No other line differs. SHA-256 of the frozen file: `d49886e299fecd4ddcbede7deb0913f755dd24ced7a5c5503dd9a5008f787ae1`
(the value in the manifest); of the published copy: `4864ed9bb479339d3b5bb607e7222fe48ff89583d7a04e8c6bb0317bbaea708b`.

`code/study159_amended.py` is the frozen `study159.py` with only the six post-quantum input sizes changed (Amendment 1).
`code/reimpl.py` and `code/reimpl_reconciled.py` are the independent rebuild and its reconciled copy; their file paths follow the
internal research layout (`data/p159/A/utxo_hist.csv` and so on), so to run them place the histograms from `data/` at those paths.
`code/baseline159.py` derived the own-type baseline after the outside reviews; it is not part of the frozen analysis. It and `code/rebuild.py` need only the files in `data/` and `code/`.

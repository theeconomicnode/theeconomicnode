# Published copies of the frozen scan and validation code

scan_dec14.py read every block of the confirmation window from our own node and wrote the monthly aggregate counts the analysis uses; validate_dec14.py (not included here) checked the scan's totals against the node before any outcome was computed. Both are frozen in MANIFEST-PDEC14.txt, timestamped on Bitcoin.

The copies here differ from the frozen files only in how the connection to the node is written, so that no machine-specific detail is published:
- the node's loopback address is written as the equivalent name `localhost`;
- the example path of the read-only login file in the usage line is written as `LOGIN_FILE`;
- the parsed `--cookie` option is stored under the name `login` (the command line is unchanged).

No counting, classification or output logic differs. Lines changed: scan_dec14.py usage line 18 and lines 212 and 218; validate_dec14.py lines 79, 104 and 129. The frozen synthetic tests (test_scan_dec14.py, test_validate_dec14.py, unchanged, also in the manifest) pass on these copies.

| File | SHA-256 of the frozen file (in the manifest) | SHA-256 of this published copy |
|---|---|---|
| scan_dec14.py | dcfc675b7505140319afd28381c7755b4b434a0c1e63107e80ea726bbd5d954b | b2db3d043999eded3c8fb07d608781572a1e842e1b3eb3bbde68e3c426dccd15 |
| validate_dec14.py | 340e855529c123e4dbb09d37ddfb057bdec922643a5d3ffea43b2b8ca1115d4f | aeb58590370c77a166db20bd23bb65ec2fff59835129312d6f2a1fb55ea2f6d5 |
| test_scan_dec14.py | 471baadcd21ac9ca9d85fcf1dfb382fa033ce3be40275372650d967fe85603ae | same file |
| test_validate_dec14.py | 5243890821b9b4d4312fb5cddb01c8eaeedec55b8b88de678a343cb6af5dfd95 | same file |

Running the scan needs a Bitcoin Core node with full blocks and a read-only RPC login: `python3 -I scan_dec14.py --cookie LOGIN_FILE --rpc URL --start 336000 --end 980170 --workers 3 --out DIR`. The 1-in-100 discovery sample is skipped by its txid rule, so a rerun reproduces the confirmation counts, not the sample.

# Amendment 1 to P159: input-size framing (dated December 22, 2026)

Written after the frozen run of December 17, 2026 and after reading its results and an outside methods review (finding 3). It changes no frozen file (P159-pq-cost-map.md, study159.py, utxo_hist.py, pay_hist.py, MANIFEST-2026-12-10b) and no frozen number. The amended run is reported beside the frozen run as a sensitivity; the frozen run remains the pre-registered result. This file and the amended script are fingerprinted in MANIFEST-2026-12-22-p159a.txt and the manifest is submitted for a Bitcoin timestamp before the amended run is executed; the amended results have not been seen when this is written.

## Why
The frozen sizes imply 12, 10, 14, 14, 10 and 10 witness bytes of framing beyond signature and public key for SHRINCS first signature, SHRINCS fallback, Falcon-512, ML-DSA-44, SLH-DSA-128s and SLH-DSA-128f. A literal count under the dossier's stated layout gives 9 (short-key scripts) or 13 (long-key scripts).

## Layout counted (single key, single-leaf script, script-path spend, no aggregation, default sighash so no sighash byte)
Witness = item count (1 byte, three items) + signature item (CompactSize length, 3 bytes for 253 bytes or more, then the signature) + script item (CompactSize length, then script) + control block item (1-byte length, 1-byte control block). Script = public-key push + one signature-check opcode. A key of up to 75 bytes is pushed with a 1-byte length (48-byte and 32-byte keys); longer keys (897, 1,312 bytes) use OP_PUSHDATA2, 3 bytes. A script of 253 bytes or more takes a 3-byte CompactSize length. Input = 41 non-witness bytes + witness/4.

| Scheme | Sig | Key | Count | Sig len | Script len | Push | Opcode | Ctrl len + block | Framing | Witness | vB frozen | vB amended |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SHRINCS first | 548 | 48 | 1 | 3 | 1 | 1 | 1 | 2 | 9 | 605 | 193.00 | 192.25 |
| SHRINCS fallback | 5,777 | 48 | 1 | 3 | 1 | 1 | 1 | 2 | 9 | 5,834 | 1,499.75 | 1,499.50 |
| Falcon-512 | 666 | 897 | 1 | 3 | 3 | 3 | 1 | 2 | 13 | 1,576 | 435.25 | 435.00 |
| ML-DSA-44 | 2,420 | 1,312 | 1 | 3 | 3 | 3 | 1 | 2 | 13 | 3,745 | 977.50 | 977.25 |
| SLH-DSA-128s | 7,856 | 32 | 1 | 3 | 1 | 1 | 1 | 2 | 9 | 7,897 | 2,015.50 | 2,015.25 |
| SLH-DSA-128f | 17,088 | 32 | 1 | 3 | 1 | 1 | 1 | 2 | 9 | 17,129 | 4,323.50 | 4,323.25 |
| Taproot key path (unchanged) | 64 | in output | 1 | 1 | | | | | 2 | 66 | 57.50 | 57.50 |

This counts the dossier's assumed layout. It is not a validated spend path: the proposed rules must specify how large signatures and keys are carried and verified, and ordinary tapscript limits do not establish that these spends work. The SHRINCS 548/5,777/48-byte sizes remain frozen assumptions from the August 2026 draft announcement, not checked against a pinned draft.

## What changes
Only the six post-quantum values in SCHEMES (study159_amended.py; a diff against study159.py shows no other change). Not changed: Taproot 57.5; the own-type sizes (CURRENT_VB, OTHER_VB); output size 43, overhead 10.5; fee rates; thresholds; histograms; price; interpolation; population rules.

## What is rerun
python3 -I protocols/p159/study159_amended.py --utxo data/p159/A/utxo_hist.csv --utxo2 data/p159/B/utxo_hist.csv --pay data/p159/pay/pay_hist.csv --usd 46866.6 --out gates/study-159/p159-amended/results159-amended.json
Same three histograms, same price. Frozen results159.json is never overwritten.

## Expected change (to be confirmed, not assumed)
Each input is smaller by 0.75 (SHRINCS first), 0.25 (fallback, Falcon, ML-DSA, SLH-DSA-128s, SLH-DSA-128f) vB, so a threshold moves by at most 3.75 sats at 5 sat/vB and the standard transaction fee by at most 3.75 sats.

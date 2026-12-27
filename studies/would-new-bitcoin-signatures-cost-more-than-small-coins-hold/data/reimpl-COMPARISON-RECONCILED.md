# #159 reconciliation of the independent rebuild with the frozen code (Dec 22, 2026; finding r1-8)
Script: reimpl_reconciled.py (a copy of reimpl.py, original untouched) with three switches, env RECON=edges,types,zero, each adopting one choice of the frozen study159.py. Same histograms (data/p159). Results: reimpl_results_<switches>.json. Compared with gates/study-159/p159-run/results159.json.

Switches: edges = read band edges from the CSV as written (frozen) instead of recomputing 10^(k/20); types = price pay-to-anchor and unknown output types at 148 vB as the frozen CURRENT_VB/OTHER_VB do (the rebuild priced P2A at 41 and left unknown types out); zero = drop zero-value rows from the payment "simple" set (frozen requires value above 0).

Largest relative difference per group (224 coin-set cells each for A, A above 1,000 sats, B; own-type baseline at 4 fee rates; payment 1%-or-more share and median fee share for 7 schemes x 4 fee rates; median recorded amount):
| Switches | A | A above 1,000 | B | own-type baseline | payments | median amount |
|---|---|---|---|---|---|---|
| none (original rebuild) | 2.5e-05 | 5.8e-06 | 2.5e-05 | 3.4e-02 | 8.6e-07 | 2.9e-07 |
| edges only | 2.1e-15 | 4.5e-16 | 2.1e-15 | 3.4e-02 | 1.9e-16 | 0 |
| types only | 2.5e-05 | 5.8e-06 | 2.5e-05 | 4.9e-07 | 8.6e-07 | 2.9e-07 |
| zero only | 2.5e-05 | 5.8e-06 | 2.5e-05 | 3.4e-02 | 8.6e-07 | 2.9e-07 |
| all three | 2.1e-15 | 4.5e-16 | 2.1e-15 | 0 | 1.9e-16 | 0 |

Result: after the three switches the independent rebuild agrees with the frozen code to floating-point precision on every compared cell. The earlier rounding-level differences came entirely from recomputed band edges; the own-type baseline difference (3.4% relative) came entirely from how P2A and unknown types are sized; the zero-value switch changes nothing because pay_hist.py records only outputs above zero, so no zero-value payment row exists in the histogram.
Limits of this agreement: it shows both programs do the same arithmetic on the same histograms under the same assumptions (log-even placement inside bands, counts and sats interpolated separately, own-type layouts assumed). It does not validate those assumptions, the input sizes, or the within-band placement. The exact inclusion rules (cost at least the coin's value; "1,000 sats or more" = bands whose upper edge exceeds 1,000; zero-value coins in the coin denominator) are those of the frozen code. The whole-band exclusion variant of the rebuild (A_excl_le1000_and_band_1000_1122) remains exploratory. Exact point masses at 965 and 1,000 sats are not available from the histograms.

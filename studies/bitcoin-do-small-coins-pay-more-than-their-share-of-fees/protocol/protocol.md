# PF113: confirmatory protocol, FROZEN 2026-12-17 (protocol text; analysis code is NOT yet written and needs its own manifest amendment before any run)
Founder approved the text (review 19:31Z) and froze it by decision card 19:32Z. Validation and the full historical pass are NOT authorised; each needs the founder's separate word.

Incorporates only the six points of the founder's 19:29Z review of F113-12. Everything else is as in F113-12. Freeze, resource check, validation and full run are separate steps, each needing his word.

## 1. Time-weighted holdings: exact counting convention
- A block height h counts in year Y if the block timestamp falls in Y by UTC date. B_Y = number of blocks of year Y. 2026 is partial (to the end height) and never primary.
- An output created in block c and spent in block s (s > c, or s == c) is ALIVE at the end of each block h with c <= h < s. It contributes value x A / B_Y, where A = number of blocks h of year Y with c <= h < s. Counted at the end of the block (state after the block is applied).
- Created and spent in the SAME block (s == c): alive at the end of no block, contributes 0 to every stock; its spent input still receives fee allocation as usual.
- An output unspent at the end height E: alive for all h with c <= h <= E (taken from the UTXO dump at E).
- Single-count check, mandatory: every output is in exactly one of (a) the dump at E, (b) a spent record seen as an input in blocks 1..E, or (c) the zero-lifetime same-block set; the totals (a)+(b)+(c) equal the outputs created, per snapshot, and no outpoint appears twice (checked with a streaming hash count; any double or missing outpoint fails the pass).

## 2. Decision rule: interval procedure fixed
Pass rule as approved: R >= 3 on the time-weighted denominator in a year, and the lower end of the block-concentration sensitivity interval above 1.5; at least 4 of 5 primary years = SUPPORTED, 2-3 = INCONCLUSIVE, 0-1 = NOT SUPPORTED; an ineligible year neither passes nor fails, and with fewer than 4 eligible primary years the claim is INCONCLUSIVE.
Interval: resample the blocks of the year with replacement (block bootstrap), recomputing R each time with the denominator fixed; 10,000 replications; lower end = 5th percentile of R; random seed recorded in the protocol (PROPOSED seed 20261217, numpy default_rng); the interval is a block-concentration sensitivity interval, never a sampling interval.

## 3. Primary years
2018, 2020, 2022, 2024, 2025 as justified in F113-12 section 4 (accepted). No year is substituted if one becomes ineligible. All 2015-2026 shown.

## 4. Accounting: separate universes
Reconciliation, per snapshot, uses ONE universe: the node's UTXO set (outputs the node counts as unspent). Reported as separate lines:
 1. total UTXO value;
 2. of which immature coinbase UTXO value (UTXOs; included in the total);
 3. of which mature, spendable UTXO value;
 4. of which in suppressed cells (n<10; amounts kept);
 5. unexplained residual (must be exactly 0, else the snapshot fails).
Items that are NOT in the UTXO set are listed in a separate table and never enter the UTXO reconciliation: provably unspendable outputs (e.g. OP_RETURN, never entered the set), unclaimed subsidy, and the genesis output (documented as never spendable and absent from the set). Zero-value outputs: documented per output type according to whether they are in the node's UTXO set; counted where present, excluded from value shares.
Subsidy-issued is compared with UTXO total only through these named items, as a separate table.

## 5. Sensitivities, defined
Which must hold: R above 1.5 in each of the primary years for each of sensitivities (a)-(d) below; (e) is a stress test, not a pass condition. Failing one is reported as WEAKENS with the cause.
 (a) Equal-input allocation instead of value-weighted.
 (b) Immature coinbase excluded from the denominator.
 (c) Band edge moved: the primary band is outputs below 0.01 BTC (below 1,000,000 sats); tested alternatives are below 0.001 BTC and below 0.1 BTC (one decade each side), band-edge fixed in advance.
 (d) Year-end denominator instead of time-weighted.
 (e) Concentration stress test: the top 1% of blocks by attributed fees is removed from the numerator only; the denominator is held fixed; labelled a stress test, not an alternative estimate of fee incidence.

## 6. Validation run: one added gate
All earlier acceptance checks stay. Added: the validation range must include outputs created BEFORE the range and spent INSIDE it (checked against hand-calculated creation heights from public explorers, outpoints listed in the private validation file only), proving the prevout retrieval and creation-height logic on inputs whose origin lies outside the scanned range. The run must also include a same-block create-and-spend case and the suppressed-cell BTC accounting.

## Sequence (each step needs his word; the validation and the full run are NEVER combined into one authorisation)
1. Freeze (his freeze card, after he reads this text).
2. PC resource check (disk, memory, node support, dump support, measured blocks per hour).
3. Hand-calculated validation expectations written before the run.
4. Short validation run.
5. Founder reviews the validation results.
6. Authorisation of the full historical pass.

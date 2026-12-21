# Study #1 — Does anyone price in bitcoin? Confirmation protocol

The Economic Node · Version 1.2 · Written December 9, 2026

## Status of this document

This protocol was written on December 9, 2026, while the second full-chain scan (`econ_scan.py`) was still running and **before anyone had looked at any of its results**. It replaces drafts 1.0 and 1.1, written the same day, which were never frozen. Version 1.2 was revised using only the information disclosed below and the source code of both scans, never their outputs.

When the founder approves it, this exact file is frozen. Its SHA-256 hash is timestamped on Bitcoin with OpenTimestamps. Any later change is a separately dated and timestamped amendment; this file is never edited.

A timestamp proves only that this document existed by that time. It does not prove the research was conducted honestly. That is what the published data, code and checks are for.

## What was already seen (disclosed in full)

- **December 8, 2026:** the five questions (Q1–Q5) and their competing answers were recorded in the governing document. One day of trial data (October 5, 2026) had been seen.
- **December 9, 2026:** the first full-history scan (`uoa_scan.py`, blocks 0–979,320) produced the provisional results in the Record tab. For outputs worth under $100, round in dollars vs round in bitcoin:
  - 2025: 3.7% vs 2.3%.
  - 2026: 2.6% vs 1.7%.
  - Round in bitcoin over time: 42% (2012), 20% (2015), 7% (2019), 1.7% (2026).
  - Over $10,000: whole-bitcoin amounts 9.7% vs dollar amounts 0.7%.
- **First-scan baseline file:** `uoa_daily.csv`, SHA-256 `058e56cf623d5e8db04e919d46eb0be036f235299bf055c39084ec6723d0154a`, blocks 0–979,320 (Bitcoin Core 31.1). The T1 baseline counts below are computed from it by summing its daily rows.
- **Not seen:** any output of the second scan, including parts files, CSVs, run_info.json and the discovery sample.

**Limitation stated in advance:** the second scan reads the same blockchain as the first, so this is not an independent held-out sample. It is a confirmatory test of pre-specified robustness predictions, using splits the first scan did not have: transaction shape, and the 1,000-sat level. The study's write-up must say this.

## Data and definitions

**Source:** `econ_shape.csv` from `econ_scan.py`, every block from 0 to the tip at scan start (979,414). Daily rows are aggregated by calendar year (UTC).

**2026 is a partial year.** It runs from January 1 to the scan tip, about December 9. Every table and chart must label it as partial.

**Unit:** one transaction output.
- In the technical results, use "outputs in simple transactions", "outputs in batch-shaped transactions", and so on.
- For readers, "payment-like outputs" is acceptable, with a caveat.
- "Payments" is not used for any group, because no group excludes change or self-transfers.

**Excluded everywhere (same in both scans):**
- Coinbase outputs.
- OP_RETURN (nulldata) outputs.
- Outputs under 1,000 sats.
- Days with no price.

**Prices:** the same daily closing-price file, `price_close.json`, is used for both scans. No per-block prices.

**Transaction shapes:** fixed in the scan. Each output belongs to exactly one shape, set by its transaction.
- **Simple:** 1–2 outputs.
- **Batch-shaped:** 10 or more outputs.
- **Consolidation:** 1 output from 3 or more inputs.
- **Other:** 3–9 outputs.
- Consolidations are excluded from T2–T6, because their amounts are not chosen. They are included only in T1, to match the first scan's population.

**Size classes (dollar value at the daily close):**
- **Small:** under $100.
- **Mid:** $100 to $10,000.
- **Large:** over $10,000.

**Shares are output-weighted:** total qualifying outputs in the year divided by total outputs in the year, within the group. They are never averages of daily percentages.

### Round in dollars

- **Reference values:** {1, 2, 2.5, 5} × 10^k dollars. The set has no duplicate values; for example, 2.5 × 10^k is 25 × 10^(k−1), not 5 × 10^(k−1). The smallest gap between neighbouring values is 25% (from 2 to 2.5).
- **Distance:** for each output, the log-symmetric relative distance to the *nearest* reference value, d = exp(|ln a − ln r|) − 1.
- **Near:** d ≤ 0.01.
- **Background:** 0.03 ≤ d ≤ 0.05.
- **Counting rule:** each output is tagged at most once, as near, background or neither. Only one nearest value is used, and the bands can't reach two reference values because those are at least 25% apart. So near and background are mutually exclusive, and no output is counted twice.
- **Outputs worth under $0.50** are untagged but remain in the denominator, in both scans. This lowers the dollar share mainly in early years.
- **Dollar-round share:** (near − background / 2) / n. The background band is twice as wide as the near band in the defined relative-distance measure (in log distance the ratio is about 1.93). Halving its count is an approximate local-background adjustment, not an exact correction for the distribution of output amounts. The result measures rounding conventions in output amounts, not intent. The raw near and background counts are released.

### Round in bitcoin

- **Main (identical to the first scan):** the share of outputs whose amount in sats is an exact multiple of 10,000. Raw, with no adjustment.
- **Extended:** the share of outputs that are an exact multiple of 1,000 sats. Raw.
- **Uniform-baseline-adjusted versions:** main minus 0.0001, extended minus 0.001. These are the shares expected if amounts in sats were uniformly distributed. Real amounts aren't uniform, so the adjusted figures are not measures of intentional rounding.
- **Decisions use the raw shares.** Raw bitcoin shares are the higher of the two, so using them makes it harder, not easier, for dollars to lead.
- Raw and adjusted shares are both released.

## Tests, in order

**T1 — Consistency (an audit gate, not a finding).**
- **Precondition:** the price file used by the second scan is byte-identical to the one used by the first. Both files' SHA-256 values are compared before T1 and recorded in the decision log. If they differ, the outcome is Stopped.
- **Population:** pool all four shapes, including consolidations, with the exclusions and definitions above (main bitcoin definition, raw). That is exactly the first scan's population.
- **What is compared:** integer counts, not percentages. For the small class: outputs (n), outputs that are a multiple of 10,000 sats, near outputs, and background outputs. Second-scan counts are summed over shapes and over the 10,000-sat-and-above levels.
- **Periods:**
  - Calendar 2025.
  - January 1 to December 7, 2026. These are the complete UTC days covered by both scans. The first scan ends partway through December 8, and the 94 extra blocks fall after that.
- **Baseline counts** (from the file named above):

| Period | n | Multiple of 10,000 sats | Near | Background | % bitcoin | % dollars |
|---|---|---|---|---|---|---|
| 2025 | 146,220,407 | 3,415,432 | 10,608,876 | 10,530,784 | 2.335811 | 3.654404 |
| 2026, Jan 1–Dec 7 | 186,750,341 | 3,079,738 | 11,095,045 | 12,363,202 | 1.649120 | 2.631023 |

- **Tolerance: none.** Same blocks, same prices and the same code paths should give identical integer counts. Any difference in any of the eight counts means Stopped: find and explain it before running T2–T6, and record the audit as a timestamped amendment.

**T2 — Dollar lead among outputs in simple transactions.**
- Group: simple transactions, small class.
- Prediction: the dollar-round share exceeds the bitcoin-round share (main, raw) in both 2025 and 2026.
- Fails if bitcoin is equal or higher in either year.

**T3 — 1,000-sat level.**
- Group: simple transactions, small class.
- Prediction: the dollar-round share exceeds the bitcoin-round share (extended, raw) in both 2025 and 2026.
- Because extended ≥ main, a T3 pass implies a T2 pass.

**T4 — Distribution across shapes (wording only; not a pass/fail finding).**
- Report the dollar-round and bitcoin-round shares for batch-shaped vs simple transactions, small class, 2025–2026.
- Shape does not identify a service, purpose or purchase:
  - A batch-shaped transaction can come from any exchange, payment processor or custodial service.
  - A simple transaction can contain change or a self-transfer.
- **If the dollar lead appears in batch-shaped but not simple transactions:** the article may say dollar-round amounts are concentrated in batch-shaped transactions. This is consistent with payout conventions set in dollars, but doesn't identify who or why.
- **If the dollar lead appears in simple transactions:** the article may say outputs in simple transactions are round in dollars more often than in bitcoin.
- **In every case:** no result here shows that goods or services are priced in dollars, and the article must say so. Stage-of-money claims stay framed as "consistent with" Menger and Mises.

**T5 — Trend (answers Q3).**
- Group: simple transactions, small class, bitcoin-round share (extended, raw).
- Prediction: the unweighted mean of the yearly shares for 2022–2026 is lower than for 2015–2019.
- Each year counts equally, including partial 2026, so this is a defined comparison, not an average over complete calendar years. The write-up reports all ten annual shares individually and marks 2026 as partial.
- Fails if it is equal or higher.

**T6 — Large outputs.**
- Group: simple transactions, large class.
- Prediction: the bitcoin-round share (main, raw) exceeds the dollar-round share in both 2025 and 2026.

## How the result is classified

| Outcome | Condition | Consequence |
|---|---|---|
| **Stopped** | T1 fails | No conclusion until the difference between scans is explained. |
| **Confirmed** | T2, T3, T5 pass | Headline: outputs worth under $100 in simple transactions are round in dollars more often than in bitcoin, and bitcoin rounding has fallen. Wording set by T4. |
| **Confirmed, crossover only** | T2, T3 pass; T5 fails | The dollar lead stands; the claim that bitcoin rounding has declined is withdrawn. |
| **Confirmed, narrower** | T2, T5 pass; T3 fails | The dollar lead holds only when bitcoin rounding is counted at 10,000 sats or above; the 1,000-sat result is stated next to the headline. The trend stands. |
| **Narrower, crossover only** | T2 passes; T3, T5 fail | The narrower dollar lead only; the trend claim is withdrawn. |
| **Crossover withdrawn** | T2 fails; T5 passes | The crossover headline is withdrawn. The falling bitcoin-round share may be published as its own result once it passes the remaining gates. |
| **Not confirmed** | T2, T5 fail | Recorded in the decision log as not confirmed, and published as a null or inconclusive result under the publishing rules. |

T2 failing with T3 passing can't happen (see T3). T6 is reported in every case; if it fails, the large-output line is removed.

## Fixed in advance

- **Uncertainty:** with millions of outputs per year, random sampling error is negligible. That does not make uncertainty negligible overall. Classification (what an output represents), measurement (prices, chance baselines) and specification choices are larger sources, and the write-up must discuss them. Decisions use the point estimates above. No significance tests are used to rescue or reject a result.
- **No substitutions:** no other shapes, thresholds, size cut-offs, round-number sets, weightings or years will be substituted after results are seen. Any extra analysis is labelled exploratory and cannot change the classification.
- **One run:** every number in the published study comes from the same run and is rebuilt by the release check (#83).
- **Later gates:** the technical-artefact review and the fresh-agent red team still follow, whatever the outcome here.

## Approval

Drafted by Claude. Approved and frozen by the founder: ______________ (date and time, in the decision log). The SHA-256 of the frozen file and its OpenTimestamps proof are recorded in the decision log at freezing.

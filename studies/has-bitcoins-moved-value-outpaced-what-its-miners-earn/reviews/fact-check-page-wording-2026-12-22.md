# F12 fact check: two public wordings
Worktree /tmp/m12 (HEAD c24637fd), read-only. Paths are relative to studies/has-bitcoins-moved-value-outpaced-what-its-miners-earn/ unless noted.
R = data/results_f12.json. Its sha256 7550b19e... matches study.json provenance and data/RUN.json. I recomputed ratios from its stored medians; I did not rerun the chain scan (daily series not in the package).

## Verdicts
- **A, "38 to 200 per 1 paid": CONFIRMED WITH CHANGE.** Figures, units and periods are right. The wording can be read as a range, and the paired sentence contains neither 38 nor 200.
- **B, finding sentence: CONFIRMED.** True as written, "moved" is acceptable, and dropping "2020-24 was higher still" leaves it true and not misleading on the page. No statement on the page contradicts it. No change required to the sentence; conditions and two optional edits below.
- **Outside the two wordings, must fix:** the published card image and queued posts still carry the OLD number and sentence.

## A. "38 to 200 per 1 paid"
| Item | Checked value | Source |
|---|---|---|
| 2013-16 | 37.7416, rounds to 38 | R, H1.full.era_medians.E1; outputs/eras.csv 37.7 |
| 2024-25 | 200.2813, rounds to 200 | R, H1.full.era_medians.E4; outputs/eras.csv 200.3 |
| Unit | bitcoin recorded as moving / bitcoin paid to miners, same UTC day | code/study_f12.py series() (V/W); protocol/protocol.md s.2 |
| "Typical day" | MEDIAN of the daily ratios in the period (not a mean, not a ratio of totals) | code/study_f12.py h1(); page "How we measured" |
| 2013-16 | 2013-01-01 to 2016-07-08, 1,285 days | outputs/eras.csv; R era_days |
| 2024-25 | 2024-04-20 to 2025-12-17, 607 days (neither year is whole) | same |
| Held-out check | 37.78 and 200.00 | R, H1.held_out_sampling_validation |

Means would give 43.8 and 216.1 (R, robustness_means), so "typical day" (median) matters.

Discrepancies:
1. **Reads as a range.** "38 to 200" can mean "anywhere from 38 to 200". That is false: the period medians run 38, 73, 363, 200, so the top is 363, and single days vary more.
2. **No noun, period or "moved".** "Per 1 paid" does not say what is counted. It could be read as a price, fee or payout.
3. **The paired sentence does not explain it.** study.json discovery.sentence gives only 5.3. /tmp/m12/tools/STUDY-PACKAGE.md requires "the published sentence that says what the number is".
4. 200/38 = 5.26, not 5.31. Rounding only; both round to 5.3.
5. The phrase is not on index.html (only 38 and 200 are). It is in study.json only, and I found no reader-test record for it in content/comprehension.json.

Required change (limit is 24 characters):
- Number: **"38 → 200 moved per paid"** (23) or, minimum, **"38 → 200 per 1 paid"** (19). The arrow is the house form for a change ("21.5% → 6.7%").
- Pair it with a sentence holding both figures. This one is already on the page word for word (chart note): "On a typical day in 2024–25, about 200 bitcoin were recorded as moving for each bitcoin paid to Bitcoin's miners, up from 38 in 2013–16."

## B. Finding sentence
**5.3 is correct.** R, H1.full.E4_E1 = 5.3066 (95% interval 4.272 to 6.774). Held-out 5.294. It is a ratio of two period medians. Other counts, computed from R: all outputs 5.59; simple shapes 6.70; without 10,000+ BTC 5.36; means 4.93. All clear the pre-set doubling.

**"Moved" is acceptable without "recorded as".** The page's own chart title, axis, meta description and technical summary use "moved". The 30-second summary directly below says "recorded as moving", and the limit "does not mean 5.3 times the economic activity" is there too. It would be an overclaim if it said spent, paid, sent to others or used. What "moved" hides: the largest output is set aside as assumed change (a counting rule), and moves between one owner's wallets count.

**Biggest misreading risk: the opening clause is essential.** "5.3 times as much bitcoin moved" on its own is false, and the study's own files point the other way. In data/zero_value_check.csv (1-in-100 sample, b_impl_btc x 100 / days; my calculation) bitcoin moved per day averaged about 168,000 in 2013-16 and about 98,000 in 2024-25, a FALL. The ratio rose because pay in bitcoin fell more. Caveat: sample means, not the study's medians. So never shorten the sentence to drop "For each bitcoin paid to miners". The current text passed the reader test 6 of 6 with 0 misreads (/tmp/m12/content/comprehension.json, finding_sentence~v14).

**Miners definition: accurate as a plain gloss.** Precisely, miners add blocks (batches) of transactions, and pay is measured as coinbase outputs (new bitcoin plus claimed fees). The page's opening says "add each new batch of transactions", which is slightly more exact. Not required (a "batch" variant, v16, scored only borderline with readers).

**Outcome label: compatible, but the sentence carries only half of it.** "Widened, not in steady steps" (R, H1.class): size and uncertainty pass, order fails. The sentence states "widened" and is silent on "not in steady steps". It claims no steady rise, so no conflict. finding_type confirmed-narrower also fits (F1 supported, F2 order contradicted, in study.json findings).

**2020-24.**
- All transactions: 362.70, above 200.28 (R, H1.full.era_medians). Only 3.2% of resamples put 2024-25 above 2020-24 (ordering_share E3<E4 = 0.032).
- Without transactions whose moved value is 10,000 BTC or more: 37.0, 71.4, 120.2, 198.2 (R, robustness.x10k). 2020-24 falls below 2024-25 and the four periods rise in order.
- The peak does survive the other counts (A 1643.5 v 1485.5; C 317.1 v 140.7; means 546.0 v 216.1).

**Dropping "2020-24 was higher still": still true, not misleading on the page.** The sentence compares two named periods, and that comparison holds with or without the very large transactions (5.31 v 5.36). The omitted peak is the fragile part. "It pulled well ahead. But not in a steady climb." sits just above it, and the 363 / 120 bullet just below.
Condition: where it travels alone, a reader may assume a steady rise to a 2024-25 high. Currently alone in CITATION.cff (abstract). /tmp/m12/studies.json summary is offset by its "plain" field ("The rise was not steady"), and zenodo.json lists the 2020-24 limit. Recommended for CITATION.cff: add "The rise was not steady: 2020–24 was higher, a peak that rested on transactions of 10,000 bitcoin or more."

**Contradictions on the page (index.html layers 1-3): none.** Checked: 30-second summary, both charts and tables, Questions, technical summary, outcome, era tables, "The opening and summary, in full" ("of four periods, 2020–24 was highest"), "about five times", limits. All agree with the sentence and with R.

Lesser points:
1. Page and study.json leave open how much of the rise is "more moving, less pay, or both". For 2013-16 v 2024-25 in bitcoin terms, the sample file above suggests less pay, not more moving. Not a contradiction, but worth a checked line or a review before release.
2. The 30-second bullet says 2020-24 drops to about 120 but not that this is below 2024-25; that comes later on the page.
3. study.json robustness lists the 10,000 BTC check against F2 only. F1 also survives it (5.36), which supports the new sentence.

## Must fix: old wording still live elsewhere in the worktree
- cards/discovery.png shows "Moved vs paid: 5.3 times" and "...; 2020–24 was higher still." It no longer matches study.json. "Moved vs paid: 5.3 times" is also wrong as read (moved is 38 to 200 times pay, not 5.3); the outside post review flagged it as critical (F1 in /tmp/m12/distribution/queue/2026-12-28-has-bitcoins-moved-value-outpaced-what-its-miners-earn-discovery/review.md).
- post.toml in that same folder: old number, old sentence, old alt text.
- /tmp/m12/distribution/queue/2026-12-28-has-bitcoins-moved-value-outpaced-what-its-miners-earn-thread/post.toml (summary): old sentence. True, but out of step.
- /tmp/m12/media/has-bitcoins-moved-value-outpaced-what-its-miners-earn-v1/ (transcript.txt, episode.json, captions.vtt, captions.srt): old sentence. True, but out of step.
Changing study.json, the card or CITATION.cff means the package must be re-signed.

## Applied after this check (Dec 22)
The card number was changed to "38 → 200 moved per paid" (23 characters). The finding sentence was kept as checked. The abstract in CITATION.cff and zenodo.json is built from the finding sentence and does not carry the "not steady" caveat; this was left for the next English edit.

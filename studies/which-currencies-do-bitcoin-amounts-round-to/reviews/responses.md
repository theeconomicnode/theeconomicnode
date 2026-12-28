# Responses to the reviews of "Which currencies do Bitcoin amounts round to?"

December 11, 2026. Reviews: outside AI review of methods (OpenAI, round 1, verdict "only in narrower form"), outside AI review of the page for three readers (OpenAI, round 1), our technical-artefact review and our AI red team. AI review is not peer review. Every finding is answered below. Checks added after the run are exploratory: they are in `exploratory/` (script `sensitivities.py`, results in `exploratory/results/`) and cannot change the research outcome, which comes from the frozen analysis run once.

## Methods review

**M1 (major) Log-symmetric bands.** Agreed that the implementation is log-symmetric (near R/1.01 to 1.01R; background R/1.05 to R/1.03 and 1.03R to 1.05R; widths in log units). The frozen code is hashed in the manifest timestamped before the run, so it defines the estimator; the protocol's "within 1%" and "3–5%" are its plain-language description, and the histograms are on a log10 scale, where the log reading is the natural one. The page's definitions and the data README now state the implemented endpoints and width metric, and that literal percentage bands would move the outer edges by at most a quarter of a percent of R. A side-by-side recomputation needs the per-output histograms, which stay on our machine; it was not run, and the page says so. We do not describe this as a deviation, but we no longer rest "unchanged" on the script alone: the page names the reading.

**M2 (major) Weekends.** Agreed there is a conflict: the analysis-days rule (all four rates exist in the frozen FX file, which carries the last rate over weekends and holidays) admits every day, while the limits line says "no weekend days". The run is reported as frozen and the conflict is disclosed in layer 2 and in the limitations. Sensitivity (exploratory): weekdays only, 1,804 days, H1 2.54, H2 2.31, H3 2.58 points; days with a newly published rate, 1,772 days, H1 2.53; all three tests pass with p = 1/10,001 in both. The dollar excess is somewhat higher at weekends; the page says so.

**M3 (major) Bootstrap details.** Agreed. Layer 2 now says the bootstrap resamples individual calendar months with replacement (the protocol's parenthesis; its "moving-block" label was loose), that p adds one to numerator and denominator, that no draw was at or below zero for any test (0 of 10,000; `1_tail_counts.json`), and that secondaries use 2,000 draws, which the protocol does not specify. Consecutive-month sensitivity (exploratory, `3_month_block_bootstrap.json`): with 6-month moving blocks H1's interval is 2.47 to 3.01 points; no draw reaches zero for any test with 3- or 6-month blocks.

**M4 (major) H2 is a signed sum; H3 extreme bins.** Agreed. The outcome section now says H2 compares the dollar with the signed sum of the other four (the pound's negative estimate makes it easier to pass) and is not four pairwise tests, that the five-currency ordering is descriptive, and that H3 compares the extreme bins only. No tests were added or replaced.

**M5 (minor) Arithmetic.** Confirmed: H1 2.7244, H2 2.4762, H3 2.7662; pooled ratio 12.37, 2023–26 ratio 13.46. The size wording now gives 38% and 42% of the smallest-bin rate, and the technical summary gives 1,005,929,363 transactions in range, 10,059,755 excluded, 995,869,608 read.

**M6 (major) "At most" and "no trace at all".** Agreed. Removed everywhere. The page reports non-detection under the frozen rule; the yen FAQ quotes the widest yen interval (0.09 points) and says it is not an upper limit on use. The pound's widest interval (0.12) is in the secondary table.

**M7 (major) Clustering is not the unit.** Agreed. Round amounts are now called a clue to the unit, "consistent with" dollar denomination, with person, wallet default and payment service as alternatives. The replacement inference ("What this means for you") and "almost always the dollar" are removed, and small outputs are no longer equated with spending.

**M8 (major) Size claims and stability.** Agreed. The size claims are differences in rates. Bin counts and denominators are published (`4_usd_bins.csv`): 97% of the dollar near-minus-expected count is in the smallest bin, which the page now states as counts. "Disappears" is replaced by "close to zero"; "steady" is replaced by the annual range, 1.9% to 3.2%.

**M9 (major) Pooled euro, ratio, chance statement.** Agreed. The pooled 12:1 ratio is gone from the finding, the lede, the 30-second box, the surprise and the discovery post. The page uses the 2023–26 ratio (about 13, descriptive), and the chart note says the pooled euro includes 2020–22, which the method cannot read. The one-in-17 statement is removed, and the large-euro cell is no longer used as corroboration. The FAQ now says the stricter exploratory check put the recent euro inside the placebo range, and that the stricter version was not rerun on the confirmation data.

**M10 (major) Outputs, bins, denominators.** Agreed. The lede defines outputs before the first number. Layer 2 states both binning rules (numerators by the round amount's dollar value, denominators by each output's own dollar value; bands can straddle an edge) and that every currency's denominator counts all eligible outputs. Captions use "estimate" and "nonpositive estimate".

**M11 (major) Alternatives without direction.** Agreed. The counterargument and limitations now list change, fee deductions, batching, withdrawal conventions and wallet defaults without assigning a direction, and say stale or daily-close rates can move amounts into or out of the bands, unequally across currencies. Sensitivities by fee regime, format or rate age need the per-output data and are not possible from the published aggregates; they are recorded as follow-ups.

**M12 (major) The 95-day check.** Agreed. The rule (fixed in the red-team pass before this response), the day list with each day's score and the estimates are now published (`exploratory/sensitivities.py`, `5_btc_round_days.csv/.json`), with a month-bootstrap interval for the $30,000+ cell on the remaining days (−0.17 to 0.03 points). The attribution is softened to "consistent with", and the page says whole-day removal does not prove it and an output-level test needs the unpublished histograms.

**M13 (major) Histogram centres, low support, lattice.** Noted as a real limitation. The published aggregates are summed per day and size bin, so support diagnostics per round point cannot be computed from them. Exploration ran a clear-support version on the sample (it withdrew the recent euro there, which the page reports). A confirmation-data run of a clear-support, lattice-aware estimator would be post hoc and needs the collector's histograms on our machine; it is recorded as a follow-up for a dated update or new version, and would be labelled as such. It is not substituted silently.

**M14 (major) Exporter and rebuild.** Agreed in part. The exporter (`code/p006-export.py`, example paths replaced by placeholders) is now published. It re-reads the parts with the frozen collector, writes the full-precision aggregates (including denominators and the rate-eligibility flag) and checks they reproduce results006.json byte for byte, which they did. `code/rebuild.py` reruns the frozen analysis from the published aggregates and reproduces every result key. Layer 3 now separates rebuilding the analysis from validating the extraction, which needs the unpublished collector. Assertions on part coverage and repeated days are in the collector's run record on our machine and are not verifiable from here; the page does not claim otherwise.

**M15 (major) Freshness.** Agreed. The page no longer promises an appended-block rerun. The FAQ says any later rerun is a dated update, reported separately; the freshness note says what the protocol allows (optional rerun, ±25% relative tolerance on H1–H3). Because the frozen END date stops at November 30, a refresh needs END moved with all other rules unchanged; it will be labelled with its own dates.

**M16 (major) Asymmetric masking, BIS, BTC comparison.** Agreed. "Lower bounds" is removed; the chart note and limitations say the setting-aside can move estimates either way. BIS is now context only (the yen and pound rank third and fourth in FX trading but left no detectable pattern here); the "more one-sided" conclusion is removed. The page makes no fiat-versus-BTC rounding comparison beyond pointing to the earlier study and its overlap.

**M17 (major) First-layer limitations.** Agreed. Layer 1 now states the local-smoothness assumption, the unequal currency error from rates, the two-way effect of the dollar mask, power differing by currency and period (0.2–0.3 points in exploration), and coverage limited to five currencies and on-chain amounts. Currency- and period-specific power diagnostics on the confirmation data are not in the aggregates; the exploration synthetic results are in the research record. The yuan is reported as not distinguishable from placebos, not as a small latent share.

**Could not verify.** The OpenTimestamps proofs and manifest are in `protocol/`; the run record and the extraction stay on our machine. We agree these cannot be verified from the review bundle alone.

## Editorial review

**E1 (major) Outputs before numbers; 2.7% framing.** Done: the lede defines outputs, including change, before any number, and says the 2.7 is an estimated excess among outputs, not a share of payments or people. The label "The reader's question" stays: it is our house structure on every study.

**E2 (minor) Technical summary position; plain language.** The collapsed technical summary is our standard structure on every study (it sits closed at the top for specialists). The plain-language paragraph now says nearby amounts *estimate* chance and explains that placebo rates move with the currency but put its round numbers in different places.

**E3 (major) Prevalence and use.** Done: "a large share of everyday amounts" and "almost always the dollar" are gone. The wallet and service explanation now sits in the first interpretation; small outputs are not treated as spending; large amounts are not said to be set in bitcoin, and that evidence is attributed to the earlier study with the overlap stated.

**E4 (major) 12-to-one takeaway.** Done (see M9). The surprise now rests on the yen and the pound.

**E5 (major) "At most", "no trace at all".** Done (see M6). The yen FAQ keeps the on-chain versus exchange distinction.

**E6 (major) BIS conclusion.** Removed; context only (see M16).

**E7 (minor) Exploration account.** Done: the FAQ and "What changed" separate what prompted the selection, what the stricter sample check found, and the frozen analysis on the untouched data, and say the rule was fixed before the confirmation data were examined.

**E8 (major) Captions, bins, notation, counts.** Done: binning rules and denominators in layer 2 and in the chart notes; round amounts written as "1, 2, 2.5 or 5 times a power of ten"; transaction counts before and after the exclusion.

**E9 (major) Layer 3.** Done: rebuild versus extraction is separated, the exporter and exploratory checks are linked, and the materials page lists every file (aggregates, frozen script, rebuild, exporter, protocol, manifest and proofs, reviews, responses). Full hashes are in the protocol manifest and study.json provenance.

**E10 (minor) Inline links.** The rendered page links every mention of the earlier study, the BIS survey, Bitview, the ECB reference rates, BitMEX Research, Möser and Narayanan, Kappos and co-authors, the stablecoin study and Nershi; the release check (mentions, per paragraph) passes. Header, footer and layer anchors are part of the site template.

## Technical-artefact review and red team

All artefact-review items are closed (file `artefact-review-2026-12-11.md`). Red team: R1 is now published with its rule and softened (M12); R2's one-in-17 statement is withdrawn (M9); R3's "upper figure" framing of the pooled ratio is superseded by dropping the pooled ratio as a takeaway; R8's "at most about 0.1 points" is withdrawn (M6). R4–R7 and R9 stand as written.

## Founder's outside review of the preview (December 11, 2026)

An outside review the founder obtained and passed on (approve in principle, one substantive correction):
1. **Main currency chart pooled the unreadable 2020–22 euro.** Done: the key chart now shows all five currencies for 2023 to November 2026 (dollar 2.57, euro 0.19, yuan 0.15, yen −0.01, pound −0.10 points); the pooled figures stay in the table beside it, with the euro's caveat. The "about 13 times the euro" comparison returns for that period only, labelled descriptive.
2. **Ordering is descriptive.** Done: the chart is retitled "The dollar is far ahead of the other four", and its note says the main test compared the dollar with the other four together, not pairwise.
3. **Weekends.** Done: recorded in layer 2 and in protocol/README.md as a deviation from the protocol's wording, with the weekdays-only check beside it.
4. **Bootstrap.** Done: described exactly in layer 2 and protocol/README.md (individual months with replacement, 10,000 draws, seed, +1 p-value, 2,000 draws for secondaries).
5. **Euro secondary.** Kept as "a faint euro pattern", a descriptive secondary throughout.

## Outside review of version 1.2 (December 28, 2026)

A wording correction, so the reviewer (outside AI review, OpenAI) was sent the changed text and a short context note, not the package (file `outside-review-v1.2-diffs-2026-12-28.md`). Verdict "only in narrower form"; no critical finding, six major, five minor.

**V1 (major) Preset test flags.** Checked: H1, H2 and H3 in `preset_tests` are copied from the main run in `outputs/tests.json` and the outcome rule in the protocol, not from the checks. The context note sent to the reviewer did not say so.

**V2 (minor) Weekday check.** Kept. "All days" are the study's eligible days, defined in the same entry of the register.

**V3 (major) "About 13 times".** Kept. The unrounded ratio is 13.46. The line says "pile-up", which the bullets around it explain as amounts above what nearby amounts predict, and gives the size range and the years.

**V4 (major) Finding sentence, short answer, interpretation.** Kept. The methods section gives the 1% window, the bands beside it and that the baseline is estimated. "Drew far less extra" was chosen because the four other estimates are small or below zero. A fuller definition in the finding sentence was not understood when read alone.

**V5 (major) One-line summary and the pound.** Changed: the summary now reads the euro only from 2023, the years in which the method can measure it. "No extra was found" is true for both the yen and the pound; the chart, table and image text show that the pound is below zero.

**V6 (major) Size chart.** Changed: the note inside the image now says each bar is the extra, as a share of amounts of that size. The title stays; the page gives 97% as a share of the extra.

**V7 to V9 (minor) Yearly chart, invented rates, titles.** Kept. The euro's 2020 to 2022 points are drawn hollow and the note says they are not read. The chart note gives the yuan's three of 16. "Who chose is unknown" states a limit and names no one.

**V10 (major) End date and rerun.** Checked: the page gives the block range, the November 30 cutoff and the December 13 rerun, and says that rerun is separate from the frozen results.

**V11 (minor) Correction record.** Changed: the entry now says which text gained the warning about a small extra, and no longer calls the interpretation paragraph a methods sentence.

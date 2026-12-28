# Responses to the reviews of "No sign of miners gaming Bitcoin's difficulty clock"

December 15, 2026. Two outside AI reviews (OpenAI): methods (outside-methods-openai-2026-12-15.md) and editorial (outside-editorial-openai-2026-12-15.md), both unedited. AI review is not peer review. Nothing below changes the research outcome, which comes from the frozen analysis run once (H1 ruled out; H2 ruled out). Suggestions that would change the method are recorded here and assessed for a later version; none was folded into version 1.0.

## Outside methods review

Verdict "only in narrower form". We agree with the narrowing: the page now ties every takeaway to the two network-wide average measures and their bars, and no longer says miners "have not coordinated at any scale that matters".

- **M1 freeze, audit trail, "checked twice".** Fixed. The second attempt started at 00:24:38 UTC, not 00:28; the timeline, execution note and metadata now say so and call it the only recorded confirmation output. "Checked twice" is gone from the summary; the page says the freeze followed the odd-period exploration, and that the exploration half is not a second test.
- **M2 split and shared endpoints.** Disclosed in the technical summary: each period's measures use the next period's first block, which belongs to the other half, so the halves share boundary timestamps; no even-period result was computed before the freeze, but even-period data were not physically withheld. A buffered or disjoint holdout is recorded for any future version (assessment: a design change, not a correction; v1.0 keeps the frozen split).
- **M3 arithmetic.** H1 detection from the exploration spread is 0.0321 in logs, 3.26%; the page now says "3.2% (3.3% converted exactly)" because the frozen protocol states 3.2%. The run record's 3.86% upper bound is the log bound times 100; the page uses the time-scale 3.94% and layer 2 explains the conversion. The direction count is 129 of 235, checked from the published per-period values: 129 periods have D2 > 0 and 129 have S > 0, none is zero, so we keep 129 and label it an added descriptive count, not a test. The exploration note's era minimum (−4.9%, log times 100) is −4.77% converted; that note is not published and the page uses converted values.
- **M4 claims vs evidence.** Fixed: the counterargument's "What it suggests" now describes the network-wide averages, the FAQ no longer claims who profits, "What it means" names the 74-second shift, H2's exclusion of zero is called a secondary observation that was not a frozen rule and is not replicated, and pool labels are described as locating offsetting behaviour, not proving intent.
- **M5 incentive and thresholds.** Fixed: "Only for everyone together" removed (a large enough miner can gain alone in Goren and Spiegelman's model); 0.36% described as an all-else-equal retarget calculation (5% of one day out of fourteen); easier difficulty described as more blocks per unit of work; both bars called benchmarks we chose in advance.
- **M6 header time and the boundary gap.** Fixed: windows are defined by header time, and the last window and the last-12-block check are stated to include the gap into the next period's first block. A sensitivity check without that gap is recorded for a later version.
- **M7 alternatives for H2.** Fixed: layer 1 (counterargument) and layer 2 list what else raises the measure (gap lengths, boundary computing-power changes, pool or template conventions, timestamp errors). The claim that daily windows average out timestamp error is removed. Comparison with independently recorded arrival times is listed as follow-up.
- **M8 H2 scaling and edge handling.** Disclosed in the technical summary: S moves by (1 + 1/r)/2 seconds per second at fixed r, r uses the same header, the placebo uses blocks 1 to h−2, and the one-second floor was never triggered in either half (checked on the published block table). The ratio was not checked against header targets; no confirmation period hit the clamp (one exploration period did). Calibrating S against realised difficulty is recorded for a later version.
- **M9 clipped interval.** Fixed: the threshold chart now runs from −70%, so the exploration H1 lower bound (−62.6% of its bar) is drawn in full; the page and downloadable SVG are rebuilt from the same code.
- **M10 coverage, dates, eras.** Fixed: the technical summary gives the input, pooled and half-specific block ranges and dates (confirmation to block 977,759, November 27, 2026, closed by 977,760; exploration to 979,775, December 12, 2026, closed by 979,776). The summary bullet now reads "every other period from December 2009 to late November 2026". Eras are labelled as block-height ranges; the hardware label is not shown on the page.
- **M11 phase chart and gauge.** Fixed: the phase chart's dashed 5% line is labelled as the test's bar "shown for scale", and the text explains the all-fourteen-day fit attenuates the last day. The gauge note says H1 is in logs and H2 in seconds and that each dot is compared only with its own bar. Era bars stay descriptive.
- **M12 inference and detection.** Fixed: layer 2 states that the bootstrap treats periods as independent and that 2.8 standard errors is an approximate benchmark, not exact power for the decision rules; "What we can't tell" adds that uncertainty may be wider. A dependence-aware (block bootstrap) sensitivity is recorded for a later version, as a labelled sensitivity, never a replacement confirmation.
- **BIP 54 check (requested).** The reviewer confirms our description of the boundary rule. One accuracy fix applied: in the time-warp description, the last block is dated "far ahead of those low dates", not necessarily far ahead of real time. We do not describe BIP 54 more broadly, so the separate last-not-before-first rule is not added. The page and FAQ keep that the study does not test a majority attack.

Recorded for assessment in a later version (none changes v1.0): disjoint or buffered holdout (M2); sensitivity without the cross-boundary gap (M6); arrival-time comparison (M7); S calibrated against header targets (M8); dependence-aware intervals (M12).

## Outside editorial review

- **E1 undefined terms; "gaming"; reset by block count; split first bullet.** Applied: the lede now says the reset happens every 2,016 blocks and reads miners' own timestamps; computing power and mining pools are explained at first use. Title kept: it was approved with the article, and "no sign of ... gaming" states the absence of a pattern, not intent; the page body attributes no intent. The first bullet keeps one sentence, with its period range corrected.
- **E2 timestamps vs pace; glosses.** Applied: the article explains that the reset reads the times miners write, not the times the network saw, and glosses computing power and mining pools.
- **E3 "no measurable collective response"; "at any scale that matters".** Applied: "What it means" now names the 74-second shift beside the finding; "at any scale that matters" removed everywhere (counterargument, "What this means for you").
- **E4 cost and gain; one-block bar; "only for everyone together".** Applied as in M5; free-riding is presented as one explanation, not a measured motive.
- **E5 audit detail in layer 1; plain words.** Applied: "Checked twice" replaced by "Rules fixed first"; the detection-capability sentence moved to layer 2. Kept: the H2 paragraph ("small positive displacement", "statistically distinguishable from zero") is the approved wording for that finding, immediately followed by the plain reading (an eighth of the bar, not evidence of coordinated manipulation). The era paragraph and chart stay in layer 1, labelled descriptive, because the chart carries the 74-second section.
- **E6 materials; last block vs next first block.** Data, code, protocol and reviews link to the materials page directly. Applied: windows and the last-12 check now say they include the gap into the next period's first block.
- **E7 inline links.** Checked in the rendered HTML: every named source (Goren and Spiegelman, Kim and Seo, Kılıç and Akar, BIP 54) is linked inline; the review's text version had links stripped. No change.
- **E8 counterargument scaffolding; founder wording.** "Approved by our founder" removed from the timeline. Kept: the four counterargument labels are our standard structure for every study, and the audit table's "Founder approval to publish" row is our standard audit-trail row.

## Second round: outside methods and editorial reviews (December 21, 2026)

Two further outside AI reviews of the revised page (methods; editorial). Nothing below changes a number, a finding or the frozen protocol and code.

**Applied (wording, facts, links, limits, layers):**
- Methods 1: the page now says the first run attempt had computed its results in memory before failing to open the output file, that there were two identical runs and one recorded output, and that the recorded order does not show that nobody looked at the confirmation data. "Before the confirmation data were opened" became "before the confirmation results were computed".
- Methods 2 and editorial 10: the era, day-by-day and last-12-block comparisons are labelled descriptive (robustness rows now read "not tested", with the reason); the exploration half is a counterfactual label only; "too consistent to be chance" and "most likely somewhere between" are gone; the exploration half's different sign is stated beside the interval that excludes zero.
- Methods 3: the other-era range is now −0.7% to +1.9%. The run record's −0.74% to +3.86% are log points times 100; the page already gives the time-scale 3.94% and layer 2 says so. The frozen output is unchanged.
- Methods 4: the 1.6% and −0.8% are named as figures after subtracting the same comparison from mid-period, in the short answer, the first "In 30 seconds" bullet and "The surprising part". The 0.36% difficulty figure is labelled an illustration, not the measured effect.
- Methods 5 and editorial 1, 2, 3, 8: the lede, finding, short answer, reader question, search title, bullets and "What this means for you" are bounded to the network-wide average timing in the tested half. "Temptation" became "incentive"; "bent it" and "one group acting alone would not show" were replaced by the narrower limit (a group can affect the average, but these data cannot identify its contribution); the flat-heating comparison is called loose, with the difference named.
- Methods 7: BIP 54 is described as proposed, conditional on adoption, and as untested here, in the page, FAQ, prior-work notes and limits.
- Methods 8, 9, 10: "day" is defined as 144 block intervals by recorded time; the clock test is said to compare gaps in recorded times; the last-12 result is a placebo-adjusted contrast with a bootstrap interval; the profile's line absorbs part of an end-only rise and unrelated shifts can move the measures; the block-explorer check no longer claims three times reproduce the measure (it also uses the first block time and blocks 1 to 2,013 of the period, counted from 0), and the ratio is described as computed, not verified against header targets.
- Methods 11: scopes are now the input blocks 1 to 979,892, the eligible periods 16 to 485 (to December 12) and the 235 tested even periods 16 to 484 (blocks to 977,759, November 27); claims of confirmation over every eligible reset and "half of all there have been" are removed.
- Methods 12, editorial 4, 5, 6: chart titles, subtitles, captions, alt texts and notes carry the tested-half scope, say the 1.4% comes from a line through all 14 days and the 5% line is for scale, say era values are descriptive, say "later than expected" is against nearby recorded times, and say each share is of its own bar.
- Methods 13: the effect of period dependence on interval coverage is called unknown; the 2.8-standard-error benchmark is labelled in the table; the two-hour allowance is not presented as a measured error.
- Editorial 9 and 11: first-use glosses for mining and the reset, a result-led heading for "The surprising part", and added links to the fees study, Goren and Spiegelman, and BIP 54 where they are named.

**Declined, with the rule:**
- Editorial 1, headline: the reviewer's suggested headline is the current one, which passed the newcomer check (NEWCOMER-WRITING.md); a title change would restart every translation for no tested gain.
- Editorial 3, fourth bullet and 7, 9 (partly): the "What it doesn't show" bullet already passes the newcomer check; the site's boilerplate, audio controls and fixed reading order belong to the page template (tools/test_reading_order.py), not this study; moving the 144-block window to layer 2 would drop the plain comparison the article needs.
- Editorial 7: the missing metadata fields were absent only from the reviewer's extract; they exist in study.json and are updated.
- Methods 1 (second half) and 3 (editing the frozen run record), and any request to re-run, re-split or add a buffered holdout: these change the signed protocol or code, so they are listed as design changes for a later version.


## Outside review of version 1.2 (December 28, 2026)

A wording correction, so the reviewer (outside AI review, OpenAI) was sent the changed texts and a short context note, not the package (file `outside-review-v1.2-diffs-2026-12-28.md`). No critical finding, twelve major, seven minor. The numbers below are the reviewer's.

**Changed**
- 7, 16, 18 (major), sample of the 1.6%: the "In 30 seconds" line says "in the periods we tested"; the correction note and the changelog say the 1.6% and the 2% come from the tested half.
- 8 (major), ranking of day 14: the article now says the last day was the slowest of the 14 when measured against the trend line, in the tested periods.
- 10 (major), chart of the two results: its subtitle said "in 235 tested periods" while the chart shows both halves. It now says so.
- 17, 19 (minor), "no number changed": the notes now say no result, test, finding or conclusion changed, because one block range did.

**Kept**
- 1, 6, 15 (major), feed text, search text and question page: each gives the 235 periods, which are the tested ones, and says the result is an average that was too small to matter. The two measures are defined in the article. The suggested wordings use terms such as "adjusted last-day slowdown" that a new reader does not know.
- 2, 3, 13, "1.4% slower than usual": the chart's own note defines "usual" as a straight line through all 14 days, and the title, caption and description stand with it.
- 4, 5 (major), chart by group of years: the subtitle above the bars says "in the periods we tested", and the note says the groups are approximate and descriptive.
- 9, 11, 12 (minor), labels and chart note: "later than expected" and the range are explained in the same note; the bar labels follow the thresholds fixed in the protocol.
- 14 (minor), "every two weeks": the article gives the 2,016 blocks.

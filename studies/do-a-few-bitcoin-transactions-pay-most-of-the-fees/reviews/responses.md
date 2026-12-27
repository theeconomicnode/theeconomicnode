# Study #78 (fee concentration): our answers to the outside AI review, December 27, 2026

Review, unedited: outside-methods-openai-2026-12-27.md (methods, round 1). AI review is not peer review. The study is a
locked sampling validation that already ran: no number is recomputed here and no analysis is added. Where the review
points to a gap between the written plan and the code, we say so on the page (layer 2, "Where the run differed from the
written plan") instead of editing the frozen files. Verdict line: "only in narrower form". We agree with that: the page
claims a historical result on confirmed non-coinbase transactions of the held-out 99% of 2016 to December 17, 2025, and nothing about
people, causes or a new period.

## r1 (methods)
1. Freeze record vs code (C3, C4b); proof files. PARTLY APPLIED. The deviations are now listed as deviations on the page.
   The manifest, its timestamp proof and the freeze record are in protocol/ (the review bundle did not include the
   proof file). A corrected re-analysis was DECLINED (new analysis on seen data; would not be a locked validation).
2. C3 pairs (20 vs 21; stored backward estimates). APPLIED as disclosure: 2021 moved to the later group because the
   held-out data hold 22 inscription-shaped transactions in 2021; labelled a deviation. Excluded-pair estimates are not
   shown on the page. A pair-by-pair reconciliation table: DECLINED for this version (limitation).
3. C4b median vs mean. APPLIED as disclosure: the code removes a centred mean, the note says median; descriptive only;
   the only reading kept is "fell after detrending in nine years, rose in 2020" (checked against the records).
   A median version: DECLINED (new analysis).
4. Gates 4A/4B, loading. APPLIED as disclosure: counts not fees for the busy-day check; post-cutoff rows were loaded
   and counted before exclusion, none scored; "kept untouched" replaced by "no transaction from December 18, 2025 on was
   scored". A keyed row-level reconciliation: LIMITATION (not done).
5. Scoring rules and second code. APPLIED: C1 average-gap rule, C4a fixed bounds, four claims / five outcomes, both
   second-code labels with denominators (FAIL 294 of 427, PASS 294 of 294) and what it did not re-derive. Extra full-table
   columns (realised group sizes beside intervals, dropped-day counts): LIMITATION; they are in the run records in data/.
6. Arithmetic. FIXED. "In other years it was more" removed (the ratio ran 59 to 205; 62 in 2024). Other checks of the
   reviewer match the records. Rounded displays come from the stored records.
7. "Half or more", opening. PARTLY APPLIED. The finding says "about half or more": nine of ten years are above half and
   2016 is 47.1%, which "about half" covers; the 2016 figure and the 2025 figure are now stated in the counterargument
   paragraph, and the search description gives the range 47% to 76%. The opening sentence stays as tested by newcomer
   readers; it says the group is the ten that paid the most. Changing tested wording was declined.
8. "Big, not pricey", size vs rate. PARTLY APPLIED. The page now says the study ranks transactions two ways and does not
   measure each payer's price; "Mostly they do not" and "Mostly they are big" are removed; the courier analogy stays as an
   illustration of charging by size (fee = size x rate). The bullet and chart title name two measured results, not a
   cause; a joint size and rate analysis is an open question (not done).
9. Busy-day values. FIXED. "about a fifth to a quarter" for calm years; named years and values are in the full tables;
   "busiest" no longer appears in the article text.
10. C3 table reading. APPLIED: the page says the table gives percentage-point differences under a stated counterfactual,
    not a share of change caused, and that type labels are shapes. Fractional-cut baseline and intervals in the table:
    LIMITATION.
11. C5. APPLIED: 2020 point outside interval explained (ties vs fractional cuts); two episodes only; windows are 365 days
    around the halving block's UTC date. Recomputed interval: DECLINED (new analysis).
12. Terminology. APPLIED: type labels described as shapes, not purposes; miner context limited to fees.
13. Alternative explanations. APPLIED as an untested list in layer 2.
14. Code (day_share denominator, missing block times, C5 upper bound, rebuild coverage). LIMITATION. The frozen files
    stay byte-identical; none changes the run (full day coverage). The rebuild limits are stated on the page.
15. Dates, heights, publication status. FIXED in study.json (freshness reason no longer ties December 17, 2025 to
    block 981,301). "Editor's approval" row and dated first-published fields are draft placeholders that the release
    step sets; nothing is published.
16. Prior work. FIXED: "four sources compared (three read in full, one read in part: written text only)"; the NBER paper
    is listed as not included, and its check stays open before sign-off.
17. Fee vs rate ranking, day benchmark. PARTLY APPLIED: the chart legend now says "what 1 in 10 days would pay if fees
    were spread evenly" and the FAQ says "about 10%". Realised group sizes: in the run records. A common-eligibility
    comparison: DECLINED (new analysis).
18. Limits and robustness. APPLIED: partial 2025 stated; unrun sensitivities are not claimed; the incompatible 2016
    discovery interval is explained in the full results. A separate sensitivity report: LIMITATION.
19. study.json standalone texts. PARTLY APPLIED: discovery number now "71% of 2024 fees"; "paid only a fifth of all fees
    or less"; search description gives the 47% to 76% range. Short answer and finding keep their newcomer-tested wording.
20. Reusable context. LIMITATION: the supported limits stay; the cards keep their tested wording.
21. Chart alt texts. DECLINED for now: scope sits in each chart's subtitle and note ("99 of every 100 transactions each
    year; 2025 runs to December 17; counts transactions, not people"); alt texts keep their tested wording. The
    2019 to 2021 bars are now inside a labelled "not tested" band on the chart.

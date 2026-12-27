# Small coins and Bitcoin fees: our answers to the outside AI reviews, December 21, 2026

Reviews, unedited: outside-methods-openai-2026-12-21.md (methods) and outside-editorial-openai-2026-12-21.md (editorial).
AI review is not peer review. A human editor's review of the result (December 21) set the scope for these answers: the
research phase is complete, with no redesign or new analysis, and three limits on the page (coin sizes, never holders;
fees are a small part of miners' pay, with no claim that active coins pay for most of Bitcoin's security; the rise in the
ratio is observed, not a confirmed trend). Every answer below stays inside that. No number changed.

## r1 (methods)
1. Year convention (A1 heights by running max vs frozen own-timestamp). APPLIED as disclosure + check. Checked every New
   Year boundary 2017-18 .. 2025-26 against public block timestamps (Bitview `timestamp` by height, +-15 blocks around
   each E_Y from validation.json): all in order, so no block changes year; results identical under either rule. Layer 2
   "Two changes from the frozen text".
2. Suppressed-cell check moved from validation into the full pass; single-count is a whole-record identity. APPLIED as
   disclosure (same paragraph): passed in the full pass, not before; partition and scope stated.
3. Stress test (e) definition. APPLIED: page now says top 1% of fee-paying blocks by TOTAL fees, dropped from small-coin
   and all fees, holdings fixed, outside the pass rule (verified in the frozen analysis code). Rerun under
   another definition DECLINED (no new analysis; (e) is outside the rule).
4. Table labels. APPLIED: "Rule" column = passes/fails (primary), "meets the rule (descriptive)" otherwise, "n/a (not
   eligible)" for 2015/2026; eligibility rule stated (fees >= 1% of miner pay, >= 1,000 small coins spent, >= 10,000
   held). Sensitivity-in-ineligible-years point: no effect in this run (all primary eligible); noted, no change.
5. Arithmetic: confirmed by reviewer. "about 63" kept as marked approximate; dollar analogy REMOVED (now "of every 100
   sats in fees"). Unrounded fee/stock totals: DECLINED for v1.0 (the frozen analysis did not write them; computing
   them is new analysis). Shares are published to 3/2 decimals plus R to full precision in results_f113.json.
6. Attribution wording. APPLIED throughout: "assigned", "split by value across the coins a transaction spends",
   "transaction" not "payment", security FAQ now "can't answer that". The title later became a plain statement about coins ("small coins carry far more fees than
   value"); the finding and charts carry "assigned".
7. Necessity/causal claims. APPLIED: "costs about as much", "always", "that is the reason" removed; room in a block is
   "likely part of the story", other drivers named, contribution not measured. Mechanism analysis by input type/weight/
   fee rate DECLINED (new analysis; listed as open question in limits).
8. Subsidy incidence. APPLIED: every "every holder carries in proportion" claim removed; miners' pay defined as computed
   fees + new bitcoin claimed (accounting split); "does not measure who bears the cost of new bitcoin".
9. Alternative explanations (coin selection, batching, script mix, fixed BTC cutoff vs purchasing power). APPLIED in
   counterargument and layer-2 limits.
10. Zero-value and remainder rules. APPLIED as disclosure: zero-value handling stated; remainder bound computed from
    run output (<= 1 sat per small input moved away; at most 0.33% of small-coin fees in 2025, 0.03-0.12% other primary
    years; lowers R). Exact-fraction rerun DECLINED (new analysis; bound shows direction and size).
11. Reconciliation wording/provenance. APPLIED: year-end check described as internal; end-height dump match as the
    independent check. The materials page links the run manifest, runner and run-gate record.
12. Day stats vs height year; coin age. Day/height populations identical in these years (point 1 check). Coin age now in
    blocks (262,800, roughly five years), not holding period. APPLIED.
13. Rebuild claim. APPLIED: rebuild.py now fails clearly on a missing/suppressed small band and missing suppression
    entry; page says it redraws the three charts and the shares table and derives fee share as R x held share (a redraw,
    not a recount). Publishing unsuppressed fee totals DECLINED (as 5).
14. Ranges and trend. APPLIED: "The surprising part" names endpoints 2018 vs 2025, says 2015 was 159 and 2026 partial
    about 120, not a steady climb; sensitivity paragraph says direction robust, size not stable (2025 33.2 to 505.7;
    2024 112.6 -> 125.5). Charts and notes mark 2026 partial.
15. Flow vs stock. APPLIED: limit "Spending against holding" in layer 1; layer 2 explains same-block spends and dormant
    coins; bootstrap scope stated; turnover diagnostic DECLINED (new analysis; open question). Evidence status already
    says the full count includes the discovery sample.

## e1 (editorial)
1. Coin gloss / benchmark / "paid". APPLIED: lede defines coin and says one balance can be many coins; finding names
   "five tested years" and "assigned". "Pieces" DECLINED (house terminology rule: say "coin", never "piece").
2. Mechanism before use. APPLIED: lede explains fee per transaction by room and price; bank analogy kept only as relative
   weight; "payment" -> "transaction"; spent defined.
3. 30 seconds. APPLIED: same basis (bitcoin and sats), no dollars; subjects named; process detail cut.
4. Issuance. APPLIED (with r1 8). FAQ answers the identification question directly.
5. Two comparisons; "gap grew". APPLIED (with r1 14); second chart sentence ties fees to miners' pay.
6. Charts stand alone. APPLIED: titles, subtitles, notes name Bitcoin, period, split and "coins are not owners";
   "(tested)" removed from chart tables (kept as "primary test" in layer 2). Source lines are already linked inline.
7. Headings. Fixed headings "The surprising part" and "The strongest counterargument" KEPT (READING-ORDER: required by
   release_check for studies dated Dec 27+). Counterargument now ends on what is open. Worked example marked made-up,
   uses a coin straddling the cutoff; change defined; issuance vs supply worded in next question 2.
8. Takeaway. APPLIED: economic point first ("a charge for recording transactions need not fall in proportion to
   value"); price disclaimer cut; reading-path line rewritten.
9. Eligible/passes key; why 2015; top-1% check. APPLIED (with r1 3, 4).
10. Coin age, "lower bound", rounding. APPLIED: age in blocks; value split "gave a lower ratio than the equal split in
    this run; not a general lower bound". 0.65% vs 0.6% are the same figure at 2 and 1 decimals (layer 3 vs table).
11. Reusable fields. PARTLY: search title and short answer now in gen.py (SEARCH_TITLE, SHORT_ANSWER); study.json fields
    are written and checked in the release package.

## Corrections after a human editor's reviews of the draft (December 21, 2026)
No correction changed a number or the finding.
- The 0.4% held figure is stated as an average across the year's blocks, not a snapshot.
- The key chart shows fee share and held share as two aligned panels, each on its own scale, one point per year; the
  same-scale chart stays in the methods ("Both shares on one scale").
- 2015 and 2026 are kept apart from the five tested years everywhere they appear: figures shown for description only.
- What the study adds is stated precisely: fees by coin size compared with time-weighted holdings, on the full chain,
  against a rule set in advance.
- Flow against stock is explained in the article's limits: fees count coins as they are spent, holdings count coins as
  they sit, so the ratio is not a fee bill per person or per bitcoin owned.
- These reviews and answers are linked from the materials list.
- Framing that asked "who pays Bitcoin's fees" now says where fees are assigned by coin size; the "flat charge" analogy
  was replaced with a sentence saying this is a difference by coin size, not evidence that small holders paid more; the
  sentence on miners' pay says the fee part is assigned to transactions spending small coins far beyond their share of
  value; a coin made and spent in the same block "can be assigned part of a transaction fee, but never counts as held".
- The rebuild script's disclosure is kept: it derives each displayed fee share as the ratio times the held share, so it
  is a redraw, not an independent recount.
- Final edits before approval: the sentence on miners' pay now says the fee part is assigned far more to coins under 0.01
  bitcoin than their share of the bitcoin held in coins that size, and that the study does not identify the people or
  services behind the transactions; the line joining yearly points on the key chart is lighter, since the points are
  yearly figures, not a continuous series.

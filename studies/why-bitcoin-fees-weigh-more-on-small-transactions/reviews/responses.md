# #8 v2: responses to the outside AI reviews (Dec 14, 2026)

Reviews: openai-methods-v2-r1-2026-12-14.md (methods; verdict "only in narrower form"; 13 major, 0 critical) and
openai-editorial-v2-e1-2026-12-14.md (editorial; 10 major, 2 minor, 0 critical). AI review, not peer review.

**Materiality.** No finding changes any frozen P008b result or decision (H1, H2a, H2b, H3 all stand as computed; the
internal audit, methods-audit-2026-12-14.md, recomputed each). The reviews found interpretive overreach in the wording, which
has been cut. "Narrower form" is met by the wording below; no new analysis was run.

## Methods review (r1)
1. Denominator reconciliation: the `seen` counts are scan-range counts summed before the date filter. Layer 2 now says so and
   that a by-window reconciliation will be added. Does not affect any estimate (estimates use the windowed tables).
2. Full H1 grid: all six variants x ten years now in Layer 2; data-excluded series stated as primary description for 2023-26;
   frozen vs post-freeze material separated (descriptive items labelled "not part of P008b").
3. H2b population: labelled data-excluded, equal-year mean log ratios (4.0x space, 5.7x fee); all transactions 3.8x / 6.7x
   given beside it; small-share range scoped "from 2023 to 2026".
4. v1 454-8,259x: now defined in text (total fees / total value, small over large; >1,000x in 11 of 14 years) and in Layer 2.
   Dice-site aside and "before inscriptions existed" removed from the v1 caption.
5. Causal/personal-cost claims: card/wire comparison and "close to a fixed charge" removed; proportional pricing is the benchmark.
6. H2a: described as the fitted slope split; urgency/wallet speculation, the "minority of very large transactions" explanation
   and "little room to bid" removed; 2026 0.32 vs 0.09 called a contrast, not a cause.
7. Value definition: "outputs of at least 1,000 sats, can include change, several payments, or none"; "virtual byte"; data-carrying
   = pattern-flagged, not identified purpose.
8. Alternatives: limitations now list wallet fee settings and coin selection, batching, script mix, congestion, relay policy,
   within-day/block variation as not distinguished. Counterargument no longer uses the aggregate rate slope as evidence.
9. Scanner predicates disclosed in Layer 2 (inscription rule incl. 10,000-sat postage not caught; nulldata; no-fee skip).
10. Bootstrap edge cases: disclosed as checked, no decision affected.
11. Fee floor: definition moved to Layer 2 with "blocks with at least one non-coinbase transaction, all of which paid fees"
    (verified: every such block had fees > 0) and source extent (block 979,892, Dec 13; window cut Dec 6).
12. Comparability: zero-fee difference between H2b and the elasticity disclosed; H3 stated as not a prevalence estimate.
13. Scope language: "nearly every eligible transaction"; "removes the chance the exploration sample was unusual"; bootstrap =
    day variation only; freeze by commit, Bitcoin timestamp later (already disclosed).

## Editorial review (e1)
1-2. Opening and terms: benchmark rewritten; data-carrying patterns glossed at first summary mention; "typical" replaced.
     Remaining term polish (block space, inputs/outputs glosses) is light and left to the release edit.
3. Value: fixed as r1.7; repeated caveats consolidated in "What the blockchain can't tell us".
4. "Always" bounded to the years measured; 454-8,259 explained.
5. Fixed as r1.6 and r1.3.
6. Pattern wording; 2026 high scoped to the ten years tested; 0.32->0.09 framed as sensitivity.
7. Fee-floor implementation detail moved to Layer 2.
8. Scope language fixed as r1.13; 0.08-0.32 labelled main series.
9. "Myth" framing removed; practical advice made conditional, no savings claim.
10. Layer 3: materials paragraph added. Direct links to protocol, code, data and reviews are added in the release PR, when the
    materials page paths exist (links must not point into GitHub folders or the private repo).
11-12. Inline links (v1, #20 block-supply study, getblockstats docs): added in the release PR once the target pages are live
    (v1 and #20 are not yet published). "Earlier fee-burden work" will be named or the sentence dropped at that step.

## Release follow-up (December 14, 2026)
- Methods review 1 (denominator reconciliation): done. The collection counts are reconciled to the window in window-reconciliation-2026-12-14.md: 1,190,254,199 transactions in the window (the analysed total), 993,927 before it and 1,308,702 after it, which sum to the collection total; set-asides are given by zone, with the two edge parts disclosed. No estimate changed.
- Inline links (editorial 11 and 12): version 1's tables, protocol P008b, the run output, the fee-floor calculation, Bitcoin Core's getblockstats, our study of block supply and fees, the audit note and both reviews are now linked where they are named, and "earlier work" names and links Möser and Böhme (2015).
- Reproducibility: code/rebuild.py reruns the frozen analysis (study008b.py, unchanged) on the published per-day table and checks the result against data/results008b.json.

Responses to version 1's reviews: responses-v1.md.

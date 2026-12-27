# #159: responses to the two outside reviews (December 22, 2026)

Reviews, unedited: outside-editorial-openai-2026-12-21.md (editorial, e1) and outside-methods-openai-2026-12-21.md (methods, r1), both on preview v2. Page version answering them: preview v3. The frozen run was not changed. Every change is wording, disclosure or a sensitivity computed beside it: Amendment 1 (input-size framing, with its own timestamped manifest) and a derived own-type baseline, both reported in layer 2.

Status words: Applied; Declined (with the reason); Open (needs data or a decision, listed with what would close it).

## Editorial review (e1)
- e1-1 Headline/deck/opening/finding: Applied. Title 60 chars, Bitcoin in it, no "quantum-proof"; deck and lede start from the fee mechanism; finding names Bitcoin, dates the coin set, says "cost more to add to a transaction".
- e1-2 Specialist terms: Applied. Coin, signature, sats, size unit glossed in the lede; Taproot in dfn; scheme names given by role (current type, lightest new, large); UTXO, dust, vB, own-type moved to layer 2.
- e1-3 Denominators: Applied. 1 in 100 / 46 in 100 / 45 newly, all "of all coins"; 0.002% is tied to the newly crossing coins; above-1,000-sat subgroup count and value both in layer 2 (T2). The unsupported FAQ claim is gone.
- e1-4 Two questions, $10.82, change: Applied. One chart per question; chart 2 says modeled fee on recorded amounts, includes change, not purchases; $10.82 used, a literal $10 only in layer 2. Open: how the protocol selects transactions beyond "1-2 outputs" is described from pay_hist.py; first block of the 52,560-block window not checked.
- e1-5 Fee analogy / assurance / consolidation: Applied. Postage comparison holds size and rate fixed; "normal amount" assurance and "Not if" FAQ removed; consolidation objection says overhead is shared, per-coin cost stays, worth not established.
- e1-6 Limits and forecast: Applied. "fill blocks and push fees up" and "understate the shock" removed; fixed-fee scope beside first result; migration kept separate; January timetable dropped. Open: source for the January 2027 timetable is not in the dossier or literature review.
- e1-7 Fee history: Applied. Table reads as share of sampled transactions paying at least each rate; "middling", "busy years", "today's fee" removed; 2026 dated "so far"; rounded zeros shown "under 1%"; sampling detail in layer 2. Open: the exact last day of the 2026 rows is not in the qf120_01 result (needs the sample's last block time).
- e1-8 Economic interpretation / originality: Applied. Cost tied to size not amount explained; why newly affected share falls at higher rates (20 sat/vB: about 5 in 100); Taproot-equivalent rate limited to marginal input cost; novelty bounded to sources checked; "strands"/"make payments uneconomic" gone.
- e1-9 Layering/headings/fairness: Applied. Tests, full table, snapshot audit and reviewer instruction moved to layers 2-3; "two guesses" bullet dropped; headings carry their point; "junk"/"huge"/"shock" removed; "confirmed on a second snapshot" replaced by the scope of the nearby-date check.
- e1-10 Methods-to-materials handoff: Partly applied. Own-type sizes, band interpolation, population, price use and rebuild scope written out. Open (at packaging): links to the histograms, protocol, manifest, results, run record, code and rebuild comparison need the public package; these files are in the private repo. Open: byte-by-byte witness layout per scheme (see r1-3).
- e1-11 Inline links: Applied where a public URL exists: Galaxy (both mentions, press summary), Pont, Pérez-Solà, Bitcoin Core, BIP 340, FIPS 204/205, Falcon, SHRINCS announcement, Bitview, methods note, reading anchors. Open: links for protocol/manifest/results/run/code/comparison (packaging), the weekly price refresh file, the January timetable (no source).
- e1-12 Standalone copy and chart assets: Applied in text: distinct chart titles, subtitles, captions, alt text (aria-label), search title/description, short answer, reader question, source lines with "counts coins, not people". Not done: rendered chart images (charts are HTML bars; no SVG); legibility not signed off; only the 390px top of the page was viewed.

## Methods review (r1)
- r1-1 Protocol/expectations: Applied. E1 as selected branch; E3 total shares at all four rates; cells covered by each check named; A-B headline values 44.77/44.67 and 0.001827/0.001819 with no generalisation; price deviation explicit. Open: freshness rule recheck at release.
- r1-2 Sources of sizes: Partly applied. Standard tables linked, Falcon padded encoding noted, SHRINCS sizes labelled frozen assumptions. Open: a versioned SHRINCS draft or commit with parameter rows.
- r1-3 Input vB framing (critical): Disclosed, not fixed. Frozen constants imply 12/10/14/14/10/10 framing bytes; reviewer's count gives 9 or 13 (at most 0.75 vB, 3.75 sats at 5 sat/vB); frozen run kept and labelled. Open: byte-by-byte layout and a dated amendment plus rerun to see the effect on shares; rounding note (289.5 vs 290 vB) added.
- r1-4 Within-band envelope: Disclosed. Reviewer's 43.6-45.1% and 0.00178-0.00185% reported as conditional. Open: exact sat values near 287.5, 965, 1,000 and actual band counts (new aggregate query on the node).
- r1-5 Estimand and baseline: Applied. Marginal input cost against uniform Taproot stated; own-type baseline 8.97% vs 1.16% shown; stand-alone-spend and wallet assurances removed; dust distinguished from Core policy; consolidation worded as above. The reviewer's 36.96% own-type figure is quoted as the reviewer's and is Open (not computed by us).
- r1-6 SHRINCS reuse/fallback: Applied. First-signature case labelled; +20 sats per earlier signature, threshold 1,005 at two; fallback 57.43% / 0.004942% not a frequency. Open: growth rule check against a pinned draft.
- r1-7 Payment chart: Applied. Population, change, one exchange rate, template carried into chart/summary; $10.82 not $10; literal $10 gives 3.61/6.78/25.17% (our arithmetic, outside frozen cells).
- r1-8 Cutoffs and rebuild scope: Partly applied. Band-edge inclusion, interpolation limits, rebuild differences stated and whole-band exclusion called exploratory. Open: point masses at 965 and 1,000 sats need a new aggregate query; reconciling the two implementations' populations needs a rerun.
- r1-9 Reconciliation: Applied. Tables generated from the JSON; total (45.93%) vs newly (44.77%) kept apart; 74,322,833 coins, 0.001842%; 17.45% and 38.47% (T2); E2 stated as newly costly coin shares. The 24.7%/0.02027% rounding point was not separately re-examined.
- r1-10 Fee context: Applied. Exploratory, at-least wording, 44.77% to 5.35% change explained, equivalent rate limited, migration outside.
- Could-not-verify list: unchanged and listed as Open (pinned drafts, manifests/hashes, node logs, block hashes, histogram generators, exact-value clustering, fee sample selection and 2026 cutoff).


## Later changes on the page
- The headline framing now prices each coin at its own current lock type for "today" (8.97% already cost more to add than they hold), keeping the frozen uniform-Taproot figures (44.77% newly) in layer 2 beside the own-type ones (36.96% newly).
- Amendment 1 (dated December 22, 2026, fingerprinted before the rerun) counts the signature framing bytes literally. The rerun moved no article figure; layer 2 shows both sets.
- The independent rebuild was reconciled with the frozen code and agrees to floating-point precision once three implementation choices are aligned (layer 2).
- Short texts were revised after reading tests with newcomers. The first "In 30 seconds" point and the reader question say "add to a transaction"; other short texts say "spend" for readability, and the lede and "What this means for you" give the exact definition.

## Status at release (December 22, 2026)

The items marked Open above were taken up after preview v3, in this order. The frozen run was not changed.

- r1-3 (input sizes): done as Amendment 1 (`protocol/amendment-1-input-framing.md`), fingerprinted before the rerun; the lightest scheme's newly-dust share moves from 44.77% to 44.76% (`data/results159-amended.json`). It is a sensitivity, not a validated spend path.
- r1-4 and r1-8 (exact values near the cutoffs): done. The unspent-coin set at block 979,536 was recreated on the node, hash-checked against snapshot A, and counted exactly at the cutoffs (`data/exact-bounds.json`, `data/utxo_exact.json`): 44.96% of coins newly dust (0.001831% of all bitcoin), inside the reviewer's envelope. Only totals are published, not the full exact-value table, because it has cells with very few coins.
- r1-5 (own-type baseline): computed by us (`data/own-type-baseline-all-schemes.json`); the reviewer's 36.96% was reproduced.
- r1-8 (rebuild scope): the independent rebuild matches the frozen results to floating-point precision once three named choices are aligned (`data/reimpl-COMPARISON-RECONCILED.md`).
- r1-2 and r1-6 (SHRINCS source and growth rule): the draft BIP 363, version 0.2.0, was read in full on December 22, 2026 and is pinned by file hash (`data/sources/SHRINCS-SOURCE-NOTE.md`). Sizes are unchanged; the draft states growth of 16 or 17 bytes per signature and defines no spend layout.
- r1-1 (freshness): the price file and snapshot dates were rechecked on December 22, 2026; the December 10 close and snapshot A are the data the study uses.
- e1-10 and e1-11 (links): the protocol, manifests, results, run record, code and comparison are linked from the page's materials section.
- Still open: the exact last day of the 2026 fee-sample row (the sample's result does not record it; the page says "so far"); the January 2027 timetable (no source, not used); a git commit id for the SHRINCS draft (the pin is version plus file hash).
- Correction found while packaging: the page's source line named Bitview for the exchange rate; the December 10 close is the weekly refresh's Kraken daily close appended to that series (`data/price-used.json`). The value, $46,866.6, is unchanged.

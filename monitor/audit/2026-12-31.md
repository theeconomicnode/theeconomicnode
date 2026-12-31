# Daily audit, 2026-12-31

**Result: 116 problem(s)** (run 2026-12-31T18:15Z)

## Workflows failing on main: problem
- Open escalation for 0 day(s): "Merge Zenodo DOIs from branch zenodo/doi-52851398206" (issue 1557, https://github.com/theeconomicnode/theeconomicnode/issues/1557)
- Open escalation for 0 day(s): "Merge Zenodo DOIs from branch zenodo/doi-52814707822" (issue 1550, https://github.com/theeconomicnode/theeconomicnode/issues/1550)
- Open escalation for 1 day(s): "Merge Zenodo DOIs from branch zenodo/doi-52741402116" (issue 1539, https://github.com/theeconomicnode/theeconomicnode/issues/1539)
- Open escalation for 1 day(s): "Merge Zenodo DOIs from branch zenodo/doi-52740919507" (issue 1538, https://github.com/theeconomicnode/theeconomicnode/issues/1538)
- Open escalation for 1 day(s): "Merge Zenodo DOIs from branch zenodo/doi-52737103131" (issue 1533, https://github.com/theeconomicnode/theeconomicnode/issues/1533)

## Scheduled workflows: ok

## Posts and releases, next 7 days: problem
- Tue Jan 05: no social post and no release queued
- Wed Jan 06: no social post and no release queued

## Posts held past their slot: ok

## Posts accepted but not delivered: ok

## Independent archive copies: problem
- No Internet Archive copy yet: https://theeconomicnode.com/data/small-bitcoin-coins-are-spent-more-often/v2/small-bitcoin-coins-are-spent-more-often-v2.5.zip
- No Internet Archive copy yet: https://theeconomicnode.com/data/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/v1/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed-v1.4.zip
- No Internet Archive copy yet: https://theeconomicnode.com/data/which-currencies-do-bitcoin-amounts-round-to/v1/which-currencies-do-bitcoin-amounts-round-to-v1.2.zip
- No Internet Archive copy yet: https://theeconomicnode.com/research/repeated-bitcoin-amounts-keep-their-dollar-value-more-often/
- No Internet Archive copy yet: https://theeconomicnode.com/data/bitcoin-fees-weigh-most-on-small-transactions/v1/bitcoin-fees-weigh-most-on-small-transactions-v1.3.zip
- Re-requested the "Archive published studies" workflow

## Weekly freshness coverage: problem
- "Is anything priced in bitcoin, or is it all dollars?" has no freshness block yet: The results are archived through block 979,414 (December 9, 2026) with a frozen protocol; no weekly rerun is wired to this study's script yet. (needs A freshness block (script, arguments, headline tolerances) added in a new version, or a rerun on later blocks published as a separate dated update.)
- "Is bitcoin spent more or less than it used to be?" has no freshness block yet: The frozen script rebuilds the stock from genesis through block 979,718 (December 11, 2026); the weekly refresh does not supply that input, and 2026 is a partial, descriptive period. (needs A refresh input that extends the full-chain stock, then a freshness block in a new version, or a rerun on later blocks published as a separate dated update.)
- "In 2014–25, big coins were spent more, but less so lately" has no freshness block yet: The frozen script also needs the full-chain stock through block 979,414 (December 9, 2026; analysis cutoff December 8), which the weekly refresh does not yet merge into one input; 2026 is held out. (needs A merged refresh input for the full-chain stock, then a freshness block in a new version, or a rerun with later blocks published as a separate dated update.)
- "Bitcoin sometimes ran slow. Did its fees go up when it did?" has no freshness block yet: The test window is 2016 to 2024 and the frozen results use difficulty periods to block 979,892; the weekly refresh does not feed the frozen script. (needs A freshness block with tolerances in a new version, or a rerun with later difficulty periods published as a separate dated update.)
- "Bitcoin's miners could slow it down together. Did they?" has no freshness block yet: The test uses the even-numbered difficulty periods 16 to 484 (through November 27, 2026) fixed in advance; later periods are not part of the protocol. (needs A forward test on later difficulty periods, or a freshness block in a new version, published as a separate dated update.)
- "Did old-style Bitcoin transactions switch, or just fade?" has no freshness block, so the weekly freshness check does not cover it
- "After an hour, was bitcoin spent more often than usual?" has no freshness block yet: The results cover transaction inputs from January 2015 to November 2026 outside the discovery sample; the weekly refresh does not feed the frozen script. (needs A freshness block in a new version, or a rerun on later months published as a separate dated update.)
- "Do Bitcoin amounts match round dollar figures, like $50?" has no freshness block yet: The tests cover days through November 30, 2026 (the block range read runs a few days past it). A dated rerun to December 13, 2026 is reported on the page; its output file is not in the package. (needs A freshness block in a new version, or a rerun on later blocks published as a separate dated update.)
- "Do bigger Bitcoin coins have locks with more keys?" has no freshness block yet: The protocol fixed the period at 2013-01-01 to 2025-12-17 before the run; transactions from December 18, 2025 on were seen during exploration and are not used (evidence class C). (needs A forward test on later years, published as a separate update.)
- "On Bitcoin, small coins carry far more fees than value" has no freshness block yet: The archived results run to December 20, 2026; 2026 is a partial year and never a test year. (needs A rerun with later blocks, published as a separate dated update.)
- "Would new Bitcoin signatures cost more than tiny coins hold?" has no freshness block yet: The coin set is the December 10, 2026 snapshot; a different day gives somewhat different shares. (needs A rerun on a later coin set, published as a separate dated update.)
- "An address gets bitcoin twice: do the dollar values match?" has no freshness block yet: Series are built from receiving scripts keyed during a full-chain pass (keys deleted after the run); the weekly refresh does not keep script identity, so the frozen analysis cannot rerun on it. (needs A refresh input of recurring-series move pairs for the held-out half (a new collection pass), or a separately dated reassessment.)
- "How big a bite do Bitcoin fees take from small amounts?" has no freshness block, so the weekly freshness check does not cover it

## DOIs on published studies: ok

## Translations: problem
- Translation not on the site: /es/data/ (incomplete (52 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /pt/data/ (incomplete (52 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /zh/data/ (incomplete (52 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ja/data/ (incomplete (52 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ko/data/ (incomplete (52 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /tr/data/ (incomplete (52 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /vi/data/ (incomplete (52 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /hi/data/ (incomplete (52 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /id/data/ (incomplete (52 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /de/data/ (incomplete (52 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /es/glossary/ (incomplete (31 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /pt/glossary/ (incomplete (31 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /zh/glossary/ (incomplete (31 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ja/glossary/ (incomplete (31 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ko/glossary/ (incomplete (31 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /tr/glossary/ (incomplete (31 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /vi/glossary/ (incomplete (31 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /hi/glossary/ (incomplete (31 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /id/glossary/ (incomplete (31 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /de/glossary/ (incomplete (31 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /es/media-kit/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /pt/media-kit/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /zh/media-kit/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ja/media-kit/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ko/media-kit/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /tr/media-kit/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /vi/media-kit/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /hi/media-kit/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /id/media-kit/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /de/media-kit/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /es/methods/measures/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /pt/methods/measures/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /zh/methods/measures/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ja/methods/measures/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ko/methods/measures/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /tr/methods/measures/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /vi/methods/measures/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /hi/methods/measures/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /id/methods/measures/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /de/methods/measures/ (incomplete (23 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /es/methods/timestamps/ (incomplete (8 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /pt/methods/timestamps/ (incomplete (8 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /zh/methods/timestamps/ (incomplete (8 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ja/methods/timestamps/ (incomplete (8 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ko/methods/timestamps/ (incomplete (8 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /tr/methods/timestamps/ (incomplete (8 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /vi/methods/timestamps/ (incomplete (8 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /hi/methods/timestamps/ (incomplete (8 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /id/methods/timestamps/ (incomplete (8 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /de/methods/timestamps/ (incomplete (8 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /es/podcast/ (incomplete (1 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /pt/podcast/ (incomplete (1 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /zh/podcast/ (incomplete (1 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ja/podcast/ (incomplete (1 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ko/podcast/ (incomplete (1 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /tr/podcast/ (incomplete (1 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /vi/podcast/ (incomplete (1 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /hi/podcast/ (incomplete (1 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /id/podcast/ (incomplete (1 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /de/podcast/ (incomplete (1 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /es/questions/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /pt/questions/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /zh/questions/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ja/questions/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ko/questions/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /tr/questions/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /vi/questions/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /hi/questions/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /id/questions/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /de/questions/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /es/reading-paths/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /pt/reading-paths/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /zh/reading-paths/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ja/reading-paths/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ko/reading-paths/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /tr/reading-paths/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /vi/reading-paths/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /hi/reading-paths/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /id/reading-paths/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /de/reading-paths/ (incomplete (4 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /es/work-with-us/sample-standard/ (incomplete (2 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /pt/work-with-us/sample-standard/ (incomplete (2 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /zh/work-with-us/sample-standard/ (incomplete (2 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ja/work-with-us/sample-standard/ (incomplete (2 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ko/work-with-us/sample-standard/ (incomplete (2 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /tr/work-with-us/sample-standard/ (incomplete (2 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /vi/work-with-us/sample-standard/ (incomplete (2 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /hi/work-with-us/sample-standard/ (incomplete (2 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /id/work-with-us/sample-standard/ (incomplete (2 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /de/work-with-us/sample-standard/ (incomplete (2 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts

## Notable mentions (weekly mention check): ok


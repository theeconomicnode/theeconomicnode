# Daily audit, 2026-12-22

**Result: 55 problem(s)** (run 2026-12-22T18:04Z)

## Workflows failing on main: problem
- Open escalation for 0 day(s): "Merge Zenodo DOIs from branch zenodo/doi-51057799081" (issue 896, https://github.com/theeconomicnode/theeconomicnode/issues/896)
- Open escalation for 0 day(s): "Failing: Distribution: dataset mirrors (Kaggle, Hugging Face)" (issue 890, https://github.com/theeconomicnode/theeconomicnode/issues/890)
- Open escalation for 0 day(s): "Merge Zenodo DOIs from branch zenodo/doi-51048685535" (issue 889, https://github.com/theeconomicnode/theeconomicnode/issues/889)
- Open escalation for 0 day(s): "Merge Zenodo DOIs from branch zenodo/doi-51047755844" (issue 888, https://github.com/theeconomicnode/theeconomicnode/issues/888)
- Open escalation for 0 day(s): "Merge Zenodo DOIs from branch zenodo/doi-51046111076" (issue 887, https://github.com/theeconomicnode/theeconomicnode/issues/887)
- Open escalation for 0 day(s): "Failing: Monitor: podcast feed and listings" (issue 884, https://github.com/theeconomicnode/theeconomicnode/issues/884)
- Open escalation for 0 day(s): "Failing: Distribution: publish approved posts" (issue 877, https://github.com/theeconomicnode/theeconomicnode/issues/877)
- Open escalation for 0 day(s): "Merge Zenodo DOIs from branch zenodo/doi-50890649909" (issue 832, https://github.com/theeconomicnode/theeconomicnode/issues/832)
- Open escalation for 0 day(s): "Merge Zenodo DOIs from branch zenodo/doi-50866807213" (issue 809, https://github.com/theeconomicnode/theeconomicnode/issues/809)
- Open escalation for 1 day(s): "Merge Zenodo DOIs from branch zenodo/doi-50863964369" (issue 806, https://github.com/theeconomicnode/theeconomicnode/issues/806)
- Open escalation for 1 day(s): "Merge Zenodo DOIs from branch zenodo/doi-50844908252" (issue 760, https://github.com/theeconomicnode/theeconomicnode/issues/760)
- Open escalation for 1 day(s): "Merge Zenodo DOIs from branch zenodo/doi-50804601090" (issue 738, https://github.com/theeconomicnode/theeconomicnode/issues/738)
- Open escalation for 1 day(s): "Failing: Monitor: weekly site health and indexing" (issue 717, https://github.com/theeconomicnode/theeconomicnode/issues/717)
- Open escalation for 1 day(s): "Merge Zenodo DOIs from branch zenodo/doi-50752064558" (issue 716, https://github.com/theeconomicnode/theeconomicnode/issues/716)
- Open escalation for 1 day(s): "Merge Zenodo DOIs from branch zenodo/doi-50748705745" (issue 714, https://github.com/theeconomicnode/theeconomicnode/issues/714)
- Open escalation for 1 day(s): "Merge Zenodo DOIs from branch zenodo/doi-50746142745" (issue 712, https://github.com/theeconomicnode/theeconomicnode/issues/712)
- Open escalation for 1 day(s): "Merge Zenodo DOIs from branch zenodo/doi-50744526742" (issue 710, https://github.com/theeconomicnode/theeconomicnode/issues/710)
- Open escalation for 1 day(s): "Merge Zenodo DOIs from branch zenodo/doi-50742482278" (issue 707, https://github.com/theeconomicnode/theeconomicnode/issues/707)
- Open escalation for 1 day(s): "Merge Zenodo DOIs from branch zenodo/doi-50739675360" (issue 704, https://github.com/theeconomicnode/theeconomicnode/issues/704)

## Scheduled workflows: problem
- "Distribution: publish approved posts": latest run on main ended "failure" (https://github.com/theeconomicnode/theeconomicnode/actions/runs/51125692218)
- "Monitor: podcast feed and listings": latest run on main ended "failure" (https://github.com/theeconomicnode/theeconomicnode/actions/runs/51113500126)
- "Monitor: weekly site health and indexing": latest run on main ended "failure" (https://github.com/theeconomicnode/theeconomicnode/actions/runs/50863941069)

## Posts and releases, next 7 days: problem
- 2026-12-21-bitcoins-six-confirmation-bunching-shrank-to-a-seventh-narrated: due Wed Dec 23 with no outside review of its current text (dispatch distribution-review.yml, or wait for the nightly run)

## Independent archive copies: problem
- No Internet Archive copy yet: https://theeconomicnode.com/data/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/v1/bitcoins-six-confirmation-bunching-shrank-to-a-seventh-v1.1.zip
- No Internet Archive copy yet: https://theeconomicnode.com/data/which-currencies-do-bitcoin-amounts-round-to/v1/which-currencies-do-bitcoin-amounts-round-to-v1.1.zip
- Re-requested the "Archive published studies" workflow

## Weekly freshness coverage: problem
- "Is anything priced in bitcoin, or is it all dollars?" has no freshness block, so the weekly freshness check does not cover it
- "Is bitcoin spent more or less than it used to be?" has no freshness block, so the weekly freshness check does not cover it
- "Big bitcoin coins are spent more, but the gap shrank" has no freshness block, so the weekly freshness check does not cover it
- "Bitcoin sometimes ran slow. Did its fees go up when it did?" has no freshness block, so the weekly freshness check does not cover it
- "Bitcoin's miners could slow it down together. Did they?" has no freshness block, so the weekly freshness check does not cover it
- "After an hour, was bitcoin spent more often than usual?" has no freshness block, so the weekly freshness check does not cover it
- "Do Bitcoin amounts match round dollar figures, like $50?" has no freshness block, so the weekly freshness check does not cover it
- "Do bigger Bitcoin coins have locks with more keys?" has no freshness block yet: The protocol fixed the period at 2013-01-01 to 2025-12-17 before the run; transactions from December 18, 2025 on were seen during exploration and are not used (evidence class C). (needs A forward test on later years, published as a separate update.)

## DOIs on published studies: problem
- "Is anything priced in bitcoin, or is it all dollars?" has been live 12 days with no DOI: dispatch distribution-zenodo.yml (dry_run false) and merge its DOI pull request

## Translations: problem
- Translation not on the site: /es/research/does-anyone-price-in-bitcoin/ (blocked (7 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /pt/research/does-anyone-price-in-bitcoin/ (blocked (9 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /zh/research/does-anyone-price-in-bitcoin/ (blocked (13 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ja/research/does-anyone-price-in-bitcoin/ (blocked (10 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ko/research/does-anyone-price-in-bitcoin/ (blocked (10 issues; run tools/translate/translate.py check)); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /es/about/ (unreviewed); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /pt/about/ (unreviewed); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /zh/about/ (unreviewed); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ja/about/ (unreviewed); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ko/about/ (unreviewed); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /tr/about/ (unreviewed); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /vi/about/ (unreviewed); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /hi/about/ (unreviewed); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /id/about/ (unreviewed); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /de/about/ (unreviewed); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /es/subscribe/ (unreviewed); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /pt/subscribe/ (unreviewed); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /zh/subscribe/ (unreviewed); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ja/subscribe/ (unreviewed); fine for a day while reviews run, a problem if it lasts
- Translation not on the site: /ko/subscribe/ (unreviewed); fine for a day while reviews run, a problem if it lasts

## Notable mentions (weekly mention check): ok


# Daily audit, 2026-12-28

**Result: 31 problem(s)** (run 2026-12-28T10:58Z)

## Workflows failing on main: problem
- Open escalation for 0 day(s): "Failing: Monitor: every link" (issue 1418, https://github.com/theeconomicnode/theeconomicnode/issues/1418)
- Open escalation for 0 day(s): "Failing: Monitor: weekly site health and indexing" (issue 1417, https://github.com/theeconomicnode/theeconomicnode/issues/1417)
- Open escalation for 0 day(s): "Merge Zenodo DOIs from branch zenodo/doi-52229653261" (issue 1411, https://github.com/theeconomicnode/theeconomicnode/issues/1411)
- Open escalation for 0 day(s): "Merge Zenodo DOIs from branch zenodo/doi-52229330606" (issue 1410, https://github.com/theeconomicnode/theeconomicnode/issues/1410)
- Open escalation for 0 day(s): "Merge Zenodo DOIs from branch zenodo/doi-52102158347" (issue 1273, https://github.com/theeconomicnode/theeconomicnode/issues/1273)
- Open escalation for 1 day(s): "Merge Zenodo DOIs from branch zenodo/doi-51978629525" (issue 1240, https://github.com/theeconomicnode/theeconomicnode/issues/1240)

## Scheduled workflows: problem
- "Monitor: every link": latest run on main ended "failure" (https://github.com/theeconomicnode/theeconomicnode/actions/runs/52259450801)
- "Monitor: weekly site health and indexing": latest run on main ended "failure" (https://github.com/theeconomicnode/theeconomicnode/actions/runs/52256333271)

## Posts and releases, next 7 days: ok

## Independent archive copies: problem
- No Internet Archive copy yet: https://theeconomicnode.com/data/does-anyone-price-in-bitcoin/v1/does-anyone-price-in-bitcoin-v1.6.zip
- No Internet Archive copy yet: https://theeconomicnode.com/data/when-bitcoin-blocks-come-slower-fees-rise/v1/when-bitcoin-blocks-come-slower-fees-rise-v1.2.zip
- No Internet Archive copy yet: https://theeconomicnode.com/data/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/v1/bitcoins-six-confirmation-bunching-shrank-to-a-seventh-v1.2.zip
- No Internet Archive copy yet: https://theeconomicnode.com/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/
- No Internet Archive copy yet: https://theeconomicnode.com/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/
- No Internet Archive copy yet: https://theeconomicnode.com/data/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/v1/would-new-bitcoin-signatures-cost-more-than-small-coins-hold-v1.1.zip
- Could not reach the Internet Archive to check https://theeconomicnode.com/research/small-bitcoin-coins-are-spent-more-often/
- Could not reach the Internet Archive to check https://theeconomicnode.com/data/no-sign-of-miners-gaming-bitcoins-difficulty-clock/v1/no-sign-of-miners-gaming-bitcoins-difficulty-clock-v1.2.zip
- Could not reach the Internet Archive to check https://theeconomicnode.com/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/
- Could not reach the Internet Archive to check https://theeconomicnode.com/data/which-currencies-do-bitcoin-amounts-round-to/v1/which-currencies-do-bitcoin-amounts-round-to-v1.2.zip
- Could not reach the Internet Archive to check https://theeconomicnode.com/data/bitcoin-do-bigger-coins-more-often-show-multisig-locks/v1/bitcoin-do-bigger-coins-more-often-show-multisig-locks-v1.1.zip
- Could not reach the Internet Archive to check https://theeconomicnode.com/data/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/v1/bitcoin-do-small-coins-pay-more-than-their-share-of-fees-v1.0.zip
- Re-requested the "Archive published studies" workflow

## Weekly freshness coverage: problem
- "Is anything priced in bitcoin, or is it all dollars?" has no freshness block yet: The results are archived through block 979,414 (December 9, 2026) with a frozen protocol; no weekly rerun is wired to this study's script yet. (needs A freshness block (script, arguments, headline tolerances) added in a new version, or a rerun on later blocks published as a separate dated update.)
- "Is bitcoin spent more or less than it used to be?" has no freshness block yet: The frozen script rebuilds the stock from genesis through block 979,718 (December 11, 2026); the weekly refresh does not supply that input, and 2026 is a partial, descriptive period. (needs A refresh input that extends the full-chain stock, then a freshness block in a new version, or a rerun on later blocks published as a separate dated update.)
- "In 2014–25, big coins were spent more, but less so lately" has no freshness block yet: The frozen script also needs the full-chain stock through block 979,414 (December 9, 2026; analysis cutoff December 8), which the weekly refresh does not yet merge into one input; 2026 is held out. (needs A merged refresh input for the full-chain stock, then a freshness block in a new version, or a rerun with later blocks published as a separate dated update.)
- "Bitcoin sometimes ran slow. Did its fees go up when it did?" has no freshness block yet: The test window is 2016 to 2024 and the frozen results use difficulty periods to block 979,892; the weekly refresh does not feed the frozen script. (needs A freshness block with tolerances in a new version, or a rerun with later difficulty periods published as a separate dated update.)
- "Bitcoin's miners could slow it down together. Did they?" has no freshness block yet: The test uses the even-numbered difficulty periods 16 to 484 (through November 27, 2026) fixed in advance; later periods are not part of the protocol. (needs A forward test on later difficulty periods, or a freshness block in a new version, published as a separate dated update.)
- "After an hour, was bitcoin spent more often than usual?" has no freshness block yet: The results cover transaction inputs from January 2015 to November 2026 outside the discovery sample; the weekly refresh does not feed the frozen script. (needs A freshness block in a new version, or a rerun on later months published as a separate dated update.)
- "Do Bitcoin amounts match round dollar figures, like $50?" has no freshness block yet: The tests cover days through November 30, 2026 (the block range read runs a few days past it). A dated rerun to December 13, 2026 is reported on the page; its output file is not in the package. (needs A freshness block in a new version, or a rerun on later blocks published as a separate dated update.)
- "Do bigger Bitcoin coins have locks with more keys?" has no freshness block yet: The protocol fixed the period at 2013-01-01 to 2025-12-17 before the run; transactions from December 18, 2025 on were seen during exploration and are not used (evidence class C). (needs A forward test on later years, published as a separate update.)
- "On Bitcoin, small coins carry far more fees than value" has no freshness block yet: The archived results run to December 20, 2026; 2026 is a partial year and never a test year. (needs A rerun with later blocks, published as a separate dated update.)
- "Would new Bitcoin signatures cost more than tiny coins hold?" has no freshness block yet: The coin set is the December 10, 2026 snapshot; a different day gives somewhat different shares. (needs A rerun on a later coin set, published as a separate dated update.)

## DOIs on published studies: ok

## Translations: ok

## Notable mentions (weekly mention check): ok


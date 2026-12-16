# Outside review of 2026-12-28-small-dollar-on-chain-activity-lagged-after-two-fee-surges-short-limits

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-16, about $0.02 (one call shared by 9 posts on the same source).

Hold for human review of the limitations copied from metadata. The detailed methods do not support reading the episodes as independent replications or the simulated false-alarm rate as the probability that the reported result is false.

## Findings

- **F1** (critical, rule 2, YouTube description, first paragraph; claim table): “Payment-shaped transactions are not payments” says categorically that the counted transactions are not payments. The study cannot verify which are payments; some may be.  
  Fix: Use “They are a proxy (a stand-in measure), not verified payments or people,” or “It counts transaction shapes, not payments, so it cannot say whether fewer people made small payments.”
- **F2** (major, rule 2, YouTube description, dollar-valuation paragraph; claim table): “The fixed-sat control finds no shortfall” is ambiguous between not detecting a comparable gap and establishing its absence. The 2020–21 fixed-amount trend interval was too wide to distinguish a shortfall from a rise.  
  Fix: Use “Counted in fixed bitcoin amounts, no comparable shortfall was detected.”
- **F3** (critical, rule 1, YouTube description, episode-count paragraph; claim table): “Only two independent surges are tested” implies independent evidence. The page treats 2023–24 as secondary evidence rather than an independent replication.  
  Fix: Use “only two episodes are tested, the second as secondary evidence rather than an independent replication.”
- **F4** (critical, rule 2, YouTube description, power and false-alarm paragraph; claim table): “A 2023-24 shortfall reading carries about a 7% false-alarm rate” invites readers to take 7% as the chance that the observed finding is false. It is the share of simulated zero-gap histories that were labelled a shortfall or stronger. The 17–18% estimate likewise comes from simulations of the dollar test, not the fixed-amount check.  
  Fix: Specify “dollar test only” and “shortfall or stronger 17 to 18% of the time.” For 2023–24, say “in the simulated zero-gap scenario … a shortfall-or-stronger label came up in … 72 for 2023–24 … 7.2%.” Retain “These are properties of the simulated design under its noise model, not the probability that this result is a false alarm.”
- **F5** (major, rule 2, YouTube description, final limitations paragraph): “Activity on Lightning, exchanges and other layers is not observed” is broader than the stated blind spot. The exchange example is transfers inside exchanges that leave no main-chain record, not every transaction involving an exchange.  
  Fix: Use “Lightning or to transfers inside exchanges, which need not leave a record on the main chain,” and “This study sees only the main chain.”
- **F6** (minor, rule 0, YouTube description, trend-sensitivity paragraph): “78-week pre-trend,” “own-trend interval” and “log-price covariate” are left unexplained in a Short aimed at a general audience.  
  Fix: Use “with a shorter trend window, both trend comparisons become inconclusive, and allowing for bitcoin's price makes the 2023–24 trend comparison inconclusive.”

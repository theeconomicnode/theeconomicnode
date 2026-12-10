# Outside review of 2026-12-10-does-anyone-price-in-bitcoin-bank-definition

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-10, about $0.04.

Revise before publication. The three percentages match the study, but the posts omit qualifications needed to interpret the comparison, X lacks the study link, and the chart source is not identified in the supplied copy.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X part 1; claim table, first claim): “Small outputs, 2025” leaves out the under-$100 cutoff and the restriction to simple transactions. The Bluesky and Nostr alt text gives that scope, but the posts themselves do not.  
  Fix: Replace “Small outputs, 2025” with “Small outputs (under $100) in simple transactions, 2025” in the posts and claim table.
- **F2** (major, rule 2, Bluesky, Nostr and X part 1; claim table, first claim): “3.9% round in dollars” reads like a raw observed share. The dollar estimate subtracts the share expected by chance; the sat figures are shares of exact multiples. The Bluesky and Nostr alt text already preserves this distinction.  
  Fix: Use “3.9% round in dollars (net of chance)” and label the sat figures “multiples of 10,000 sats” and “multiples of 1,000 sats.”
- **F3** (major, rule 3, Bluesky, Nostr and X part 1): “Which ‘wins’” and “the answer flips” give the rounding comparison without its interpretive limit. The result describes amounts written on-chain, not prices or the currency people had in mind.  
  Fix: After the comparison and before the study link, add: “These numbers describe how amounts are written, not what anything is priced in.”
- **F4** (major, rule 2, Bluesky, Nostr and X part 1): “Small outputs” does not carry through the study’s warning that outputs are not payments. The count includes change, which can shift either share, and does not see Lightning or custodial payments one by one.  
  Fix: Add “Outputs, not payments: change outputs are included and cannot be separated” and “These are small on-chain outputs only.”
- **F5** (major, rule 2, Bluesky, Nostr and X part 1; claim table, second claim): “Move the line and the answer flips” leaves out that both bitcoin thresholds were fixed before the test and that 10,000 sats was the headline measure. X says both are reported, but not that this was decided in advance.  
  Fix: Use the FAQ wording in the posts and as support in the claim table: “We fixed in advance that the headline uses 10,000 sats and that the 1,000-sat result is shown beside it.”
- **F6** (major, rule 10, Bluesky, Nostr and X part 1): Flag for human approval: “which ‘wins’” compares measures that can change for different mechanical reasons. Daily closes can miss dollar rounding on volatile days, and the fixed sat step grew stricter for small outputs as the price rose. The effect of the fixed step remains untested.  
  Fix: Qualify the comparison with the study’s limitations: “Daily closing prices miss some dollar-round amounts on volatile days; the calm-day check keeps the 2025 crossover.” “The bitcoin test is a fixed sat step, which grew stricter for small outputs as the price rose; its effect is untested.”
- **F7** (major, rule 5, Bluesky and Nostr part 1 image alt and accompanying copy): The alt text beginning “Bar chart of outputs under $100” gives the year, units and values, but neither it nor the accompanying copy identifies the chart’s data source. A study link is present, but no chart caption with source credit is supplied.  
  Fix: Keep the 2025 scope, percentage units and sat multiples. In the caption, credit “Data from our own full node” and “Bitview daily bitcoin price in US dollars (close),” and state: “At multiples of 10,000 sats (0.0001 BTC), dollars lead among small outputs. At multiples of 1,000 sats, bitcoin does.”
- **F8** (major, rule 9, X part 1): The post ends with “rather than pick the one that flatters an answer” and provides no link to the original study.  
  Fix: End with https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/
- **F9** (minor, rule 7, Bluesky, Nostr and X part 1): Bluesky and Nostr repeat the same copy verbatim, and X reprises the same lead, figures and conclusion with different line breaks and one added sentence.  
  Fix: Give one version a different published lead, such as “Less than before: the share round to 1,000 sats averaged 21.5% in 2015–19 and 6.7% in 2022–26.”

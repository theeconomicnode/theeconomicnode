# Outside review of 2026-12-18-small-bitcoin-coins-are-spent-more-often-video-plain

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.10.

Hold publication: all three versions say that bitcoin overall moves less, but the study measured only movement from eligible coins already present at the start of each three-month period. The Bluesky and X versions also need to define which small coins the finding covers and give the periods compared.

## Findings

- **F1** (critical, rule 2, Bluesky and X parts 1–3; YouTube opening and slowdown paragraph): “Yet bitcoin overall is spent less” and “why does bitcoin overall move less?” present a result about all bitcoin movement. The study follows only coins of 1,000 sats or more already present at each three-month start. Bluesky and X give the start-of-period restriction only in part 3 and never give the minimum size; YouTube gives both restrictions, but its opening and its question still state the broader claim.  
  Fix: Replace “Yet bitcoin overall is spent less” with “Less bitcoin was spent from coins of 1,000 sats or more already there at the start of each three-month period.” Replace “why does bitcoin overall move less?” with “Why did less bitcoin move from those coins?”
- **F2** (critical, rule 2, Bluesky and X part 1): “Small bitcoin coins are spent more often than same-age coins used to be” leaves “small” unbounded. This reads as a finding about all small pieces, including those below 1,000 sats, which the study excluded. It also leaves the two comparison periods unstated.  
  Fix: Say “Of the coins already there at the start of each three-month period, those from 1,000 sats to under 0.01 BTC were spent more often in 2023–25 than coins of the same age in 2013–16.”
- **F3** (major, rule 3, Bluesky and X part 2; YouTube slowdown paragraph): “Part of it is that coins got older” gives the interpretation before explaining what was compared. “Older coins alone would explain about half the slowdown, but the range runs from 39% to 96%” gives the right figures, but leaves out the assumption behind the estimate and what makes it vary.  
  Fix: Say “If coins of each age had kept being spent as often as in 2013–16, older coins alone would explain about half of the slowdown from 2016–17 to 2023–25. The estimate runs from 39% to 96%, depending on which three-month periods are included.”
- **F4** (major, rule 2, Bluesky and X part 1; YouTube small-coin finding): The unqualified “were spent more often” reports the observed direction but drops the study's caution that the small-coin result passed its test only narrowly.  
  Fix: Add “This passed the test we set, but only narrowly.”
- **F5** (major, rule 3, Bluesky and X part 1; YouTube opening and small-coin finding): “Coins are spent more often” can sound like the same piece was spent repeatedly. The definition explains what a coin is, but not that each coin is used up when it is spent. The descriptions also omit the approved figure that makes the count comparison concrete.  
  Fix: Add “A coin can be spent only once. The difference was about one extra spend a year for every five or six small coins.”
- **F6** (major, rule 2, YouTube slowdown paragraph): “Bitcoin worth about the coins' whole value was spent in a year in 2016–17” can read as an actual year of spending from one starting set of coins. The figures are yearly rates calculated from three-month spending, averaged over the periods compared.  
  Fix: Say “We count how much bitcoin is spent from those coins in each three-month period, then turn that into a yearly rate. At that pace, the amount spent in a year fell from about the coins' whole value in 2016–17 to about two thirds in 2023–25.”
- **F7** (minor, rule 0, YouTube description, slowdown paragraph): “So why does bitcoin overall move less?” starts the interpretation before the description gives the evidence for the fall; the comparison from about the coins' whole value to about two thirds comes at the end of the paragraph.  
  Fix: Put the 2016–17 to 2023–25 spending comparison before the explanation about older coins.
- **F8** (major, rule 2, Video title card, as quoted in the alt text): “Small bitcoin coins are spent more often” drops the comparison with coins of the same age. The video title supplies that comparison, but the title card can read as a finding about small coins without adjusting for their age.  
  Fix: Use the published chart caption: “Small coins are spent more often than coins of the same age used to be.”
- **F9** (major, rule 5, Video alt text, all three charts): “Each with its published caption” does not identify the source in the supplied description. The ranges “2014 to 2026” and “2012 to 2026” also omit that the last year is partial. The supplied alt text does not establish what appears on screen.  
  Fix: Retain the published captions and source line on screen and include the source and cutoff in the alt text: “Source: The Economic Node. Existing coins only; coins, not people. 2026 is to December 11, a partial year.”
- **F10** (major, rule 5, Video alt text, third chart): “Actual value velocity of existing coins falls from about 0.99 … to 0.63” gives the numbers without saying what they measure.  
  Fix: Use the published unit: “Bitcoin spent each year from existing coins, as a share of those coins.”
- **F11** (minor, rule 5, Video alt text, first chart): “0.01–1 BTC and 1 BTC or more” makes the two size groups appear to overlap at exactly 1 BTC.  
  Fix: Use “0.01 to under 1 BTC and 1 BTC or more.”
- **F12** (major, rule 3, Claim table): “The share of bitcoin spent each year from coins … fell” could mean those coins accounted for a falling share of all spending. The denominator is the value of the eligible coins themselves. The cited “finding_sentence” does not establish the size limits, periods or yearly measure.  
  Fix: Use “Bitcoin spent each year from existing coins, as a share of those coins.” Cite the page's measurement paragraph and the “Value velocity by window” table for the slowdown, and study.json's “discovery.sentence” for the small-coin comparison.

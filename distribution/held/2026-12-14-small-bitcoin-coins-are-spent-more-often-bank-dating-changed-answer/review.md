# Outside review of 2026-12-14-small-bitcoin-coins-are-spent-more-often-bank-dating-changed-answer

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-13, about $0.02 (one call shared by 5 posts on the same source).

Block as written. The comparison needs to distinguish the first run’s proxy-measured slowdown from the corrected slowdown and state which coins the main estimate covers.

## Findings

- **F1** (critical, rule 2, Bluesky, Nostr and X, part 1): “First run: older coins alone would explain about three quarters of the … slowdown in yearly spending from existing coins” describes the first run as if it measured the same starting stock and slowdown as the correction. The proxy admitted some coins created just after the quarter began, along with their quick spending. That changed the measured slowdown as well as the share attributed to ageing.  
  Fix: Add: “Some coins created just after a three-month period began were counted as if they already existed at its start, along with their quick spending.” Then use: “When we counted exactly which coins existed at the start of each period, the share fell to about half, and the result became unresolved.”
- **F2** (critical, rule 2, Bluesky, Nostr and X, part 1): “Spending from existing coins” does not state the 1,000-sat minimum for the main estimates. The sensitivity chart includes other minimum sizes, but that does not make the corrected main estimate an all-output result.  
  Fix: Identify the main comparison as a test “for outputs of 1,000 sats or more”, and keep that qualification separate from the chart’s 27 specifications.
- **F3** (major, rule 5, Bluesky and Nostr, part 1 chart description): “27 ways of running the test” gives the specification ranges but does not identify the chart as the exact-quarter-start comparison or distinguish those ranges from the uncertainty of the main estimate. The distinction matters next to a post comparing two runs.  
  Fix: Label the chart “Exact quarter starts (this version)” and add: “These ranges are not the same as the uncertainty of the main estimate.”
- **F4** (major, rule 5, Bluesky and Nostr, part 1 chart description): The supplied “Dot chart” description retains the measure and comparison dates but omits the source credit.  
  Fix: Retain “How you group coins by age changes the answer” and “Source: The Economic Node. Existing coins only; coins, not people.” with the chart.
- **F5** (minor, rule 0, X, part 1 image alt): The X submission includes a “Dot chart” attachment description even though the X version is text only.  
  Fix: Keep the corrected text and remove the image attachment from the X version.
- **F6** (major, rule 10, All versions, publication status): The source page says “Pending publication approval”, while the changelog says “First published, as version 2”. The X line “We publish both” is supported as a description of the research materials, but the supplied records do not settle whether the study is cleared for release.  
  Fix: Confirm “Founder approval to publish” before distributing the post.

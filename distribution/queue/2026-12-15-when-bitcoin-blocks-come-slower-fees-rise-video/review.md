# Outside review of 2026-12-15-when-bitcoin-blocks-come-slower-fees-rise-video

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-15, about $0.07.

No publication blocker in the supplied wording: the 36% estimate, the stronger response at the cheap end and the unresolved results match the study. Clarify what was measured and check that the rendered charts retain their labels and sources.

## Findings

- **F1** (minor, rule 8, Bluesky part 1, X part 1, YouTube part 1): “Yes, strongly:” answers a question that the post does not ask. It reads like an excerpt rather than a standalone opening.  
  Fix: Delete “Yes, strongly:” and lead with “From 2016 to 2024, when blocks came 10% slower”.
- **F2** (major, rule 2, Bluesky part 1, X part 1, YouTube part 1): “When blocks came 10% slower, the median fee rate was about 36% higher” gives the right estimate but does not say that slower means fewer blocks per day or that the estimate compares consecutive periods while allowing for bitcoin price moves.  
  Fix: Add “(10% fewer a day)” after “10% slower” and “allowing for bitcoin price moves” after the estimate. Where space permits, identify the comparison as “241 pairs of consecutive difficulty periods” and give the range, “21% to 46%”.
- **F3** (major, rule 3, Bluesky part 1, X part 1, YouTube part 1; video title-card finding in alt text): “Most at the cheap end” is attached to the median estimate, even though it describes a separate comparison. “Most of all for the cheapest transactions” also leaves unclear that the largest change was proportional, not necessarily the largest change in sats per virtual byte or in total fees.  
  Fix: State the contrast separately: “The largest percentage rise was at the cheap end of the market.”
- **F4** (minor, rule 0, Bluesky part 1, X part 1, YouTube part 1): “Fullness or pool concentration” names the two measures without explaining what they mean to a newcomer.  
  Fix: Use the plain-language caveat: “Two open questions: whether full blocks, or a few large mining pools, make the effect stronger. The data did not settle either.”
- **F5** (major, rule 2, Video title and title card): “When bitcoin blocks come slower, fees rise” is the published title, but on its own it can read as a general claim about total fees. The measured result concerns fee rates in 2016–2024; the video description and title-card finding already give that scope.  
  Fix: Use “When bitcoin blocks come slower, fee rates rise (2016 to 2024)”.
- **F6** (major, rule 5, Video alt text, all three charts): “3 charts from the study, each with its published caption” identifies their origin generally, but the supplied alt text does not retain the published source credit or the eligible-pairs qualification. It also does not show which caption accompanies each chart.  
  Fix: Retain each chart’s published caption and source line: “Source: The Economic Node, per-block statistics from our own full node; difficulty periods 2016–2024 (eligible pairs only). Blocks and fee rates, not people.”
- **F7** (major, rule 5, Video alt text, scatter chart): “Change in blocks per day across, change in the median fee rate up; points slope down, fitted slope -2.9” omits the log-change scale and does not say that the fitted line allows for the bitcoin price.  
  Fix: Identify the axes as “consecutive-period log changes” and add “The line is the fitted relationship after allowing for the bitcoin price.”
- **F8** (major, rule 5, Video alt text, dot chart): “Dot chart with 95% intervals” gives the response units but omits the chart’s own date range. “Cheapest tenth” and “dearest tenth” also leave the denominator unclear: the percentiles are over each block’s space, not a count of transactions.  
  Fix: Use the published subtitle, “Change in fee rate for each 1% more blocks per day, at three points of the fee market, 2016–2024”, and identify the ends as “the cheapest tenth of each block’s space” and “the dearest tenth”.
- **F9** (major, rule 10, YouTube part 1, study-link line): “With its frozen protocol” is supported, but singling out the freeze without saying that the same history had already been explored can suggest a stronger test than the study reports. Flag this wording for human approval if it is retained.  
  Fix: Use “The full study, with its data, methods and limitations”. If retaining the protocol reference, add “not blind and not held-out confirmation”.

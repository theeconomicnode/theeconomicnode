# Outside review of 2026-12-17-no-sign-of-miners-gaming-bitcoins-difficulty-clock-thread

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-17, about $0.02 (one call shared by 6 posts on the same source).

Block publication. The thread has the right figures, but it misstates how Bitcoin reads the clock, what each estimate compares, and what smaller effects the study can see.

## Findings

- **F1** (critical, rule 1, Bluesky, Nostr and X part 1 opening): “Every two weeks … based on how fast recent blocks came” describes a fixed calendar schedule and suggests the reset reads when blocks actually arrived. It happens every 2,016 blocks and uses the times miners write into them.  
  Fix: Use: “Every 2,016 blocks, about every two weeks, Bitcoin resets how hard it is to mine, based on how long those blocks took according to the times miners write into them.”
- **F2** (major, rule 2, Bluesky, Nostr and X part 1): “Miners could gain by slowing down” leaves out that the benefit is shared and the miner who switches off gives up blocks. “We checked 235 two-week periods” is correct for the test, but omits when they were and that they were every other period.  
  Fix: Say “If miners slowed down together before a reset, mining would get easier afterwards. We tested every other period from December 2009 to late November 2026: 235 in all.”
- **F3** (critical, rule 4, Bluesky, Nostr and X part 2, slowdown result): “Blocks came about 1.6% slower than the period's usual pace” presents a simple comparison and does not say it is an average. The 1.6% is the average last-day difference from the pace set by the preceding days after allowing for the same difference mid-period. The descriptive chart uses a different comparison and gives about 1.4% on the last day.  
  Fix: Use: “On the last day, blocks came about 1.6% slower on average than expected from the days before it, after allowing for the same comparison in the middle of the period.”
- **F4** (critical, rule 2, Bluesky, Nostr and X part 2, recorded-time result): “The block times miners record were about 74 seconds late” expands the estimate to recorded block times in general and makes it sound as though lateness was measured against actual arrival. The study estimates a difference for the last block of each period and does not know its cause.  
  Fix: Use: “On average, the period's last block was dated 74 seconds later than expected. We don't know why. We had set 600 seconds in advance as the smallest shift that would matter.”
- **F5** (critical, rule 1, Bluesky, Nostr and X part 3): “We can't see … effects smaller than those limits” is false: the study did find a measurable 74-second shift below its 600-second cutoff. The limits are for what would matter, not what can be measured. “No sign that miners act together” also needs to stay bounded to what the network-wide average can show.  
  Fix: Use: “The network-wide averages are evidence against miners regularly acting together enough to make a meaningful difference. They cannot rule out isolated manipulation, smaller effects, or actions by different miners that cancel out.”
- **F6** (major, rule 5, Bluesky, Nostr and X part 1 chart and alt text): The chart description lists estimates and units but omits the source, date range and the takeaway that both tests fell short of the amounts set in advance. “A dashed line marks 100%” does not say that each measure is compared with its own cutoff.  
  Fix: Retain the published caption and add “Source: The Economic Node. December 2009 to December 2026. The dashed line at 100% marks the smallest effect set in advance for each test. The other half was explored first, not used as a second test.”
- **F7** (minor, rule 0, X part 1 image): The supplied dot-chart alt text indicates an image for a version that is text only by house rule.  
  Fix: Remove the chart attachment from X and retain the figures and their limits in the thread text.

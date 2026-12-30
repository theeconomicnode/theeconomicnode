**Curious newcomer.** The opening gets to an economic question before the methods, and the postage comparison gives the reader a way to understand why the same fee takes a bigger share of a smaller amount. The reader can explain that part back, but may say that small *payments* lost more money or that small transactions stopped and then came back. The page does not establish either. The second finding is harder to explain back because the top reports a comparison with an earlier trend, while the main chart reports a change in the ratio of small to large transactions.

**Bitcoin-literate reader.** The useful contribution is not that Bitcoin charges for space. It is the measured distance from proportional pricing, the different explanations for the fee slope and the gap between size groups, and the way the post-surge result changes with the definition of “small.” The short article gives little of that first distinction, while its second result can sound like a clean price check. A specialist will ask how much of the reversal comes from changing the groups, not just from switching the unit, and whether the large-transaction count is a credible reference.

**Researcher.** The technical and materials layers identify the protocols, estimates, sensitivities and replay route. The main difficulty is locating the status of a result: the fixed-bitcoin ratio was specified in the protocol, but its trend comparison was an additional calculation in the frozen code, and the page promotes the latter at the top. The archive also puts some pre-specified checks under a post-run heading. The distinction between a new set of transactions and a new period is documented, but several summaries overstate what that distinction buys.

## Numbered findings

1. **Major — Headline, opening, finding sentence and first 30-second bullet. The unit and size of the claim are easy to misread.** “Lose to fees” and “lost far more” can mean a larger absolute fee or bitcoin that became unusable. The study compared fees with **recorded transaction value**, which can include bitcoin returned to the originating wallet. It did not measure individual-input economics at a fixed fee, uneconomic coins, losses of coins, or anyone’s behavior. The review focus’s individual-input framing does not match this draft; if that is the intended claim, this is not the article for it. For this article, make the *share* explicit in the question and first answer, and explain the recorded-value denominator where the first percentage appears, not after both charts. Separate the observed result from the conditional arithmetic that an identical fee takes a larger share of a smaller amount. Keep Bitcoin near the front of the headline.

2. **Major — Opening, finding sentence, 30-second surge bullet and first surge chart. The page asks about recovery but shows two different comparisons.** “Come back” and “dropped off” imply a known fall in absolute counts and a subsequent recovery. The study instead looked at one window about a year after each of two surges. It asked whether the small count was below where its earlier trend pointed, and whether the small-to-large count ratio had changed since before the surge. Name both questions before the first surge numbers and tie each chart and figure to one. The −29% and −41% are gaps from projected trends; the two −16% figures in the main chart are changes in ratios, not declines in small counts. Put the implication of the shorter trend window beside the trend result: with less history used to draw the trend, neither below-trend result is conclusive. Do not imply a continuous decline, a recovery, or an effect of fees.

3. **Major — 30-second surge bullet, “The surprising part,” both versions of the price check, and the limits. The two yardsticks do not sort the same transactions.** The draft explains why rising bitcoin prices can move unchanged amounts out of the small-dollar group, but it leaves out the other side of the ratio: the same price movement can qualify more unchanged amounts for the large-dollar group. It also leaves the reader to infer that the fixed-bitcoin bands are dollar bands with the price effect turned off. They are different bands, including a lower bound for small fixed-bitcoin amounts that the dollar band lacks. Explain the two directions of reclassification and the unmatched groups at the result. Lead with the protocol-specified fixed-bitcoin **ratio**, which moved in the opposite direction in both episodes. Keep the additional fixed-bitcoin **trend** fit, its uncertain first estimate, and hypothetical decision labels in Layer 2. Do not describe the reversal as proof that price explains the gaps, that the shortfall disappeared, or that small payments recovered.

4. **Major — “In 30 seconds,” “How we measured,” chart notes and tables, “Next questions” and FAQ. Layer 1 withholds terms the reader needs and supplies test details the reader does not.** At first use, explain what *transaction size* means in each context: recorded amount in the charts, room used on the record in the fee mechanism. Gloss *trend* as a continuation of the earlier pattern, *fee surge* as a jump in the price of space, and *fixed bitcoin amounts* as bands that do not move with the dollar price. Where needed, explain *change* as an amount returned to the originating wallet, an *output* as one recorded amount created by a transaction, and *2024 dollars* as dollars adjusted for changes in consumer prices. Replace “everything it moves” with an accurate description of the included amounts; Part 1 sums qualifying amounts, whereas Part 2 uses the smallest recorded amount in a filtered set, which could itself be change. Keep that distinction in Layer 1; move the one-or-two-input/output rule, eligibility and filter detail, statistical ranges and decision labels in the surge table, and the 2017 assignment and run history to Layer 2 or 3. If *input*, *sats*, *block space*, *per byte*, *main chain*, *Lightning* or *custodial platforms* remain in Layer 1, explain them where they first matter or use their ordinary economic meaning. Check the rendered top for the required `<dfn>` markup on retained technical terms.

5. **Minor — Opening, postage comparison and “What this means for you.” Put the mechanism before the numbers and keep the analogy conditional.** The postage comparison arrives after the 30-second results, and “the fee does rise a little with the amount” follows it as though the amount sets the fee. Bring the comparison forward and make clear that equal room **and** an equal price per unit of room give the same fee; the weak rise with recorded value was an association across transactions in the years studied. Preserve the distinction between unequal percentage burdens and unfairness. Make the wider economic point once: pricing scarce settlement capacity by space can put a larger percentage cost on small recorded amounts without a fee schedule based on value. The analogy explains that mechanism; it is not evidence about other settlement systems, what the reader will pay, or what people sent.

6. **Minor — “The surprising part,” “The strongest counterargument,” “What we can’t tell” and the FAQ. Repeated caveats compete with the ones that change the result.** The opening does not assign a motive, and it does not need a stronger hook. The repeated price and off-network caveats, however, make it harder to see which limit matters for which claim. Put the recorded-amount versus payment limit with the burden result, the price and group-definition limit with the ratio result, and the trend-window limit with the trend result. Give each its consequence for the reader. Replace the stock “surprising” and “counterargument” headings with headings that identify the result or the unresolved question; retain the possible alternatives without recasting them as observed behavior. The question about “how much of the gap is fees, how much is price” must not imply that the study can divide the gap into those causes or that the listed explanations exhaust the possibilities.

7. **Major — “The fee barely followed the amount,” Layer 2’s “Why the fee rises at all,” and “What this adds.” The specialist contribution needs a more exact claim of interpretation and novelty.** The 1.5–4.3× comparison is implied by yearly fitted relationships in the eligible sample, not the fee paid by a particular transaction worth 100 times another. Keep that distinction in every summary. For a Bitcoin-literate reader, separate what was already known about pricing by space from what this study adds: the historical magnitude, the exact split of the fitted slope into space and fee-rate components, and the separate, **non-exact** comparison of mean space and mean fees between value groups. Tie the rate-split chart to the first question, not to why the average large transaction pays more. Don’t claim to explain why transactions with larger recorded values bid more per unit. Note that excluding transactions matching data patterns weakens the rate result, and that the patterns do not identify purpose. For Part 2, retain the scoped literature-search claim rather than claiming a first; the specialist challenge is whether the moving large group, different transaction formats and sensitivity to trend choice leave a useful comparison, not whether the dataset is large.

8. **Major — FAQ on continuation, technical outcomes, and “Every limit recorded.” Some summaries overstate the strength of the checks.** “It removes the chance that our exploration sample was unusual” goes further than the design: the run checks the relationship on other transactions from the **same history**, not on independently chosen periods. “Only two independent surges” conflicts with the stated status of the second episode; remove “independent,” and describe the scheduled 2027 check as future evidence, not evidence already obtained. “A 2023-24 shortfall reading carries about a 7% false-alarm rate” reads as a probability that the observed result is wrong; identify it as a simulated rate under the zero-gap noise model. Likewise, “the smallest that matters economically” is the study’s chosen decision line, not a demonstrated welfare threshold. Keep clearly scoped numerical restrictions; avoid unsupported “only” claims.

9. **Minor — Layer 2’s “What we checked after the run” and Layer 3’s materials and citation. The inspection route has conflicting labels.** The post-run list includes the pre-specified shorter-trend sensitivity and an exploration check. Index results by when they were specified and computed, separating exploration, protocol analyses, the additional frozen-code fit and genuinely post-run work. Qualify the claim that `code/rebuild.py` rebuilds *every* table and chart at its first mention, with direct routes to the separate inputs and the exception for the descriptive output-type table. Clarify how the combined study’s version 1.0 relates to the Part 1 version history and whether the different citation title is intentional. Keep approval and review history in materials; identify the approval role without “founder” in public copy.

10. **Minor — Inline source and cross-reference links, especially Layers 2–3. The text export cannot establish which mentions are linked.** Check and add links at **each** occurrence, not just the first. Likely misses in the supplied text are Kraken in “Average prices,” Kraken and its public API in the Part 2 data note, BLS in the missing-index explanation, and “The Economic Node, main run of December 10, 2026” under the historical burden chart. Check the plain-text pointers “Our written plan is in the research materials,” the quoted or parenthetical “Methods and full results” mentions in the full article, and the repeated references to the post-run addendum, run record, published weekly/input tables, `scan_dec14.py` and replay script. Verify the rendered links on every named prior-work mention as well: both Easley, O’Hara and Basu references, both Banca d’Italia references, Möser and Böhme, Divakaruni and Zimmerman, and mempool.space. Link the specific work or artifact, not just the general materials page.

11. **Major — Reusable top and chart text, quoted below. Several items change the claim when detached.** Apply the evidence boundary to the headline, finding and bullets as described above. For the charts, make each shared title, caption and alt text name Bitcoin, the recorded quantity or comparison, and the relevant period where needed. The ratio chart title quotes one episode while the chart covers two; “Small Bitcoin transactions per year” generalizes a filtered, partial-year series; “Bigger” confuses recorded value with data size; “swells” and “disappears” imply more than a classification contrast or an uncertain estimate. Use past tense for measured associations and keep present tense for the fee rule itself. Keep diagnostic charts about decomposition, alternate definitions or decision thresholds page-only where appropriate; that does not excuse a misleading title on the page. Remove or explain private labels in shared text, including “the bar,” “the test,” “preset ratio,” “material shortfall” and “payment-shaped.” Verify missing alt text and the shared/page-only settings in the chart package.

12. **Minor — Missing reusable fields. The off-page release check is incomplete.** The export does not separately identify a search title, search description, `short_answer`, register summary, reader-question field or dataset description. The repeated headline, FAQ and materials inventory are not enough to establish those fields. Supply the actual strings and exported chart accessibility text before approval. In particular, check that the short answer and dataset description distinguish the two measured populations and do not turn recorded amounts into payments, a historical association into a forecast, or a dollar valuation into evidence of what people priced in.

## Cold-reader quotes

Quoted as supplied. Identical repeats from the chart renderings are listed once. Where the export does not distinguish alt text from other chart text, that is noted rather than inferred.

### Page top and other reusable copy

**Headline**
> How much do small Bitcoin transactions lose to fees?

**Finding sentence**
> From 2012 to 2025, Bitcoin fees took a far larger share of small transactions than large ones; whether small ones dropped off after fee surges depended on how we counted.

The opening date range reads as the scope of both clauses. The second clause does not name the two tested episodes or what was compared. See findings 1–3.

**In 30 seconds — 1**
> Small transactions lost far more to fees.  
> In 2021, 76 of every 100 Bitcoin transactions under $100 paid at least 1% of their value in fees. Of every 100 worth $10,000 or more, fewer than one did.

The numbers communicate a frequency, but the lead says neither Bitcoin nor *share*, and “value” can be read as the size of a payment. See finding 1.

**In 30 seconds — 2**
> The fee barely followed the amount.  
> From 2017 to 2026 (to December 6), on the trend across all transactions, one worth 100 times more paid only 1.5 to 4.3 times the fee.

The subject is not named, “all transactions” omits eligibility, and “one … paid” makes a fitted comparison sound like a transaction-level result. See finding 7.

**In 30 seconds — 3**
> After two fee surges, the answer depended on the count.  
> A year later, transactions under $20 were about 29% and 41% below their earlier trend. Counted in fixed amounts of bitcoin, the test detected no shortfall (−16%, too uncertain to call, and +56%).

“The answer” has no question, the episodes and dollar basis are missing, and “the test” elevates the additional trend fit to the status of the specified check. See findings 2–3.

**In 30 seconds — limitation**
> What it doesn't show:  
> Bitcoin's record shows transactions, not people or payments, so it cannot show that fees priced anyone out or tell fees apart from bitcoin's rising price.

The first limitation travels; the second needs the two-episode comparison as its subject. The inability to distinguish fee effects from price effects is a limit of this comparison, not a blanket statement about Bitcoin’s record.

**Reading-path line**
> Below: why dollars and bitcoin gave opposite answers, and what else could explain the drop.

“Below,” “answers” and “the drop” depend on the page; “the drop” also suggests an absolute decline.

**What this means for you**
> If you move a small amount of bitcoin on its main network, the amount barely sets the fee. The room your transaction takes and the price you bid for that room do. This study cannot tell you what you will pay, or whether another way of paying is cheaper. It counted transactions, not people.

The mechanism and the non-forecast belong here, but “barely sets” blurs the pricing rule with the measured association, and “another way of paying” assumes a payment. The full Layer 2 counterpart also says “likely to be a larger share of what you send, especially when fees surge.” That extends an observed pattern with a recorded-value denominator into an individualized expectation. See findings 1 and 5.

**Citation title**
> Bitcoin fees weigh most on small transactions.

As a separate title this does not say *as a share of recorded value*, and its present tense reads as broader than the historical comparison.

### Charts

**1. Layer 1 — 2021 fee burden**

Title:
> In 2021, 76% of Bitcoin transactions under $100 paid 1% or more in fees

Subtitle:
> Share of transactions that paid at least 1% of their value in fees, by transaction size, 2021

Alt-style text:
> Share of Bitcoin transactions that paid at least 1% of their value in fees in 2021, by size: Under $100 76%; $100 to under $10,000 27%; $10,000 or more 0.55%.

Reading note:
> How to read this: each bar is one size of transaction in 2021. A longer bar means more of those transactions paid at least 1% of their value in fees. The order was the same in every year from 2014 to 2025. This counts transactions, not people or payments.

The title needs the denominator after “1%”; the subtitle omits Bitcoin and “size” could mean space used. The note’s “the order” requires the chart, and “more” should communicate a share, not a larger count.

**2. Layer 1 — small-to-large ratio**

Title:
> Small vs large Bitcoin transactions: −16% sized in dollars, +144% in bitcoin

Subtitle:
> Change in the count of small transactions relative to large ones, about a year after two fee surges

Alt-style text:
> Change in the count of small Bitcoin transactions relative to large ones, about a year after each fee surge: After the 2020–21 fee surge: sizes set in dollars −16%, sizes set in bitcoin +144%; After the 2023–24 fee surge: sizes set in dollars −16%, sizes set in bitcoin +107%.

Reading note:
> How to read this: each pair of bars is one fee surge. Left of the line, small transactions fell relative to large ones. Right of it, they grew. The title gives the 2020–21 surge. Growing relative to large transactions is not the same as a recovery in plain counts.

The title does not give the 2020–21 date or identify the figures as changes in a ratio. The subtitle omits Bitcoin and the dates. The alt text identifies the two episodes but not the pre-surge reference period or that the bands select different groups. The last sentence of the note makes the key distinction; the preceding sentences depend on seeing the graphic.

**3. Layer 2 — historical fee burden**

Title:
> Small Bitcoin transactions bear the heaviest fee burden

Subtitle:
> Share of transactions paying at least 1% of their value in fees, by transaction size, 2014–2025 (2025 values in the legend)

Alt-style text:
> Share of transactions paying at least 1% of their value in fees, by size, 2014 to 2025  
> Under $100: between 22% and 86% a year, 42% in 2025. $100 to under $10,000: under 28% every year, 3.3% in 2025. $10,000 or more: under 0.6% every year, 0.03% in 2025.

Reading note:
> How to read this: each line is a size class, by the dollar value of the transaction's outputs at that day's price. 1% is a yardstick we chose in advance. The 2023–24 small-transaction levels include inscriptions (transactions that write data such as images into Bitcoin); how much they add isn't measured here. The 2017 and 2021 levels were also high (77% and 76%, against 86% in 2023). The chart starts in 2014 as a display choice; 2012–13 are in version 1’s published tables.

The title states a general burden rather than the historical share exceeding a specified fee-to-value fraction. Neither standalone description names Bitcoin. Keep the inscription explanation and display choices in the page note; the traveling caption needs the subject, measure and period.

**4. Layer 2 — fee and recorded value**

Title:
> Bitcoin fees rise far less than the value moved

Subtitle:
> How much the fee rises for 1% more value moved, by year, with 95% interval, 2017–2026

Reading note:
> How to read this: each dot is one year. Orange counts all transactions, as the test did; blue leaves out transactions matching our data-carrying patterns. 1 would mean fees grow in step with value; 0 would mean a flat fee. Every year sits far below the dashed bar of 0.5 we set in advance. The vertical lines show each estimate’s range; most are too short to see.

The title and subtitle turn a dated association into a present-tense rule. “Value moved” needs the recorded-value meaning, and 2026 is partial. “The test” and “the bar” need the nearby methods if this remains page-only.

**5. Layer 2 — split of the fitted relationship**

Title:
> Bigger Bitcoin transactions pay more mostly through a higher fee rate

Subtitle:
> Each year’s elasticity split into its size part and its fee-rate part, all transactions, 2017–2026

Reading note:
> How to read this: each bar is one year’s elasticity from the chart above (orange dots). The grey part is how much of it comes from higher-value transactions being bigger; the orange part from their bidding more per byte. The two parts add up exactly to the bar.

“Bigger” can refer to bytes, and the title sounds like a conclusion about small versus large group averages, for which the study gives a different answer. “Elasticity” and “the chart above” make this a page-only explanation, not a standalone caption.

**6. Layer 2 — effect of the classification on the small share**

Title:
> Data-carrying traffic swells Bitcoin's small transactions

Subtitle:
> Transactions under $100 as a share of all transactions, counting everything and excluding data-carrying transactions, 2017–2026

Reading note:
> How to read this: orange counts every transaction; blue leaves out transactions with data patterns from both the small group and the total. The shaded gap is how much the picture depends on that choice. It is not the share of all transactions that carry data, because the two lines have different totals.

“Swells” suggests a rise in counts caused by identified data use. This chart compares **shares** under two classification rules on eligible records; the rules match patterns, and the totals differ. The note gives the denominator distinction that the title loses.

**7. Layer 2 — yearly small-dollar counts**

Title:
> Small Bitcoin transactions per year peaked in 2016–17

Subtitle:
> Payment-shaped transactions with a smallest output under $20 in 2024 dollars (adjusted for US consumer prices), weeks starting January through November of each year, in millions

Reading note:
> How to read this: each column counts one year's small transactions over the whole weeks (Monday to Sunday) that start from January through November, the same rule every year, so years compare like for like; these are not full-year totals, and the exact week ranges are in the table. Shaded years contain one of the four surges we named in advance (2017–18, 2020–21, July 2022, 2023–24). The count peaked in 2016, with 2017 second, and has been lower in every year since, but a yearly total cannot say whether that is a surge's lasting mark or a long trend, which is what the comparisons below are for.

The title says “per year” for partial-year counts and “peaked in 2016–17” for a single peak in 2016. It also drops the filter that matters to the result. The subtitle uses a private label and does not name Bitcoin or the full span. Do not present this as a peak in payments or in all small transactions.

**8. Layer 2 — dollar comparisons after two surges**

Title:
> A year after fee surges, small Bitcoin transactions ran below trend

Subtitle:
> Transactions under $20 a year after each surge ended, against their own trend and against transactions of $1,000 or more; dashed line at a 10% shortfall

Reading note:
> How to read this: there are two kinds of rows. On the trend rows, below 0 means fewer small transactions than their expected path. On the ratio rows, below 0 means the count of small transactions fell relative to large ones since before the surge; small counts need not have fallen if large ones rose faster. The line through each dot is a 95% interval: a model-based range of values consistent with the data. Only the two tested surges are drawn.

The title generalizes beyond the two episodes and describes only one of the two comparisons. The subtitle leaves the dates, scope and adjusted-dollar basis unstated. Preserve the note’s distinction between a trend gap and a ratio change when relabeling the chart.

**9. Layer 2 — dollar and fixed-bitcoin comparisons**

Title:
> Counted in fixed bitcoin amounts, the shortfall disappears

Subtitle:
> The same two surges, measured in 2024 dollars and in fixed bitcoin amounts (each row is labelled; the preset ratio is the check set in advance, the added trend fit an additional comparison)

Reading note:
> How to read this: rows labelled in dollars repeat the dollar comparisons; rows labelled in fixed sats count transactions by fixed bitcoin amounts instead. Lines are 95% intervals. The dashed 10% shortfall line decides only the dollar test; it does not apply to the fixed-amount rows.

“Disappears” claims an absence the check did not establish. “The same two surges” and “the shortfall” refer outside the text, and “preset ratio” is a protocol label rather than a description of what changed. Even page-only, the title must distinguish the opposite movement in the fixed-bitcoin *ratio* from the uncertain trend estimate for the first episode.

No separate alt text is identifiable in the export for charts 4–9. The plotted values and labels are not a substitute for checking what those charts actually expose as accessible text.
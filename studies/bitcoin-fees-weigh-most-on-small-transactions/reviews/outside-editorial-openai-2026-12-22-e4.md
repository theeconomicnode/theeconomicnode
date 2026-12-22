## Three-reader assessment

**Curious newcomer.** The stamp gives the reader a way to explain why the same fee can take a larger share of a smaller amount. The answer arrives before the methods. But the top lets the reader mistake the recorded amount for what someone paid, and the second question asks whether small transactions became rarer when the most prominent chart shows how their count changed *relative to large transactions*. A newcomer could explain the fee mechanism after one read but could easily overstate what happened after the surges.

**Bitcoin-literate reader.** The useful result goes beyond the familiar point that fees buy space: the draft measures how weakly fees rose with recorded value, distinguishes that relationship from the gap between size groups, and shows how dollar valuation can change an apparent activity pattern. Those distinctions are easier to find in the long version than in the main article. The treatment is fair to advocates and skeptics: it neither equates a heavier fee share with unfairness nor treats possible batching or off-chain substitution as observed behavior.

**Researcher.** The definitions, decision rules, sensitivities and replay limitations are present. The obstacle is navigation: one combined page contains an original scan, two separately frozen tests, and a second version of the narrative, with repeated references to protocols, tables and files. A reader can locate the relevant evidence in principle, but the supplied text does not show whether they can jump from a claim to its exact definition, result and reproduction inputs.

## Numbered findings

1. **Major — Headline and opening.** The newcomer gets the economic question and an immediate answer; there is no unsupported claim about motive or identity. The precision problem is that the envelope’s contents invite a payment reading before the draft says what was measured. Put the recorded-amount distinction next to the first result: recorded value can include bitcoin returned as change and is not necessarily what a recipient got. Put the equal-postage-conditions qualification in the first analogy, where the comparison is made, rather than relying on the later return to the stamp. The analogy explains the fee rule; it does not establish a comparison with other payment systems. Keep the magnitude question, which the arithmetic does not answer. The headline is within 60 characters and is not stronger than the fee-share finding, but Bitcoin is not up front; the opening also exceeds the guide’s usual one-short-paragraph target.

2. **Major — Finding sentence and “In 30 seconds.”** The finding sentence meets the word limit and names the period, but it does not tell a cold reader that the size groups are based on recorded transaction value, or that the comparison is between groups, not a rule for each transaction. Bullet 1 leaves the population implicit in “three in four under $100.” Bullet 2 does not name Bitcoin, leaves the end date open, and makes a fitted relationship sound like fee growth or a per-transaction bound. Give the 2017–December 6, 2026 scope, distinguish annual estimates from individual fees, and retain the exact range alongside its plain gloss. Bullet 3 needs the two episodes, a named subject and an explicit before-to-after **small-to-large count ratio**; “fallen” and “grown” can otherwise be read as changes in small counts alone. Bullet 4 names Bitcoin and the right limitation, but its label points back to absent text and its qualification about people does not fix the separate payment-denominator ambiguity. Make the bullets travel independently without repeating the same caveat in all four.

3. **Major — Surge opening, main results and the two surge charts in the long version.** The article does eventually name two comparisons, but the opening asks simply whether small transactions were rarer, and the result section first introduces the design rather than the result. Lead with what each comparison found and label the questions before readers meet the figures: whether small counts were below an extrapolation of their own earlier trend, and whether the small-to-large count ratio fell from before the surge. The layer 1 chart answers only the second question. The fixed-bitcoin comparison changes the size bands; it is not a third baseline or the same groups with price held still. Tie each chart to the question it answers, give the fixed-bitcoin result as a ratio result, and state there that neither the sign reversal nor the price rise tells the reader how much of the dollar result was due to price or fees.

4. **Major — Layer 1 first-use glosses and layer boundaries.** A newcomer meets “earlier trend” before learning that it extends a pre-surge pattern, “simple transactions” before knowing the count uses a restricted set of transaction shapes, and “95% interval” in the surge table without an explanation of what the range conveys. Explain the trend assumption and the economically important part of the size rule at first use: a transaction can count as small because its smallest recorded amount is change. Gloss “2024 dollars” at the chart’s first use, not later; explain the uncertainty range there if it stays, or put the detailed ranges in layer 2. In “What comes next,” “per byte” needs both the correct virtual-byte unit and a plain explanation of the price per unit of room; “block space” needs an explicit connection to the earlier “room,” and “Lightning,” “custodial platforms” and “main-chain gap” need context before that list relies on them. Move the discovery-sample, final-run and frozen-code details out of the main FAQ and measurement recap. Keep the plain comparison and the essential limit—that the same history is not evidence about a new period. Verify the required first-use `<dfn>` markup in the rendered top; it is not visible in this export.

5. **Minor — “What this means for you,” “The strongest counterargument” and “What we can’t tell.”** The page does explain why the finding matters: charging for scarce recording space rather than for monetary value can put a higher percentage cost on smaller recorded amounts. Keep that point and the explicit no-forecast boundary. The opening of “What this means for you” largely repeats the mechanism and addresses someone already moving bitcoin; use the section to make the economic consequence useful to non-owners as well. The strongest counterargument section has a substantive point about interpreting the dollar shortfall, not a rebuttal to the fee arithmetic. Name that point in the heading and keep the shorter-trend qualification beside the trend result, where it tells the reader that the finding depends on the baseline. Cut repeated price and off-record caveats where they add no new consequence. The open question about what the surges changed is a better ending than another recap.

6. **Major — Layer 1 FAQ and layer 2 evidence wording.** “The fee test counts everything” contradicts the eligibility rules and blurs the difference between the tested series and the data-excluded comparison. Say which eligible transactions were counted and which comparison excludes data patterns. The Lightning answer should not say that activity there “would look like a shortfall” without the condition that it replaced transactions the study would otherwise count. In the long version, “amounts it sends,” the $20 and $20,000 “transfer,” and “when one transaction moves twice the value” can all imply amounts paid rather than recorded outputs; qualify them where the text explains the measure. In “What it means, in full,” space and rate do not *mostly* determine the fee: they determine it by construction. Keep that fact separate from the historical association with value and do not turn either into a prediction for a reader’s next transaction.

7. **Major — Layer 1 charts A and B.** Chart A’s title does not define “small” or say what the 1% is a share of. Its subtitle and note do not independently name Bitcoin, and “how much bitcoin they moved” invites a transfer-value reading. Give the under-$100 group, the recorded-value denominator and the 2021 scope where the chart travels; distinguish that snapshot from the 2014–2025 series. Chart B’s title asks about absolute rarity, but the bars compare ratios. Its subtitle lacks the episode dates and pre-surge baseline; its note starts from unlabeled context and does not name the subject or period. State the comparison in terms of before-to-after ratios for the two named episodes, not fewer transactions or a recovery. Carry that distinction into the alt text.

8. **Major — Layer 2 charts C–F: fees, pricing and data patterns.** Chart C’s “real cost” implies an economic materiality judgment the chosen 1% yardstick does not establish; the subtitle’s “since 2014” has no endpoint and names no network. Chart D’s “more money in them” and “twice as big” blur recorded value, physical transaction size and money paid; describe the fitted annual association, including the partial 2026 period, not what happens to any pair of transactions. Chart E makes amounts the actor and turns an accounting split of the fitted relationship into a general explanation of why larger transactions paid more. Keep the all-eligible-transactions scope, separate that split from the comparison of average fees in the two size groups, and do not claim to explain bids. Chart F says “stored pictures” as if content was identified; the scanner flags patterns, including patterns used for other data. State that the comparison removes flagged transactions from both the small group and the total. The difference is not a prevalence estimate. Captions for shared charts need to name Bitcoin, the measure and the period without pointers such as “the chart above.”

9. **Major — Layer 2 charts G–I: yearly counts and surge comparisons.** Chart G’s peak is specific to the primary filter and the smallest recorded amount, not to all small Bitcoin transactions; broader counts were higher in later years. Its subtitle also reads as calendar January–November rather than whole weeks *starting* in those months, and omits the 2015–2026 span. Chart H’s “fewer than expected” must be attributed to the extrapolated trend for the two named episodes; the second comparison shown is a ratio, not a second estimate of missing small transactions. Chart I’s “become rarer” again implies absolute counts, while its subtitle omits what the counts are compared with and its note depends on “repeat,” “preset ratio” and “added trend.” Separate the planned fixed-amount ratio from the additional trend fit. For charts serving as checks, splits or threshold displays, verify the page-only setting; that exemption removes the need for standalone copy, not the need for accurate labels in place.

10. **Major — Reusable fields and release check.** The export does not separately identify a search title, search description, `short_answer`, reader-question field, register summary, dataset description or any chart alt text. The repeated page title, opening and in-article summaries are not evidence of what those fields contain. Supply the actual fields and shared/page-only settings before sign-off. Check search and register copy, dataset descriptions and alt text against the same recorded-value, period and ratio boundaries; none should turn transactions into payments or people, a price-sensitive classification into evidence of how people price things, or past estimates into a fee forecast. For shared charts, provide a short standalone gallery caption rather than relying on the longer how-to-read note. Visual labels, clipping and the gallery source links cannot be verified from this text export.

11. **Minor — Layer 2 summaries and Layer 3 reproduction path.** For researchers, distinguish page version 1.0 from the earlier fee study’s versions 1 and 2, and map the three passes to the charts and files they support. Make the direct paths to the original tables, the two frozen protocols and the replay inputs easy to find without reading the duplicated narrative. Separate rebuilding published charts from rerunning the frozen analysis and rescanning the chain; name the inputs needed or withheld for each. Check the rendered `sats ÷ 108` notation and reconcile the apparent block/date conflict between the P008b scan and the fee-floor disclosure. The full limits’ “Only the 2027 check is out of sample” also reads like a completed result; identify it as planned. The other uses of “first” and “only” reviewed here are scoped, not priority claims.

12. **Minor — Inline links throughout.** No inline destinations are visible in the supplied export. Verify the live markup and add any missing links **at every mention**, not just in a bibliography or source list. The occurrences to check are:
   - **Layer 1:** each reference to “Methods and full results” or the research materials; the future-studies list; both chart source lines.
   - **Layer 2:** the study of block supply and fees and the earlier work on rationing block space; the earlier fee study, its versions and tables; Bitview, Kraken and the BLS/CPI-U series; Bitcoin Core and the named `getblockstats` reference; Easley, O’Hara and Basu in both sections that cite them; Möser and Böhme; Banca d’Italia in both parts; Divakaruni and Zimmerman; mempool.space; arXiv; and the named protocols, written plan and post-run addendum wherever cited. In the Banca d’Italia discussion, distinguish what the cited report found from any inference about which payments were too costly.
   - **Layer 3:** the materials page, protocols and manifest, OpenTimestamps proof, Kraken API, named data and code files, audit note, count reconciliation, run and attempt records, reviews and responses. Verify that chart source lines point to the underlying study when reused. A text export cannot distinguish a bare mention from an anchor whose destination was stripped.

## Cold-reader record

These are the visible strings, quoted separately. Chart subtitles and how-to-read notes are both included because the export does not identify a separate gallery caption. **Alt text is not supplied for any of charts A–I.** The separately stored metadata and reusable fields listed in finding 10 are likewise not supplied.

### Page and summary text

**Headline**

> How big a bite do Bitcoin fees take from small amounts?

**Finding sentence**

> From 2012 to 2025, small Bitcoin transactions gave up a far bigger share of their value to fees than large ones did.

**Second question in the opening** — visible article copy, not an identified reader-question field.

> A year after fees surged, were small transactions rarer?

**In 30 seconds — 1**

> Fees cost small Bitcoin transactions a far larger share of their value. In 2021, one percent or more went to fees in about three in four under $100.

**In 30 seconds — 2**

> The fee grew far less than the amount. Since 2017, a hundred times the value went with at most about four times the fee, by our yearly estimates.

**In 30 seconds — 3**

> After two fee surges, our two counts disagreed. A year on, small transactions had fallen against large ones when sized in dollars, but grown when sized in bitcoin.

**In 30 seconds — 4**

> What it doesn't show: Bitcoin's record shows transactions, not people, so this study cannot say whether fees drove anyone away.

**Reading-path line** — page-dependent: “Below,” “the gap,” “the two counts” and “it” do not travel.

> Below: how large the gap was, why the two counts disagreed, and what else could explain it.

**“What this means for you” — lead paragraph** — names the network and explains a rule, not a forecast. “This study” depends on the page if the paragraph is reused alone.

> If you move bitcoin on its main network, two things set the fee. One is the room your transaction takes. The other is the price offered for that room. This study cannot tell you what you will pay. It describes past transactions, and it is not a forecast.

### Chart A — 2021 fee share

> Three in four small Bitcoin transactions paid 1% or more in fees in 2021

> Share of transactions that paid at least 1% of their value in fees in 2021, by size

> How to read this: each bar is one group of transactions, sorted by how much bitcoin they moved, in dollars. A longer bar means more of that group paid at least 1% of its value in fees. The order was the same in every year from 2014 to 2025.

### Chart B — Surge ratios in layer 1

> Did small Bitcoin transactions fade after fee surges? Two counts disagree

> Small transactions compared with large ones a year after Bitcoin fees jumped, measured in dollars and in bitcoin

> How to read this: each pair of bars is one fee surge. Left of the line, small transactions lost ground to large ones. Right of it, they gained. Gaining on large transactions is not the same as growing in number.

### Chart C — Annual fee-share series

> Bitcoin fees were often a real cost for small transactions, rarely for large

> Share of transactions paying at least 1% of their value in fees, by size, since 2014

> How to read this: each line is a size class, by the dollar value of the transaction's outputs at that day's price, 2014 to 2025; the figures at the top are 2025's. 1% is a yardstick we chose in advance. The 2023–24 small-transaction levels include inscriptions (transactions that write data such as images into Bitcoin); how much they add isn't measured here. The 2017 and 2021 levels were also high (77% and 76%, against 86% in 2023). The chart starts in 2014 as a display choice; 2012–13 are in version 1’s published tables.

### Chart D — Fee and recorded value

> Bitcoin transactions with more money in them paid higher fees, but not in step

> When a transaction was twice as big, was its fee twice as big too, for each year since 2017

> How to read this: each dot is one year, 2017 to 2026 (2026 to December 6). Orange counts all eligible transactions that paid a fee, as the test did; blue leaves out transactions matching our data-carrying patterns. 1 would mean fees grow in step with value; 0 would mean a flat fee. Every year sits far below the dashed line of 0.5 we set in advance. The vertical lines are 95% bootstrap intervals; most are too short to see.

### Chart E — Space and rate split

> Larger Bitcoin amounts paid higher fees mostly by offering a higher price

> Why larger amounts paid higher fees each year, whether from a higher bid or from taking more room on Bitcoin's record

> How to read this: each bar is one year’s elasticity from the chart above (orange dots), 2017 to 2026, all transactions. The grey part is how much of it comes from higher-value transactions taking more space; the orange part from their offering more per virtual byte. The two parts add up exactly to the bar. This is the pattern across transactions, not a comparison of the average large and small transaction, which gives a different answer (below).

### Chart F — Data-pattern classification

> Small Bitcoin transactions looked more common when stored pictures were counted

> Transactions under $100 as a share of all, with and without those that store data

> How to read this: orange counts every eligible transaction, 2017 to 2026; blue leaves out transactions with data patterns from both the small group and the total. The shaded gap is how much the picture depends on that choice. It is not the share of all transactions that carry data, because the two lines have different totals.

### Chart G — Yearly small-transaction count

> Simple Bitcoin transactions under $20 peaked in 2016, then stayed lower

> Millions of simple Bitcoin transactions under $20 at 2024 prices, counted January to November each year

> How to read this: each column counts one year's small transactions, in millions: one or two inputs and outputs, smallest output under $20 in 2024 dollars (adjusted for US consumer prices). It covers the whole weeks (Monday to Sunday) that start from January through November, 47 or 48 weeks a year, by the same rule every year; these are not full-year totals, and the exact week ranges are in the table. Shaded years contain one of the four surges we named in advance (2017–18, 2020–21, July 2022, 2023–24). This count peaked in 2016, with 2017 second, and has been lower in every year since; counted more broadly, other years are higher (see the table). A yearly total cannot say whether that is a surge's mark or a long trend.

### Chart H — The two dollar comparisons

> A year after fees surged, small Bitcoin transactions were fewer than expected

> Transactions under $20 in 2024 dollars, against their earlier trend and against large ones

> How to read this: there are two kinds of rows. On the trend rows, below 0 means fewer small transactions than their expected path. On the ratio rows, below 0 means the count of small transactions fell relative to large ones since before the surge; small counts need not have fallen if large ones rose faster. The line through each dot is a 95% interval: a model-based range of values consistent with the data. Only the two tested surges are drawn. The dashed line marks a 10% shortfall.

### Chart I — Dollar and fixed-bitcoin comparisons

> Did small Bitcoin transactions become rarer? It depends how you measure small

> Small transactions a year after two fee surges, with size set in dollars or in bitcoin

> How to read this: rows labelled in dollars repeat the dollar comparisons; rows labelled in fixed sats count transactions by fixed bitcoin amounts instead. Lines are 95% intervals. The dashed 10% shortfall line decides only the dollar test; it does not apply to the fixed-amount rows. The "preset ratio" is the check set in advance; the "added trend" is an additional comparison, and for 2020–21 its interval is too wide to call.
## Three-reader assessment

**Curious newcomer.** The loose-change opening and the distinction between fewer pieces and less bitcoin make the mechanism understandable. The reader can probably explain that Bitcoin transactions combined fewer pieces at a time on expensive days. They are less likely to say back what “expensive” measures, why the number of merges is a separate question, or why the finding does not show that the same wallets changed their behavior. The opening and first chart need to carry those distinctions without relying on the methods.

**Bitcoin-literate reader.** The study goes beyond the familiar advice to consolidate when fees are low: it separates how often a transaction shape appeared from how many inputs it gathered. That distinction, together with the amount of recorded space the shape occupied, gives the article economic substance. The interpretation is fair to advocates and sceptics, but the repeated “tidy-up” label makes it too easy to read a transaction shape as an established purpose.

**Researcher.** The supporting layers identify the sample, classification rules, fee measure, decision rules, uncertainty, unrun checks and validator amendment. They also distinguish rebuilding the figures from rerunning the analysis. The long technical summary makes individual definitions harder to locate, and the text export does not show whether the cited work, artifacts and chart sources have working links.

## Numbered findings

1. **Major — Headline, opening and finding sentence.** The headline’s “fees rose” can suggest a rise over time followed by a response; the study compared days with different fee rates. It also does not say that the result is an average. Put Bitcoin up front and make the headline describe the observed day-to-day association, not an effect or a sequence. The opening asks the right economic question without assuming the answer, but two more paragraphs intervene before the formal finding. Bring the answer immediately after the short opening, with the minimum definition needed to understand it. The finding sentence meets the 30-word limit; make it standalone by identifying the fee as a price for the same amount of transaction space, bounding the period, and making clear that “rarer” refers to the daily number of qualifying transactions. It must not suggest that the study followed the same wallets.

2. **Major — First uses in layer 1: “transaction,” “coin,” “merge,” “usual fee” and “fee rate.”** A newcomer gets a gloss for “coin” in the opening, but “used up whole” can sound like the bitcoin disappears, and “gives back one” suggests the new piece returns to the same owner. Explain that the recorded transaction spends whole pieces and creates a new one; do not imply ownership or a payment. Give “transaction” a short economic gloss at first need. Define the three-in, one-out shape when “merge” first appears, then use that neutral label rather than treating “clean-up” or “tidy-up” as synonyms in findings or chart headings. The body explains “usual fee” as a price for room, but the top bullets and first chart reuse it without that meaning, and the chart note switches to “fee rate.” Keep the meaning consistent and mark necessary top-layer specialist terms with `<dfn>`; markup is not visible in this export. In the coin FAQ, do not guarantee that the new piece is bigger than every input: its value is the combined input value minus the fee.

3. **Major — “In 30 seconds,” the first chart and the frequency result.** The first bullet’s “twice the usual fee” can sound like twice a fixed normal fee. It is a model comparison of days whose typical fee per unit of space differed twofold, within a period. The second bullet starts with an undefined “merges,” while the fourth repeats the result without its period. Make each bullet name its subject and carry its own scope. For frequency, distinguish the small estimated differences in the two recent periods from the inconclusive test across all three periods. Neither the gray bars nor “changed little” should imply no change or fee insensitivity. Keep the 2015–19 distinction explicit: frequency was uncertain; merge size was estimated but not tested under the decision rule. Neither establishes when the pattern began.

4. **Major — Opening limitation, “What this means for you,” counterargument and limits.** The qualification that changes the reading is not just that identities are unknown: different sources or transactions may appear in the confirmed record on expensive days, so the average can fall without any one source making smaller merges. Put that practical consequence beside the main result, then develop the example once in the body rather than repeating the same disclaimer. Explain why the fee measure coming from the same recorded transactions matters: it is not necessarily the price a wallet faced when it built a transaction. Keep the hypothetical service schedules clearly hypothetical. Do not imply that any particular coins were left out because of fees, including in the archived next questions and layer 2 limits; those formulations should distinguish candidate coins followed later from coins known to have been deferred. A later test is not guaranteed to settle the question.

5. **Major — “What this means for you” and the economic comparisons.** The jar explains why the number of pieces matters. The machine that charges for every coin can instead imply a uniform per-coin toll, and “each one adds to the fee when you spend it” can read as a forecast. Explain the mechanism at a given fee rate: an additional input adds transaction size, and the charge depends on that size and the rate, not on the value of the coin. Keep the truck comparison about counting loads versus trips, not about how Bitcoin fees are set. Present the fixed-cost bank trip as an assumption of the comparison, not a general fact about banking or a mechanism the study verified. The economic point is already present: counting transactions can miss a change in how many pieces each transaction combines. Put that point before moving on; do not turn it into a claim about total bitcoin moved, fees saved or what a reader should do.

6. **Major — Reading path, first chart and space-share chart.** “Both results” has no standalone referent. Name the two comparisons early and tie each chart to its job: the fee comparison asks separately about the number of merges and pieces per merge; the descriptive comparison asks how much *used transaction space* the qualifying shapes occupied under different counting rules. The third bullet and space-share title attribute about a fifth of space to combining bitcoin without identifying the strict shape behind that figure. Attach the fifth to the narrow count, give the periods, and explain that the wider rules include other activity. These are shares under different definitions, not bounds on purposeful consolidation or shares of all available capacity. The narrow rule must retain the three-or-more-input condition; “one coin out” alone is not enough.

7. **Minor — First chart note and table, “How we measured, in short,” and the tiny-coin bullet.** Keep the worked daily average and the plain description of what was compared. Move the adjustment list, lines set in advance, and 2015–19 “reported, not tested” table notation to layer 2; retain the plain early-period qualification where the result is discussed. Keep an accessible table for what the chart actually displays. If the small-coin result remains in layer 1, say that the study could not settle whether very small pieces made up a smaller share of the pieces actually combined. The chosen cutoff, test and power details belong in layer 2; the finding does not concern how many small pieces were available and left out.

8. **Minor — Section leads and labels.** “The surprising part” starts with an expectation rather than the result, “What gives when fees rise” starts with the regression setup, and “The smallest coins” starts with exploration rather than the inconclusive result. Lead each with its own answer, then give the explanation. “The strongest counterargument” introduces an alternative explanation, not a rebuttal of the association; the specific mix-of-sources point does the work without the stock label. In layer 2, “Why bitcoin needs tidying” assumes a need the study does not establish. Explain why combining pieces *can* lower the size of a later transaction without claiming the study observed that motive or measured the saving.

9. **Major — Standalone chart copy and chart roles.** The visible notes require the page around them. The first chart title omits the period and ambiguity about what was smaller; its second line and note use purposeful “tidy-up,” an ambiguous doubling, or color references without independently giving the subject and dates. The space-share chart’s second line and note omit the period and depend on the chart to identify the counting rules. Give each shared chart a short caption and alt text that independently identify Bitcoin, the measure, the period and what the chart shows. Reserve protocol explanations for notes beside the page-only charts. The interval and smallest-coin charts compare results with preset rules; verify that they are page-only. Even there, replace private labels such as “the bar,” “H3” and unexplained color rows in reader-facing chart text. The smallest-coin subtitle assumes a decline and omits the subject, period and cutoff; its title should distinguish a **share among combined pieces** from a count of tiny pieces. Spell out “percentage points” in that chart’s units. Make the first chart the shareable key chart without relying on color alone to distinguish its two measures.

10. **Major — Missing publication fields.** The supplied export does not identify a separate search title, search description, `short_answer`, register or homepage summary, canonical reader question, dataset-card description, or chart alt attributes. The repeated title and the layer 2 “one-sentence finding as first written” are not evidence of what those fields contain. Supply the final fields for a standalone check before release. They must preserve the measured transaction shape, the dated association, the unresolved frequency finding where relevant, and the distinction between figure rebuilds and a full rerun. None should substitute payments, people, holding periods, a bitcoin market price or a forecast for what was measured.

11. **Minor — Researcher navigation and reproducibility wording.** Make the sample and exclusions, classification, fee measure, uncertainty and decision rules individually locatable from the technical summary and result tables. The materials layer should continue to state plainly that the published output can rebuild figures, but the published files alone cannot rerun the analysis. In “How this was checked,” distinguish what the timestamp attests about the frozen files from what the run record says about data access and the single analysis run; “before the data were opened” is too broad beside the documented discovery work. Verify the rendered tables and formula notation: the export runs cells together and renders the doubling conversion as `2e − 1`.

12. **Minor — Inline links throughout.** No destinations are visible in the export, so these are unverified links, not confirmed omissions. Check the references to **William Baumol and James Tobin**, **Pérez-Solà and co-authors (2019)**, the earlier fee-market work and the future-studies list. Check repeated references to **Methods and full results**, **Research materials, code and data**, **Data and code**, and the visible navigation and footer page names. Link the named downloadable files, protocol, amendment, manifests, timestamp proofs, validation reports, validator diff and AI reviews/responses where mentioned. For the unpublished whole scan, link to the manifest entry rather than implying a download. Verify that every chart source line links to the underlying study, including outside the article.

No unscoped “first” or “only,” or use of “proves” or “debunks,” was found in the supplied draft.

## Cold-reader record

The chart text below is quoted in the order supplied: title, second line, and “How to read this” note. The export does not distinguish subtitles from separate captions or alt text.

**Headline**

> When Bitcoin fees rose, fewer coins were combined at a time

**Finding sentence**

> Since 2020, on days when Bitcoin's usual fee was higher, transactions merging several coins (pieces of bitcoin) into one gathered fewer on average; whether they were rarer is unsettled.

**Question in the opening** *(not identified as the canonical reader-question field; “room” and “tidying up” rely on the opening)*

> So when room got expensive, was there less tidying up, or were fewer coins tidied at a time?

**In 30 seconds — each bullet on its own**

> Merges were smaller: since 2020, transactions turning several coins (separate pieces of bitcoin) into one gathered about a tenth fewer on days with twice the usual fee.

> Whether merges were also rarer is not settled: since 2020 their number changed little, but the years before that were too uncertain to call.

> Combining several coins into one took about a fifth of the space Bitcoin transactions used. Our widest count gives over a third to over a half, by period.

> What it doesn't show: Fewer coins were combined at a time on high-fee days. We can't see who combined them, why, or whether fees caused it.

**Reading-path line**

> Below: both results as a chart, how much of Bitcoin's traffic has this shape, and what else could explain the pattern.

**Chart 1 — pieces per merge and number of merges**

> Groups of coins combined into one were smaller on days with high Bitcoin fees

> Size and number of tidy-up transactions on days with twice the usual fee, since 2020

> How to read this: each bar shows the change that went with twice the usual fee. Orange: merges gathered about 10% fewer coins. Gray: the number of merges changed little. A merge is a transaction with three or more coins in and one coin out.

**Chart 2 — transaction-space shares**

> Combining pieces of bitcoin took about a fifth of the space used on Bitcoin

> How much space tidy-up transactions took, on a strict count to a loose one, by period

> How to read this: each bar runs from the narrow count of merges to the wide one. The upright line marks a count in between. Room used means the space transactions actually filled, not all the space there was. The wide count takes in other activity, so the bars are not limits on how much real tidying went on.

The caption-like line in the full chart notes also depends on the study for the subject, dates and counting rules:

> Share of the space used by transactions (in virtual bytes) and of fees paid that went to merge-shaped transactions, from the strictest counting rule to the broadest.

**Chart 3 — period estimates and intervals**

> Since 2020, Bitcoin tidy-ups were smaller on high-fee days, not clearly fewer

> Change in the number and size of merges on days with twice the usual fee, by period

> How to read this: each dot is an estimate for one era and the line through it is its 95% interval, the range consistent with the data. Top: the shaded zone is what we decided in advance counts as a small change in the number of merges; the test needed every era's line inside it. Bottom: the dashed line is the smallest drop in coins per merge we set as meaningful; the test needed both recent eras' lines to stay left of zero with the dot past the bar. The blue row was reported, not tested.

The title describes the recent result; the chart also displays 2015–19. Keep that difference visible rather than letting the title define the full plotted period.

**Chart 4 — share of very small pieces**

> Tiny pieces of bitcoin were not clearly rarer in tidy-ups on high-fee days

> How many fewer of every 100 coins combined were tiny, on days with twice the usual fee

> How to read this: tiny means under 10,000 sats (0.0001 bitcoin), and the number of coins per merge is adjusted for. The orange row is the test, run once on 2020 to December 2026 together. The dashed line is the bar; the test needed the dot past it and the whole line left of zero. The blue rows are each era on its own, reported beside the test but not deciding it; their coefficients are the H3 rows of tests.csv in the materials.
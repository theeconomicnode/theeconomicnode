### Three-reader assessment

**Curious newcomer.** The draft gives readers a familiar way to think about fees: moving a larger amount of bitcoin does not necessarily take more room in the record. But the explain-back test fails at the main number. A reader could remember that one design took about seven times as much room and still think that means seven times the size of a whole transaction, seven times the fee, or seven times the cost of getting privacy. The draft needs to make clear what was counted and what the comparison can tell them.

**Bitcoin-literate reader.** The substantive result is that the same transaction shape can look expensive per equal-sized output and compact per input or output. That goes beyond familiar commentary about privacy and fees. But the article blurs the two yardsticks and leans on consolidation as an explanation the study did not establish. The specialist question is whether the large ratio reflects extra work, the decision to count only one output amount, or both. The reported comparisons help distinguish those interpretations, but do not isolate a privacy cost.

**Researcher.** The technical and materials layers identify the classification rules, annual results, sensitivities, frozen protocol, run output and rebuild materials. The main obstacles are inconsistent names for the benchmark, ambiguous population labels, and shorthand that conflicts with the exact definitions. The text export also does not expose link destinations or several release fields, so it is not enough to verify the publication package.

### Numbered findings

1. **Major — Review focus, `00a`, versus Study #48.** The brief asks about individual-input economics at fixed fees, coins lost, and count versus value. This draft does not study whether individual inputs are economical to spend or whether coins are lost. It measures transaction size allocated across different **counts**, plus a secondary comparison of transaction counts versus shares. The value-normalized fee table is a separate descriptive measure. Align the brief with the draft before approval; do not add an input-economics or coin-loss conclusion. For this page, the general reader needs to distinguish the size comparison from a fee comparison **at a common fee rate**, and both from any claim about behavior.

2. **Major — Opening and finding sentence; newcomer.** “Some software makes that harder” and “hands back coins” can sound like the study verified software, return paths, or privacy gained. The opening also ends on the measurement task before explaining why shared, limited room has an economic cost. Keep the distinction between what the public record shows and what cannot be inferred from it. Explain the fee mechanism before relying on it, then deliver the result without the “We measured how much” and “Below” previews. The finding meets the 30-word cap, but it does not define its denominator or yardstick on the spot. Readers need to know that the study charges each shape’s full size to outputs at **one** amount—the most common one in that transaction—and compares the result with the average size of a small benchmark transaction. That is not a measured cost of getting privacy.

3. **Major — “The surprising part,” “How we measured,” and the full explanation of A and B; all readers.** Name the two questions early: how much room was used per output at the most common amount, and how compact were the transactions per input or output? The pooled and yearly charts both answer the first question. The **0.84** answers the second: it is relative to the benchmark’s room **per input or output**, not to the room taken by a whole simple transaction. The exact definition in Layer 2 is right, but “0.84 of an ordinary payment’s room per coin” elsewhere contradicts it. Explain the change in denominator before giving the number. Show why counting one amount matters especially for Wasabi-2-like shapes, which can contain several repeated denominations. Neither ratio measures the marginal cost of making an equal output or verifies that the other activity was consolidation.

4. **Major — “What this means for you,” “What it means,” “Where this came from,” and “What comes next”; newcomer and Bitcoin-literate reader.** The parcel analogy makes size versus value tangible, but parcel prices do not universally depend on size alone. Limit the analogy to the dimension it illustrates. Lead the implications section with what the finding changes: the choice of what to count changes the apparent resource cost of a transaction format, and a size difference translates proportionally into a network-fee difference only at a common rate. Do not generalize from this to what privacy costs, what any participant paid, what they will pay, or who bore the cost. The closing question assumes two verified activities and two distinct groups of people; keep fee incidence open without assuming either. Distinguish fees paid off-chain from any on-chain transfers the study cannot identify as service or participant fees.

5. **Major — Top qualification, look-alikes section, “What we can’t tell,” and FAQ; all readers.** The main limitation is visible, but repetition competes with it, and “labelled rounds … would settle it” promises too much. Place the consequence once beside the main comparison: if a class contains look-alikes, its figure still describes the selected transactions but may not describe the named software’s transactions. Retain the portable qualification at the top; consolidate the repeated body caveats. Keep the exact sorting-rule variants and the two empty classes in Layer 2. A labeled sample could help evaluate the classifier; it would not by itself establish the composition of the historical sample or the privacy achieved. Describe the inscription exclusion as a rule for identifying **inscription-like** transactions, not a verified separation of data storage from privacy activity.

6. **Major — 2024 bullet, limits section, and the two 2024 charts; all readers.** “One design became more common” blurs the observed shape, a raw count and a share. Name the questions separately: how many transactions matched the shape before the filter, and how did its share of eligible transactions compare in 2024 and 2022 after the filter? The count chart answers the first; the share chart answers the second. Lead with the result of the preset comparison: the filtered estimate was about 1.68 times the 2022 share, and the range neither established nor excluded a doubling. Explain that this is not a finding of no rise. Put the shutdown chronology and decision thresholds after the result, in Layer 2, and do not infer migration, demand, or an enforcement effect.

7. **Minor — First uses in Layer 1 and detail placement; newcomer.** The opening glosses *coin*, and the body explains *block* and *block space* when it introduces them. The gaps are *privacy-style* in the headline, *equal coin* and *simple transaction* in the finding, *leftovers* in the chart label, *95% interval* in the first “Show the numbers” table, *coordinating service* in the fee limitation, and *chain* in the FAQ. Explain each where it first matters, including what transactions do with existing and newly created coins before the reader has to parse “coins in” and “coins out.” Check the required `<dfn>` markup in the source. Move the interval table and sorting-variant details to Layer 2; keep the plain benchmark, allocation and tested-year scope in Layer 1. An interval, if shown there, needs to say what it does **not** cover: wrong classification.

8. **Major — “What this adds to earlier work,” allocation definitions and fee results; Bitcoin-literate reader and researcher.** State what is new relative to the research actually read: the measured comparison across selected shapes, using this yardstick and these windows, not a new fee mechanism or an exhaustive survey of privacy activity. “Full-chain” overstates the scan scope. Explain what the existing size-matched comparison adds and why it still is not a causal estimate of privacy overhead. Put the common-year ordering beside the pooled result so readers can distinguish it from a comparison of differently weighted windows. Name the fee table’s denominator as the recorded value of the counted outputs, not “amounts mixed.” Keep “ordinary payment” from functioning as the name of a verified economic event, particularly in charts or tables that travel without the definition.

9. **Minor — Layer 2 navigation and terminology; researcher.** The short H4 definition says ties go to the first input’s type; the exact definition says the **earliest input among the tied types**. Make them agree. Distinguish the “above 10,000 sats (tested)” series from the filtered H3 population at the table itself, and distinguish the share-chart alternatives from the separate classifier variants. Define virtual bytes as the size unit used in fee rates, not the unit fees are paid in. Keep the missing variant counts and unreported dropped bootstrap draws visible as gaps in the published record. Reconcile the January 2027 page date with the 2026 citation year or make the dating convention clear.

10. **Minor — Body structure and voice.** “The surprising part” and “The strongest counterargument” are generic labels for two distinct issues: changing the denominator and uncertainty about what matched the classifier. Name those issues directly. Cut the age-of-design lead unless it helps explain the measured comparison; otherwise it delays the result and invites readers to interpret software history from transaction shapes. The page is not promotional or dismissive toward any audience. No unscoped priority claim appears: the draft explicitly declines to claim it was first.

11. **Minor — Inline linking, all layers.** The export does not show destinations. In the supplied text, the plain-text mentions to check include **Whirlpool, JoinMarket and Wasabi 2** in the FAQ; the named software and coordinator in the 2024 chronology; the prose references to **Layer 2**; and the **`cost.csv`, `by_year.csv`, `t1j_counts.csv`, `tests.csv`** and run-output references under chart sources, including the later `by_year.csv` mention. Link each named source or page at the mention. Verify the link on **every occurrence** of the Stütz, Möser and Böhme, Svenda, and Hawkins, Levett and Shahandashti citations, as well as the repeated source-table, protocol, manifest and run-record references. The `-like` class labels are measurement labels, not citations to software.

### Cold-reader audit

The quotes below are the text visible in the export. Chart subtitles and “How to read this” notes are quoted separately; the export does not identify separate gallery captions or expose alt text.

12. **Major — Headline, finding and release fields; cold reader.**

   **Headline**
   > How much room do Bitcoin's privacy-style transactions take?

   **Finding**
   > From 2019 to 2026, three privacy-style designs for Bitcoin transactions took very different amounts of room for each equal coin created: from about half a simple transaction to about seven.

   **Reading-path line**
   > Below: why the bulkiest design looks lean by another count, how look-alikes could change the picture, and how we measured.

   The headline fits the length limit but does not put Bitcoin up front; “privacy-style” is unexplained and the question sounds like it asks about whole transactions. The finding names Bitcoin and the period but leaves “equal coin,” “simple transaction” and the shape-only qualification to surrounding text. The reading-path line depends on “Below,” “the bulkiest design” and an unnamed second count; keep it page-only or make it independently intelligible. **Not supplied as separate fields:** search title, search description, short answer, reader question, register/homepage summary and dataset description. The headline is the visible candidate for the reader question, not evidence of what that field contains. Supply the actual fields and all chart alt text before sign-off; each must preserve the measured unit and scope without implying payments, people, privacy achieved or a forecast.

13. **Major — “In 30 seconds”; cold reader.**

   > Very different amounts of room. Take a simple Bitcoin transaction: one or two coins in, one or two out. Call the room it takes 1. For each equal coin, the leanest design took about half of that. The middle one took about a third more. The bulkiest took about 7.

   > The same order every year. The three designs never swapped places in any year we tested.

   > A jump in 2024 is not settled. One design became more common that year. We could not show that its share doubled, or rule that out.

   > What it doesn't show: how much privacy any design gives. We sorted transactions by their shape, not by who built them or why, so some may be look-alikes that were never built for privacy.

   Each bullet needs a result-led sentence whose subject travels with it. The first names Bitcoin but not the shapes, period or precise counted unit; “7” relies on the earlier scale. The second does not say what was ordered and implies the three were all tested every year. The third omits the shape, filter, share denominator and 2022 comparison. The fourth is the needed qualification but opens with “it” and does not name Bitcoin or the measured comparison.

14. **Major — Layer 1 pooled chart; cold reader.**

   **Title**
   > Per equal coin, one privacy-style design took the room of about 7 simple transactions

   **Subtitle**
   > Room taken by three privacy-style transaction designs for each equal coin created, 2019 to 2026, each in its tested years

   **Displayed note**
   > How to read this: each bar is one design, and a longer bar means more room for each equal coin. Equal coins are the same-amount coins a transaction creates. Each design is named after the software known for that shape. We matched shapes, not software.

   Neither title nor subtitle names Bitcoin. The note does not name the subject or dates, and its definition suggests that **all** repeated amounts count. For the shared chart, identify the quantity, benchmark, selected shapes and tested windows. Explain what “0.55 times” is a multiple of. The JoinMarket-like label should not present its extra outputs as verified leftovers.

15. **Minor — Layer 1 yearly chart; cold reader.**

   **Title**
   > Three privacy-style Bitcoin designs kept the same order in every year tested

   **Subtitle**
   > Room for each equal coin created, counted in simple transactions, by design and year

   **Displayed note**
   > How to read this: each line is one design, shown only in the years we chose for testing it before the test was run. The three lines never cross. The Whirlpool-like line crept up from 0.43 to 0.71. It ends in 2024, the last year we set for testing this shape. All three were tested together only in 2022 to 2024. 2026 runs to mid-December.

   The title names Bitcoin but not what was ordered. The subtitle lacks the period and a plain unit; the note supplies the overlap but relies on the image to identify the subject and meaning of the numbers. Carry the comparison unit and observed-year scope in the reusable text. Do not imply that all three were compared head-to-head throughout 2019–2026 or that a line ending means the activity stopped.

16. **Major — Layer 2 pooled chart; cold reader and researcher.**

   **Title**
   > Bitcoin privacy designs differ widely in block space cost

   **Subtitle**
   > Block space per mixed coin, in ordinary payments, all active years from 2019 to 2026 combined

   **Displayed note**
   > How to read this: each dot is one design. Further right means more room per mixed coin. The line at 1 is one ordinary payment. The scale is stretched so that each step of the same proportion, such as halving or doubling, takes the same distance. Sampling uncertainty is smaller than each dot; it does not cover doubt about which transactions were really privacy rounds.

   The present-tense title generalizes from selected shapes. “Mixed coin,” “ordinary payments” and “active years” imply verified mixing, payments and software use. Identify the counted output and the benchmark as structural units, and refer to tested years. Keep chart-reading and uncertainty detail in the note, not in the standalone caption.

17. **Major — Layer 2 yearly chart; cold reader and researcher.**

   **Title**
   > Bitcoin privacy designs kept the same cost order every year

   **Subtitle**
   > Block space per mixed coin, in ordinary payments, by design and year

   **Displayed note**
   > How to read this: each line is one design, shown only in the years we set in advance for testing it (not the years the software was in use). The scale is stretched the same way as the chart above. The three lines never cross. All three were tested together only in 2022 to 2024. 2026 runs to mid-December.

   “Every year” is wider than the evidence, “cost” can mean money paid, and the subtitle repeats the pooled chart’s terminology problem. “The chart above” cannot travel. Name the size comparison and observed windows without borrowing context from another chart.

18. **Major — Layer 2 raw-count chart; cold reader and researcher.**

   **Title**
   > JoinMarket-like Bitcoin transactions bulged for one year in 2024

   **Subtitle**
   > JoinMarket-like transactions whose equal payouts were each above 10,000 sats, per year (thousands)

   **Displayed chart note**
   > Raw counts include inscription-like transactions. The test below excludes them.

   **Displayed reading note**
   > How to read this: each column is one year's count of transactions with this shape, including inscription-like ones. The test used the two orange years, after removing those. 2026 runs to mid-December.

   The title describes a raw-count peak, but “bulged” adds drama and “for one year” can suggest there was no residual elevation. The subtitle calls outputs payouts, leaves the cutoff and unit unexplained, and does not state the plotted years. The notes depend on “the test below,” color and “this shape.” If shared, make the population, period and raw-count metric independently clear. If retained as context for the filtered test, mark it page-only and explain why the two highlighted years differ from the full series.

19. **Major — Layer 2 share-and-sensitivity chart; cold reader and researcher.**

   **Title**
   > Bitcoin's JoinMarket-like share rose in 2024, but not clearly doubled

   **Subtitle**
   > Share of JoinMarket-like transactions in 2024 as a multiple of their 2022 share

   **Displayed note**
   > How to read this: the orange row is the test we set in advance, with its range. A doubling needed the bar's left end at or right of the "×2" line. Layer 2 explains the other lines and the blue rows, which use other groups or other comparison bases and decide nothing.

   The title and subtitle do not say share **of what**; neither identifies the filter behind the 1.68 estimate. “Tested measure,” “Population B” and “3+ in/out base” are private labels, and the note refers readers to the layer they are already in. Mark this threshold-and-sensitivity chart page-only, name the populations and bases where readers meet them, and distinguish the estimated rise from the inconclusive doubling test. The alternative rows are not interchangeable estimates of the same population.
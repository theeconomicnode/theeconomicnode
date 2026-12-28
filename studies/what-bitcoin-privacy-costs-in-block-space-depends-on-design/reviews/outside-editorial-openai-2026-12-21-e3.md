## Three-reader assessment

**Curious newcomer.** The parcel comparison explains why transaction size matters even when the amount of bitcoin does not. But it arrives after the reader has already met the result. At the top, a newcomer can repeat “half to seven” without knowing that the study divides a transaction’s whole size by only some of the pieces of bitcoin it creates. That makes it too easy to explain the finding back as a comparison of transaction sizes, fees, or privacy gained.

**Bitcoin-literate reader.** The substantive result is that the largest shape looks expensive by one count and compact by another. That distinction goes beyond the familiar claim that privacy costs extra. The article does not give the two comparisons equal clarity, however, and the 2024 finding about one shape’s frequency competes with the main result about scarce space.

**Researcher.** The technical layer supplies the definitions, formulas, yearly results, decision rules, sensitivities and limits needed to challenge the interpretation. The materials layer distinguishes published aggregate data from transaction-level records. The supplied export does not show link destinations, however, and the only displayed rerun command rebuilds tables and figures from existing results; it does not reproduce the scan and analysis.

## Numbered findings

1. **Major — Headline, opening and reader question.** For newcomers, “fill” suggests a share of all available space, while “each design” could mean the size of a whole transaction. The study’s headline comparison measures neither. The headline is within 60 characters, but Bitcoin is not up front. In the opening, “Anyone can follow coins … from one transaction to the next” followed by “which is which” blurs the difference between seeing which pieces were used and knowing how those pieces correspond to newly created ones. Put the scarce-space question up front and make the subject transactions **matched by shape**, not verified tool use. Keep the equal-amount mechanism as an explanation of what amounts alone cannot distinguish, not as a privacy effect the study measured. The answer can still follow immediately.

2. **Major — Finding sentence, first and fourth bullets, and first result in “What this means for you.”** A cold reader cannot tell which coins count, what makes the yardstick “simple,” or what “about seven” is seven of. The first bullet’s gloss does not say that the counted coins are newly created; the fourth points outside itself with “What it doesn’t show.” Explain at first use that the whole transaction’s room is divided among the newly created pieces at its most common amount, then compared with the room of **one whole** simple transaction. Make clear that this counts one amount, not every repeated amount or each participant. Keep exact figures beside their plain comparisons, and preserve the shape-only qualification at the top. The finding sentence is already within 30 words; use the available space to fix the unit, not to add a second result. Check required `<dfn>` markup in the rendered top.

3. **Major — Two measures of room; pooled and yearly cost charts.** The Bitcoin-literate reader can recover why the Wasabi-2-like shape looks bulky and compact, but a newcomer can easily take 7.07 and 0.84 as conflicting answers to the same question. Name both questions before presenting the comparison: room allocated to each newly created piece at the most common amount, versus room per piece used or created at any amount. Tie both cost charts explicitly to the first question. Explain beside 0.84 that its benchmark is also measured **per piece**, and that the number averages five yearly comparisons. Neither measure isolates an added cost of privacy. In “What comes next,” name the unresolved question about the other pieces directly; “leaves the first question” does not tell the reader what remains open.

4. **Major — The third bullet, “What we can’t tell,” and the two 2024 charts.** The top-line bullet reads as a rise in JoinMarket-like transactions’ share of all Bitcoin transactions; the tested share excluded flagged transactions from both the shape count and the comparison base. The raw-count chart uses the inclusive group and answers a different question. Lead the technical results section with the result and its scope: the filtered share was higher in 2024 than in 2022, but the preset doubling test was inconclusive and the estimate was sensitive to classification. If this stays in the top bullets, include the filter and make it clearly secondary to the room comparison. Do not equate either chart with adoption, migration or an effect of the shutdowns. Treat the five-way share chart as page-only; keep the raw-count chart beside the explanation if its job is to show why filtering mattered.

5. **Major — Four cost-chart titles, subtitles and accompanying text.** The first title reads as a result about whole transactions; both pooled subtitles can be read as counting every same-amount piece. The Layer 2 pooled title also leaves “equal coin” undefined when detached. The yearly titles leave “order” unnamed, and the repeated yearly subtitle suggests that all designs were compared across all years through 2026. Give each title the measured unit or ranking; make each traveling caption name Bitcoin, the shapes, the benchmark and the applicable period. Distinguish pairwise overlap from the 2022–2024 three-way overlap and mark 2026 as partial. The plain pooled chart can carry the main finding; keep scale instructions, weighting, preset windows and uncertainty details in notes or Layer 2, not in the traveling caption.

6. **Major — Titles and accompanying text on the two 2024 charts.** “Appeared most often” can mean the most common design, although the count chart compares one shape across years. “One … design grew” makes the design, not its measured share, the subject. “Our inscription rule,” “the two orange years,” “the bar’s left end,” and “the blue rows” do not stand alone. Name the JoinMarket-like shape, identify whether the chart shows inclusive annual counts or a filtered share comparison, and give the dates. For the page-only share chart, keep the preset lines and alternative populations in the nearby explanation, not in a reusable title or caption. Check the rendered legends so no group is identified by color alone.

7. **Minor — Layer 1 chart notes, “The strongest counterargument,” and “How we measured, in short.”** “95% intervals” is an unexplained statistical term at first use. The unexplained 0.43-to-0.71 change, annual weighting note, preset-window procedure, sorting variants that emptied a group, and held-out procedure interrupt the main narrative. Move the statistical and audit details to Layer 2 while retaining the comparison recipe and the reader-facing consequence of missing years: an unplotted year does not show the activity stopped. The look-alike objection belongs in Layer 1, but state its consequence where the shapes first become the subject: look-alikes contribute to the estimates, so the figures cannot rank tools. Give the full caveat once in the body rather than restating it in each section. The “surprising part” and “strongest counterargument” prefixes add nothing to headings that already name the points.

8. **Minor — “What this means for you” and Layer 2 “Where this came from.”** The parcel analogy is economically sound as a comparison at a common price per unit of space. It is not a tested fee result. Keep that condition beside the analogy and avoid implying that the study checked a privacy surcharge or tells readers what they would pay. The page does state why space matters; take the economic implication one step further by explaining that fee efficiency for a scarce shared resource depends on what task its use is allocated to. Do not carry the result over to prices or incentives in other payment systems. The phrase “the one resource every transaction must buy” is an unscoped exclusivity claim and suggests every transaction necessarily pays a fee; limit it to the fact that an included transaction occupies space.

9. **Major — Layer 2 “How we measured, in full,” “The results in brief,” and “What it means.”** The terminology note does not prevent later results from reading as observed payments: “ordinary payment,” “a payout … used,” “mixed coins they paid out,” and “the large Wasabi-2-like rounds pay out” attribute activity the shape rules do not verify. Keep verified CoinJoin mechanics separate from descriptions of matched transactions. Use the structural benchmark and counted outputs when stating results; retain old labels only where needed to map published fields. Scope “least compact” to the per-counted-output comparison, because the second measure is precisely why that ranking should not be read as general compactness. There is no corresponding claim about holding time, prices, or a fee forecast in the supplied top.

10. **Major — Inline links throughout; materials rerun and citation path.** No link destinations are visible in the supplied export, so the founder’s linking rule cannot be signed off. Check **each occurrence**, not just the bibliography:
    - **Layer 1:** the three reading-path destinations; each reference to “Methods and full results”; the cost and yearly source lines; the future-studies list; and the FAQ mentions of Whirlpool, JoinMarket and Wasabi 2, which explicitly promise links.
    - **Layer 2:** the Svenda et al. mentions in the outcome, full method, 2024 chronology and prior-work section; Stütz et al. and Möser and Böhme in both the full method and prior work; Hawkins, Levett and Shahandashti in prior work; all four chart source targets; and named cross-references to the protocol, definitions, sensitivity table, datasets, run output and validation record.
    - **Layer 3 and site furniture:** the named data, code, protocol, manifest, timestamp proof, logs and reviews, plus named navigation and policy pages.
    
    For researchers, distinguish a figure rebuild from a full scan and analysis, and link directly to the instructions or prerequisites for the latter. The layer promises “how to cite this study”; make the citation locatable. Also make the share chart’s source pointer distinguish the four alternative populations and comparison bases from the separate changes to classification rules.

11. **Major — Reusable fields and rendered chart package, not supplied.** The draft does not separately identify a search title, search description, short answer, register summary, metadata reader question, dataset description or chart alt text. The duplicated leading headline is not enough to establish the search title. Supply those fields, along with the rendered chart text and page-only flags, before release. Test each field as actually distributed, including any fallback to the finding sentence. The visible “What this means for you” copy can be assessed here; it is not a substitute for checking any separately distributed version.

## Cold-reader quotes

The chart export shows titles, subtitle-like lines and explanatory notes, but does not identify separate caption and alt fields. The visible text is quoted below in reading order; the findings above distinguish traveling captions from notes that can stay on the page.

**Headline**

> How much space do privacy-style Bitcoin transactions fill?

**Opening question, if reused as the reader question**

> How much does each design use?

**Finding sentence**

> How much space a privacy-style Bitcoin transaction took from 2019 to 2026 depended on its design: per equal coin, from about half a simple transaction to about seven.

**“In 30 seconds” — each bullet in isolation**

> Per equal coin (one at a transaction's most common amount), the leanest design used about half a simple Bitcoin transaction's room and the bulkiest about seven times it.

> The order held: these three privacy-style Bitcoin designs ranked the same in every year compared, though all three were tested together only in 2022 to 2024.

> 2024 is not settled: one design, JoinMarket-like, made up a larger share of Bitcoin transactions than two years before. Our test could not say whether it doubled.

> What it doesn't show: how much privacy any design gives. We sorted transactions by shape, so some may be look-alikes never built for privacy.

**Layer 1 — pooled room chart**

> One kind of privacy-style Bitcoin transaction took far more space than others

> Room used per coin of a transaction's most common amount, for three privacy-style designs, 2019 to 2026

> How to read this: each bar is one design, and a longer bar means more room. Equal coins are the ones at a transaction's most common amount. The yardstick, a simple transaction, has one or two coins in and one or two out. Each design is named after the software known for that shape. We matched shapes, not software.

> All tested years combined. A year counts for more when that design had more transactions in it. The 95% intervals are in Methods and full results.

**Layer 1 — yearly room chart**

> Three privacy-style Bitcoin designs kept their order in every year compared

> Space per same-amount coin in three designs, compared with a simple transaction, each year from 2019 to 2026

> How to read this: each line is one design, shown only in the years set for testing it before the test was run. The three lines never cross. All three were tested together only in 2022 to 2024. The Whirlpool-like line rose from 0.43 to 0.71. A line that stops does not mean the activity stopped. 2026 runs to mid-December.

> Room for each equal coin, in simple transactions of the same year.

**Layer 2 — pooled room chart**

> Three privacy-style Bitcoin designs used very different room per equal coin

> Space three Bitcoin designs took for each same-amount coin they created, compared with a simple transaction

> How to read this: each dot is one design. Further right means more room for each equal coin. The line at 1 is one simple transaction. The scale is stretched so that each step of the same proportion, such as halving or doubling, takes the same distance. Month-to-month uncertainty is smaller than each dot. It does not cover transactions sorted into the wrong group.

**Layer 2 — yearly room chart**

> Three privacy-style Bitcoin designs kept the same order in each shared year

> Space per same-amount coin in three designs, compared with a simple transaction, each year from 2019 to 2026

> How to read this: each line is one design, shown only in the years we set in advance for testing it (not the years the software was in use). The scale is stretched so that halving or doubling always takes the same distance. The three lines never cross. All three were tested together only in 2022 to 2024. 2026 runs to mid-December.

**Layer 2 — annual count chart**

> One privacy-style Bitcoin design appeared most often in 2024

> Thousands of Bitcoin transactions each year that fit one privacy-style design, including some that may only look similar

> Counts before our inscription rule. The share test leaves flagged transactions out.

> How to read this: each column is one year's count of JoinMarket-like transactions, including flagged ones. The test compared the two orange years after removing those. 2026 runs to mid-December.

**Layer 2 — 2024-to-2022 share chart**

> One privacy-style Bitcoin design grew by 2024, but we cannot say it doubled

> One design's share of Bitcoin transactions in 2024 compared with 2022, counted five ways

> How to read this: the orange row is the test we set in advance, with its 95% interval. A doubling needed the bar's left end at or right of the "×2" line. The "×1.5" line and the blue rows are explained under "Definitions and how each number is built". The blue rows use other groups or other comparison bases and decide nothing.
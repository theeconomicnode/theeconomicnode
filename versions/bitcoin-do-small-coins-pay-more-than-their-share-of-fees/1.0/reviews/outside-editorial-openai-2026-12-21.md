## Three readers

**Curious newcomer.** The page asks an economic question and answers it before introducing the method. The 2025 example gives the comparison a scale a reader can picture. But a newcomer could leave saying that people with little bitcoin paid most of the fees, or even most of the cost of securing Bitcoin. The opening needs to distinguish recorded pieces of bitcoin from owners’ balances, and fees from the full amount miners received.

**Bitcoin-literate reader.** The substantive result is the size and changing scale of the mismatch between fee share and share of recorded value. That goes beyond the familiar observation that transaction size matters for fees. The article blunts that contribution by calling the result inevitable arithmetic: the fee rule does not establish the observed annual split, explain why it changed, or identify who bore the cost.

**Researcher.** The technical layer gives the fee allocation, denominator, pass rule, sensitivity results and discovery-sample history. The materials layer points to data, code and validation. The main navigation problem is that “tested,” “eligible” and “passes” appear to describe different things without a clear key. The reader also has to infer what was recalculated in the fee-heavy-block check.

## Numbered findings

1. **Major — Headline, deck, lede and finding sentence | Newcomer and cold reader.** “Small coins” can mean small balances or small holders, and “their share” leaves the benchmark unstated or sounds like a judgment about fairness. The lede glosses coins only after the headline has relied on the term; the reusable finding has no gloss at all. Keep the question about the recorded units the study actually measures. Explain at first use that these are separate recorded pieces of bitcoin, not a person’s total holdings, and that the comparison is with their share of recorded unspent value. Describe fees as **attributed** to those pieces, not as separately charged to them. In the finding sentence, identify the five selected years within 2018–25 rather than implying a test of every year in the span. Keep any necessary top-layer specialist term immediately glossed and marked as required.

2. **Major — Lede, “What this means for you,” and “The strongest counterargument” | All three readers.** The generic network-upkeep opening delays the concrete mechanism; “fees … only when bitcoin moves” can be read as a claim about payments or changes of owner. The body then calls the record entry a “payment,” treats a small and large coin as costing about the same to move, and says that this is *the reason* for the aggregate pattern. Explain the size-versus-value mechanism before relying on it: the fee is for a transaction, the room it takes and the price per unit of room both matter, and a transaction can move coins without paying anyone else. The flat bank-charge analogy works only as a comparison of the **relative** weight of the same charge, not as a description of Bitcoin’s fee schedule. Keep the observed annual split separate from the mechanism; the study did not establish that it was inevitable or explain its change over time.

3. **Major — “In 30 seconds” | Newcomer and cold reader.** The first bullet makes the ratio tangible but mixes a rescaled stock of bitcoin with a dollar illustration for fees. It can sound like a dollar measurement and does not say that the stock share is an average across the year. Keep the worked example, put both shares on clearly distinguished bases, and identify the fee share as an allocation from the Bitcoin record. The second bullet needs its subject and comparison, not “the gap” and “their share”; the third needs to name Bitcoin and distinguish the full input record from the years analyzed. Move test selection and full-pass detail to layer 2. Use the final bullet for the owner-identification limit rather than making it compete with a second qualification.

4. **Major — Lede, “What this means for you,” miner-pay passage, limits and security FAQ | All three readers.** The page repeatedly turns new issuance into a bill every holder demonstrably pays in proportion to their holdings. New issuance changes the share of supply represented by an unchanged balance; these data do not establish a loss of purchasing power or who economically bore a security cost. The FAQ’s “Only the fee part” also reads as a qualified *yes* to whether small users paid for security, which the study cannot answer even for fees. Distinguish dilution of supply share from measured costs, scope miner pay to the on-chain reward counted here, and make the FAQ answer the identification question directly. Put the owner limit by sentence two of “What this means for you”; repeat it elsewhere only where it does a distinct job.

5. **Major — Lede, “What this means for you,” both charts and “The surprising part” | All three readers.** The page never clearly names its two comparisons: how fees attributed to sub-0.01-bitcoin pieces compared with their share of recorded value, and how large fees were relative to the on-chain reward miners received. Tie each chart to its question and explain why the second changes the interpretation of the first. “The gap grew” also slides between a difference in percentage shares and a ratio. Name the measure and endpoints: the primary-year ratio was higher in 2025 than in 2018, but the displayed series was not steadily rising, the 2015 ratio was higher than 2025’s, and the partial 2026 value was lower. Do not make a trend claim across the whole chart from the selected endpoints.

6. **Major — Chart titles, subtitles, reading notes and source lines | Chart-gallery reader.** Chart 1’s title leaves “their share” undefined; its note depends on line position and calls “the gap” the finding without naming the period or explaining the comparison. Chart 2’s title leaves the period implicit; its note gives fractions without naming Bitcoin or the dates and does not clarify what counts as miners’ pay. Make each caption and alt text independently identify the chart, measure and period, including the partial 2026 endpoint. Keep the coin-not-owner distinction visible on chart 1. Remove unexplained “(tested)” labels from shared chart tables or keep the test distinctions in the technical table. Link both currently unlinked *The Economic Node* source lines inline to the underlying study or results. The omitted images cannot be checked for axes, visual hierarchy or legibility.

7. **Minor — “The surprising part,” “The strongest counterargument,” “How we measured, in short,” and “What comes next” | Newcomer.** The set headings make the reader wait for the point, and the counterargument section presents an accounting objection as settled causation instead of ending on what remains open. Use the permitted point-bearing headings; keep the worked method example, but make clear whether it is hypothetical and use “transaction,” not “payment.” Gloss “spent” as including moves that need not change ownership, and “change” as the remainder returned in a transaction. The two-below-cutoff example shows how pieces are counted but not why allocation matters; an example straddling the cutoff would make that choice visible. Move full-pass and sensitivity detail out of layer 1. In the open questions, distinguish declining **new issuance** from a shrinking supply, and do not imply that the present data identify exchanges or predict future fee shares.

8. **Minor — “What this means for you” and reading-path line | Newcomer and Bitcoin-literate reader.** The reader-facing takeaway mostly restates the chart, then lists negatives. Make the economic point explicit: a charge for recording transactions need not fall in proportion to the value recorded as held. Explain why that distinction matters for reading Bitcoin’s funding model, without treating a bank charge as evidence about another system or turning the result into advice about the reader’s next transaction. Cut the generic price disclaimer. If “Below: …” is reused off-page, it needs the subject and what the sections add, not just internal section labels.

9. **Major — Technical summary, results table and sensitivity section | Researcher.** The stated numeric pass rule appears to be met in 2015, yet the table says “Eligible: no / Passes: no”; several years called “not tested” are marked “Passes: yes.” Define eligibility and distinguish primary tests, descriptive application of the rule and ineligible years. Explain why the displayed results begin in 2015 although the input record begins in 2009. For the top-1% check, reconcile “by attributed fees” with “most fees” and say which totals were recomputed; otherwise the higher ratios after exclusion are hard to interpret. Keep the chronology explicit: the rule was fixed before the full run, after exploration of a sample included in that run.

10. **Minor — Technical descriptions, rounding and materials navigation | Researcher.** “Coins held 5 years or more” should describe coin age from recorded creation to spend, not anyone’s holding period. In “What we counted,” use transaction rather than payment, and describe the value split as yielding a lower ratio than the equal split tested, not as a general lower bound. Reconcile the 2026 miner-fee share shown as 0.6% and 0.65%, and use consistent rounding across prose and tables. Verify the rendered jumps to the article, methods and limits, and the specialist entry point. Link the unlinked protocol reference in the results discussion and the amendment mentions in the chronology and audit table directly to the corresponding materials. The named prior-work authors and reports already have inline links.

11. **Major — Reusable fields not supplied | Cold reader and release editor.** The preview does not identify a separate search title, search description, short answer, register summary, canonical reader question, dataset description or chart alt text. The deck and FAQ are not evidence that those fields carry the same wording. Supply the actual field values for review. The short answer in particular must stand alone with the measured comparison, period, key number and owner limit; none of the exports may turn fee attribution into payments by small holders, coin age into holding time, or a dated result into a forecast.

## Cold-reader quotes

**Headline**
> Bitcoin: do small coins pay more than their share of fees?

**Deck — not identified as the search description**
> On Bitcoin, the share of fees paid by small coins against their share of the bitcoin held, 2015 to 2026, read from the public record.

**Finding sentence**
> On Bitcoin in 2018–25, coins under 0.01 bitcoin paid a share of fees about 60 to 140 times their share of the bitcoin held.

**“In 30 seconds” — each bullet on its own**
> **A small slice of value, a big slice of fees:** picture all the bitcoin in 2025 as 1,000 bitcoin. Coins under 0.01 bitcoin held about 4 of them, yet paid about \$57 of every \$100 in fees.

> **Every year we tested:** the gap held in all five years chosen in advance, from about 63 times their share in 2018 to 140 times in 2025.

> **Counted on the whole record:** every coin and every fee from 2009 to December 20, 2026.

> **What it doesn't show:** who owns the small coins. A coin is not anyone's holdings. And most of miners' pay was new bitcoin, which every holder carries in proportion to what they hold.

**Reading-path line**
> Below: what this means for you, the surprise over time, the strongest counterargument, and what the record can't tell us.

**Visible reader-facing questions — no canonical reader-question field identified**
> So who pays the fees: the coins that hold most of the value, or the small ones?

> Do small Bitcoin holders pay most of its fees?

> Does this mean Bitcoin's security is paid for by small users?

> Will the published figures on Bitcoin's fees change?

> On Bitcoin, how much of the fees paid by small coins comes from exchanges and other services that move coins for many people?

> As new bitcoin issued to miners keeps shrinking, does the share of fees paid by small coins rise or fall?

The lede question and the security FAQ question depend on surrounding text when lifted out. The small-holder FAQ is a useful misconception to answer on the page, not a standalone question the study can answer from its evidence. The two future-study questions should remain open questions, not summaries of this study.

**Chart 1 — title**
> On Bitcoin, coins under 0.01 bitcoin paid far more than their share of fees

**Chart 1 — subtitle**
> Share of all fees paid, and share of all bitcoin held, by coins under 0.01 bitcoin, 2015 to Dec 20, 2026

**Chart 1 — visible reading note**
> How to read this: the top line is the share of all fees paid by coins under 0.01 bitcoin; the bottom line, near zero, is their share of all bitcoin held. The gap between them is the finding.

**Chart 1 — source**
> Source: The Economic Node, fee and held shares by year.

**Chart 2 — title**
> Fees were a small part of what Bitcoin paid its miners

**Chart 2 — subtitle**
> Fees as a share of miners' pay (fees plus new coins), 2015 to Dec 20, 2026

**Chart 2 — visible reading note**
> How to read this: fees never reached a fifth of miners' pay; most years they were under a tenth. The rest was newly created bitcoin.

**Chart 2 — source**
> Source: The Economic Node, fees as a share of miners' pay by year.

No separate chart captions or alt text were supplied; the quoted reading notes are the visible caption candidates.
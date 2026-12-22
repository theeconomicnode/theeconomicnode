**Curious newcomer.** The lock-and-key example gives the reader a way into the economic question, and the 2020–22 comparison gives them an answer they could remember. But the page asks them to interpret “single-coin spends” before explaining what a coin or a spend means here. After one read, they could easily tell someone that people with more bitcoin protect it better, rather than that certain amounts more often *revealed* a multi-key rule when moved.

**Bitcoin-literate reader.** The difference between the bitcoin and dollar groupings, and the possibility that hidden setups erase the latest period’s low-end rise, offer more than familiar commentary about wallet security. But the page treats the dollar result as a secondary disagreement without explaining what the two comparisons ask. It also calls the upper end a plateau more confidently than the results warrant.

**Researcher.** The supporting layers identify the population, classifier, decision rules, uncertainty method, and materials for rebuilding the results. The main friction is tracing what a “spend” means in the pooled-coin checks, what the Taproot ceiling actually covers, and which linked artifacts are needed to reproduce the scan rather than just rebuild the charts.

## Numbered findings

1. **Major — Headline, opening, and first use of “single-coin spend.”** The headline asks whether *amounts use protection*, rather than whether moving coins reveal a particular spending rule. It meets the character limit but does not put Bitcoin up front. The opening’s assurance that the record shows which lock was opened compounds the overstatement: some setups are not visible, and a key requirement is not a measure of how well funds were protected. Keep the economic question and the lock analogy, but use the analogy to explain authorization, not to suggest the study measured risk or how much anyone invested in security. Explain at first use that a coin is a separately recorded piece of bitcoin, that a key authorizes spending, and that moving a coin can include moving it between one owner’s wallets. Do not make readers reach “What we counted” or “What we can’t tell” for those distinctions.

2. **Major — Opening result line, finding sentence, and “In 30 seconds.”** The answer arrives promptly; there is no tease. But it appears twice before the reader has the mechanism, and the standalone finding does not carry the qualification that changes the answer. Use one short opening paragraph before the formal finding. The finding is already at the 30-word limit, so make room rather than append: retain the single-coin population, the historical scope, and the distinction between revealed setups and actual use. The top should tell readers that hidden setups could erase the apparent low-end rise in 2023–25, not just call that period “least certain.” Make each bullet independently name Bitcoin and the relevant population or measure; gloss the percentages as shares of spends and any indispensable specialist terms on the spot, with `<dfn>` where the plain-top rule requires it.

3. **Major — Upper-band result, first chart, and later summaries.** “Then no higher,” “stopped rising,” and “leveled off” imply a result the draft does not establish. The 1–10 band was slightly higher in two decisive periods, the 100+ band was slightly higher in 2017–19, and the chart includes 2013–16, when the 1–10 band was materially higher. Report the observed pattern in the decisive periods: the neighboring band was broadly similar and larger bands were mostly lower. Keep the distinction between ruling out a rise of the prespecified size and establishing a flat level. Treat 0.1–1 bitcoin as a comparison band, not an identified cutoff. If retaining the sparse-band explanation, say *smaller relative to the other bands*, not simply “few spends.”

4. **Major — “2023–25: a newer format can hide the answer,” its chart, and the FAQ about the decline.** “The truth lies somewhere between the two lines” reads as a bound on all multi-key use; the methods explicitly limit it to the categories counted. Lead with what changes for the reader: the visible rise need not be a rise in actual use. Then explain that a combined signature can look like one authorization and that the ceiling assigns every spend through the newer format’s single-signature route to the multi-key category. It is a scenario, not an estimate, and not a bound on arrangements outside those categories. “Most of what it could hide was in small amounts” also risks confusing the **share within each band** with the number of hidden setups. State which share was higher, not where hidden use actually occurred. Keep the distinct implication that a decline in revealed use is not a measured decline in actual use.

5. **Major — Bitcoin and dollar comparisons, their transitions, and charts.** A newcomer can see that the dollar chart differs without knowing why the article asks both questions. Name them early: how the revealed share varied when the same spends were grouped by their bitcoin amounts, and whether the pattern persisted when they were grouped by their estimated US-dollar value on the day. Tie each chart to its question. Lead the dollar section with the result for 2020–25, then explain the regrouping. The bands have different boundaries; do not imply that the same turning point moved, that anyone transacted at the quoted daily price, or that anyone thought in dollars.

6. **Major — “What we counted,” the two main results sections, and “How sure are we?”** Layer 1 turns into a methods report just as the reader needs the comparison. Move the exact 2× and 50% decision rules, strings of ratios and 95% ranges, holdout mechanics, and resampling and classifier detail to Layer 2. Keep the concrete 2020–22 contrast, the fact that the test was fixed after exploration and before the final run, and the plain consequence that the run checked other transactions from the same history, not later years. Reconcile “every spend” with the held-out analysis population. If a range remains in Layer 1, explain where it appears what it measures and what it does not; the technical method uses 28-day blocks of days, not simply sampled weeks.

7. **Minor — First-use language elsewhere in Layer 1.** Beyond the opening terms in finding 1, “fingerprint” needs to convey that the record can show a marker for a rule without showing the rule itself. Do not follow it with a universal claim that spending reveals the rule, or say categorically that losing a key means losing the coin. Gloss “signature” when it first matters in the Taproot explanation. If retaining “2-of-2” and “payment channels” in the article, explain that both keys are needed and why this arrangement can serve a purpose other than safeguarding savings; put the exclusion test and ratios in Layer 2. “Resampling” and “classifier” belong with those methods. In the update FAQ, explain “newer blocks” as later entries in Bitcoin’s record or use the ordinary meaning directly.

8. **Major — “Spends that combine coins” and the Layer 2 sensitivity table.** “The climb was gentler and kept going” generalizes across periods and groups; “little climb at all” can also be read as applying to the upper bands, although the methods report a rise at 100+ bitcoin for the largest pooled group. Keep the Layer 1 point that the main shape did not carry over cleanly to transactions combining coins. In Layer 2, state for each grouping whether amounts are individual input values or transaction totals, and whether the denominator counts inputs or transactions. Pair the 2–9 coin and 10+ coin results with the specific comparison and periods they describe.

9. **Minor — “What it means,” “What this means for you,” and the closing sections.** The page gives the everyday intuition but stops short of saying what the result changes about how to read Bitcoin’s economy. Make the concrete point that the public record can distinguish some spending rules by the size of the coin moved, but coin size is not a measure of anyone’s wealth, custody practice, or security. That is why one service moving funds for many customers matters to interpretation. Remove the unsupported premise about what most wallets offer; keep service practices and wallet defaults as possibilities, not attributions. The FAQ’s “Not directly” leaves open an inference about wealth that this study cannot establish. The reader-facing takeaway should name the single-coin population and dates if reused; it currently repeats the result without them. Keep the real open questions at the end rather than recapping the study again. The draft does not otherwise take sides or offer advice or a forecast.

10. **Major — Reusable chart copy and missing release fields.** The titles name Bitcoin but leave the single-coin scope to the surrounding page. The first subtitle says “higher” without naming what is higher and overstates the upper-band result. The second subtitle depends on “such setups”; its title leaves “ceiling” unexplained, and its caption’s “hidden-format spend” obscures the specific route counted. The dollar subtitle could describe a chart of dollar values rather than a chart of revealed multi-key shares. Make the title identify the comparison, and have each caption and alt text independently name the measure, population, and period. In text and table labels, distinguish a coin’s recorded value from an amount paid. The Taproot ceiling is a check and belongs page-only under the chart rule; verify that designation and keep the principal bitcoin chart shareable. The preview does not identify separate search, abstract, register, dataset-description, reader-question, or alt-text fields, so those cannot be cleared from this copy.

11. **Minor — Inline links and the research trail.** The supplied preview gives destinations beside Glassnode, Bitcoin Data Labs, Bitview, and the chart CSVs. The Layer 2 mentions of the **proposal**, **scan-2 code**, and **validation output** lack links at the point of mention; the audit trail likewise names the **timestamped manifest** without linking it there. Link each occurrence to its exact artifact, not just to a later resource list. Make the quoted “What this adds to earlier work” cross-reference navigable too. At the materials entry point, distinguish the aggregate results file and chart rebuild from the inputs and instructions needed to rerun the scan. Check that the layer links and chart source lines work in the rendered page and in shared charts.

No affirmative use of “proves,” “debunks,” or an unscoped “first” or “only” appears in the supplied copy. The reference to being first explicitly disclaims priority.

## Cold-reader quotes

**Headline**

> Do bigger bitcoin amounts use more multi-key protection?

**Opening result line — not identified as the metadata short answer**

> In 2020–22, about 4% of single-coin spends under 0.01 bitcoin revealed a setup needing more than one key, against about 24% of spends of 0.1 to 1 bitcoin.

**The finding in one sentence**

> From 2017 to 2025, Bitcoin spends from a single coin revealed a multi-key setup more often as amounts grew to about 0.1–1 bitcoin, and not much more often above that.

**“In 30 seconds” — each bullet on its own**

> Larger amounts revealed multi-key setups more often, up to a point: in 2020–22, 4.1% of single-coin spends under 0.01 bitcoin did, against 23.7% of spends of 0.1 to 1 bitcoin.

> Above about 1 bitcoin the share stopped rising: spends of 1 to 10 bitcoin were about level with 0.1 to 1, and larger spends were mostly lower.

> The pattern held in all three periods tested, 2017 to 2025, but 2023–25 is the least certain: a newer format can hide multi-key setups, and most of what it could hide was in small amounts.

> Counted in dollars, the rise ran further, to about $10,000–100,000 in 2020–25. The record shows how coins were locked, not who locked them or why.

The first bullet comes closest to standing alone, but relies on “single-coin spends” and “multi-key.” The second leaves “the share” unnamed; the third leaves “the pattern” unnamed; the fourth leaves both the measure and the baseline for “further” unnamed. Its last sentence also makes what the record reveals sound complete.

**Chart 1 — title, subtitle/reading note, descriptive text**

> Share of bitcoin spends revealing a multi-key setup, by amount

> Spends from a single coin, by bitcoin amount, 2013 to December 17, 2025: higher up to about 0.1–1 BTC, then no higher

> Share of Bitcoin spends from a single coin that revealed a setup needing more than one key, by the amount spent in bitcoin, in four periods from 2013 to December 17, 2025.

**Chart 2 — title, subtitle/reading note, descriptive text**

> Bitcoin spends in 2023–25: multi-key setups revealed, and a ceiling

> Spends from a single coin by bitcoin amount, 2023 to December 17, 2025; a newer format can hide such setups

> For Bitcoin spends from a single coin in 2023 to December 17, 2025, the share that revealed a multi-key setup, and the most there could be if every hidden-format spend were one.

**Chart 3 — title, subtitle/reading note, descriptive text**

> Share of bitcoin spends revealing a multi-key setup, by dollar amount

> Spends from a single coin, by dollar value on the day, 2013 to December 17, 2025

> Share of Bitcoin spends from a single coin that revealed a setup needing more than one key, by the amount spent in US dollars on the day, in four periods from 2013 to December 17, 2025.

The descriptive texts for charts 1 and 3 carry the measure, population, and period on their own, subject to the amount-label distinction in finding 10. Chart 2’s descriptive text still needs the condition that defines the ceiling. The actual images and distinctly labeled alt text were not supplied.

**On-page FAQ questions — no separate metadata reader question identified**

> Does this show that people with more bitcoin protect it better?

> Why did the share of small spends revealing a multi-key setup fall so low in 2023–25?

> Will this study's numbers change?

The first and third point outside themselves with “this”; the first also frames a broader question than the study measures. The second names the observed decline but leaves Bitcoin, the single-coin population, and the size meant by “small” implicit. None should be reused unchanged as the register’s reader question.

**Reading-path line**

> This study of multi-key setups revealed when bitcoin is spent has three parts: 1 · The article (#article) 2 · Methods and full results (#evidence) 3 · Research materials, code and data (#materials)

**“What this means for you”**

> If you hold bitcoin, this is a dated picture of how coins of different sizes were locked when they moved: setups needing more than one key were rare for small amounts and most common from about 0.1 to 10 bitcoin. It describes what spending revealed, not what anyone should do, and it says nothing about price.
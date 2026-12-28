### Curious newcomer
The count-versus-value contrast gives the reader something to explain back, but the draft does not yet give them the right size of claim. A reader could leave thinking that nearly half of Bitcoin becomes unusable, or that the study predicts what their next payment will cost. The opening needs to explain why fees depend on the space a transaction takes up, and the finding needs to distinguish the cost of including one coin from the cost of making a whole transaction. The fixed-fee assumption belongs at that point, not mainly in the limits section.

### Bitcoin-literate reader
The contribution is not that larger signatures cost more. It is that applying the same fee arithmetic to the observed distribution of coin sizes yields a large change in the number of coins crossing a cost threshold and a much smaller change in the share of bitcoin they represent. The draft obscures that contribution with claims about who can move coins and what happens to everyday payments. A specialist will ask how much depends on the starting fee, what combining coins actually changes, and how the distributional result differs from prior dust and migration work.

### Researcher
Layer 2 provides the main formula, sizes, comparison baseline, value-band assumption, and snapshot check. But the second analysis is harder to evaluate: the draft does not clearly identify which recorded amounts enter the sample, whether change is included, or how those amounts are paired with the standard transaction model. The above-1,000-sat value claim also lacks a directly corresponding result. Layer 3 identifies planned materials, but the preview does not yet let a researcher trace the inputs or reproduce the tables.

## Findings

1. **Major — Headline, deck, opening, and finding sentence.** The headline is 76 characters, does not put Bitcoin up front, and frames the result as an effect on the ability to spend. “Quantum-proof” also reads as an assurance the study does not evaluate. The deck compounds the scope problem with “every Bitcoin spend” and an unexplained “two-output spend.” In the opening, “every Bitcoin coin is opened” overgeneralizes the authorization model, the quantum-forgery claim brings in a capability the study did not test, and the few-cent example states a fee outcome without its assumptions. Lead with the economic question and the fee mechanism; keep any security context brief and separate from what the study establishes. The 30-word finding meets the length limit, but must name Bitcoin, date the coin set, and make clear that the comparison is the modeled cost of including one coin as an input, against the baseline at the **same** fee rate—not the full fee for spending that coin alone.

2. **Major — First use of specialist terms in layer 1.** Newcomers meet “digital signature,” “byte,” “coin,” “sat/vB,” and “output” before they have the economic model. The first table adds “input,” “vB,” “Taproot,” “dust,” “newly costly,” and stateful/fallback labels; the second adds “median” and uses “sats” without a plain unit gloss. Later, “block space,” “lock type,” “snapshot,” and “signature aggregation” also arrive without enough explanation where they matter. Identify a coin as a separately spendable piece of bitcoin, a signature by its authorization role, and the fee rate as the price per unit of transaction size for fee purposes. Use the required `<dfn>` treatment for any necessary top-layer terms. Identify scheme names by their role in the comparison, explain the wallet-state assumption where the lightest case is first interpreted, and move terms needed only for specifications or checks to layer 2.

3. **Major — “In 30 seconds,” first chart, “The surprising part,” and the small-coin FAQ.** The two denominators are not stable enough for a newcomer to repeat the result accurately. About 1 in 100 is already below the modeled cost cutoff; about 46 in 100 would be below it in total; about 45 in 100 are **newly** below it. The roughly 0.002% value share belongs to that newly crossing group under the lightest scenario, not to all 46 out of 100 or to all coins of 1,000 sats or less. The FAQ assigns that number to the latter group without support. Identify both denominators as belonging to the dated coin set and say what the recorded value share means—not bitcoins lost, owners affected, or value destroyed. Use “at least as much as the coin holds” if equality is included in the method. For the heavier schemes above 1,000 sats, identify the count and value denominators separately and show the supporting value result or omit that subgroup claim.

4. **Major — “What this means for you,” second chart, payment bullet, and personal-cost FAQ.** The study has two questions but the article does not distinguish them early: which existing coins cross the cost cutoff when counted as individual inputs, and how large a modeled transaction fee is relative to small recorded amounts. Tie one chart to each. The second chart substitutes a standard one-input, two-output transaction fee for an observed fee and applies it to recorded output amounts, not verified payments. The quoted 3.3%, 6.3%, and 23.3% use the middle amount of about **$10.82**, not an exact $10 payment; “today” is the modeled Taproot baseline at the same rate. Apply those distinctions to the title, subtitle, reading note, row and column labels, FAQ, summary bullet, and methods terminology. In layer 2, state whether change—bitcoin returned within the same transaction—can enter the amount sample, how the sample is selected, and how the reference dollar conversion is used. Do not imply purchases, observed fees on those amounts, or a bill the reader should expect.

5. **Major — Fee analogy, personal assurance, and consolidation counterargument.** The $10/$10,000 comparison works only with the same transaction size and fee rate; equal dollar amounts do not determine equal transaction sizes either. A larger signature affects its own contribution to the measured size, not the whole fee in the same proportion. Put this mechanism before readers rely on the numbers. Remove the assurance that a “normal amount” can be moved and the FAQ’s “Not if” answer: neither follows from a fixed-rate input comparison, and the FAQ shifts between “a few thousand” and 1,000 sats. The consolidation objection needs its economic meaning: sharing transaction overhead does not by itself remove each input’s modeled cost. The study does not establish when combining coins would be worthwhile, feasible, or chosen.

6. **Major — Main limits, technical limits, and “What comes next.”** “Heavier signatures would fill blocks and push fees up” and “these figures understate the shock” turn an excluded response into a forecast with a known direction. Report that the scenarios hold the fee rate fixed and do not estimate the market response; the results are not a lower bound on adoption costs. Put that scope beside the first result. Keep migration separate because the study estimates later spending costs, not the cost of moving old coins. Explain the practical consequence of the state assumption once: the least costly case does not represent the fallback case. Avoid re-listing ownership and behavior caveats unless they clarify a different inference. Keep the open questions at the end, but source the January timetable or omit it rather than treating it as settled.

7. **Major — Historical fee context.** The table reports shares of sampled **transactions paying at least** each rate. It does not show the exact rate most paid, how much room those transactions took up, or what fee a reader would need to choose. Calling 5 sat/vB “middling” in years when 73–94% met or exceeded it, calling 1 sat/vB “today’s fee,” and dubbing the 20 and 100 rows “the busy years” do not follow. Lead with what the table can establish about the changing historical position of the scenarios. Keep the cutoff wording, date the partial 2026 period, and make clear that rounded zeroes are not necessarily literal zeroes. Move sampling and banding detail to layer 2.

8. **Major — Economic interpretation and originality.** The page gives charts but leaves the reader to infer why the contrast matters. Explain that a cost tied to transaction size rather than the amount recorded can absorb a large share of a small coin’s value; counts of affected pieces are therefore a poor proxy for affected monetary value. That is a point about Bitcoin’s fee design, not evidence about how other payment systems behave. For the specialist, address why the *newly* affected share changes with the starting fee: at a higher baseline rate, some coins have already crossed the cutoff. If using the Taproot-equivalent rate to explain what the signature changes, scope it to the modeled input cost, not a whole transaction or a market fee. In layer 2, distinguish the distributional extension from prior dust measurement and from migration totals; bound the novelty claim to the literature actually checked. “Make payments uneconomic” and “strands” are not supported descriptions of that contribution.

9. **Minor — Layering, headings, register, and fairness.** The “two guesses” bullet turns a defined 10% cost comparison into “hurt small coins,” and puts pre-set tests ahead of the economic story. Move the tests, the full scheme-by-rate table duplicated in the body, the freeze and snapshot audit detail, and the reviewer instruction to layers 2 or 3. Keep the short account of what was compared. “The surprising part” and “The strongest counterargument” do not tell readers what those sections establish; the latter also introduces the unattributed “junk” judgment and “huge.” Keep the substantive question about whether the tiny coins drive the result; drop the staged argument and “shock.” Replace “confirmed on a second snapshot” with the scope of the nearby-date check. No “proves,” “debunks,” or unscoped priority use of “first” or “only” appears in the supplied article.

10. **Major — Methods-to-materials handoff.** Show which spending model is applied to which recorded lock types, how estimates within size bands are obtained, and what the protocol’s transaction selection and dollar conversion do. Reconcile “the price only sets that line” with its use in the displayed dollar examples. The nearby snapshots support stability over that interval, not general snapshot insensitivity; distinguish the independent rebuild’s agreement within tolerance from exact agreement or validation of the assumptions. Before release, link the actual aggregate input histograms, selection and analysis code, parameter and price sources, protocol and manifest, results, and rebuild comparison. Make clear what can be rebuilt from the released aggregates and what would require regenerating them.

11. **Minor — Inline linking throughout.** No inline links are shown in the supplied preview. Link Galaxy Research at **both** mentions, Pont and co-authors, Pérez-Solà and co-authors, and Bitcoin Core. Link the draft parameter sources each time they are cited, the source of the January timetable if retained, and the price series, including the weekly refresh file used in the run. Link the protocol, manifest, results file, run record, code, and independent comparison where named. Wire the reading path, “How we measured, in full,” and “All limits” to their destinations, and link the chart source lines to the study. Packaging placeholders are not links.

12. **Major — Standalone release copy and chart assets.** Neither chart is ready to travel. Chart 1’s title implies coins are priced out and money is spared, without the model boundary; it also exceeds the chart-title limit. Its subtitle lacks Bitcoin and a plain fee unit, and its note relies on the visual and omits the date. Chart 2’s title and note call recorded amounts payments and misstate or obscure the denominator; its note does not identify the sample period. Each chart needs a standalone caption and alt text naming the subject, population or period, and modeled comparison. In chart 1, make the two denominators legible even where the value mark is too small to see. In chart 2, make the distinction between modeled fees and recorded amounts visible in the labels. The images are absent, so visual legibility cannot be signed off. No distinct search title, search description, `short_answer`, register or homepage summary, designated reader-question field, or alt text is supplied. Supply the actual reusable fields for review; do not assume the deck, FAQ, or reading notes pass as fallbacks. The data note is a packaging description, not a standalone description of what the dataset measures and omits.

## Cold-reader excerpts

Quoted separately as supplied. The findings above identify the scope and language failures; missing fields have no text to quote.

**Headline**  
> Would quantum-proof signatures make small Bitcoin coins too costly to spend?

**Deck — possible search-description fallback, not a supplied search field**  
> What a bigger signature would cost on every Bitcoin spend, by coin size and by the size of a standard two-output spend, measured on the coins that exist on December 10, 2026.

**Finding sentence**  
> At 5 sat/vB, 45% of coins, taken one at a time, would newly cost more to spend than they hold with the lightest quantum-proof signature, yet hold 0.002% of bitcoin.

**“In 30 seconds” — 1**  
> Many coins, almost no money: of 100 coins on December 10, 2026, about 1 already costs more to spend than it holds at 5 sat/vB. With the lightest new signature about 46 would, each spent alone, and together they hold about 2 thousandths of a percent of all bitcoin.

**“In 30 seconds” — 2**  
> Heavier signatures, bigger bills: in a calculation, ML-DSA would make a $10 payment cost about a quarter of its value in fees, against about a thirtieth today.

**“In 30 seconds” — 3**  
> Two of our own guesses were wrong: the heavy signature did not hurt small coins five times as much as the light one, and the light one cost more than 1% of a small payment.

**“In 30 seconds” — 4**  
> What it doesn't show: what anyone would do, who owns these coins, or whether owners could gather small coins into one spend. Moving old coins and rising fees are left out.

On their own, bullet 1 does not name Bitcoin or correctly attach the value share; bullet 2 lacks the scenario rate and sample scope; bullet 3 relies on private comparisons; and bullet 4 opens with an unnamed “it” and does not identify the study.

**Reading path**  
> Below: what this means for you, what the 45% is made of, the strongest counterargument, and what we can't tell.

“Below” and “the 45%” make this page-dependent.

**Chart 1 title**  
> Quantum-proof signatures would price out many Bitcoin coins but almost none of its money

**Chart 1 subtitle**  
> Coins newly costing more to spend than they hold, at a fee of 5 sat/vB, December 10, 2026

**Chart 1 reading note — no separate caption supplied**  
> How to read this: for each signature, the orange bar is the share of all coins that would newly cost more to spend than they hold. The blue mark is the share of all bitcoin those coins hold. It is too small to see: the biggest is 0.013%.

**Chart 1 source**  
> Source: The Economic Node, frozen run on the coin set at block 979,536 (December 10, 2026), confirmed on a second snapshot.

**Chart 2 title**  
> At 5 sat/vB, fees on a $10 payment would go from 3% to 23% with ML-DSA

**Chart 2 subtitle**  
> Median fee as a share of the payment, payments under $100, fee of 5 sat/vB, 12 months to December 10, 2026

**Chart 2 reading note — no separate caption supplied**  
> How to read this: the middle payment under $100 was worth about $10.82 (23,082 sats at $46,867). Each bar is the fee for sending it as a standard payment, divided by that value.

**Chart 2 source**  
> Source: The Economic Node, output sizes of simple transactions from the 52,560 blocks to December 10, 2026.

**FAQ question 1**  
> Would quantum-proof signatures make my Bitcoin too expensive to move?

**FAQ answer 1**  
> Not if your coins are above a few thousand sats. At 5 sat/vB the lightest signature newly prices out next to none of the coins above 1,000 sats, and ML-DSA about 17% of them. The larger effect is on small payments: about 23% of a $10 payment with ML-DSA.

**FAQ question 2**  
> Why are there so many coins if they hold almost no money?

**FAQ answer 2**  
> Nearly half the coins on Bitcoin are 1,000 sats or smaller. The study counts them but does not say how they came to exist. They add to the count of coins but hold about 0.002% of the bitcoin.

**FAQ question 3**  
> Will these figures change?

**FAQ answer 3**  
> Yes, if the January 2027 drafts change the signature sizes. We will publish a dated revision.

The first question names its subject but asks for an assurance the study cannot give. The second does not name Bitcoin and asks for an origin the study does not establish. The third depends on “these figures”; its answer depends on knowing which drafts and which estimates. None of the answers works as the standalone short answer.

**“What this means for you” — mechanism**  
> Bitcoin charges by the byte, not by the amount. Sending a $10 payment costs the same fee as sending $10,000. A signature that is ten times bigger costs ten times as much to include, whoever sends it.

**“What this means for you” — implication**  
> If you hold a normal amount in coins that are not tiny, this study finds that the new signatures would not stop you moving your coins. At 5 sat/vB, a coin above 1,000 sats (about 47 cents) would next to never newly cost more than it holds under the lightest signature, and about 17% of such coins would under ML-DSA. The cost shows up in everyday payments. A $10 payment would cost about 6% in fees with the lightest signature and about 23% with ML-DSA. Today it costs about 3%.

**“What this means for you” — scope**  
> This is a dated picture of the coins on December 10, 2026 and the fee prices we chose. It is not a forecast, and it takes no side on which signature Bitcoin should adopt.

The scope paragraph depends on “This” and does not name the comparison; beside the article it is useful, but it cannot repair the two preceding paragraphs when they travel alone.

**Dataset note**  
> Data (CC0): results159.json exactly as the frozen analysis wrote it, with the run record and the independent comparison (links added at packaging; this preview is not packaged).
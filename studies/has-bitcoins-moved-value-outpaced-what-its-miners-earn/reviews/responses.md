# Responses to the outside AI reviews

Outside AI reviews are not peer review. Each review file is unedited.

## Methods review (outside-methods-openai-2026-12-19.md)


Review: reviews/results/study-F12-r1/review.md (OpenAI, batch, brief with the human editor's focus points). Verdict: "only in narrower form": the 5.31 ratio of era medians of daily ratios is supported; not economic activity, security, attack cost or value at risk. No number changes. The original run is kept intact; nothing was rerun. Page changes are in preview v6 (gen.py VER f12 v6; project files research/study-F12-F121/F12-preview-v6.html). Becomes reviews/responses.md in the release package.

| # | Severity | Finding | Response | Correction? |
|---|---|---|---|---|
| 1 | Major | Code drops zero-value outputs before the one-output rule; protocol says "spendable outputs" | ACCEPTED as disclosure. Methods now state the rule as implemented and the difference from the protocol wording, unmeasured. The frozen code is what ran (in the timestamped manifest); not rerun. Quantifying it needs a discovery-sample count of zero-value non-data outputs (possible exploratory check; not run). | Disclosure (methods) |
| 2 | Critical | Split gate listed 2010-24, not 2025; scan covers 2010-12; discovery check compares 5,457 days | ACCEPTED as disclosure. The check as coded only covers full years (>= 365 days); 2025 had 351 days, share 0.9989% (inside 0.95-1.05%). The scan starts 2010 because it is shared with F121; only 2013-01-01 to 2025-12-17 enters H1-H3. Era medians full vs held-out are on the page (table) and within 0.3%. The run command and input inventory are internal (machine paths); block counts per day passed check 1. | Disclosure (methods) |
| 3 | Major | Shortfall totals mix periods; "mostly 2012-13" unsupported | ACCEPTED. Recomputed from validation.json: whole scan 1,123 blocks / 28.96 BTC, mostly before 2013; from 2013, 241 blocks / 18.87 BTC. Count checks found no missing days or count mismatches. The per-block shortfall list ships in validation.json. | Wording fixed |
| 4 | Major | Missing days dropped before bootstrap; classifier branch broader than protocol | ACCEPTED as disclosure: every calendar day had a value (4,734 days), so no gaps; the broader branch was not reached. Ordering shares added (100%, 100%, 3.2%). Daily ratios + NumPy version go in the package for reproduction. | Disclosure + package |
| 5 | Major | H2 day 0; placebo list; H3 annual shares; H3 denominator; no-block fallback | ACCEPTED as disclosure: halving day counted in the after window; 110 placebo values are in results_f12.json (only omitted from the review bundle for size); annual H3 shares were not produced by the frozen code (deviation disclosed, not rerun); transaction share is of transactions with >= 1 counted output; every day had blocks. | Disclosure (methods) |
| 6 | Minor | "Five times more" ambiguous | PARTLY ACCEPTED: summary now "about five times as high" and "5.3 times as high"; headline kept (human editor decision, Dec 19 v5 review: do not reopen the headline). Ordering shares added. | Wording |
| 7 | Major | "Small number" of 10k+ transactions unsupported; six-block "most" wrong for E1/E2 | ACCEPTED. "Small number" removed everywhere (dek, summary, section, FAQ); counts at the 10k cutoff were not produced. Six-block wording now "since 2020 ... most; before 2020 a little under half". | Wording fixed |
| 8 | Major | Budish "two things" overclaims; safety either way; F17 citation missing | ACCEPTED. Series now "context, not a test"; "cannot say whether Bitcoin became safer or less safe"; FAQ "It can't tell either way"; F17 linked in limits (protocol section 7). | Wording fixed |
| 9 | Major | "All the bitcoin sent", "change", "single transfers" terminology; transaction-shape drift | ACCEPTED. Outputs defined; largest output = stand-in for change; outputs are not payments; consolidations, batches, exchanges count; wallet habits and transaction shapes can move the measure. "Single transfers" -> "transactions moving". | Wording fixed |
| 10 | Major | Validation claims too broad; H4 threshold; $6.2bn as general bias; missing price days | ACCEPTED. "Era figures held up on the rest of the data"; H4 described as a fixed line at 100 (about half of 2024-25), not a test of the level near 200; $6.2bn = one observed difference; check 5 = daily sample values on 5,457 days; days without a price left out. | Wording fixed |
| 11 | Major | Rebuild needs F121 data; download name; "today"/coverage | ACCEPTED. Standalone F12 rebuild at packaging (as done for F121: F12-only builder, outputs checked byte for byte); download renamed results_f12.json; every "today"/"since the 2024 halving" now "2024-25 (to December 17, 2025)". | Package + wording |
| 12 | Minor | H3 cutoff falls with reward; bootstrap coverage | ACCEPTED: H3 note added ("a fall in pay lowers the bar"); bootstrap limitation already on the page. | Wording |

Material? No finding changes a number, the class or the finding sentence. Findings 1, 2 and 5 are protocol-to-code deviations, disclosed per the human editor's rule (keep the original, document, never silently replace). Under research-stakes Rule 9, F12 passes route 1 (informative main test).

## Editorial review (outside-editorial-openai-2026-12-20.md)


Human editor, Dec 20, 2026 00:14Z, on preview v6: not approved yet; main finding and interpretation accepted, do not reopen
the main analysis. Close three items, complete the outside review and record its findings, then send the final preview.

## Hold items

**A. Zero-value output mismatch.** The frozen code keeps outputs with value > 0 that are not nulldata; the protocol's
wording ("spendable outputs ... OP_RETURN excluded") would also keep zero-value non-data outputs. Measured afterwards on
the 1-in-100 discovery sample, 2013-01-01 to 2025-12-17, without touching the frozen run: query
`explore/queries/qf12_04_zero_value_outputs.py`, results `explore/results/qf12_04_zero_value_outputs/` (RUN.json code
sha256 eb48d6e3…, finished 2026-12-20 01:17Z). The first attempt, qf12_03, stopped at the PC's output guard
(daily_effect.csv lacked its `# count-columns:` line): a failed attempt, nothing read twice, rerun under a new name.
Result: fewer than 10 sampled transactions count differently (cell suppressed), all in 2013; E1 sampled moved value
changes by 2 parts in 100 million (2,157,744.9840 vs 2,157,744.9306 BTC); 3 of E1's 1,285 days change, the largest by
0.002% (2.0e-5); no day in E2, E3 or E4 changes. 2,248 E1 sample transactions have a zero-value non-data output, but
almost all also have two or more positive outputs, so B is unchanged. Conclusion: no result depends on the choice.
Disclosed in layer 2 with these numbers ("disclosed, not rerun"). Classed as a D0 wording deviation: implementation
narrower than the protocol text, effect measured as nil.

**B. 2025 validation gap.** Facts: the held-out comparison (99 in 100, scaled by 100/99) covers all four eras including
E4 (2024-04-20 to 2025-12-17): E4 held-out median 200.0 vs full 200.3 (−0.14%); all eras within 0.3%. Only validation
check 3, the discovery-share-per-year check, was coded for full years 2010–2024; 2025 (351 days) fell outside it; its
share computed afterwards was 0.9989%, inside the 0.95%–1.05% band. Page v7: layer 1 no longer says "every era came out
within 0.3%"; layer 2 states which check covers 2025 and which does not.

**C. H3 yearly shares.** The protocol asked for H3 shares by year as well as by era; the frozen code produced era
shares only. Disclosed in layer 2 ("disclosed, not rerun"). H3 is descriptive and decides nothing.

## Editorial review e2 (reviews/results/study-F12-e2/review.md), 13 findings

Applied under VOICE.md, WRITING-STANDARD.md and EVIDENCE-WORDS.md; the guides and this review set headline, dek and
finding (human editor Dec 19 23:27Z).

1. Headline: now "Has Bitcoin's moved value outpaced what its miners earn?" (56 chars; a question the top answers at
   once; no "five times more"; nothing on activity, steady climb or security). Citation title follows.
2. Dek: 25 words, units named (bitcoin recorded as moving per bitcoin paid to miners, typical day, both periods);
   peak and "drove" removed from the dek.
3. Finding: 29 words; measured quantity is the subject; "5.3 times as high"; "recorded as moving"; "of four periods,
   2020–24 was highest".
4. Lede: starts from the two things the record lets anyone compare; block and fees explained once; halving cuts only
   the new-bitcoin part; three-way question (behind, in step, ahead). "People who run its network" removed.
5. In 30 seconds: four standalone bullets, units on 363/120/198, "driven" removed, halving bullet scoped to the three
   halvings and 110 comparison dates; security caveat merged into the ratio bullet.
6. Definitions: outputs explained as separate amounts; moving without changing owners said at once; banknote analogy
   kept for what change can be; one-output rule stated; typical day explained before the chart.
7. Results: the two questions named before the chart; halving section leads with the result; six-block cut-off
   explained (about an hour, that day's average pay per block, crossing need not mean bigger); "since 2024" bounded
   to 2024–25. Kept in layer 1: its concentration result (under 2 in 1,000 transactions carry most value since 2020)
   is a distinct finding.
8. Bootstrap, 0.3% audit, scaled-sample estimate and forward-check cut-off moved out of layer 1; takeaways kept; dollar
   figures introduced with why, and marked as not a split of the ratio or a price finding; "huge" removed.
9. Chart: standalone title, subtitle (halving explained), caption naming Bitcoin, measure, period and both series; alt
   text rewritten with values; the word transfers was replaced in the legend, table and note by a plain description of the largest transactions (10,000 bitcoin or more).
10. What it means: leads with the economic implication (the issuance schedule alone does not tell how pay and moved
    value changed relative to each other); one developed security explanation; the what-this-means-for-you section no longer
    repeats it (now says it describes the past and does not forecast fees or pay).
11. FAQ questions name the ratio and dates; last answer separates archived results from later updates; F17 link
    described as how many blocks pass before newly recorded coins move again.
12. Layer nav spaced and given a subject; Bitview linked at second mention; protocol linked at "The protocol's
    wording" and in the code entry; frozen code vs rebuild script distinguished (frozen code ships in the package's
    code folder); "second study" now "another analysis" (F121 is record only, not published); the exploration $6.2bn
    figure marked as from unpublished exploration records (no public link exists).
13. Reusable texts: search description (meta) "On a typical day, bitcoin recorded as moving per bitcoin paid to miners
    was 5.3 times as high in 2024–25 as in 2013–16, not a steady climb." Search title (for study.json, 60 max):
    "Bitcoin moved value vs miner pay: 5.3 times 2013–16 level" (57 chars). Short answer = the finding sentence. Chart alt
    text = the new SVG desc. Register/homepage summary = the dek. All checked against the finding's boundary
    (recorded movement, not payments; no people, holding, prices or forecasts). The bundle referred to EVIDENCE-WORDS.md
    without including it; the reviewer applied the evidence rules reproduced in the guides.

Declined: none.

Checks on v7: plain_top_gate PASSED (layer-1 reading level PASSED); evidence words 0 hits (noun list flags "payments"
only in "not a measure of payments" sentences); phone 390 and desktop 1280 widths have no overflow; charts rebuilt by
pkg/code/rebuild.py.

## Preview v8 (after the human editor's v7 review, Dec 20, 2026 01:44Z: "conditional approval", substance approved)

1. Uncertainty restored in layer 1: "Our 95% uncertainty range puts the comparison between 4.3 and 6.8 times. It
   reflects variation between days, not every limitation of the measure, such as how well the counting rule captures
   the value it stands for." (fact content; guide wording.)
2. Audit row "Outside AI review" corrected: it still read "results pending", but both reviews were complete (methods
   r1 Dec 19, 12 findings answered, no numbers changed; editorial e2 Dec 20, 13 findings applied). Both, unedited,
   with responses, are in the package's reviews/ folder.
3. Materials links: folder links (protocol, code) now point to the materials page anchors (#protocol, #code), as on
   published studies; every file link (data/results_f12.json, data/RUN.json, data/validation.json, code/rebuild.py,
   outputs/eras.csv) exists in gates/study-F12-F121/package-f12/pkg (make_pkg.py; privacy_check passed, 26 files;
   rebuild outputs identical to the shared builder). The zero-value check's two tables are in data/. Release metadata
   (study.json with search_title, CITATION.cff, index.html, SHA256SUMS, signature, booking) is written in the release
   pull request after approval and checked by release_check.

## Outside methods review of the reworded texts, Dec 28, 2026 (diff only; `outside-methods-openai-2026-12-28-finding-wording.md`)

The reviewer saw only the changed text fields, not the full package. It confirmed 200.3 ÷ 37.7 = 5.31, so "about five times" is accurate, and found no claim about people, payments, activity or security.

1. Major, `feed_summary` (comparison basis and baseline unnamed). PARTLY ACCEPTED. The feed summary now reads "Compared with what miners (the record-keepers) were paid, about five times as much bitcoin was recorded as moving in 2024–25 as early on." Naming 2013–16 as the baseline was tried and read worse for a newcomer (3 of 6, against 4 of 6 without it), and the typical-day (median) basis and the 2013–16 baseline are stated in the short answer and the at-a-glance box. The cap on read rounds was reached, so the best reading text stays.
2. Minor, `feed_data_summary`. PARTLY ACCEPTED, same reason: three rewordings read 3 of 6; the version at 4 of 6 stays.
3. Minor, `finding_sentence`. DECLINED. The sentence reads 5 of 6 for newcomers; the median basis and the 2013–16 baseline are stated in the short answer and at-a-glance box.
4. Minor, `discovery.sentence`. DECLINED for the same reason (the sentence is the page's finding sentence word for word, as the package check requires).
5. Major, unchanged title, reader question and study question (framing could suggest moved value itself pulled ahead; era medians do not show a step at a halving). DECLINED for the title and questions, which were not part of this change and passed the Dec 19 and Dec 20 reviews. The page already says the ratio can rise when miners are paid less ("why it matters", "What it doesn't show") and reports the halving test (only 2020 is above the 90th percentile of 110 placebo dates).
6. Major, unchanged study question and short answer ("change set aside" as heuristic; exclusion as sensitivity check). The Dec 19 review (finding 9) already led to defining the largest output as a stand-in for change, not payments; the 2020–24 exclusion is reported as a check with its 10,000 bitcoin cutoff. The wording of the study question is left as reviewed.

## Price-day correction before publication, December 30, 2026 (our own check, not a review finding)

The frozen `code/study_f12.py` read the price list two days early, so the yearly dollar levels used the closing price of two days earlier instead of the day's own. We worked the levels out again from the run's daily totals with `code/dollar_levels.py`, which first reproduces the run's own figures for every year from 2013 to 2025. On the page, 16 of the 26 figures in the yearly table change; for 2025 the value moved on a typical day goes from $9.7 billion to $9.9 billion, and miners' pay stays at about $47 million. The dollar sentence, the methods note, the data and protocol notes, one limit and one reserve post carry the corrected figures. No ratio, test or chart uses a price, and none of the study's findings in bitcoin changed. One dollar result did: the reserve post on dollar amounts, a secondary finding, now says $9.9 billion. `results_f12.json` and the frozen code stay as they ran. The run's daily totals are not published, so readers cannot rebuild the corrected figures from this package alone.

## Outside methods review of the price-day correction, Dec 30, 2026 (changes only; `outside-methods-openai-2026-12-30-price-day.md`)

The reviewer saw the changed texts, the script, the table and the frozen dollar function, not the full package. It found no mismatch between the table and the texts, and no error in the day index, the units or the medians. Five findings: four accepted, one accepted in part. No figure changed.

1. Minor, protocol note and dollar methods note (what was corrected). ACCEPTED. Both now say that the published table was corrected and the frozen run was not. The protocol note now also says that the 2010 to 2012 dollar figures in `results_f12.json` remain uncorrected, as the data guide does.
2. Major, `code/dollar_levels.py` (year and input checks). ACCEPTED. The script now covers January 1, 2013 to December 17, 2025 only; stops on a missing day, a repeated day or a blank value; needs exactly the years 2013 to 2025 from both price readings; checks both of the run's medians for every year before it works out the corrected ones; and prints how many days each reading leaves out. Rerun on the same daily totals: 4,734 days, none left out in either reading, all 26 run figures reproduced, and the corrected table identical byte for byte. Five damaged inputs (a year missing, a day repeated, a blank value, a price list cut short, a price list shifted by one day) each stopped it with nothing written.
3. Minor, the $6.2 billion exploration figure (comparability). ACCEPTED, by checking. We valued the 1-in-100 sample, times 100, on the same 351 days of 2025 and at the same prices as the $9.9 billion: $6.19 billion. With prices two days early it is $6.16 billion. The figures are comparable, and neither days nor prices explain the gap. The methods note now says so, and still says the part played by very large transactions was not analyzed separately.
4. Minor, the claim that no finding uses a price. ACCEPTED. The sentence above now separates the findings in bitcoin from the dollar result, which did change. Dependency check: we ran the frozen functions on the daily totals without any price file. The main test, its held-out check, the halving comparison, the shares of value above both size cut-offs and all the sensitivity results equal `results_f12.json` exactly. The shares of transactions above the cut-offs could not be rerun, because small daily counts are blank in the copy we used; the frozen function that makes them reads no price. The chart script, run on a results file without its dollar levels, gives the same two charts and the same table byte for byte.
5. Minor, data and code notes. ACCEPTED IN PART. The page now attaches the two-day warning to `results_f12.json` itself. The page and the data guide say that readers can reproduce the table from the corrected file but cannot recompute the medians from this package. The data guide names the exact price file, says that days without a block are also left out (there were none), and calls the two columns separate medians. Not changed: the column names, which end in `median_day`, so that the file stays the one reviewed; the data guide explains them.

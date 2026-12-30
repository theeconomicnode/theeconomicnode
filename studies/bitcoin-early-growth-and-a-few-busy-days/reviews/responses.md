# Responses to outside reviews

All reviews here are AI reviews, never peer review.

## Design review, December 30, 2026 (before the method was fixed)

| # | Finding | Response |
|---|---|---|
| 1 major | The data show recorded activity, not lasting use; header times are not transaction times | Accepted. The question and the wording were narrowed; blocks dated late are counted and reported (none). |
| 2 major | The bars are naming rules, not meaningful-effect thresholds | Accepted. Said so in the protocol and on the page, with every numerator and denominator. |
| 3 major | The rates from invented data hold only for that data | Accepted. Generator, seeds and uncertainty published; correlated noise and rises near the bar added; no claim of power. |
| 4 major | Retrospective; bars chosen after results were seen | Accepted. The order of events is stated next to the finding. |
| 5 minor | Checks were made on an earlier draft | Accepted. A second program was written from the later draft: 42 of 42 items match. |
| 6 major | The two-sided rule does not show a new level | Accepted. That reading was withdrawn; the page says what each row changes. |
| 7 major | A table of selected months is not a with-and-without comparison | Accepted in part. The table lists all twelve months, marks the figures that do not exist, and is described as whole months only. It stays under a written exception for that table. |
| 8 major | Labels said more than the numbers | Accepted. Labels reworded; no claim about "most of the rise", causes or priority. |

## Methods and results review, December 30, 2026 (verdict: supported in a narrower form; no critical finding)

The review read the draft with numbers from the trial run.

| # | Finding | Response |
|---|---|---|
| 1 major | Heading spoke of tests set in advance; outcome column, one ratio and late transactions missing | Accepted. Heading changed; outcome column, the 97.5 ratio, undefined days and late transactions added. The no-rule row keeps no outcome. |
| 2 major | Locked run described as done while the checklist said pending | Accepted. The page states the run as done only from the run record. |
| 3 major | Block counts on burst days and the split of the 2010 total missing | Accepted. Added. The Table 4 gaps are described as unavailable from the totals we kept. |
| 4 major | Exploratory status of the coinbase row missing from the limits; invented-data runs not explained | Accepted. Both stated; the invented-data results and program are published. |
| 5 minor | Median of 12.5 given as about 12; full year and later stretch | Accepted. Exact median given; the 26 days of 2010 and the 25 days of the later stretch are kept apart. |
| 6 major | 50.2% is still more than half; equal daily block counts not supported | Accepted. Both sentences corrected, with the average number of blocks a day on each kind of day. |
| 7 major | Opening and advice blurred a share of transactions with an explanation of growth; July's days are not few | Accepted. The advice, the opening, the July and November texts and the answer about 2010 were reworded. The title stays a question, and the finding answers it with the two measured quantities. |
| 8 major | "Transactions that moved bitcoin" is less exact than the filter; new scripts are not new recipients; the protocol bans some words | Accepted in part. The phrase is defined where it first appears and in Definitions, and newcomers understood it. Script note added. The banned words appear only to say what a transaction is not; `protocol/README.md` records that reading. |
| 9 major | Changes in how transactions were built or blocks were dated could move the counts | Accepted. Named as untested in the article, the limits and the alternatives. |
| 10 major | The program does not check for missing heights or compare its two sources | Accepted as a check, not a code change: the program was already fixed. Checked separately: every height once and in order, and both sources agree for every month. |
| 11 major | Some undefined cases are reported less fully than the protocol asks | Accepted and stated under Sensitivity checks. None occurs in this data. The fixed program stays as it was. |
| 12 major | The rebuild script does not rebuild every table; rerun command incomplete | Accepted. The claim is limited to the charts and the tables behind them; full command given. |
| 13 major | "Usual day", hours, late dates and height range not exact | Accepted. All defined. |
| 14 major | High share on flagged days is partly built in; small starting level; the rows vary few choices | Accepted. Added to the limits and beside the table. |
| 15 major | Reused texts too broad or vague about the earlier period | Accepted for the finding, the short answer's period, the search text, the later-years question and the guess about self-transfers. The territory label is a fixed site category and stays. The short answer keeps "than before", as the finding carries the period. |
| 16 minor | Alt texts and the surprise line should match their charts | Accepted. Dates and the unit of July's majority stated; the surprise line now says only what its chart shows. |

## Second round on the changes, December 30, 2026 (verdict: only in a narrower form; no critical finding)

This round read only the changed texts and the numbers of the trial run. The locked run came after it and wrote the same files, byte for byte.

| # | Finding | Response |
|---|---|---|
| 1 major | Page said the locked run had happened and was still to come | Resolved. The run is now done and recorded, and the page takes its status from that record. |
| 2 major | Outcome criteria not shown per row; four rules and one date change mixed; undefined cases not explained | Accepted. The outcome column gives both statements, the bars are stated beside the table, the date row is named as such, and the page says why the undefined cases do not arise. The eight days are the eight largest, found by the program over all 224 days, so eight is the minimum. The answer on other definitions now gives 19 to 33 days and the shares. |
| 3 minor | Keep yearly and later-stretch figures apart; nine runs cover both | Accepted. The runs are split into one in April and eight from May 22 on. |
| 4 major | "The count still climbs" can suggest steady growth | Accepted in part. The daily average on other days did rise from January to December 2010, with one fall, in November. The article says the climb was not smooth and shows every month. The finding names both periods. The wording stays. |
| 5 minor | Name October as the comparison and keep totals and averages apart | Already so in the surprise text, the chart note and finding F3. The section heading stands directly above that text. |
| 6 minor | Chart titles do not name the filter; alt text drops quantities | Partly declined. The filter is stated in the note printed on every chart file and under every chart on the page. The quantities are drawn on the chart and given in the table under it. |
| 7 minor | Coinbase row needs its dates; "any ratio" is too strong | Accepted. Both corrected. |
| 8 major | The 12.5 is a median; first-day rule and script lookback missing | Accepted. All three stated. |
| 9 major | The last block dated 2010 needs a check; node wording; steps of the rebuild | Accepted. Checked: no block from 100,410 to 102,000 is dated 2010, and the block-time rule excludes later ones. Node wording narrowed. The page separates redrawing the charts from redoing the count and lists the inputs. |
| 10 minor | Table 4 gaps come from the totals kept | Already stated that way. |
| 11 minor | Say what the 42 items are; "false burst day" | Accepted. Items described; wording changed. The review row says the reviews read the trial numbers. |
| 12 minor | Later-years question: name the period | Declined. It says 2010 and the same rule; a study of later years would fix its own periods. |

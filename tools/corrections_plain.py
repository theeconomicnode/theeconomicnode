#!/usr/bin/env python3
"""corrections_plain.py: the plain wording of the Corrections page (founder, Dec 21, 2026).

The changelog in each study package is the signed record and keeps its full working text. The public Corrections page
shows a plain version of every entry: what changed in everyday words, a categorical "Why" (editorial clarity, error,
new information), and nothing about how we work (no reviews, audits, simulated readers or file names).

  plain_entry(slug, k, entry) -> (text, affects, matched)   the page text for changelog entry k of a study
  plain_why(why) -> str or ''                      the categorical reason
  leaks(text) -> [terms]                           operations wording that must not appear on the page

Entries are matched by rule on their opening words; a few corrections that need their own wording are listed by study
and position in HAND. An entry no rule matches is shown as written and build.py warns, so a new changelog entry should be
written plainly at the source (one or two plain sentences, no operations detail, no file names).
"""
import re

NOCHG = 'No number or finding changed.'

# Corrections where the one-sentence finding itself was wrong or said more than the study measured (founder, Dec 29, 2026:
# surfaced on /corrections/). (slug, changelog index). The changelog entries themselves are not edited.
FINDING_CORRECTED = {
 ('would-new-bitcoin-signatures-cost-more-than-small-coins-hold', 1),
 ('which-currencies-do-bitcoin-amounts-round-to', 9),
 ('small-bitcoin-coins-are-spent-more-often', 20),
 ('does-anyone-price-in-bitcoin', 21),
}

HAND = {
 ('would-new-bitcoin-signatures-cost-more-than-small-coins-hold', 1): (
  'The finding sentence said nearly half of Bitcoin\'s coins would cost more than they hold, without saying that this depends on the fee price. '
  'It holds at the main fee price tested, 5 sats per unit of size. At 1 sat, the lowest tested, only about 1 in 100 coins would, with or without '
  'the lightest new signature. The sentence, the chart title and the summaries now say that the result is for one fixed fee price. A chart note, a count of which '
  'expectations held, a start date and one small figure were also corrected.',
  'Wording, labels and one added comparison row. No test result changed.'),
 ('bitcoin-do-small-coins-pay-more-than-their-share-of-fees', 1): (
  'We record our test plans on Bitcoin so anyone can check their dates. The page said both later additions to this plan, which fixed the analysis '
  'code, were on record before the run. We sent them before the run started on December 20, 2026, but the Bitcoin block that confirms them came '
  '27 minutes after it started. That was before any result was scored, on December 21. The page also gave the wrong day for the main plan: it was '
  'fixed on December 17 and recorded on Bitcoin on December 18, before the run.',
  'The description of when three records were made. No result, test, finding or conclusion changed.'),
 ('small-bitcoin-coins-are-spent-more-often', 0): (
  'First published after a rebuild. An earlier draft was never published: when we rebuilt it on corrected data, '
  'two of its main results moved from supported to unresolved.', 'Changed two main results before first publication; see the study.'),
 ('small-bitcoin-coins-are-spent-more-often', 4): (
  'We found that our counting program never removed coins spent in 2009, so every published count of existing coins '
  'from 2010 on included 352,633 BTC that had already been spent. We kept the original output, published a corrected set beside it, '
  'and fixed the 2026 figures and charts, which counted spending a few days past the end of the exposure data. The page now says the third '
  'test passed narrowly and would not pass under a stricter setting.',
  'No result changed category. Figures moved by 0.02 or less.'),
 ('small-bitcoin-coins-are-spent-more-often', 19): (
  'Added one sentence to the limits: the small-coin count result passed its test narrowly, and its lower bound also moves with the random draws, '
  'between about 0.045 and 0.052 in a second run of the same rule.',
  'Wording only. No number, test result or finding changed.'),
 ('small-bitcoin-coins-are-spent-more-often', 'last'): (
  'The article was rewritten in shorter sentences with a new opening. It now says "the bitcoin that already existed" wherever the result covers '
  'only coins that existed at the start of each three-month period, and the one-sentence finding names the periods. Chart colors were made consistent.',
  'Wording and chart presentation. No number or finding changed.'),
 ('big-bitcoin-coins-move-faster-but-the-gap-has-narrowed', 7): (
  'The text description of the largest-coins chart (used by screen readers and the chart page) no longer gives a 2026 share (22%) and age (11 days) '
  'for coins of 10,000 BTC or more. The drawn chart had already dropped them, but its description had not.',
  'Chart description only; the chart, finding and every other number are unchanged.'),
 ('big-bitcoin-coins-move-faster-but-the-gap-has-narrowed', 13): (
  'Corrected a claim about the 2020–22 gap between the biggest and smallest coins. The article said the gap "fell to 38". That holds only for a line '
  'fitted through all eight coin sizes. Comparing the biggest size with the smallest directly, the gap was at its widest in those years (about 115 times, '
  'against 66 in 2014–19 and 9 in 2023–25). The article now says 2020–22 depends on how you count, and the methods section shows both measures side by side. '
  'A statement about the order in which one test was run was also corrected. The article was rewritten in shorter sentences, and chart titles, colors and notes were revised.',
  'Wording, charts and added method detail. No number, finding or conclusion changed.'),
 ('big-bitcoin-coins-move-faster-but-the-gap-has-narrowed', 17): (
  'Several lines said more than the figures show. A chart title said big coins were spent "as often as lately" in 2026. The study only tested that the rate was at most half its '
  '2020–22 level, and the title now compares 2026 with 2020–22. The figures 54 times and 6.5 times are estimates across all eight coin sizes, and the summary now calls them estimates. A chart title gave a fall '
  'from 44 to 17 times a year and left out the rise to 74 in between. The summary and captions now say "the smallest tested", because coins under 1,000 sats were left out. One next question '
  'dated the growth of middle-sized coins to after 2020, when most of it came earlier.',
  'Wording, chart titles and captions. No number, test, finding or conclusion changed.'),
 ('bitcoins-six-confirmation-bunching-shrank-to-a-seventh', 1): (
  'Headline changed from "On Bitcoin, coins an hour old were spent unusually often, then far less so" to "After an hour, was bitcoin spent more often than usual?". '
  'The one-sentence finding was reworded in plainer terms. The article was rewritten in shorter sentences and a new order, and a new main chart shows the yearly values as plain bars. '
  'The page address is unchanged.', 'Wording, order and chart presentation. No number, finding, period or limit changed.'),
 ('bitcoins-six-confirmation-bunching-shrank-to-a-seventh', 2): (
  'Labels that did not match what the study measures were corrected. A label inside the month-by-month chart called November 2018 the "biggest single step down". It is where splitting the months into two levels fits best; '
  'three other months fell more. The main chart and the short summary gave about 26 and 4 more coins "for every 100 expected"; those figures are percentage points, measured against other nearby ages, and now say so. '
  'The month-by-month chart\'s title said the pattern "faded", though our test that it had faded in every year from 2022 to 2025 failed; it now says the pattern shrank. One methods note about the code was wrong and was corrected, '
  'a sentence that read as if the six-confirmation habit caused the pattern now says the record cannot show that, and the question shown with the study now asks what was measured. Two sentences gave the bump in 2019 to 2021 as about 10 points and now say about 11, as the yearly values show.',
  'Wording, labels, chart text and one rounded figure in the text. No measured value, test result, finding or conclusion changed.'),
 ('does-anyone-price-in-bitcoin', 'last'): (
  'One sentence was removed from the article: the general remark that the study "says nothing about bitcoin as an investment". The four chart titles now match the titles on the chart images. '
  'Method detail was added on how each measure is worked out and how two pairs of figures that round alike fit together, and a citation that gave the wrong date for an earlier revision '
  '(December 10; it dates from December 16) was fixed. Finding 6 now says "the lasting dollar lead starts in 2025" in place of "dollars first lead in 2025": on all days dollars were also narrowly ahead in 2021–22.',
  'Chart titles and added method detail. No number, finding or conclusion changed.'),
 ('no-sign-of-miners-gaming-bitcoins-difficulty-clock', 'last'): (
  'The article was rewritten in shorter sentences, with the answer in the first paragraph and a new one-sentence finding that says the test covered half of the two-week periods. '
  'A new point says that in 2018–2021 the last day before the reset was 5.1% slower in the tested half and 0.8% in the other half; that era was not tested on its own. '
  'Chart titles now say only what each picture shows.', 'Wording, chart presentation and added method detail. No number, finding or conclusion changed.'),
 ('when-bitcoin-blocks-come-slower-fees-rise', 11): (
  'The article now says what "10% slower" means (10% fewer blocks a day), says the test was fixed shortly before it was run, after the same years had been explored, '
  'and offers one possible, untested reason for the result at the cheap end. The article was also rewritten in shorter sentences, the three-bar chart became the main chart, and chart axes are in words.',
  'Wording, chart presentation and added method detail. No number, finding or conclusion changed.'),
 ('which-currencies-do-bitcoin-amounts-round-to', 6): (
  'A note under the main chart said the yuan\'s 0.15% "can\'t be told apart from chance". Its range of plausible values lies above zero, but we do not read it as a pattern '
  'because 3 of its 16 made-up exchange rates gave as much. The note now says so. A statement that the program that read the blockchain was not published was also corrected: it has been public since December 20, 2026. '
  'The article was rewritten in shorter sentences with a new opening and a new one-sentence finding that names the period and the size limit, and the dollar is drawn in blue in every chart.',
  'Wording, chart presentation and added method detail. No number, finding or conclusion changed.'),

 ('bitcoin-fees-weigh-most-on-small-transactions', 1): (
  'One statement was added to the research outcome and to the limits. The 2020-07 label of "shortfall" depends on a statistics setting the plan left open. '
  'With the setting we used, the label is shortfall. With the more common setting, the same data give "material shortfall". The label for 2023-24 is the same under both.',
  'One added statement. No number, label or finding changed.'),
 ('bitcoin-fees-weigh-most-on-small-transactions', 2): (
  'One sentence in the strongest counterargument said bitcoin\'s price "about tripled after each surge". It now says that a year after each surge the price was about triple its level just before the surge (2.7 and 3.2 times). '
  'The old wording did not say what the price was compared with.',
  'One sentence. No number, label or finding changed.'),
 ('bitcoin-fees-weigh-most-on-small-transactions', 3): (
  'The page said Kraken, an exchange, offers the same daily prices through its free data service. When we tried it, the service returned only about two years, so it cannot replace the price file we used. The page now says so. '
  'The page also gave an out-of-date version number for itself, and a note said a rerun script needs only Python. It also needs numpy, a free add-on.',
  'Three notes. No number, label or finding changed.'),
 ('bitcoin-do-bigger-coins-more-often-show-multisig-locks', 2): (
  'One check groups coins by what they were worth in dollars. The page said it used the closing price on the day each coin was spent. Our code used the closing price from two days before. The page now says so. '
  'We kept the published figures and did not count again. We estimate that the right price would change the shares shown by less than 0.3 percentage points (28.9% would become about 28.8%, for example). There is one exception: for coins worth $1 million or more in 2017–19, 23.8% would become about 23.3%. For that same group in 2013–16 we have no reliable estimate. '
  'One result of this check, for higher dollar groups in 2017–19, is now marked unresolved, because a new count could change it.',
  'The check by dollar value: its chart, its table and its test results. The main finding and the tests by bitcoin size use no price and are not affected.'),
 ('does-anyone-price-in-bitcoin', 18): (
  'The answer to "Will these numbers change?" said a weekly check compares them with newer blocks. No such check runs on this study yet. '
  'The answer now says we plan to compare them with newer blocks, and that any change would be published as a new, dated version with the original kept.',
  'One sentence in one answer. No number, finding or conclusion changed.'),
 ('does-anyone-price-in-bitcoin', 19): (
  'Wording and chart titles. The one-sentence finding now gives the years and the $100 limit. The short summary at the top was shortened with its figures kept. '
  'Bitcoin amounts are written as 0.0001 and 0.00001 bitcoin instead of "sats". Four chart titles now state a figure.',
  'Wording and chart titles only. No number, finding or limit changed.'),
 ('does-anyone-price-in-bitcoin', 20): (
  'Wording, labels and three rounded figures. The one-sentence finding no longer says why bitcoin rounding fell, and names the year and the two bitcoin steps. '
  'The short summary says which averages are meant. The page says plainly that rounding cannot show what anything is priced in, and that the long-run change in the gap is arithmetic, not a cause. '
  'Years where the two sides tied are called inconclusive, possible explanations such as inscriptions and wallet defaults are marked as guesses, and three more limits were added. '
  'Chart titles, notes and descriptions name their scope, and both 2026 bars are labeled "to December 8". Three displayed numbers were corrected from full precision (the 2019 gap, the 2020 dollar share and the 2025 calm-day share).',
  'No test result, finding or main number changed.'),
 ('big-bitcoin-coins-move-faster-but-the-gap-has-narrowed', 15): (
  'Two rounded cells in the table by period were wrong: the 2020–22 turnover of the smallest coins is 0.6, not 0.7, and the 2023–25 mean age of coins of 1–10 BTC at spending is 27 days, not 28. Both had been rounded twice. '
  'The main chart now says its two bars are estimates drawn from all eight sizes and why 2020–22 is left out. The 2026 chart names the December 8 cutoff. '
  'The page no longer says that how transactions are built explains part of the gap, because only age at spending was tested.',
  'Wording and two rounded table cells. No finding, chart value or conclusion changed.'),
 ('big-bitcoin-coins-move-faster-but-the-gap-has-narrowed', 16): (
  'The title now says what was measured and when: "In 2014–25, big coins were spent more, but less so lately". It had been in the present tense and did not say what big coins were compared with.',
  'Title wording only. No number, finding or conclusion changed.'),
 ('when-bitcoin-blocks-come-slower-fees-rise', 12): (
  'Wording made more careful. The scatter chart is labeled as raw counts added after the test was run, with ties shown. Claims of stability, strong response and bidding were narrowed. '
  'The 2027 check and the 2025–26 fee floor are described as planned or near zero and uncertain.',
  'Wording only. No number, finding or chart value changed.'),
 ('when-bitcoin-blocks-come-slower-fees-rise', 13): (
  'Some sentences said the lowest fees "rose the most". The study compares percentage changes, and those sentences now say so: a large percentage of a low fee can still be a small amount. '
  'Two charts now say in their titles and subtitles what they show and for which years, and the chart notes no longer say we are "95% sure" of a range. '
  'The limit about mining groups no longer mentions a 2023–24 fee floor that the study does not show. '
  'The note on 2025–26 now says the link between fees and the pace of blocks was near zero and uncertain, and that most pairs from 2026 drop out because the cheap-end fee reads zero there.',
  'Wording, labels and chart text only. No number, test result or conclusion changed.'),
 ('no-sign-of-miners-gaming-bitcoins-difficulty-clock', 11): (
  'The article was shortened and put in a fixed reading order, with the short summary shorter and its figures and limits kept. Chart titles now state the number, and the reader question is in plainer words.',
  'Wording and chart titles only. No number, finding or conclusion changed.'),
 ('no-sign-of-miners-gaming-bitcoins-difficulty-clock', 12): (
  'Wording and scope made more exact. The finding, short answer, reader question and chart text now say they are about the network-wide average in the tested half, '
  'that the 1.6% figure is after subtracting a mid-period comparison, and that the study cannot say what any miner or group did or intended. '
  'The page now says the first run computed its results before failing to save them, that the recorded order does not prove nobody looked at the data, and that the era, day-by-day and last-12-block comparisons only describe. '
  'Corrected: the range for other eras, the check anyone can make with a block explorer, and the scope of the tested periods.',
  'Wording, labels and scope statements only. No number, test, finding or conclusion changed.'),
 ('which-currencies-do-bitcoin-amounts-round-to', 7): (
  'The short summary was shortened with every number and limit kept. The opening of "What this means for you" and the short answer now lead with the finding. '
  'Chart titles and captions are shorter plain sentences with a number. The year-by-year chart moved to "Methods and full results".',
  'Wording and chart text only. No number, finding, limit or chart data changed.'),
 ('which-currencies-do-bitcoin-amounts-round-to', 8): (
  'The opening and "What this means for you" now say a Bitcoin amount is recorded in bitcoin, and that round dollar amounts are a clue, not an identification. '
  'The 97% is described as a share of the estimated extra count and the 0.04 as a rate. Chart notes no longer say "showed none" or "zero means no pattern". '
  'The study card lists the four currencies with invented rates, and two findings are marked as descriptive only.',
  'Wording and labels only. No number, finding or chart data changed.'),
 ('which-currencies-do-bitcoin-amounts-round-to', 9): (
  'Several sentences described how common round figures are. The study measures something narrower: the extra at round figures over the amounts beside them. The one-sentence finding said round euro, yen, pound and yuan figures '
  '"are far less common"; it now says they drew far less extra. A summary line said round dollar figures "turned up about 13 times as much as" round euro figures; 13 compares the two extras. '
  'The short answer tied the 2.7 figure to the wrong comparison. The main chart\'s caption said the yen and pound had "no extra round amounts at all"; it now says none was found and a small one could be missed. '
  'Chart titles, notes and descriptions were corrected to match.',
  'Wording and chart text only. No number, test result or conclusion changed.'),
}

# (pattern on the entry text, plain text, plain "affects" or None to keep the entry's own when it is plain)
RULES = [
 (r'^First (?:published|release)', 'First published.', 'Nothing earlier: first version.'),
 (r'^Shorter "In 30 seconds"', 'The short summary at the top of the page was shortened to four points. The details stay in the article.', None),
 (r'^Citations? corrected', 'Corrected the author and title of cited works. Links and use are unchanged.', 'Reference list wording only. ' + NOCHG),
 (r'^Citation corrected', 'Corrected the author of a cited paper. The paper, its link and how we used it are unchanged.', 'Reference list wording only. ' + NOCHG),
 (r'^"Consolidation" is now explained', 'One term is now explained where it first appears in the article.', 'Article wording only. ' + NOCHG),
 (r'^Long sentences in the article', 'Long sentences in the article were split into shorter ones.', 'Article wording only. ' + NOCHG),
 (r'^The article was rewritten in plainer language', 'The article was rewritten in plainer language, with a new opening, the limits as a short list and the strongest counterargument as plain prose.', 'Article wording only. ' + NOCHG),
 (r'^Every chart now says inside the image', 'Chart titles, subtitles and notes were reworded so each chart makes sense on its own, including when shared alone.', 'Chart text only. ' + NOCHG),
 (r'^Chart subtitles', 'Chart subtitles and captions were made clearer about what is measured and over which years.', 'Chart text and captions only. ' + NOCHG),
 (r'^The day-by-day chart is now the key chart', 'The day-by-day chart is now the key chart, and the chart that tests both results against the smallest effects that would matter stays on this page only. Two chart subtitles say plainly what is measured.', 'Chart text and captions only. ' + NOCHG),
 (r'^Two fee charts now run', 'Two fee charts now match the article: the scatter puts slower blocks on the right, and the three-bar chart shows how much higher fees were when blocks came 10% slower (+79%, +36%, +16%) instead of the slope for 1% more blocks. The estimates are the same, written another way.', 'Chart direction and labels only. ' + NOCHG),
 (r'^The placebo chart', 'Axis numbers on one chart were redrawn in the site typeface, and a note was dropped from the key chart\'s caption.', 'Chart drawing and caption only. ' + NOCHG),
 (r'^Added: a paragraph in "What this means', 'Added a short passage on the wider economic question the study bears on, and how Bitcoin differs.', 'Wording only. ' + NOCHG),
 (r'^Added: one sentence in the opening', 'Added a sentence to the opening paragraph, and one on how Bitcoin differs from national currencies, naming the wider economic question the study bears on.', 'Wording only. ' + NOCHG),
 (r'^Changed: the paragraph in "What this means', 'Reworded the paragraph on the wider economic question so it no longer opens by addressing readers who do not use Bitcoin.', 'Wording only. ' + NOCHG),
 (r'^Added: a shorter opening paragraph', 'The article was shortened and reordered so the main points come first. Method detail, extra charts and the full list of limits moved to "Methods and full results", and each chart now has a table of its numbers.', 'Presentation and wording only. ' + NOCHG),
 (r'^The one-sentence finding now names', 'The one-sentence finding now names what miners were tested on (making the next period\'s mining easier), so it reads correctly on its own.', 'Wording only. ' + NOCHG),
 (r'^"The finding in one sentence" shortened', 'The one-sentence finding was shortened to 30 words or fewer. The qualifications it carried stay in the short summary and the article.', 'Wording only. ' + NOCHG),
 (r'^Section names replace', 'Section names were made plainer, and the page now shows the date it was last revised.', 'Wording only. ' + NOCHG),
 (r'^Plain-language wording at the top', 'Plainer wording at the top of the page: "small outputs" and "large outputs" now read "small amounts sent" and "large amounts sent", a unit is explained where it first appears, and "sensitivity check" now reads "check".', 'Wording only. ' + NOCHG),
 (r'^Two terms in the article made plain', 'Two terms in the article were made plain, and two other terms are explained where they first appear.', 'Article wording only. ' + NOCHG),
 (r'^The search title, the reader question', 'The search title, the reader question, two chart captions and "What this means for you" now describe amounts recorded on Bitcoin\'s network and rounding, not payments, people sending or pricing.', 'Wording only. ' + NOCHG),
 (r'^The effect-size note said', 'Corrected a note about when a follow-up statement would be added: it will come in a later version.', 'Wording only.'),
 (r'^Wording only: the outcome is now', 'Wording was brought in line with the evidence: the page now describes more exactly what was fixed in advance and what was not, and the results list uses plainer words.', 'No number, test or conclusion changed.'),
 (r'^Page presentation changed on the day', 'Layout, links and charts changed on the day of publication: the finding now leads, every named source is linked, and charts were redrawn for phones.', 'Layout, links and charts only. ' + NOCHG),
 (r'^Added two charts to the article', 'Added two charts to the article, both drawn from results already published, and moved the note on what this study adds to earlier work to the methods section.', 'Presentation only. ' + NOCHG),
 (r'^Literature: ', 'Added to the literature section: works we read in full, each compared on data, period and findings, and the relevant work we could not read in full. Wording about what is new now speaks only of the work we read.', 'No number, test or finding changed.'),
 (r'^Version \d\.\d+\. A "What survives', 'Added a table setting each finding against the other explanations already tested, including those that weaken a result and those never tested. No new analysis was run.', 'No number, test, finding or conclusion changed.'),
 (r'^The top of the article was rewritten', 'The top of the article was rewritten in plainer language: a new opening with a concrete example, "amounts recorded on Bitcoin\'s network" in place of "payments" in the finding, and the short summary reordered to lead with the main change.', 'Article wording only. ' + NOCHG),
 (r'^"In 30 seconds" shortened', 'The short summary at the top of the page was shortened to four points. The details stay in the article.', 'No figure or finding changed.'),
 (r'^Headline shortened', None, None),
 (r'^Headline changed', None, None),
 (r'^"A sensitivity check"', None, None),
 (r'^"What this means for you" now describes', None, None),
 (r'^The headline now says', None, None),
 (r'^"When a large payment', None, None),
 (r'^The reader question now asks', None, None),
 (r'^The article was rewritten in shorter sentences', 'LAST', None),
 (r'^The article text is unchanged except', 'LAST', None),
 (r'^Added: methods headings', 'The article was shortened and reordered so the main points come first. Method detail, extra charts and the full list of limits moved to "Methods and full results", and each chart now has a table of its numbers.', 'Presentation and wording only. ' + NOCHG),
]

# Operations wording the page never carries.
LEAKS = re.compile(r'\b(?:audits?|reviews?|reviewers?|red[- ]team|simulated|reader sim\w*|outside review|AI review|peer review|'
                   r'timestamps?|timestamped|SHA-?256|protocol|frozen|preregist\w*|pre-registered|OpenTimestamps|\.json|\.toml|\.svg|\.py|\.csv|file path)\b', re.I)

_WHY = [
 (r'^first (?:publication|release)', ''),
 (r'^(?:pre-publication correction|error corrected|accuracy and disclosure)', 'error'),
 (r'^accuracy and editorial clarity', 'error and editorial clarity'),
 (r'^new information', 'new information'),
 (r'^(?:editorial clarity|wording brought|plainer wording)', 'editorial clarity'),
 (r'^wording and (?:scope|rounding) brought', 'editorial clarity'),
]


def plain_why(why):
    w = (why or '').strip().lower()
    for pat, cat in _WHY:
        if re.match(pat, w): return cat
    return None if w else ''   # None = a reason no rule recognises: build.py warns, never guess a category


def leaks(text):
    return sorted({m.group(0).lower() for m in LEAKS.finditer(text or '')})


# Shorter page wording (founder, Dec 29, 2026: minimum info, true but shorter); the signed changelog keeps the full text.
SHORT = {
 ('would-new-bitcoin-signatures-cost-more-than-small-coins-hold', 1): "The finding sentence said nearly half of Bitcoin's coins would cost more than they hold, without saying this depends on the fee price. It holds at the main fee price tested; at the lowest, very few coins would. The sentence, chart title and summaries now say the result is for one fee price. A chart note and a few small details were also corrected.",
 ('bitcoin-do-small-coins-pay-more-than-their-share-of-fees', 1): "The page said two later additions to our test plan were on record on Bitcoin before the run started. We sent them before it started, but the block that confirms them came minutes after it started, still before any result was scored. The page also gave the wrong day for the main plan's record.",
 ('bitcoin-do-bigger-coins-more-often-show-multisig-locks', 1): "Wording said mid-sized coins showed locks naming several keys over four times as often as tiny coins, without saying this holds for coins spent alone; counting every spend, the gap is smaller. Titles and captions now say \"spent alone\". A definition, a what-if label, a claim about which sizes showed such locks most often, and two small figures were also corrected.",
 ('which-currencies-do-bitcoin-amounts-round-to', 6): "A note said the yuan result \"can't be told apart from chance\"; it now explains why we do not read it as a pattern. A statement that the program that read the blockchain was not published was corrected: it is public. The article was rewritten in shorter sentences with a new finding sentence.",
 ('which-currencies-do-bitcoin-amounts-round-to', 7): "Short summary shortened. The opening and short answer lead with the finding, chart titles and captions are shorter, and the year-by-year chart moved to the methods section.",
 ('which-currencies-do-bitcoin-amounts-round-to', 8): "The opening and \"What this means for you\" now say amounts are recorded in bitcoin and that round dollar amounts are a clue, not an identification. Two figures are described more exactly, chart notes no longer say \"showed none\", and two findings are marked descriptive only.",
 ('which-currencies-do-bitcoin-amounts-round-to', 9): "Several sentences described how common round figures are, but the study measures the extra at round figures over nearby amounts. The finding sentence said round euro, yen, pound and yuan figures were \"far less common\"; it now says they drew far less extra. A comparison of two extras, a caption about the yen and pound, and chart text were corrected to match.",
 ('bitcoins-six-confirmation-bunching-shrank-to-a-seventh', 1): "New headline and a plainer one-sentence finding. The article was rewritten in shorter sentences and a new order, with a new main chart of yearly bars.",
 ('bitcoins-six-confirmation-bunching-shrank-to-a-seventh', 2): "Labels did not match what the study measures. A chart called one month the \"biggest single step down\" though other months fell more; a chart title said the pattern \"faded\" though our test of that failed; summary figures were percentage points, not coins per hundred, and now say so. A methods note, a sentence implying the habit caused the pattern, and one rounded figure were corrected.",
 ('no-sign-of-miners-gaming-bitcoins-difficulty-clock', 9): "Article rewritten in shorter sentences, answer first, with a finding sentence saying the test covered half of the two-week periods. A new point notes one era was not tested on its own. Chart titles say only what each picture shows.",
 ('no-sign-of-miners-gaming-bitcoins-difficulty-clock', 12): "Wording and scope made more exact: the finding, answer and chart text now say they describe the network-wide average in the tested half and cannot say what any miner or group did or intended. The page says more about the first run, the recorded order, and which comparisons only describe. A range, a block-explorer check and the scope of the tested periods were corrected.",
 ('no-sign-of-miners-gaming-bitcoins-difficulty-clock', 13): "Wording corrected. A summary compared the last day with \"the middle days\" when it is measured against the trend of the days before it; a chart said blocks \"ran seconds behind\" where they were dated later than expected; blocks were called batches of payments, not transactions; and the article now says the last day was the slowest of those tested, but only just. Several ranges and chart notes were also corrected.",
 ('when-bitcoin-blocks-come-slower-fees-rise', 6): "Two fee charts now match the article: the scatter puts slower blocks on the right, and the three-bar chart shows how much higher fees were when blocks came slower. The estimates are the same, written another way.",
 ('when-bitcoin-blocks-come-slower-fees-rise', 11): "The article now says what \"10% slower\" means, that the test was fixed shortly before it was run after the same years had been explored, and offers one untested reason for the result at the cheap end. It was rewritten in shorter sentences, the three-bar chart became the main chart, and chart axes are in words.",
 ('when-bitcoin-blocks-come-slower-fees-rise', 12): "Wording made more careful. The scatter chart is labeled as raw counts added after the test, claims of stability, strong response and bidding were narrowed, and the 2027 check and 2025–26 fee floor are described as planned or uncertain.",
 ('when-bitcoin-blocks-come-slower-fees-rise', 13): "Some sentences said the lowest fees \"rose the most\"; the study compares percentage changes, and they now say so. Two charts say what they show and for which years, chart notes no longer say we are \"95% sure\", and a limit and the note on 2025–26 were corrected to match the study.",
 ('big-bitcoin-coins-move-faster-but-the-gap-has-narrowed', 13): "The article said the 2020–22 gap between the biggest and smallest coins \"fell to 38\". That holds only for a line fitted through all eight coin sizes; comparing the biggest with the smallest directly, the gap was at its widest in those years. The article now says it depends on how you count and shows both. A statement about the order of one test was also corrected, and the article, chart titles and notes were revised.",
 ('big-bitcoin-coins-move-faster-but-the-gap-has-narrowed', 15): "Two rounded table cells were wrong (each rounded twice) and are corrected. The main chart says its two bars are estimates from all eight sizes, the 2026 chart names its cutoff date, and the page no longer says transaction construction explains part of the gap, because only age at spending was tested.",
 ('big-bitcoin-coins-move-faster-but-the-gap-has-narrowed', 17): "Several lines said more than the figures show. A chart title said big coins were spent \"as often as lately\" in 2026, though the study only tested that the rate was at most half its 2020–22 level. Two figures are estimates and now say so, a chart title left out a rise in between, and two other wordings were corrected.",
 ('small-bitcoin-coins-are-spent-more-often', 4): "Our counting program never removed coins spent in 2009, so every published count of existing coins from 2010 on included bitcoin already spent. We kept the original output, published a corrected set beside it, and fixed the 2026 figures and charts. The page now says the third test passed narrowly.",
 ('small-bitcoin-coins-are-spent-more-often', 7): "Headline shortened from \"On Bitcoin, small coins are spent more often, while spending from existing bitcoin has slowed\" to \"Small coins move more, while bitcoin as a whole moves less\", to fit our headline length limit.",
 ('small-bitcoin-coins-are-spent-more-often', 18): "Article rewritten in shorter sentences with a new opening. It says \"the bitcoin that already existed\" wherever the result covers only coins existing at the start of each period, and the finding sentence names the periods. Chart colors made consistent.",
 ('small-bitcoin-coins-are-spent-more-often', 20): "Sentences claimed more than the study measured. The finding sentence said less bitcoin was spent \"overall\"; the study follows only bitcoin that already existed at the start of each period, and the sentence now says so. Several lines said small coins were spent more often than before without \"of the same age\"; without that condition the statement is false. A chart description, a caption and a chart note were corrected, and one published share now also shows its corrected-data value.",
 ('does-anyone-price-in-bitcoin', 17): "One general sentence removed (\"says nothing about bitcoin as an investment\"). Chart titles now match the chart images, method detail was added, a wrong date in a citation was fixed, and Finding 6 now says \"the lasting dollar lead starts in 2025\", because dollars were also narrowly ahead in 2021–22.",
 ('does-anyone-price-in-bitcoin', 18): "An answer said a weekly check compares these numbers with newer blocks. No such check runs on this study yet. It now says we plan to, and that any change would be published as a new, dated version with the original kept.",
 ('does-anyone-price-in-bitcoin', 19): "Wording and chart titles. The finding sentence now gives the years and the dollar limit, the short summary was shortened, bitcoin amounts are written out instead of \"sats\", and four chart titles state a figure.",
 ('does-anyone-price-in-bitcoin', 20): "Wording, labels and three rounded figures corrected. The finding sentence no longer says why bitcoin rounding fell. The page says rounding cannot show what anything is priced in, calls tied years inconclusive, marks possible explanations as guesses, adds limits, and names each chart's scope.",
 ('does-anyone-price-in-bitcoin', 21): "The finding sentence said small amounts were \"just as often\" round in bitcoin as in dollars; in 2025 dollars led at the coarse bitcoin step and trailed at the fine one, and the sentence now says so. Chart wording said \"payments\" where the study counts outputs, and a note on the token check described outputs above the cap wrongly.",
}


def plain_entry(slug, k, entry):
    """(text, affects, matched) for changelog entry k of a study. A hand wording is keyed by (slug, k), or by (slug, 'last')
    for the study's 'article rewritten in shorter sentences' entry."""
    t = entry['text']
    if (slug, k) in SHORT:
        return SHORT[(slug, k)], '', True
    key = (slug, k) if (slug, k) in HAND else ((slug, 'last') if (slug, 'last') in HAND and t.startswith(('The article was rewritten in shorter', 'The article text is unchanged')) else None)
    if key:
        text, aff = HAND[key]; return text, aff, True
    for pat, text, aff in RULES:
        if re.match(pat, t):
            if text == 'LAST': break
            return _no_version((text if text is not None else t)), (aff if aff is not None else entry.get('affects') or ''), True
    return _no_version(t), entry.get('affects') or '', False


def _no_version(text):
    """Version numbers show only on study pages (founder, Dec 23, 2026): the register drops "Version 1.1 is kept." sentences."""
    text = re.sub(r'\s*Versions? \d+(?:\.\d+)* (?:is|are) kept\.', '', text)
    return re.sub(r'^Versions? \d+(?:\.\d+)*\.\s*', '', text)

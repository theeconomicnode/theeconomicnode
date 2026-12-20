# Reading order and the reader simulation (founder, December 20, 2026)

This file adds to `WRITING-STANDARD.md`, `VOICE.md` and `EVIDENCE-WORDS.md`. Where it speaks about the order and length of a study article, it wins. It is a separate file so that the outside reviewers' briefs, which read those three, do not change with it.


A reading test with simulated newcomers (`tools/reader_sim/README.md`) showed that people new to Bitcoin read about 500 to 650 words of a study article, whatever its length, and stop at dense chart notes, method paragraphs and phrases they cannot picture. So the article is built for those words, and everything else is one click away in "Methods and full results".

**Study articles follow one order** (this is the one exception to WRITING-STANDARD.md section 5, which otherwise prescribes no order):

1. Title, lede, "The finding in one sentence".
2. "In 30 seconds": three or four points. Where the headline number is abstract (a ratio, a rate, "beyond chance"), the first point shows it with one worked example the reader can picture ("picture 100 amounts"). The last point is "What it doesn't show", the one limit that most changes how the finding reads. Then one line, "Below: …", naming what the rest adds.
3. "What this means for you": the wider question about money, then what the reader can now check and what it does not say.
4. The main chart, with a note of at most 60 words that says what to look at.
5. "The surprising part".
6. A second chart, if it carries a point from "In 30 seconds".
7. "The strongest counterargument", ending on the open question.
8. "How we measured, in short": one worked example, at most 120 words, and a link to the full method.
9. "What we can't tell": at most three limits, and a link to the full list.
10. "What comes next", then "Questions".

**Length.** About 900 to 1,200 words of article text before "Questions". Sentences of at most 25 words, paragraphs of at most 80.

**Fewer qualifiers in the article, none lost.** The article keeps the limit that changes how the finding reads, in "In 30 seconds" and in "What we can't tell". Secondary caveats, method detail, extra charts, the full list of limits and "what changed in our understanding" move to "Methods and full results", word for word. The article never claims more than the finding sentence, and WRITING-STANDARD.md section 4 (evidence and meaning survive simplification) still holds.

**Words.** Prefer removing a technical term to explaining it. A term the article needs is explained in plain words where it first appears. A number the reader cannot picture gets a worked example that is exactly true to the measure.

**Titles** (tested on the six published studies: 75 title versions in three rounds, each shown to twelve readers inside a list of six titles, as on the Research page). Readers tap one or two titles in a list and skip the rest, and the title decides it alone. What held up in every round:

- The title is the question a newcomer would ask, in everyday words. "Is bitcoin spent more or less than it used to be?" was tapped by 8 of 12; the title that stated the same finding ("Bitcoin: small coins move more, bitcoin overall moves less") by none. Titles that state the finding drew 0 to 4.
- No word a newcomer does not know. Every title with "coins", "blocks", "miners", "mining reset", "round to", "counted in", "sums" or "whales" drew 0 to 2 taps of 12. Say what the reader would say: "spent", "expensive to use", "busy", "cheating the rules".
- No claim about what people think, want or intend, even as a question. "Do people think in Bitcoin, dollars, euros or yen?" drew 12 of 12, and the study behind it counts amounts and cannot say what anyone thinks (EVIDENCE-WORDS.md). Ask about the thing measured: "Dollars, euros or yen: which shows up most in Bitcoin?".
- Readers expect a story about people from every title, whatever it says. So the lede and "In 30 seconds" say early what the record cannot show.
- The limits stay: 60 characters, Bitcoin in the title, never more conclusive than the finding, and the standalone test (WRITING-STANDARD.md section 3). The search title is separate and follows SEARCH-METADATA.md.
- Before a study is booked, five title versions go through the title test (`tools/reader_sim/README.md`, "Titles"), beside the current titles of published studies. A title that no reader taps, or that three or more readers name a word in, is rewritten. The same title can swing between lists, so a version counts as better only when it wins beside different neighbours.

**Reader questions and title wording** (tested on 68 study ideas and the 26 published, booked and open titles: each as a plain question inside lists of ten, read by twelve simulated newcomers twice and by six informed readers; twelve ideas in three wordings). The same idea moved from 1 of 24 taps to 12 with a different wording, so the wording is settled before the study is written, not after. This adds to "Titles" above:

- Every study carries one reader question from the moment it is proposed: the question a newcomer would ask, which the study can answer. The title is built from it. The research repository's question screen (`ranking/README.md`, "Question screen and reader lanes") tests it in at least two wordings.
- An everyday verb the reader does themselves: "pay", "spend", "lose", "send", "cost". "Does anyone actually use bitcoin to pay for things?" drew 16 of 24.
- A comparison the reader already knows (a card payment, a bank transfer, cash, gold) or a claim they have heard, named plainly ("People say bitcoin is ...; is it?").
- Something that can be counted. Questions with "how many", "how often" or "how much" drew no doubt; "Is bitcoin becoming ..." and "Is bitcoin safer ..." drew doubt from a third of readers or more.
- No metaphor and no insider noun. Besides the words listed under "Titles": "block space", "node", "custody", "holders", "fixed supply", "quantum" and "claims" each cost the title most of its taps.
- A wording counts only when it holds in two lists beside different neighbours. Never test beside one very strong title: it takes the taps from every other title in the list.
- A study that keeps the informed readers and loses the newcomers in two or more wordings is not reworded further. Its title is written for the reader who follows Bitcoin, and it is not the lead item of a week.
- The wording never widens the finding. A question about what people think, want or intend is not used when the record shows only coins and amounts.

**Voice** (simulated voice read of the six published studies, December 20, 2026: twelve newcomers and six professional readers per text, 30 panels). Readers called the writing careful and dry, and most could name nothing they would recognise again. Rewording openings moved little; these did, or guard against what made things worse:

- The opening paragraph starts with the concrete thing: an amount, a habit, a temptation, a common belief. A sentence about economics in general ("one of the oldest questions in economics") never comes first; if it is needed, it comes after the reader has the example. Readers' hooks were always the concrete line.
- "What this means for you" opens with the reader, and states the limit that most changes the reading by the second sentence. Never thin the limits to sound warmer: a warmer version with fewer limits doubled the readers who left believing a cause the study did not show (3 to 6 of 12).
- No general disclaimer in the article ("not a view on bitcoin as an investment", "not financial advice"). It was the sentence most often read as fine print. The site footer carries it once; limits in the article are about this finding.
- "The surprising part", "The strongest counterargument" and "What we can't tell" may carry their point after a colon ("The surprising part: the yen and the pound are missing"). The other headings stay exactly as written.
- Every study page opens with the same two sentences on who is talking, added by build.py from site.json. Professional readers' main reason not to return was not knowing who is behind a study; with the line, four of six heard "a curious person" where one had.
- The named devices keep the same names everywhere they appear, in the article, the email, posts and video: "The finding in one sentence", "In 30 seconds", "How to read this", "What it doesn't show". Readers who came back to them recognised them; they are the signature.
- The finding sentence is where newcomers trip most ("for the amount held", "beyond chance", "same-age coins"). Test several candidates on simulated readers before release, as with titles; plainer wording alone did not test better.

**Charts** (tested on the twelve article charts, twelve readers each). Most readers take a chart from its title, a few from the shapes, and about half read only the first sentence of the note. So:

- The title states what the chart shows as a full plain sentence. Charts whose title did that were restated correctly by 11 or 12 of 12 readers; charts titled with a measure name ("Extra spends per coin", "timestamp shift") by 7.
- The first sentence of the note is the reading ("of every 100 amounts, about 2.6 more than luck would give…"). Anything else in the note is for the few who go on.
- No unit, code or statistical label on the chart itself: "sats", "beyond chance", "held out", "annualised", "tenth", "Fixed age mix" and "reset" were the labels readers stopped at. Use the words from the article, or say it in the title.
- Every chart has its numbers in a "Show the numbers" table. How the chart was made belongs in "Methods and full results".

A second test showed ten charts as shared pictures with no article around them, as a reader meets them in a feed, the chart gallery or a link preview (twelve readers each, published version against a redrawn one). It adds (`tools/STUDY-PACKAGE.md`, "Chart rules from the reader tests", has the full rules and the checks):

- The chart that travels is the simplest honest picture: a few bars or one line, with the number in the title. Bars with the number in the title stopped 12 of 12 readers and all restated it correctly; scatters, dot plots and several-line charts stopped 1 to 7, however they were relabelled.
- A chart reads in the direction of its title, and its caption says it the same way round. No reversed axis.
- One title per chart, the same on the page, in the image and in the gallery, and never stronger than the picture. A stronger verb in place of a qualifier ("net of chance") took wrong beliefs from 2 to 9 of 12.
- Readers turn coins and amounts into people. A chart about coins says "This counts coins, not people or purchases." where it will be read, not only in small print.
- An effect printed on a fitted line reads as a sure cause. Keep it in the note, with its scope.
- The note under the main chart is at most 60 words, best about 40, and starts with what to look at.
- Ordered periods or sizes are drawn in one colour from light to dark, not a different colour for each: that version stopped 4 of 12 readers against 1, with the same say-backs.

**Social posts** (tested on 27 unsent posts and eight rewrites, twelve readers each, as a feed). Most posts were scrolled past by nearly everyone. What made the difference:

- A picture, on every post. Posts with a chart or card stopped 3.7 of 12 readers on average, text-only posts 0.6. A card with one big number and one plain line stopped 10 of 12.
- An everyday comparison in the first line. "With cash, small notes get spent and big ones get saved. Bitcoin did not work that way." stopped 9 of 12; the same finding opened as "Bitcoin's coin sizes did not work like banknotes" stopped none. Rewrites that only swapped units for plain words, or opened with a question, did not help.
- No unit or range in the first part ("1,000 sats to under 0.01 BTC", "multiples of 10,000 sats", "bitcoin spent per bitcoin held", "two-weekly mining reset" were the phrases readers left at). If the finding cannot be said without one, lead with the comparison and keep the unit for the linked page.
- Readers turn "coins" and "amounts" into people ("rich holders trade less", "people think in bitcoin"). A post about what miners or holders "would" do reads as what they did. Keep the subject the coin or the amount, and state incentives as incentives.
- One idea, read cold: the standalone test (WRITING-STANDARD.md section 3) applies in full, and the evidence boundary (EVIDENCE-WORDS.md) is unchanged.

**Entrance and navigation pages** (tested on the home page and thirteen other pages, six or twelve readers each; reordered versions of four). Readers of these pages decide within about 100 to 200 words whether to tap something or leave. So:

- The first 100 words say, in everyday words, what the page is and what the reader can do next. A plain three-point opening on Methods raised "this is for someone like me" from 6 to 9 of 12 and correct say-backs from 8 to 11.
- A list of studies shows a plain question and a plain one-line answer for each (studies.json `plain`), never a taxonomy label ("Unit of account", "Velocity of money"). On the Research page this raised readers who tapped a study from 8 to 11 of 12.
- Moving sections around without rewording them changed nothing (home page), as with study articles.
- A page that answers a trust question (About, Independence, Support) answers it in the first two paragraphs: who is behind this, who pays, what AI does.
- Specialist words belong lower down or on specialist pages: "operational definitions", "frozen protocol", "datapackage", "null result", "DOI" were where readers left.

**Numbers an expert will check** (tested with a panel of five simulated experts on the six published studies, 30 reads; 43 of the 120 figures they tried to reconcile between the article and the deeper sections did not match at first read). Specialists read the article too, and compare it with the table under the chart and with "Methods and full results". So:

- A number in the article that is fitted, pooled or modelled says so in the same sentence in a few plain words ("fitted across all eight sizes"), or the "Show the numbers" table beside it shows that same statistic. An article sentence never describes a direction ("fell", "rose") that its own table contradicts.
- Where the article and a table use different cut-offs or periods for what reads as the same figure, the sentence names its cut-off.
- A subgroup or period that crosses the study's own bar is named in "What we can't tell" or linked from it, even when the pooled result does not cross it.
- A heading or a "Questions" answer says no more about what was fixed in advance than the audit trail records ("set before the test was run", not "fixed in advance and blind", when the data had been explored).
- One figure has one rounding everywhere on the page.
- The specialist's basics (sample size, interval, estimator, what was set in advance) are not added to the article. They sit in the "Study at a glance" card that opens "Methods and full results", one tap from the "For specialists" line (`tools/STUDY-PACKAGE.md`, "Expert layers").

**The simulation is a check for all of these.** A new or rewritten article, entrance page, chart text or batch of posts is read by twelve simulated newcomers before a person sees it (`tools/reader_sim/README.md` says how, and what blocks). It is a simulation: it points to where readers stop, and it does not replace the fact review, the outside reviews or the human editor. A study is also read by the five simulated experts before its preview: a figure they cannot reconcile, or a basic item they cannot find, blocks the preview (`tools/reader_sim/README.md`, "Expert panel").

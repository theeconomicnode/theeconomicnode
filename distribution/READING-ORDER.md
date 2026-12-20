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

**Charts** (tested on the twelve article charts, twelve readers each). Most readers take a chart from its title, a few from the shapes, and about half read only the first sentence of the note. So:

- The title states what the chart shows as a full plain sentence. Charts whose title did that were restated correctly by 11 or 12 of 12 readers; charts titled with a measure name ("Extra spends per coin", "timestamp shift") by 7.
- The first sentence of the note is the reading ("of every 100 amounts, about 2.6 more than luck would give…"). Anything else in the note is for the few who go on.
- No unit, code or statistical label on the chart itself: "sats", "beyond chance", "held out", "annualised", "tenth", "Fixed age mix" and "reset" were the labels readers stopped at. Use the words from the article, or say it in the title.
- Every chart has its numbers in a "Show the numbers" table. How the chart was made belongs in "Methods and full results".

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

**The simulation is a check for all of these.** A new or rewritten article, entrance page, chart text or batch of posts is read by twelve simulated newcomers before a person sees it (`tools/reader_sim/README.md` says how, and what blocks). It is a simulation: it points to where readers stop, and it does not replace the fact review, the outside reviews or the human editor.

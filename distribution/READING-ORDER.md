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

**Charts.** The same readers stop at a chart they cannot read at a glance. Axis and legend labels are words, not symbols or codes. The note under a chart says what to look at and the one number that matters; how the chart was made belongs in "Methods and full results". Every chart has its numbers in a "Show the numbers" table.

**Social posts.** The same lessons at post length: one idea; the thing a reader can picture before the number; no term the reader has to look up; what it means before how it was measured; the limit in plain words where it changes the reading. A post is read cold, so the standalone test (WRITING-STANDARD.md section 3) applies in full.

**The simulation is a check for all of these.** A new or rewritten article, entrance page, chart text or batch of posts is read by twelve simulated newcomers before a person sees it (`tools/reader_sim/README.md` says how, and what blocks). It is a simulation: it points to where readers stop, and it does not replace the fact review, the outside reviews or the human editor.

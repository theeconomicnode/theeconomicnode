# Evidence words: what the chain records, and what it doesn't

Founder decision, December 18, 2026. Part of the house voice (`distribution/VOICE.md`, section 5 "Evidence words", whose
table this extends) and binding on everything written for readers, in the current pipeline and from now on. It is kept
in its own file because `distribution/VOICE.md` is part of the outside post reviewer's prompt, which changes only when
the reviewer eval passes (`tools/review_models.py`); the mechanical checks below cover posts in the meantime.

The blockchain records outputs, coins, blocks, fees and times. It does not record people, payments, prices, holding
periods or reasons.

**The rule behind the table** (December 19, 2026): a word for a person (people, users, holders, savers, buyers) or a
decision (pay, buy, save, price, choose, tidy up) needs evidence about people or decisions. Otherwise name what the chain
records: the coin, amount, address or transaction. The table lists phrasings that broke this rule on the site; it is not
the whole rule. Where this file and VOICE.md section 5 differ, this file is binding (WRITING-STANDARD.md section 3c).

| Say | Don't say (unless the study shows it) |
|---|---|
| amounts recorded on Bitcoin's network, on-chain amounts, outputs | bitcoin payments, amounts sent, when people send (outside the methods notes that explain the difference) |
| rounding evidence; amounts are round in bitcoin | payment evidence; people price things in bitcoin (rounding is not pricing) |
| the coin stock got older; coins of a given age were spent more or less often | people hold it longer (coin age is not how long a person held) |
| in the periods studied, X tended to coincide with Y | expect to pay more, you will (an association is not a forecast for the reader's next transaction) |
| what the record shows about coins, amounts, fees and timing | how people hold, spend, save or price bitcoin can be measured directly |
| the question the study measures (are small on-chain amounts round in dollars or in bitcoin?) | a bigger question the study only touches (is bitcoin actually used as money?) |

**One exception** (founder decision, December 21, 2026): study #1 keeps its headline "Is anything priced in bitcoin, or is it all dollars?" and its search title as they stand, although the study shows rounding and rounding is not pricing. It covers that one study's headline and search title only and is no precedent for any other title, post, chart or text (`distribution/READING-ORDER.md`, "Titles").

**Every derived text keeps the study's boundary** (founder, December 18, 2026). The careful wording of a study page is not enough if a shorter text written from it says more. The same rules apply, in full, to chart titles, captions and alt text, search titles and descriptions, register summaries, reader questions, reading paths, dataset descriptions, the chartbook, the media kit, the data page, release-program questions, "What this means for you" lines, posts and scripts. "What this means for you" is where overstatement is most likely: it may say what the finding suggests for the reader, never turn an association into a prediction or a measurement into a claim about what people do. This applies to studies already in the pipeline as well as new ones. `tools/evidence_words.py` lists the phrasings that crossed the line on the site; `build.py --check` reports them.

Before you submit, also ask: Do the derived texts (chart titles, captions, alt text, search title and description, register summary, reader question, dataset description, "What this means for you") stay inside the same evidence boundary as the finding?

## How it is checked

- `tools/evidence_words.py` holds the phrasings that crossed the line on the site. `build.py --check` reports them on every
  built English page and chart (warnings; `TEN_STRICT_EVIDENCE=1` makes them failures). Add a pattern when a new one is found.
- Posts get the same list through `postqueue.CAUTION` in `tools/distribute/check.py`.
- The outside methods review of study pages (`tools/review/brief-results.md`) checks every derived text against the finding (the separate editorial review was dropped on December 23, 2026).

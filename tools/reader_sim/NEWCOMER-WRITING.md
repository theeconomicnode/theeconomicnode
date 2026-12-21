# Writing for a newcomer: what passed and what stopped readers (Dec 21, 2026)

Every writer brief and generator that produces public text (chart titles/subtitles/captions/alts, study titles, findings,
"In 30 seconds", posts, cards, emails, listings, feed and video text) follows this. The gate (tools/comprehension_gate.py)
needs 5 of 6 simulated newcomers to say a text back correctly with no phrase they cannot picture. First read of 284 live
texts: 11 passed. Almost every failure was one of the patterns below. `tools/newcomer_precheck.py` catches most of them
before the gate; run it on every draft.

## The seven patterns that failed
1. **Undefined shorthand.** "hour-old coins", "coins of each size", "difficulty reset", "six-block bunching", "multiples of
   10,000 sats", "nearby ages predict". Say the thing: "bitcoin that had sat unspent for an hour"; "when Bitcoin adjusts how hard
   mining is (every two weeks)".
2. **Units and money words with no picture.** "sats", "BTC 100 or more", "percentage points", "95% interval", "fee rate",
   "median". Use dollars or "a small fraction of one bitcoin"; say "typical" not "median"; "range we are 95% sure of" once, in plain words.
3. **Comparison-first openers.** "Extra share of amounts that are round..." A reader needs the subject first: "How often
   people send round dollar amounts, beyond what luck would give" is still too hard; say "Round dollar amounts (like $50) show up more than luck would give."
4. **Words that sound like a result but name a tool.** "revealed", "net of chance", "beyond chance", "placebo", "made-up exchange
   rates", "faint trace". Replace with what was done: "we also tried 16 invented exchange rates; none showed it".
5. **People where there are coins.** Coins are not holders; amounts are not people. Write "coins" and "amounts".
6. **A title that needs the chart.** The reader sees only the words (shared alone). Put the unit and the thing compared in
   the title; one clause in the subtitle; the gap/blank labelled in plain words ("2021-22 held out of testing").
7. **Piles of numbers.** More than two figures in one line, or a figure with no "of what" ("about 18 more"). One number, with its base.

## Define it where it appears
A newcomer who meets a term in a title cannot scroll for the definition. Either use the everyday phrase, or put the meaning
in the same clause: "coins (separate pieces of bitcoin)". Never start a text with the term.

## Plain-word list (use left, avoid right)
unspent bitcoin that sat for an hour | hour-old coins · when mining gets harder or easier (every two weeks) | difficulty
reset/period · the usual fee | typical (median) fee rate · small payments (under about $100) | small coins · luck | chance,
beyond chance, net of chance · tried and found nothing | null, placebo · bitcoin amounts | outputs · a difference of 3 in
every 100 | 3 percentage points · "we are fairly sure it is between X and Y" | 95% interval · groups of miners | mining
concentration · blocks (about every ten minutes, a batch of payments) once, then "blocks".

## Before / after (from the live reads)
- Chart title "Extra spending of hour-old coins was about 7 times smaller by 2022-25" (stopped: hour-old coins, extra spending) ->
  "Bitcoin moved within the hour was rarer by 2022-25" with subtitle "Share of all bitcoin moved within an hour of arriving, by year".
- Finding "Fee rates were higher in periods when Bitcoin made fewer blocks a day" (stopped: fee rates, blocks a day) ->
  "When Bitcoin ran slower for two weeks, the fee people paid to get in a block was higher."
- "The dollar's extra share of Bitcoin amounts" (stopped: extra share) -> "Round dollar amounts, like $50, turn up more often than luck would give."
- "Older coins explain roughly 40% to 60% of the spending slowdown" (stopped: older coins explain, slowdown) -> "Coins sat longer, and that
  explains about half of why less bitcoin was spent each year."
(More are added by `short_tabulate.py` to content/comprehension-log.json: every failed text with its stop phrases, by content type.)

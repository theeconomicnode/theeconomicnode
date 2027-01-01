# What we have learned about presenting our research (writers read this before drafting any post, card, Short or video script)

Purpose: the memory of the social creative loop (PLAYBOOK section 13, "The creative learning loop"). It holds what readers actually did, what
simulated readers said, and what failed, so the next post starts from evidence instead of from scratch. It covers **presentation only**:
openers, stories, comparisons, graphic titles, length, visuals, video openings, timing. It never decides which study is published, which
finding is posted, or how strongly a claim is put (PLAYBOOK 13, "What results may not change").

Every entry carries its **evidence grade**. Simulated readers (six or twelve fresh Claude readers) are a start, not proof: they are graded
`sim`. Real readers of our own posts are graded `real` only when the weekly report's noise rule is cleared (8 or more posts per group at
7-14 days, a gap of 1.5 times or more, rank test, `tools/distribute/improve.py`). A `sim` entry is written as a lean, not a rule, until a
`real` result agrees or contradicts it. Attention (impressions, views), engagement (likes, reposts, replies), retention (watch time) and
research discovery (visits to the study page, downloads) are kept apart: an opener that wins attention and loses visits is not a win.

## Supported, in use

| Lesson | Grade | Evidence | Check on |
|---|---|---|---|
| Open on an accurate everyday comparison, or an expectation and its turn; the finding lands by sentence two or three. | sim | Dec 20 social voice audit (PLAYBOOK 7f rule 2): stopped 37 of 48 for a comparison first line against 4 for a bare finding, no more wrong beliefs. | First `real` reading of `opening` (comparison + expectation vs finding), when each has 8 posts on a platform |
| Video: comparison words on screen in the first seconds beat a title card. | sim | Dec 20 audit: watching after 3 s 11% to 89%. | YouTube retention, first 8 videos after the change |
| A picture repeats the post's own claim; a plain-sentence card or a simple chart. | sim | Dec 20 audit; card-layout test Dec 24. | Buffer/Threads/X impressions per visual form |

## Tried and dropped (do not retry without a new idea)

- Sloping line, line through periods, two dots on a line, circles by area as post cards: each read as price, trend, range or amount of bitcoin (Dec 24 card-layout test, 6 readers each).
- Openers "If you..." and "We checked...": lost readers (Dec 20 audit).
- "Amounts turned into owners" misread: it is the wording, not the drawing (Dec 24).

## Open questions the real data should answer (none answered yet)

As of the first report under this loop (January 1, 2027) each platform has about 15 posts with a one-week reading and median interactions near 1,
so **nothing is yet a `real` lesson**. The loop is in its collecting phase. Questions in the order they will become readable: which opening form
(`opening` label) holds attention per platform; which first three seconds hold a Short; which graphic form earns impressions; which posts send
readers to the study page (GoatCounter campaign, `?ref=` and `campaign=` tags) rather than only liking; single post against thread; posting time.

## Scope: platform and format first, beyond openers

A lesson names the **platform and format** it holds for ("Bluesky single posts", "YouTube Shorts"); it is never applied elsewhere until that place shows it too. Write it in the table's Lesson cell, for example "Bluesky, single, chart card: ...". The loop reads these presentation features, and agents add more as they find them:

- `opening` (first-sentence form, derived), `length` (words in part 1, derived), `visual`, `link_position`, `format`, hour and weekday (existing labels);
- `approach` (new, free text, optional): a writer's own short name for a storytelling idea being tried, such as "one shop-counter comparison", "the surprise is the size", "graphic title as a question". There is no fixed list; the report groups by whatever names writers use, so an idea becomes testable the moment two names match. Write in the PR why the approach might work. Graphic-title wording, explanation order and video openings are named this way until a pattern is stable enough to get its own derived label.

Discovery is open: a writer may try any presentation idea that passes the same gates. Nothing is forced into a taxonomy.

## How an entry is added, changed or retired (no founder step; Claude and GPT agree, PLAYBOOK 13)

1. **Candidate.** The Monday report or the voice loop shows a comparison that clears the noise rule (8+ posts per group, 1.5x, rank test). With medians near 1 interaction this is weak: it is marked "Candidate only" and is never written as a lesson.
2. **Confirmed by new observations only.** A candidate becomes a lesson when **12 or more posts per group sent AFTER the candidate report** (so the same posts are never read twice, not even at a later age) point the same way on the same platform and format, rank test p below 0.05, median gap still 1.5x and at least 2 interactions (`improve.fresh_check`). Two reports of the same posts count as one. A result that clears this on one platform is a lesson there only; another platform gets it as a test (1 post in 5), never as a rule. Attention, engagement, retention and visits to the study page are judged apart: an opener that raises likes and lowers visits is not confirmed.
3. **Write it down.** A pull request adds a row above (grade `real`, platform, format, numbers, examples of the best and worst posts, a `Check on` condition). Claude and GPT agree first through the existing vote BEFORE the merge. Nothing merges ahead of a required vote.
4. **Persistence.** At the `Check on` date, fresh posts again: held, weakened, or moved to "Tried and dropped". An effect that fades is a finding.
5. **Keep exploring, never at the price of quality.** About 1 supporting post in 5 (and at least one per bank of 4 or more, `bank.py check` warns) tries a form other than the current leader. An exploring post has to pass every gate and be as good as any other: if no accurate alternative passes, the slot simply stays on the leading form or stays empty. It never adds posts, never lowers a bar and never replaces a ready post with a weaker one. A leading form is re-tested against a fresh alternative every quarter.
6. **Guardrails.** A presentation that wins attention by being less accurate, less plain or more alarming is never a winner. The comprehension gate, outside review and claim table apply first, unchanged. Research selection, claim strength and conclusions are never tuned to performance.

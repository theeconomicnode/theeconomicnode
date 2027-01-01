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

## How an entry is added, changed or retired (no founder step; Claude and GPT agree, PLAYBOOK 13)

1. **Candidate.** The Monday report ("Recommendations", `improve.py`) or the voice loop (`feedback_loops.py`) shows a comparison that clears the noise rule. One week is a candidate, not a lesson.
2. **Supported.** The same direction appears in a second weekly report at least 7 days later (other posts, not the same ones reread), or on a second platform. Then a pull request adds a row above with grade `real`, the numbers, and a `Check on` condition. Claude and GPT agree first, through the existing vote (`tools/vote`, tier 2 for a presentation lesson); a disagreement follows the standing disagreement rule. A lesson that changes a line in VOICE.md or WRITING-STANDARD.md needs the reviewer-eval run (AGENTS.md); one that only steers drafting stays here.
3. **Persistence.** When the `Check on` condition is met, the row is confirmed ("held", with the new numbers), weakened, or moved to "Tried and dropped". An effect that fades is a finding, not a failure.
4. **Keep exploring.** No lesson becomes a formula. At least one supporting post in five, and at least one of any bank's four or more posts (`bank.py check` warns otherwise), opens in a form other than the current leader, and a named experiment (PLAYBOOK 13, `experiment`/`arm` labels, now carried by bank posts) is run whenever two forms are both plausible. A leading form is re-tested against a fresh alternative every quarter.
5. **Guardrails.** A presentation that wins attention by being less accurate, less plain or more alarming is never a winner. Nothing here reaches the newcomer comprehension gate, the outside review or the claim table: they still apply to every post first.

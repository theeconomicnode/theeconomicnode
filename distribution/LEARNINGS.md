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

## Scope and labels

A lesson names the **platform and format** it holds for ("Bluesky follow-up posts"); another platform gets it only as a test. Labels the report compares are **observable and versioned** (`tools/distribute/hooks.py`, `VERSION`; each sent record carries `label_version`): `opening` (first-sentence form) and `length` (words in part 1), read from the text actually sent to that platform, plus the existing `format`, `visual`, `link_position`, hour and weekday. Posts sent before the label existed have **no** opening label (unknown, never backfilled or guessed). The free-text `approach` label is a **writer's note**: it is kept with the post and read by people, and is never counted or compared by the report. A note that keeps recurring may become a versioned label later, by a Claude-GPT vote.

## How a lesson is made (GPT and Claude vote, January 1, 2027: MODIFY, agreed)

1. **Current results are descriptive.** The Monday report shows groups and gaps ("Descriptive only, not a lesson"). At this volume (median about 1 interaction) apparent winners are unstable. Nothing is written into a writer brief from a weekly comparison.
2. **Only a predefined pilot can support a lesson.** `improve.PILOT` fixes, in advance: one contrast (a comparison or expectation opening against a plain finding opening), existing follow-up supporting slots only, a fresh-data window (28 days from 2027-01-05, posts sent in it, never earlier ones), and a minimum absolute effect (+2 mean interactions per post at 7-14 days, with the 95% range above zero). The report states the numbers and their uncertainty and **never confirms anything by itself**.
3. **A lesson also needs a vote.** A result that meets the pilot's effect is written here as a row (grade `real`, platform, format, numbers, best and worst examples, a `Check on` date) only after Claude and GPT agree, and BEFORE the merge. Only rows that passed this (and the older simulated rows above, already approved voice rules) reach the writer briefs. Repeated readings of the same posts never count as replication.
4. **Persistence.** At the `Check on` date a fresh window is read again: held, weakened, or moved to "Tried and dropped".
5. **Exploration is capped and never costs quality.** At most about 1 in 5 of the supporting slots that already exist tries a form other than the current leader (`bank.py check` warns when a bank of four or more opens all the same way). No extra posts, no lower bar: an exploring post passes every gate and is as good as any other, and if no accurate alternative passes, the slot stays on the leading form or stays empty. Each further pilot is defined in advance the same way and added here by vote.
6. **Guardrails.** A presentation that wins attention by being less accurate, less plain or more alarming is never a winner. The comprehension gate, outside review and claim table apply first, unchanged. Publication authority, payments, sign-ins and passwords stay with the founder. Research selection, claim strength and conclusions are never tuned to performance. No test post may relax accuracy, voice, comprehension, independence or privacy rules; a sent post cannot be recalled.

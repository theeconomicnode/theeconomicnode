# Writing for a newcomer: what passed and what stopped readers (Dec 21, 2026)

Every writer brief and generator that produces public text (chart titles/subtitles/captions/alts, study titles, findings,
"In 30 seconds", posts, cards, emails, listings, feed and video text) follows this. The gate (tools/comprehension_gate.py)
needs 5 of 6 simulated newcomers to say a text back correctly with no phrase they cannot picture. First read of 284 live
texts: 11 passed. Almost every failure was one of the patterns below. `tools/newcomer_precheck.py` catches most of them
before the gate; run it on every draft.

**Enforced (founder, Dec 24, 2026):** every kind of public text needs a passing record for its exact wording, and the site build fails on a new or changed text without one (`content/comprehension-grandfathered.json` lists the Dec 24 backlog; AGENTS.md "Newcomer reader check"). Write for the first read: about 6 in 10 texts written under these rules still fail it.

## The eight patterns that failed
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
8. **A subset passed off as the whole.** Dec 25, 2026 (F23 outside review, three criticals): a finding sentence about a subset states the subset in the sentence (example: "whose change we could tell apart"), and chart text and alt text that carry the same figure say the same; a limit kept only in the next sentence or on the page does not count.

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

## Writers: draft variants, read them in ONE batch, keep the best (founder, Dec 21, 2026)
The read is noisy: near-identical wordings score 2 of 6 and 6 of 6, so a pile of near-copies only finds a lucky one.
1. For every text that needs a reading, draft 3 or 4 genuinely different wordings (founder, December 30, 2026; it was 5 to 12) from the
   patterns above. Vary the idea that leads, the plain word for the thing, and where the limit sits; do not just swap synonyms. When an
   optional text (a supporting post, an extra caption) has no clear idea to say, drop it instead of wording it more ways.
2. `python3 tools/reader_sim/variants.py build variants.json <folder>` pre-checks each variant with `newcomer_precheck.py` (a
   variant it rejects is dropped, so no read is wasted) and writes one set of briefs. Send ALL variants in one batch: one reader
   session per `batch_NNN.txt`, then the grader, then `short_tabulate.py tabulate <folder>`.
3. `variants.py choose variants.json <folder> --records <records>` keeps, per text, the best level. At the same level it takes the
   one with fewer misreads, then the simpler, then the shorter: one reader more or less is noise. It names any text whose best variant is only floor, borderline
   or fail. Draft a second round only when the readers point at a real problem (the same stop phrase, the same false belief), and fix that.
4. **Levels** (`short_tabulate.level`): **pass** = 5 of 6 say it back and nobody misreads (titles, subtitles and other short titles
   may have one misread). **floor** (posts) = 4 of 6, no misread: it may go out once its feed test passes and the outside review has
   no criticals, with no approval card (founder, Dec 21, 2026, 19:45Z); it is flagged in the gate output. A question line on an
   answer page has its own floor ("Question-line floor" below). **defendable** (captions, alts, posts and the question-list cards; Dec 25, 2026) = fewer than 4 of 6 but no misread: flagged, never blocks ("Round cap" item 5). **borderline** (captions, alts, findings and other texts
   that are not titles) = 4 of 6 or one misread: flagged, never blocks. **fail** = 3 of 6 or fewer, or a misread beyond that,
   or any title below 5 of 6: blocks. Below the floor a post's slot stays empty.
5. Each exact text is read once. An incomplete run (`RUN AGAIN`) is no read at all: send that brief again, never rewrite because of it. A failed variant is never re-read; write a new one.
6. `brief_rubric.txt` is a single-rater screen to fill by hand ({ITEMS}, {OUT}); it gives only a prior and never replaces the six-reader read.
7. A floor post is released, by adding its id to voice-released.txt, only after its outside review has no critical (check.py reports the review). The founder does not approve posts one by one (Dec 21, 2026, 19:45Z); releases are reported in normal updates.

## Answer texts (founder, December 23, 2026; the question and answer pages)

**How they are read (founder, December 23, 2026, card "Yes for answer pages"):** the card is read on its own, because it is shared on its own. "What the study found", "What it does not establish" and "How to interpret this finding" are read TOGETHER with the question, as one answer page (item kind `answer_page`, one read per page), because that is how a reader sees them. A word defined in one part counts as defined for the others on that page, but each part must still be true on its own. All four follow these rules. **Audience rule (founder, December 23, 2026, 22:09Z):** the target reader of an answer page is someone who knows a little about Bitcoin (has held some, knows roughly what a wallet, fee, block, coin and confirmation are), not a total newcomer. The page gate reads with that profile (`brief_short_little.txt`, used automatically for kind `answer_page`). The one-line intro stays. The card shared on its own, study titles and findings keep the total-newcomer bar.

**Governing rule (founder, December 23, 2026):** reader comprehension is assessed on the complete answer page in its published reading order, as four points: what was measured, what was found, what cannot be concluded, and what practical reading is justified. A reader need not understand every technical term. Individual sections are not required to pass comprehension independently. But every section must stay factually accurate, properly qualified and not misleading when read alone: no section may rely on another to correct a factual error or a materially misleading implication, and "What it does not establish" may never rescue a finding that misleads. So two checks stay separate: the page-level read (the gate) and a section-by-section fact review (unsupported claims, missing qualifications, unclear figures or units, wrong cause implied, dependence on another section). The evidence standard is not relaxed. The outside review and the founder's final look still happen before the flag is turned on.

Why: the 41 texts of the first answer pages took three rounds because they were shortened study sentences, not written for a reader who sees one sentence alone. Most failing reads got the claim right and stopped on a word they had not met ("block", "held", "an hour old") or on a sentence that carried the finding, its years and a limit at once.

1. **One idea per sentence, 25 words at most** (`newcomer_precheck.py`, kinds `answer_part` and `answer_page`). Split a long sentence in two instead of adding a clause.
2. **At most two figures or year ranges in a text.** The study page keeps the rest.
3. **The card holds the result plus at most one limit.** Every other limit goes to "What it does not establish". A what-if or a method detail belongs only on the study page.
4. **Define a Bitcoin word where it first appears in that text, with the glosses that passed:** block = a batch of payments; coin = one piece of bitcoin waiting to be spent; several keys = a shared lock; "an hour after it arrived", not "an hour old". Reuse the same gloss word for word.
5. **Never name "the link", "the gap", "the pattern" or "this" without saying between what.**
6. **Avoid the words that stopped readers:** point estimate, controlled for, network-wide average, fee rate, held (as in "bitcoin held"), coarse and fine steps, near the floor. The pre-check flags the first, second, third, fifth and last of these.
7. **Write the study's own short answer and "does not show" in the same pass, in one-idea sentences,** so an answer text is a cut of them and a fact review of the study covers the answer too.
8. **Order of work:** fact review first, then 3 or 4 wordings per text, then one batch read of all variants. Rounds: "Round cap and simplification rule" item 1.

**Question-line floor (founder, December 24, 2026, card "Which F113 question line should ship", then "that standard would be fine for the future"):** the question at the top of an answer page (item kind `answer_ask`, id `<qid>:ask`) is search wording that newcomers often cannot picture ("coins", "fees"), and twelve F113 wordings all failed the strict read. A question line therefore never blocks: a read below 5 of 6 (but at least 1 of 6 saying it back) is level `floor` and flagged, provided (1) the card and the page under it have non-failing records (pass or borderline) (`comprehension_gate.status` fails the line otherwise) and (2) the fact review of the page finds no critical (a manual step; the code cannot check it). The wording still follows the most likely search wording (Dec 23 rule), stays true to the study, and never names people as payers ("pay" misled readers). Study reader questions and titles stay strict. F113's line "How much of Bitcoin's fees come from the smallest coins?" is the first at the floor (1 of 6).

**Plain wording the page backs beats the method's exact wording (founder, December 24, 2026, card "Pick the wording for the three #159 video descriptions": he kept "costs more to use").** The outside reviewer blocked "using one costs more than it holds" because the study measures the extra fee of adding a coin to a transaction. Its wording ("adding one to a transaction costs more than it holds") was said back by 2 of 6 newcomers, twice; the plain wording by 6 of 6. So, for posts, cards, Shorts and video descriptions: when (1) the plain wording says what the page's own finding, short answer or "In 30 seconds" line says, (2) the text names what it is (a model, an estimate, a count of coins), and (3) the exact wording fails the newcomer read where the plain one passes, keep the plain wording. Answer the finding in `review.json` ("rejected: plain wording backed by the page; exact wording read N of 6; NEWCOMER-WRITING.md") and do not send him a card. The exact definition stays on the page. The posts reviewer's brief says the same (`tools/distribute/brief-posts.md`, the "plain compression" bullet).

**A founder's wording vote becomes a rule the same day (founder, December 24, 2026: "when i vote on things like this or give instructions it should get implemented into voice or not ask me future questions, you should be self improving").** When he picks a wording or settles a style point, the agent that asked writes the choice and its reason here (or in `distribution/VOICE.md` for voice, the reviewer's brief when the reviewer raised it) in the same pass, as an edit to the operative line, and adds a decision-log row. Later cases of the same kind are decided by that rule without asking. He is asked only for a new kind of choice, with options and a recommendation.

## New studies lead with the question (founder, December 28, 2026; going forward only)

Studies that open on or after December 28, 2026 (a study whose opening date is earlier, or that is booked or already drafted, keeps its title) lead the title with the fundamental economic question, and the test mechanism goes in the subtitle. The same question is the study's `card_question`, and `card_takeaway` (about 30 words) is set with it, or the standard card is drawn instead of the question card (`tools/cards/README.md`); these checks are manual, `release_check.py` does not enforce them. The question must stay honest: the study speaks to it and does not claim to settle it. It must pass the newcomer title test and the evidence-words rule, and the finding sentence keeps its strict form unchanged. Title limits still apply: the headline and the `search_title` are each at most 60 characters (`tools/release_check.py` `TITLE_MAX`), so a long question cannot be rescued by a short search title; the question itself must fit. Confirmed by the founder ("do it"). Never retroactive: no published, booked or already-drafted title changes.

## "record" or "blockchain" in titles (read test, December 26, 2026)

Two feeds of six search-style titles, 24 simulated newcomers per wording (12 per feed), three texts each way: the home search title, the "what can't it tell us" note title and the "which questions can the public record answer" note title. "Record" was tapped 10 times and "blockchain" 6; the reader's expectation matched the page 17 times against 12 (of 36). "Blockchain" was named as the word they could not picture by 8 to 10 of 12 readers on each title and was pictured as "computer code" or "a chain of computers"; "record" was pictured as a ledger or history, with some "hospital records" and "price history" reads. Rule: keep "record" ("Bitcoin's record", "public record") in titles and search titles; use "blockchain" only where a text defines it in the same clause. No title needed to change. Raw reads: project files status/record-vs-blockchain-dec26/.

**Founder override, December 31, 2026 (replaces the December 26 rule above, no further test asked):** write "blockchain" where the text said "Bitcoin's record" or "public record" in NEW public text (posts, cards, videos, titles, pages written from now on); sent and live texts are not rewritten. Keep it plain (no need to define it: founder, 18:23Z, "blockchain approved to use always"), and keep "records show amounts, not people" style limits in the same plain words with "blockchain" in place of "record".

## Post and card headlines lead with the most interesting finding (founder, December 31, 2026)

The bold line of a card, and the first line of a post, is the study's most interesting finding, in economic terms where the study has one (what happened to money, price or behaviour) and otherwise the single most interesting thing the data shows (founder: "or just the most interesting finding, you both figure it out"), with the study's own figure ("9 in 100 repeated amounts kept their dollar value; luck gives 3"). A study name, a technical observation ("a few extra amounts sat on round numbers") or a method detail is never the bold line; if the headline only makes sense with the study open, it fails. The data is the interesting part and the presentation must say why it matters. Founder, December 31, 2026, on a card headline: lead with the economic insight and support it with the precise evidence underneath; a headline may simplify when the body sentence and the limit line supply the context, and only has to avoid a materially false impression (example: "Repeated bitcoin transfers increasingly track dollars." over the 9-in-100 sentence). `tools/distribute/package.py` already refuses a discovery number with no figure (PR 1565); the rest is judged by the newcomer gate and the review.

## Approved words: the OK dictionary (founder, December 31, 2026)

The founder (December 31, 2026, 18:12Z and 18:16Z) approves single words that readers flag but that his readers know, and they go into `tools/reader_sim/approved-words.json`. The reader brief tells the simulated newcomers to treat each one as an everyday word, and the tabulator does not list a stop at only that word. Started with "quantum computer" (the threat to Bitcoin is widely known) and "signature" (what proves you may spend a coin). December 31, 2026, 18:23Z, after his review of the flagged-words list: also miner, fee, transaction, wallet, address, block, CC0/CC BY, RSS, halving, percentage points and "blockchain" ("enough people understand it; approved to use always", which also drops the define-it-once clause for "blockchain"). Everything else on the list stays flagged and is reworded, and misread cases (coins read as people) are fixed by wording, never approved. The no-misread floor, the read floor and the outside review do not change, and neither does the rule that a claim resting on a word says what it means for the reader.

When to ask him: only when one word is the main thing stopping a text (the same word named as a stop phrase in at least three readings or two different texts), after the two fix rounds. One-off stops and phrases ("fee price", "model") are fixed by rewording, not a card. The card is plain: the word, the sentence it sits in, what readers said it means, options (approve as everyday / keep rewording / replace with a plainer word) and a recommendation. His approval goes into the file with the message id, plus a decision-log row. Later texts using an approved word are not held for it.

## Never-generate phrasings (founder, December 31, 2026, 18:26Z)

Phrasings that readers took to mean something false are never approved as words and are kept out of generated text altogether: they live in `tools/reader_sim/never-phrases.json` (coins turned into people, "cost more in fees than they hold" read as lost or worthless, bigger coins read as safer). `writing_tells.py` warns on each, writers and card or post generators read the list before drafting, and a new phrase is added only from a recorded misread, with the plain wording that replaces it. "It depends on context" is settled this way: the word may stay, the misreading sentence does not.

## Misread triggers (from 16,380 simulated reads, December 23, 2026)

Why: a text can be understood by most readers and still be misread by some. `ledger/READER-READS.jsonl.gz` (research repo) holds 16,380 reads, 2,967 flagged `would_misread` (18% on average). The patterns below are the ones whose texts were misread far more often than that. They are checked before any reader sees a draft (`newcomer_precheck.py` misread triggers; the writer step is `WRITER-PROMPT-ANSWER.md`). People-word and "held back" ideas that seemed likely were measured too and are NOT rules: texts that name holders misread 2%, texts with "hide / held back / pushed" 11%.

| Trigger in the text | Misread rate | Do this instead |
|---|---|---|
| "big", "giant" or "largest" coins | 36% (n=1,092) | "coins of 100 bitcoin or more", and "coins, not people" in the same text |
| verbs of choice or behaviour: favored, preferred, liked, busiest, acted, traded, waited, decided | 27% (n=576) | say what was counted: "appeared more often", "were spent more often" |
| "payments in dollars" | 35% (n=168) | "amounts that were round dollar figures (like $20)" |
| a percent or "about N more" with no base | 38% (n=144) | "N more in every 100 <what was counted>" |
| turnover, multiple, ratio | 35% (n=216) | "was spent N times as often" |

The reads also show three misreads no word list catches, so the writer step asks for them by name: a coin-level fact heard as a fact about people ("coins were spent after an hour" heard as "people waited an hour"), a measure heard as safety or intent (a lock with several keys heard as "more secure"), and a hint heard as a result.

## Round cap and simplification rule (founder approved Dec 22, 2026)

Wording work has a limit, so a sentence cannot loop for hours. It applies to every writer of reader-facing text.

1. **At most two fix rounds per text** (founder, December 23, 2026, 20:39Z; 3 or 4 wordings a round, one batch of reads each): a text that fails its first read gets up to two rewrites, each re-read. After that, use the best text that is true and has no misread, even if it is only borderline (4 of 6), and flag it. **Study titles and findings stay strict** (5 of 6 and no misread beyond the title limit) and get at most 3 read rounds.
2. **At most 2 outside-review rounds on settled wording.** Rebuild posts once per round, only after the page wording is settled. A critical that survives round 2 goes to the founder with the two best candidates; the best text readers pass goes out meanwhile, with the remaining critical flagged.
3. **Simplify before rewording.** Headline sentences (title, finding, discovery card, 30-second bullets) carry no year ranges and few figures; the exact figures stay in the short answer, charts and tables. Define at most one term per sentence.
4. **A repeated stop phrase is removed**, not reworded around, when two rounds in a row show the same one.
5. **Defendable test for captions, alts and posts (founder, December 25, 2026, 15:32Z, card "Which simpler scoring rule should replace the multi-round newcomer reads?", chose "Defendable test"):** a chart caption, a chart alt, or a social or thread post needs ONE read of 6 with 0 misreads, and the text must be true and backed by the page; the limit may sit on the page or in the link, so a read that drops the limit but misreads nothing passes. Level `defendable` (`short_tabulate.level`: 0 misreads with fewer than 4 of 6 saying it back; 4 of 6 or more keeps its usual level): flagged, never blocks, records carry a note citing this rule. Writers confirm "true and backed by the page" by hand (the code cannot). It extends the Dec 23 tweet rule (PLAYBOOK 7b) to captions, alts and threads. **Optional supporting posts (content bank) need at least 3 of 6 as well** (founder, December 30, 2026): one below that is dropped, not rewritten (`check.py`, PLAYBOOK 7d). **Titles and finding sentences stay strict** (5 of 6, no misread beyond the title limit, 3 read rounds), and so do the outside review and the method and fact reviews. Every rule stops at two fix rounds; a text with a misread after round 2 ships only as its best true wording and is flagged.
5. Write subject first, past tense with the years measured, and name the periods compared in any "highest" or "most" claim.
6. Budget: about 40 texts read per study for page wording; ask before going past it.

Why: F12 used 23 texts (138 reads) in four rounds on Dec 22, with the same stop phrases ("miners", "5.3 times", year ranges, "bitcoin moving") coming back each round. The table is in project files research/study-F12/F12-page-wording-attempts-2026-12-22.md.

## Three speed rules (founder, December 23, 2026)

Standing for every thread and writer of reader-facing text.

1. **Run reads in parallel.** Start every reader batch of a job at once, one fresh session per batch (about 20 texts, 6 readers each) and one per grading batch; never run batches one after another. Writers draft all variants of all texts first, then launch every read in a single step. (Dec 23: 23 reader sessions plus 7 graders took about 5 minutes for 8 study bodies and 121 variants.)
2. **Two fix rounds per text** (founder, December 23, 2026, 20:39Z: "allow 2 rounds always"; it was one). The numbers are in "Round cap and simplification rule" item 1 above, the one place they are set.
3. **Review when written, not at the slot.** Every new or changed public text (study text, page, note, glossary entry, email, post, video, caption, card) gets its whole chain (precheck, newcomer read, outside review, chart check) in the same job that writes it, never later when its release slot nears. A text with an open step is not released.

## Story toolbox (optional tips, founder approved Dec 25, 2026)

For narrated videos, threads and posts. These are tips only: no check, gate, reader test or reviewer rule depends on them, and every line a tip produces must still pass the defendable test above (true, backed by the page).

1. **Open on the finding or the change** (the 5-second moment), and **end on the strongest number**. No wind-down line after it.
2. **In threads, join parts with "but" or "therefore"**, never "and then". Each post should follow from the one before it.
2b. **In Shorts with more than one point, the same "but" or "therefore" link** (Dec 28, 2026): choose page sentences that follow from the one before; never reword one to add it. PLAYBOOK 12b has the pacing check (a visual change at least every 10 s) and the retention-overlay step.
3. **In narrated videos, raise the question early and answer it at the end** (an open loop).

4. **Keep one odd, true detail.** Pick the one specific fact from the data that a reader would repeat to a friend (a single number, date or comparison), and keep it in the text instead of a general statement.
5. **Plan, then break it, only when the record shows it.** If the frozen protocol set a prediction or test in advance and the result differed, say what was set, then what happened, in that order. Take the wording from the protocol; never write "we expected" unless it is recorded there.
6. **Open on the contrast, when the data holds it.** If the finding is a real reversal (one measure rose while another fell), start with the two facts side by side before any background.

Not adopted: in medias res, story spine, story circle, hero's journey, customer-as-hero and kishotenketsu. They are built for personal or brand stories and push toward drama and overclaiming.

Also not adopted, from a ten-tip "elite storyteller" carousel the founder shared on Dec 26 (its tips on starting near the end, "but/so", the odd detail, plan then break it, slowing down at the peak and opening on the opposite of the ending are covered above): lead with a personal story, show the danger early as a personal story, quote someone else's clever line, and tell the story behind what you sell. They need first-person anecdotes, named people or a founder story, which we never write or invent. Its recall and save figures are second-hand and unverified, so we do not quote them.

## AI-sounding patterns (optional tips, founder asked for suggestions Dec 25, 2026)

For every kind of public text. These are tips only, like the story toolbox (the ones that can be matched by pattern are now checked, warn-only, by `tools/writing_tells.py`: see "Writing tells (checked)" below): no gate, reader test or reviewer rule depends on them, `distribution/VOICE.md` is unchanged, and every line a tip produces must still be true and backed by the page. Source: a ten-card "signs your posts sound like AI" graphic the founder shared; we do not quote its statistics (one unverified source).

1. **"Not just X, but Y" and "rather than merely".** Say what it is, then stop. Search a draft for "not just", "not simply", "not merely" and "rather than"; delete the first half of the sentence.
2. **Empty feel-good adjectives** (dependable, practical, meaningful, powerful, robust). Swap each for the number, place or fact it stands for.
3. **"This matters because".** Don't announce importance; show the consequence in the next sentence.
4. **A last line that repeats the opening** on short posts. Stop when the point is made.
5. **Removing em dashes alone does not remove the AI sound.** Fix the sentence shape, not the punctuation.

Not adopted: first-person "I" openings, drafting from voice notes, named people and places, and restoring brackets or exclamation marks. We are an anonymous institution: we never invent anecdotes, never identify private people, and the house voice is already set.

## Writing tells (checked, founder approved Dec 27, 2026)

Source: two card series the founder shared (six cards by Jay Yang on filler, the flip, specifics and saying it aloud; a 19-card storytelling series). `tools/writing_tells.py` is a free script (no AI call, no reader round) run by `build.py --check` over the built English pages, study.json reused fields, queued posts, content banks and narration transcripts. Review records, protocols, old versions and translations are skipped. `python3 tools/writing_tells.py --text "..."` is the writer's pre-check; `--all` lists every hit; `--counts` gives one line per text. `distribution/VOICE.md` is unchanged (edits to it need the posts reviewer eval), and no reader test, gate or reviewer rule depends on this check.

**Warn-only.** Every hit prints as a warning. FAIL-level hits (the flip and a short banned list) fail the build only with `TEN_STRICT_WRITING_TELLS=1`; nothing sets it yet. Published and translated pages are never edited for a hit without a cost estimate to the founder (an English edit restarts every translation review).

| Idea | Already covered before | Added |
|---|---|---|
| Filler (just, really, truly, very, genuinely) | not checked | WARN `filler` (not "just under", "very large/calm" size classes) |
| Buzzwords (delve, unlock, elevate, leverage, seamless) | not checked | FAIL: delve, seamless, "to leverage"; WARN: unlock, elevate, other leverage |
| Setup phrases ("here's the thing", "the truth is") | not checked | FAIL for those two and close kin; WARN for "let's be honest", "the reality is" and similar |
| The bare word "thing" | not checked | WARN `bare-thing` |
| The flip, "It's not X, it's Y" and a full sentence plus a verbless "Not X." | tip only (item 1 above, "not just X, but Y"); PLAYBOOK rule 9 bans telegraphic fragments in posts, unchecked | FAIL `flip`; WARN `not-just` |
| Be specific: vague claims | EVIDENCE-WORDS (evidence boundary) and standalone_check (scope) cover other cases; the tip on empty adjectives (item 2) is unchecked | WARN `vague`, WARN `adjective-for-number` (huge, enormous, bad... in a sentence with no digit) |
| Summary closers and generic morals | story toolbox item 1 (no wind-down line), a tip | WARN `closer`; WARN `restating-closer` (last sentence of a paragraph repeats the one above it) |
| Say it out loud: fragment stacks, trailing modifiers | not checked | WARN `fragment-stack` (3 or more verbless sentences in a row), WARN `trailing-modifier` (", with examples", ", and why") |

Not added from the storytelling series: withholding the answer and curiosity gaps (they conflict with finding-first and the stand-alone title rule). Already covered there: open on the finding or change, end on the strongest number, "but" or "therefore" (story toolbox).

## Writing frameworks (optional tips, founder asked Dec 27, 2026)

For studies' plain layers, posts, threads and narration. Tips only, like the sections above: no check, gate, reader test or reviewer rule depends on them, `distribution/VOICE.md` is unchanged, and every line a tip produces must be true and backed by the page. Source: ten "writing frameworks" cards the founder shared.

1. **One spine.** Before drafting, write the one claim the whole piece serves (for a study, its finding sentence). Cut any paragraph, post or slide that does not carry it. It is the finding-first rule applied to the draft.
2. **Specificity ladder.** When a sentence is general ("fees rose"), climb it: how much, when, compared with what ("fees were 36% higher in 2016 to 2024"). Stop at the number a reader could repeat. The writing-tells check flags the vague and adjective-only versions.
3. **Bookend, only with new information.** A last line may return to the opening number or image if it adds something the reader did not have (the limit, the next question). A closing line that restates the sentence above it is flagged by the writing-tells check as `restating-closer`.

Already covered above, so not repeated: before and after and the zoom from wide to narrow (open on the contrast, "Reading order" layers: finding, 30 seconds, then detail), open loop (story toolbox item 3, narration only).

Not adopted: in medias res (invents a scene; already declined), problem-agitate-solve (the "agitate" step sells worry and breaks the no-hype and no-advice rules), rule of three (it pulls in a padded third item to fit the rhythm; list what the record shows, however many), and old way versus new way (it claims a replacement, which an association study cannot).

## Story cards: what we use (founder approved Dec 28, 2026, "yes do that")

Source: a 20-card storytelling deck the founder shared. Tips only, like the sections above: no check, gate, reader test or reviewer rule depends on them, `distribution/VOICE.md` is unchanged (no reviewer eval, no bank restamp: this file is not in `bank.standard_hash`), and every line a tip produces must still be true and backed by the page. Where a card is already covered above, it points there instead of repeating. Each example is our own published wording. Checked against the voice guide, EVIDENCE-WORDS, the standalone test, `tools/writing_tells.py` and the Dec 20 social rules S1-S13 (S1, a comparison before the finding, still decides a post's first line; "start in the middle" applies when no comparison passes the reader read).

**Adopted**
1. **Start in the middle** = open on the finding or the change, never on background. Same as "Story toolbox" item 1; not a scene, which we never invent. Example (discovery sentence of the big-coins study): "54 times as often in 2014-19, 6.5 times in 2023-25" opens the page; how coins were grouped comes after.
2. **Stakes: say early what a reader loses if the number is wrong,** as a plain "if you read..." line, never a warning. Before: "This matters because spending patterns are important." After (small-coins study): "If you read that bitcoin is being spent less than ever, ask whether the coins simply got older."
3. **Show, don't tell: one concrete number beats an adjective.** Same as the specificity ladder under "Writing frameworks" item 2. Before: "about two thirds of existing bitcoin was spent in a year". After (a published correction): "about 63 of every 100". Also "21% in 2016, 39% in 2025" in place of "coins got much older".
4. **Open loop and foreshadowing: state the question early, answer where you promised, and in a post or thread never more than two lines later.** The answer is never withheld (the "curiosity gap" stays not adopted above). Example: the small-coins page asks "Is bitcoin spent more or less than it used to be?" and the finding sentence, one screen down, answers it in 2023-25 terms. Narration keeps item 3 of the story toolbox.
5. **Full circle = bookend,** already "Writing frameworks" item 3: return to the opening only with something new. Example: that page opens on "spent less than ever?" and its "for you" line returns to it with the one thing to check (did the coins get older), not a repeat of the opening.

**Adapted**
6. **But and therefore** (story toolbox item 2): "but" for a turn in the data, "so" or "therefore" only for a step the study shows. Fine: "Lately the difference has shrunk, but over twelve years big coins were spent more often." Not fine: "Coins got older, so bitcoin is spent less", when the page says "the reason is unsettled". A result with no tested cause takes "and" or a period.
7. **Reversal and the fair twist:** only when a result truly contradicted what the protocol set in advance or what the data first showed; same test as story toolbox items 5 and 6 (take the wording from the protocol, never "we expected" unless recorded). Example kept: "After 2022 the coin sizes moved toward each other, and not only at the top." Never manufactured, never as a headline hook.

**Not adopted**
- **One person, not a million:** we never invent or identify people. One concrete coin or transaction does the same job, if a study shows it.
- **Ticking clock and red herring:** artificial urgency and hidden facts break the honesty rules.
- **Unreliable narrator, frame story, rule of three:** fiction devices (writing tells already flags repeated triples; see "Writing frameworks" not-adopted list).
- **Story circle, man in a hole, want and need, bomb under the table, Chekhov's gun:** narrative shapes and stagecraft that do not fit evidence-first pages. Their useful part (a question raised early and answered; the one detail worth keeping) is already covered by items 4 above and story toolbox item 4.

## Video and post packaging (optional tips, founder approved Dec 26, 2026)

For video titles, thumbnails, narrated videos, Shorts and post graphics. These are tips only, like the two sections above: no check, gate, reader test or reviewer rule depends on them, and every title or line a tip produces must still be true, backed by the page and no more conclusive than the finding. Source: four pages of notes on a popular video maker's methods that the founder shared.

1. **Test every title on one question:** would a curious person, with no stake in Bitcoin, want to read or watch this? It is the two-reader test in one line.
2. **Give the payoff in the first 5 to 10 seconds.** Say the finding at once, with no greeting, no "in this video" and no wasted words.
3. **One subject per graphic, readable at a glance.** One number or one comparison; if it needs a second look to parse, simplify it. (The card rules in `tools/cards/README.md` still decide layout.)
4. **Read retention after each upload.** Once YouTube shows where viewers drop off, cut or tighten that kind of passage in the next narration.
5. **Take the critique and apply it.** A review or a reader comment that names a dull or unclear part is used in the next piece, not argued with.

Not adopted: extreme titles and thumbnails (they push a claim past its evidence), dropping an idea because its thumbnail is weak (research value picks our studies, never packaging), and mystery or puzzle hooks (we lead with the answer).

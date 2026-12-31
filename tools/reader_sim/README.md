# Reader simulation

A reading test with simulated newcomers (founder decision, December 20, 2026). It answers three questions about a piece of reader-facing text before a person sees it: where do people who know nothing about Bitcoin stop reading, can they say back what it found, and do they leave believing something it did not show?

It is a simulation: AI readers playing a role. Read the direction, not the decimals. It does not replace the fact review, the outside methods review, or a human editor's approval.

## What it showed (study #6, 12 versions, 144 reads, and five readers on each of the six studies)

- Newcomers read about 500 to 650 words of an article, whatever its length. What sits after that is not read.
- Changing the order alone did not help. A shorter, plainer article in the new order did: readers who reached "What this means for you" went from 0 of 12 to 10 of 12, and the wrong belief the page warns against became rarer.
- Readers stop at dense chart notes, at method paragraphs, and at any phrase they cannot picture ("beyond chance", "for the amount held", "slower than trend"). A worked example ("picture 100 amounts") helped more than a definition.
- Removing the "In 30 seconds" box raised wrong beliefs. Its last line, "What it doesn't show", does real work.
- Question headings and cliff-hanger lines made no clear difference.

The rules that follow from this are in `distribution/READING-ORDER.md` and `tools/STUDY-PACKAGE.md` ("Article order"); `tools/release_check.py` checks the order ("reading order").

## When to run it

- Every new study article, before its preview goes to the human editor (after the mechanical checks, alongside the outside reviews).
- A published article whose layer 1 is rewritten.
- A new or rewritten entrance page (home, Start here, Research, About, Subscribe), a new chart with its title and note, and a batch of social posts: same method, with the text file holding the page, the chart's text, or one post.
- Comparing two versions: give both to the same readers (same seed).
- Methods notes and guides: test them with the readers-with-background panel (`brief_expert.txt`, `expert_panel.py`), not the newcomer brief. In 90 newcomer reads on December 20, 2026 the notes stayed at 1 to 3 of 6 "written for me" whatever the opening, while readers with background got what they came for and trust never fell. Newcomers meet the same ideas in each study's "What it doesn't show" and in the glossary.
- The email journey (sign-up box, welcome email, weekly email, the next one): the brief and both test texts are in project files `audits/notes-email-journey-2026-12-20/sim/` (`brief_journey_*.txt`). Rerun it when the box, the welcome email or the weekly email's layout changes.

## How to run it

1. Text as the reader sees it. For a page: build the site, open the page at phone width, and save the visible text of layer 1 (closed layers removed) to `<folder>/<version>.txt`. For a chart: its title, subtitle, labels, note and source line. For a post: the post.
2. Readers: `python3 tools/reader_sim/personas.py --n 12` (fixed seed, so the same twelve every time; change the seed for a fresh draw).
3. One fresh AI session per six readers and version, with the brief filled in: `brief.txt` for an article, `brief_page.txt` for an entrance or navigation page (links in [square brackets]; {ARRIVE} says how the reader got there), `brief_post.txt` for posts as a feed (up to four unrelated posts in one file, each with its picture file named) and `brief_chart.txt` for chart images as a phone shows them. For an article that is `brief.txt` ({READERS}, {PAGE}, {OUT} = `<folder>/out_<version>_<group>.json`). A fresh session each time: a session that has seen the study, another version or these rules is not a newcomer. A mid-tier model is enough.
4. `python3 tools/reader_sim/tabulate.py <folder>`.

## What counts

- **Blocks the preview:** a majority of readers cannot restate the finding; or more than a third leave with a wrong belief about the main finding (who, why, intent, people instead of coins or amounts; read their say-backs, the flag alone is noisy); or fewer than half reach "What this means for you".
- **Fix when cheap:** a phrase named by three or more readers as the one that cost them most gets a worked example, a plain replacement, or moves to "Methods and full results".
- **Not a target:** finishing the page. Most newcomers will not, and the article must work for the 600 words they do read.

Never let a fix change a number, widen a claim or drop the "What it doesn't show" line. After fixes, an independent fact review compares the new text with the study's own figures.

## Pages, posts and charts (December 20, 2026)

The same twelve readers were run on the home page and thirteen other pages, on 27 unsent posts and on the twelve article charts, then on reordered or reworded versions. What held up is written as rules in `distribution/READING-ORDER.md` ("Charts", "Social posts", "Entrance and navigation pages"). For these, what counts is: on a page, how many readers tap something and whether they can say what the page is; on a post, how many stop scrolling and whether the say-back is right; on a chart, whether the say-back is right and where it came from (title, shapes or note).

## Posts and short videos: test in the same feed (December 20, 2026)

A post's result depends on its neighbours. In the social voice audit the same post stopped 12 of 12 readers in one feed and 2 of 12 in another, where every other post also opened with a comparison. A reader stops at one or two posts of four, so stops are a share of attention inside a feed, not a property of the post.

1. Never compare a feed of old wordings with a feed of new ones. Put the new wording of one finding and the old or a plain-statement wording of other findings in the same feed, and rotate, so each wording meets each finding once (a Latin square: four findings, four feeds).
2. `brief_post.txt` for newcomers; it also asks who the account sounds like, three words for the writer, whether they would follow, and which words read as fine print. `brief_post_savvy.txt` for the Nostr wording: six fixed readers who know Bitcoin, asked whether it talks down to them, which words are loose and whether it told them anything new. `brief_video.txt` for Shorts and vertical videos, written out as a storyboard (what is on screen and what the voice says, second by second).
3. A new wording passes when it beats the plain statement in the same feeds and leaves no more wrong beliefs. Read the say-backs: the flag is noisy, and the real wrong readings are amounts turned into people and coins turned into holders.

What it showed and the rules that follow: `distribution/READING-ORDER.md` ("Social posts"), `distribution/PLAYBOOK.md` 7f and 8.

## Titles (December 20, 2026)

A title is tested inside a list, because that is how it is met: on the Research page, in search results, in a feed. `brief_title.txt` shows six titles to six readers; {TITLES} is the list as `T1: …` to `T6: …`, and {FINDINGS} gives, per title, one sentence on what the article found, for the observer part only.

0. Fact review first (December 21, 2026): an independent reviewer reads each version against the study's measure and `distribution/EVIDENCE-WORDS.md`. Only versions that pass go into a list; the test measures pull, never accuracy.
1. Write five versions of the new study's title. Put each in its own list, beside the current titles of five published studies, in a shuffled order. Give each list to both reader groups (twelve readers).
2. Read three things per version: how many of twelve would tap it, the word readers name as the one that put them off, and what they expect the article to say.
3. A version counts as better only when it wins in more than one list: taps are relative, since a reader taps one or two titles of six, and the same title can move a lot beside different neighbours. The observer's "expect_ok" flag is noisy; read the expectations.

What it showed on the six published studies, and the rules that follow, are in `distribution/READING-ORDER.md` ("Titles"). The wording rules from the larger test of 68 study ideas are in the same file ("Reader questions and title wording"); the tool for that test is the question screen in the research repository (`tools/ranking/question_screen.py`). The test never overrides the evidence boundary: the title most readers tapped was a question about what people think, which the study cannot answer, and it was not used.

## Voice read (December 20, 2026)

The stop-point test shows where readers leave and what they wrongly believe. The voice read asks how the writing sounds and whether a reader would come back: three words for the writer, what it sounds like (a curious person, a textbook, a company, a lawyer, a news site), the sentence that read as fine print, whether they would read another article or subscribe, and what they would recognise again. `brief_voice.txt` is for the twelve newcomers ({READERS} from `personas.py`), `brief_voice_pro.txt` for a fixed panel of six professional readers; the text file is the article top as far as most people read, about 600 words. Run both on every new study beside the stop-point test, one fresh session per brief.

What counts: a sentence three or more readers mark as fine print is cut or moved if it is not a limit about this finding; "a textbook" from most newcomers means the opening starts with a general statement. Simulated newcomers almost never subscribe after one article, so compare versions, not levels. The rules that follow are in `distribution/READING-ORDER.md` ("Voice" and "House voice for the article").

Pass marks (founder, December 20, 2026, after the writing audit). The newcomer voice read of a new or rewritten article passes when at least 10 of 12 say the finding back correctly, at least half hear "a curious person", at least half would read another article, and, in the stop-point test, no more readers leave with a wrong belief than on the version it replaces. An article that misses a mark is rewritten once and read again; if it still misses, the preview goes ahead with the result stated. Warmth, trust and "would subscribe" are reported and carry no mark.

The yardstick. `yardstick.txt` is a fixed text that is not ours and not about Bitcoin: a warm personal-finance post, written for this purpose. Run it through `brief_voice.txt` in the same batch as the article. On the twelve readers it scored 3.8 of 5 for warmth, 12 of 12 "a curious person", 8 of 12 would read another and 3 of 12 would subscribe. That is the top of this scale, so nobody should promise 8 of 10 on warmth, return or sign-up for a study article. If a batch scores the yardstick far from those figures, the batch is off and is run again.

Always rerun the current version in the same batch as the new one. The same text read in two batches differed by several readers on some measures.

`python3 tools/reader_sim/voice_marks.py --voice <voice out files> --new <stop-point out files, new version> --old <stop-point out files, version it replaces>` prints the four marks; give every file of a version, so all twelve readers count. Without the stop-point files the fourth mark reads NOT CHECKED and the article has not passed.

## Expert panel (December 20, 2026)

The newcomer readers test the article. The expert panel tests the two closed sections, "Methods and full results" and "Research materials, code and data", and whether the article's numbers survive a comparison with them. Five fixed readers (`personas.py --experts`): a monetary economist checking a citation, a quant who wants to rerun the study, a data journalist on deadline, a journal referee and a Bitcoin protocol developer.

What it showed on the six published studies (30 reads): every expert stayed past the first 90 seconds, each naming the "For specialists" line; trust then stopped at 3 of 5 in 28 reads. The reasons were the same on every study: figures that did not reconcile between the article and the deeper sections (43 of 120 tried), a second hand-written citation that disagreed with the first, the sample size and the interval spread through a dense paragraph, data and code under an "Audit trail" heading, and nobody to hold responsible. The rules that follow are in `tools/STUDY-PACKAGE.md` ("Expert layers") and `distribution/READING-ORDER.md` ("Numbers an expert will check"); release check 33 warns on what a program can see.

How to run it, for every study before its preview goes to the human editor (after the newcomer run):

1. `python3 build.py`, then `node tools/reader_sim/page_dump.js <slug> <folder>/<label>.txt`: the whole page as text, with the closed sections and blocks marked as closed.
2. `python3 tools/reader_sim/expert_panel.py briefs <folder>/<label>.txt <folder> --study <label>` writes five filled briefs.
3. One fresh AI session per brief, on the strongest model (these readers must be able to do the arithmetic): "Read the file <brief> and follow it." A session that has seen the study, its protocol or these rules is not an outside expert.
4. `python3 tools/reader_sim/expert_panel.py tabulate <folder>`.

What counts:

- **Blocks the preview:** a figure an expert could not reconcile between the article, a table and the deeper sections; or one of the seven basics (method, sample size, headline number with interval, what was set in advance, limits, data and code, how to cite and who is responsible) "not found". Check every claimed mismatch against the page before acting: a simulated expert can misread, and a correct number that looks wrong needs one explaining sentence, not a change.
- **Fix when cheap:** a term three or more experts did not know; the place where three or more left.
- **Not a target:** the trust score. The simulated experts cluster (nearly all gave 3 of 5 and about twelve minutes), and an unnamed author and AI review set a ceiling that structure does not lift. Count concrete finds, not scores.

A fix never changes a finding or a number. A change to a published article sentence is a new version with the founder's approval.

## Coming back, signing up and who answers (December 20, 2026)

Four more instructions, from the return, sign-up and trust audit (61 sessions, 357 reads; rules in `distribution/READING-ORDER.md`, "Coming back and signing up").

- `brief_return.txt`: one article with a sign-up box at a set place (write the box as a part that starts with "▣"). {WHO} says who the readers are (for our pages: "None has ever owned, bought or studied bitcoin; each knows only that it is 'internet money whose price goes up and down'."), {NEXT} is the title of the link the same friend shares a week later.
- `brief_three_articles.txt`: the tops of three articles from the site, as shared over three weeks, in one file.
- `brief_trust.txt`: an article top, for newcomers: who do they think is behind it, and which phrase raised or lowered trust.
- `brief_trust_expert.txt`: an excerpt (page top, the opening of the materials layer, what About says) for the five experts in one session with a top model. {EXPERTS} from `personas.py`.

**What these can judge:** whether readers reach the box, whether they would tap next week's link, whether they recognise the site at the third article and by what, which phrase raised or lowered trust, and whether an expert finds who is responsible and how to complain.

**What they cannot judge:** how many people sign up or come back. With an honest instruction ("most people never give an email address") sign-up was 0 to 1 of 12 and "come back by themselves" 0 of 12 on every version, and a warm personal-finance text with the same box scored the same. An instruction that starts the reader at the box gives 4 or 5 of 12 instead, which measures the instruction. So never report a simulated sign-up or return rate as a forecast, never choose a wording by it, and never set a target for it. Those are judged by real counts: the weekly subscriber row and the monthly report's "Return and sign-up" section.

Always run the current page in the same batch as the new one: the same page scored differently between batches.

## Search and AI answers (December 20, 2026)

Two more briefs test whether people and assistants can find a study and quote it with its limit.

- `brief_search.txt`: simulated people (newcomer, journalist, economics student, bitcoiner, skeptic, a long-prompt assistant user) search the study's three `search_card` queries. Read: does the site appear, which outside source answers instead, what makes a result clickable. On December 20, 2026: 0 of about 55 searches showed the site, including exact titles; outside sources (BitMEX 2020, Glassnode, two 2026 arXiv papers, Zenodo) answered instead. Run at release, +14 and +60 days; record the top five in `monitor/search-demand/serp-checks.json`.
- `brief_ai_quote.txt`: an assistant is sent to the page and asked a trap question. On December 20, 2026 all six studies kept their limits, with `ai-context.md` the most reliable route. Run at each release preview and after a change to a title, description, `quote_line` or `ai-context.md`.

The search tool is one engine, not Google or Bing. Fill every persona placeholder before sending.

## Shorts, narrated video and podcast (December 20, 2026)

The video and audio audit (35 sessions, 840 reads) used the same rule: mix old and new forms in the SAME feed, rotated so each form meets each finding once. Videos and episodes are written out as scripts (what is on screen, what the voice says, second by second; a podcast as its transcript with a time stamp on each paragraph).

- `brief_video.txt` (Shorts, 20 to 60 s) and `brief_video_savvy.txt`; `brief_video_long.txt` and `brief_video_long_savvy.txt` (the narrated YouTube video); `brief_audio.txt` and `brief_audio_savvy.txt` (a podcast episode: listing line, then transcript).
- Read: still watching after 3 s (Shorts) or 10 s (video); say-back right; wrong belief (coins read as holders, amounts as people); seconds watched or minutes listened; who finished; the AI-voice reaction; words lost by ear; would follow or subscribe. Savvy: new to them, talks down, imprecise.
- A new form passes when it beats the current one in the same feeds with no more wrong beliefs, and the limit line plays within the first 40 seconds. A notice or title card as the first thing seen or heard did worse than anything else tried (3 of 24 stayed).
- What it showed and the rules: `distribution/PLAYBOOK.md` 12b (Shorts, two cuts, podcast opening); project files `audits/video-audio-audit-2026-12-20/`.

## Newcomer comprehension gate (founder, December 21, 2026)

Word and rule checks passed a chart title no newcomer could read ("extra spending of hour-old coins was about 7 times smaller by 2022–25"). So no short public text merges or publishes without a record that six simulated newcomers read it on its own and understood it.

**What is gated.** Every short text that travels alone: per chart its title, subtitle, caption, alt text and search title; per study its title, finding sentence, short answer, reader question, search title and each "In 30 seconds" bullet; on the whole site each page's opening paragraph (lede) and each glossary entry's first line. `tools/reader_sim/short_items.py collect` lists them in `items.json` as `{id, kind, text, intended_meaning, sha256}`; `intended_meaning` is what the text is meant to say (the chart's caption or the study's finding; the page's purpose), for the grader only.

**How to run it.**
1. `python3 tools/reader_sim/short_items.py collect --out <folder>/items.json` (add `--study studies/<slug>` for one study; the whole site needs `python3 build.py` first so generated pages count). Then `python3 tools/reader_sim/short_items.py briefs <folder>/items.json <folder>`: up to 20 items per `batch_NNN.txt`, charts first, the same six fixed readers as `personas.py --n 6`, `brief_short.txt` as the template. Answer pages go in their own batches, for readers who know a little Bitcoin (`brief_short_little.txt`); the two audiences are never in one brief. Use an empty folder for each run. Only texts without a passing record for their current hash need reading: pass `--only-missing` (below) or give the missing items.
2. One fresh AI session per brief ("Read the file <brief> and follow it"), which writes `out_batch_NNN.json`: per reader and item a `say_back` (one sentence), whether it was `guessed`, a `stop_phrase` (the exact words they cannot picture, or empty) and `would_misread` (a hint for the writer since December 30, 2026; it no longer decides). A mid-tier model is enough; a session that has seen the study, the intended meanings or these rules is not a newcomer.
3. `python3 tools/reader_sim/short_tabulate.py grader <folder>` writes `grade_batch_NNN.txt`. A SECOND fresh session per grader brief gives each say-back two separate judgements (`grade_out_batch_NNN.json`): understood (correct, partly, guess or wrong; a lucky guess does not count) and misread (true with the reader's own words that show the false belief, or false). Code never judges a say-back.
4. `python3 tools/reader_sim/short_tabulate.py tabulate <folder>` merges the result into `content/comprehension.json`, keyed by the text's sha256: `{id, kind, profile, level, passed, readers_ok, n, would_misread, reader_flags, date, stop_phrases}`. A reader is OK when their say-back was graded correct and is not a misread; **an item passes when at least 5 of 6 readers are OK.**

**What it blocks.** `python3 tools/comprehension_gate.py studies/<slug>` (or `--all`) recomputes each item's hash and fails any without a passing record for its current wording; `--warn` reports without failing (rollout). Release check 37 "newcomer comprehension" runs it for each study: FAIL for a study dated from December 22, 2026, WARN for older ones until their next version (`TEN_COMPREHENSION=warn` downgrades while records are written). `build.py --check` runs it for the whole site as a WARN only. Test: `python3 -m unittest tools/test_comprehension_gate.py`.

**A failed item** is rewritten in the words of its stop phrases and the wrong say-backs (worked example, plain replacement) and read again; changing one word changes the hash, so every edit needs a new reading. A fix never changes a number or widens a claim; fact review follows as for any rewrite. The gate measures whether a newcomer can say the text back, not whether it is true, not how it sounds, and not sign-up or return.

Rule for repeat reads (Dec 21, 2026): ONE read per exact text decides it. The simulated readers are noisy (the same text scored 5 of 6 on one read and 2 of 6 on another), so a text is read again only after its wording changes; tabulate never lets a later read replace an earlier passing record. A link-only part of a post ("The study, with its data and limits: <link>") carries no claim and is not read (short_items.post_text).

Lessons from the F17 rereads (Dec 21, 2026): a text can be tested in several wordings at once by giving each candidate its own id suffix in `items.json` (the record is keyed by the text's hash, so only the wording that is adopted counts). Readers stop at words that name a comparison without saying what it is ("than expected", "another way", "spike"); a chart title that restates the subtitle's unit passed 6 of 6 where a title built on "spending pattern" scored 0 of 6. One read per exact text still decides it.

Grader rule (Dec 21, 2026, for the whole gate): the intended meaning is the plain main point plus its limit. A say-back is correct when it holds both in everyday words; technical qualifiers are not required and a hedge that matches the text's own hedge is correct. Partly = the point or the limit is missing, vague or overstated (a hint turned into proof). Written in brief_grade.txt before any grading.

Short-title rule (founder, Dec 21 18:36Z): chart titles, chart subtitles, chart search titles, study titles, study search titles and reader questions pass with 5 of 6 correct and at most 1 of 6 misreading, because the study itself clarifies. Everything else, posts above all, stays at 5 of 6 correct and none misreading. short_tabulate.passes() holds the rule; records carry their kind, and `short_tabulate.py retabulate <folder...>` re-applies the rule to existing reads without reading again.

Checks on the reads themselves (founder, December 30, 2026, outside audit of the reader simulation). (1) The grader, not the reader, decides what is a misread; in 222 of 4,708 earlier records the two disagreed. A say-back that holds the main point and also a false belief is not a full pass. (2) A record is judged under the rule of the kind it is used as (`comprehension_gate.level_for`): the same words read as a caption do not pass as a title, and a text read only by people who know a little Bitcoin still needs a newcomer reading before it is used elsewhere. When both readings exist, both are kept (`also` in the record). (3) Every tabulation refuses an incomplete run: a missing, doubled, unknown or malformed answer, a changed items file, or answers changed after the grading brief was written. It prints `RUN AGAIN` and writes no record for the texts it touches. That is never a pass and never a reason to rewrite. `voice_marks.py` needs the same twelve readers on the old and the new version, and `expert_panel.py` needs all seven basics and at least one figure check from every expert. (4) An unknown level blocks. Records and folders made before this date keep their old result (a folder without `run.json` is tabulated under the old rule).

# Distribution playbook

How The Economic Node shares its work on Bluesky, Nostr and X (Mastodon is supported but switched off). Which channels we use, and why, is in `CHANNELS.md`. Every distribution agent and every person posting in the institution's name follows it. Version of December 10, 2026 (fourth edition: five editorial formats, ten editorial rules and their outside review, weekly publication slots, narrated Shorts, weekly digest email, feed and indexing monitors, research catalogue and embeddable charts). It sits under the operating rules and `AGENTS.md`: where they differ, they win.

## 0. Operating principle (founder decision, December 9, 2026)

**Distribution, marketing and monitoring run with no recurring human involvement.** The founder's approval is a research-governance safeguard and applies to research publication only. Human execution of routine distribution is an avoidable operating cost.

In practice: every post is generated from a published page and rides in the pull request that publishes that page (a study or correction). Methods notes are reference pages on the site only (founder decision, December 12, 2026): no social posts, no email digest entry, no narration, podcast episode or video, and they do not use a release slot. The founder's "approve" on that publication's HTML preview is the publication decision, and it approves the posts that ride with it. Posts that come later in their own pull request (a study's package or content bank added after publication, reserve releases, update posts, re-shares) are merged by the agent once no critical outside-review finding is open (founder decision, December 10, 2026, 19:47 UTC: "auto approve all PRs"). There is no founder step for a distribution batch, no manual posting, no personal outreach and no relationship management. Monitoring reports are written automatically and are read by agents; only exceptional cases are escalated (section 15).

Never changed by this: every rule below on what a post may and may not say, the claim table, and the rule that distribution never selects research.

**Enough machinery until 8 studies (founder rule, December 10, 2026).** No new marketing automation (channels, formats, generators, schedules, outreach tools) is built until 8 studies are published. Fixes to what exists, the voice guide (`VOICE.md`) and measurement are allowed. The job until then is to learn which existing channels bring new and returning readers (section 13, "Readers by channel") and to keep everything sounding like one publication.

## 1. What distribution is for

Distribution helps researchers, journalists and curious readers find published work, and points them to the full study, its methods and its data. It is not research and never selects research. Engagement can break ties between ready posts; it never picks topics, wording or findings (operating rules, section 8).

There are two kinds of output, and a post never blurs them:

| Output | What a post may do |
|---|---|
| **Research** (passed every gate, published) | Report the published finding at its published evidence stage, with its limitations, and link to the study. |
| **Distribution** (statistics updates such as "The Week on Chain", announcements) | Describe measurements or news. Never presented as a finding. |

## 2. Who approves, and how

1. The agent preparing a publication (study or correction; never a methods note) also generates its posts in `distribution/queue/`, in the same pull request. For a study: `python3 tools/distribute/package.py studies/<slug>` (section 12b).
2. The pull request description carries the claim table (section 5) and the output of `python3 tools/distribute/check.py --preview`.
3. **Posts that ride in a publication** (study): the founder says "approve" on the HTML preview, and that approval covers the posts in the same pull request.
4. **Post-only pull requests** (founder decision, December 10, 2026: "auto approve all PRs"): a pull request that only adds or changes posts (a package or content bank added after publication, reserve releases, update posts, re-shares, corrections of posts) is merged by the agent that opened it, without waiting for the founder, once all of these hold: the outside review has run on every post's current text; no critical finding is open (fixed, or answered in `review.json` with a reason); `check.py --preview` and `bank.py check` pass; and every CI check is green. Major findings are warnings: list them in the pull request description so the founder can read them later, but do not hold the merge or rewrite posts to clear them. Minor findings are advisory. A post that a rule-10 flag says could change a finding's interpretation is fixed first or dropped from the batch. **Automatic merge (founder, December 17, 2026):** `distribution-automerge.yml` (`tools/distribute/automerge.py`) merges a post-only pull request from a `claude/` branch by itself after each review run and hourly, once these conditions hold on the merge result (post files only, under `distribution/queue|bank|reviews|held/`; every changed post due within 8 days reviewed on its current text). So an agent opens the pull request, fixes criticals, and needs no reminder task just to merge it. Add the label `hold` (or mark it draft) to keep one open.
5. The publishing Action sends each approved post at its scheduled time. It refuses any post that did not arrive through a pull request merged by an approver.

Statistics updates ("The Week on Chain") are not built yet. When they are, their approval rule is recorded with them; until then nothing posts without a merged pull request.

Never automated: replies, likes, reposts, follows, direct messages, or any posting on forums (Reddit, Hacker News, Stack Exchange, Discord, Telegram groups and the like). Forums ban accounts for it and it would cost credibility. Sharing by hand is also not done: the founder decided on December 9, 2026 that nothing needs their hands after setup (`CHANNELS.md`).

## 3. What a post may claim

A post may say only what a published page on theeconomicnode.com already says, at the same strength or weaker.

- **Source.** Every study, note, statistics or correction post names its source page (`source` in the post file). The check refuses a source that points to a study not marked published in `studies.json`.
- **Evidence stage.** Keep the published wording's stage: observation, classification, interpretation or hypothesis. "We measured" and "we observe" are not "we found that people", and neither is "proves". Transaction behaviour, inferred payment behaviour and intentions stay apart.
- **Numbers.** Every number carries its unit, its period and its definition in plain words, exactly as published. Round only the way the study rounds. A share of outputs is not a share of payments or of people.
- **Limitations.** A thread about a finding includes the study's main limitation, in one plain sentence, in the thread itself.
- **Nulls and narrow results** get the same treatment as positive ones. "We looked, and found little" is a legitimate post.
- **Review.** Say what review happened, by whom, exactly as the study's "How this was checked" box says. AI review is never called peer review. Don't imply any review happened before it has.

## 4. What a post may not claim

The check (`tools/distribute/check.py`) blocks the mechanical cases. The rest is the drafter's responsibility and the founder's review.

- Anything not on a published page: no hints about studies in progress, "coming soon" findings, scan progress or provisional numbers.
- Price predictions, trading signals, "buy" or "sell", or anything that reads as financial advice.
- Being first, only, or the inventor of empirical Bitcoin economics. A study's own narrow "first" may be repeated only as its page states it, where the literature review supports it (originality standard, December 12, 2026); never present an established phenomenon as a new discovery.
- Certainty the study doesn't have ("proves", "settles", "debunks", "guaranteed").
- Anything identifying a person, company, address, transaction or extended key. Aggregates only. Public companies' self-published holdings may be cited only as the study cites them.
- Anything about the node, its location, the machine, holdings, IP addresses or how the scans are run beyond what Methods publishes.
- Opinions on other people, projects or organisations; responses to controversies; politics.
- Leading with AI ("AI-native"). The About page discloses how the work is made; a post may link to it.

## 5. The claim table

Every study, note or correction post lists its claims in the post file:

```toml
[[claims]]
claim = "<the claim, as worded in the post>"
support = "<section name>: '<the published sentence, quoted exactly>'"
```

`support` quotes the published sentence that backs the claim. The pull request description repeats the table so the founder can check each claim against the page in one pass.

## 6. Voice

**Voice and writing guide: `distribution/VOICE.md`** (founder decision, December 17, 2026, replacing the one-page guide of December 10; worked examples in `distribution/VOICE-EXAMPLES.md`). Every page, email, post, script, description, dataset card, translation and profile follows it, and so does every generator and agent; the outside post reviewer receives it (voice problems are minor unless already critical or major under section 7b). Promise line, used beside the Charter tagline in bios, the podcast, the newsletter, video descriptions, feeds and the subscribe box: *Understanding money through Bitcoin, one finding at a time.* (`site.json` `promise`).

Plain, precise, calm. Write like a careful researcher explaining a result to a smart friend.

- Lead with the question or the result, not with ourselves. No "we're excited to", no "thread:", no 🧵.
- Short sentences; active voice; one idea per post.
- Numbers as numerals with units and ranges spelled out: "12% of outputs", "blocks 0 to 900,000", "January 2020 to June 2025".
- Finding first, then why it is interesting (the tension, puzzle or stakes) in one or two short sentences (VOICE.md section 8). No hype words (breaking, huge, massive, shocking), no question that teases without an answer straight after, no engagement bait ("thoughts?", "like and share").
- Emoji: none. Hashtags (founder, December 15, 2026): one `#Bitcoin` at the end of the first post on every platform except X, for discovery; added at send time and only where it fits (`postqueue.with_hashtag`). Bluesky's community tag (`#EconSky`, section 7e) sits on the same line. Nothing else.
- Links (founder, December 15, 2026): every link must be clickable where the platform allows it. Bluesky gets link facets, Nostr, Threads and YouTube link URLs themselves, and X carries no links. Instagram and TikTok captions can't link, so study URLs become the short link `theeconomicnode.com/s/<id>`, with "(link in bio)" on Instagram.
- Covers and thumbnails (founder, December 15, 2026): always the chart, never text alone or black. Vertical videos open on a title card with the key chart, YouTube gets the key chart card as its thumbnail (`thumbnail.py`), and Instagram images are 4:5. Template for every vertical cover and portrait image (founder, December 16, 2026: "the reel was perfect", the "Does anyone price in bitcoin?" Short): white, orange rule along the top, wordmark, a small upper-case label ("The finding"), the study title in the serif, then the study's own phone-drawn chart (outputs/*.svg) across the full width; the short link at the bottom of images.
- US spelling, as on the site since December 16, 2026 (behavior, organization, license).
- Name what we don't know as readily as what we do.
- Same message on every platform; only the length and link handling change.
- One byline everywhere: "The Economic Node". Never a personal name, never "the founder" (founder decision, December 10, 2026).
- The named devices keep one name in every channel (founder, December 20, 2026, after the simulated voice read): "The finding in one sentence", "In 30 seconds", "How to read this", "What it doesn't show". An email, post or video that uses one uses those words, so a returning reader recognises them. Don't rename them per channel.
- An editorial "we": the research team speaks as "we" ("we counted", "we don't know yet"), never "I". It is recognisably the same calm voice on every page, post, email and video.

## 7. Formats

| Format | Use | Shape |
|---|---|---|
| **Study thread** | A published study | Up to 3 parts by default (section 7f), each one complete on its own: the finding with its number; why it matters or the surprising part; the qualification that changes the reading; link in the last part. A chart on the first part when it makes the finding easier to grasp. |
| **Single post** | A note, a correction, an announcement | One part with the link. |
| **Chart card** | One chart from a published study | One part: one sentence stating what the chart shows, the link, the image with full alt text. |
| **The Week on Chain** | Weekly statistics update | One part, labelled "The Week on Chain", describing measurements only, linking to the statistics page. Generated from the data; approved like any other post until a founder decision says otherwise. |
| **Nostr article** | Every published study, alongside its thread | A long-form copy (NIP-23) of the published page: same title, its published summary, the text in Markdown, a link back. Nothing that isn't on the page. Format: `distribution/queue/README.md`. |
| **Correction** | A published study changed | Single post linking to the corrections entry, replying to (or quoting) the original thread where the platform allows. A correction gets at least the reach of the original. Never delete a post silently: deletion is the founder's call, and a deleted post still gets a correction post. |

Threads: 3 parts by default; a longer thread only when every extra part adds something a reader would miss (the check warns above 3 and errors above 8). Every part must make sense on its own, since most readers see only one (section 7f; `check.py` fails a part that opens by pointing back).

## 7a. The five editorial formats (founder decision, December 10, 2026)

A study's announcement and data discovery follow these formats; its supporting posts now come from the content bank (section 7d), and the fixed follow-up rows below are used only for a study without a bank. A study's posts are drawn from five fixed angles, so readers learn to recognise them and each post is a different piece of the research, not the same announcement rewritten. `package.py` builds them from the published package:

| Format (`angle` label) | What it carries | Built from |
|---|---|---|
| **The finding** (`finding`) | One chart, one result, one explanation: the launch thread | `finding_sentence` (or `short_answer`), `key_chart`, question, result type, measure, first limitation, `counterargument` |
| **The data discovery** (`discovery`, required in every package; founder decision, December 10, 2026) | One striking number (for example "21.5% → 6.7%"), one plain sentence saying what it is, one caveat, the link, with a big-number card. Built to travel alone on social media, two days after the launch, on every social platform (X as text) | `discovery.number` (every figure on the page), `discovery.sentence` (word for word on the page), `does_not_show` |
| **The surprising comparison** (`surprise`) | Two periods, groups, sizes or measures side by side, and why the difference matters | `surprise` (text and optional chart) |
| **How we tested it** (`method`) | The measurement and the pre-registered test | unit, population, period, `protocol.timestamped_utc` |
| **What the data cannot tell us** (`limits`) | A limitation or identification problem, explained plainly | `limitations`, `counterargument` |
| **The question that remains** (`next-question`) | A genuinely open question the study raises | `next_questions` |

The editorial fields (`finding_sentence`, `surprise`, `counterargument`, `next_questions`) are written with the study and approved with it; each must appear word for word on the published page, and `package.py` refuses one that doesn't. A format is left out when the study has nothing published for it. `next_questions` also feed article idea generation, through the research catalogue (section 14), under the challenge note like any idea.

**Every post stands on its own**, in the house order: observation (something specific), evidence (the number, comparison or chart), interpretation (what it suggests, at its evidence stage), caveat (the most important qualification), source (the study's own page). A reader who never clicks should still learn something true.

## 7b. The ten editorial rules (founder decision, December 10, 2026)

Permanent constraints on every post, video description, Short and email:

1. Never invent a stronger finding to make a post more interesting.
2. Never remove a material qualification from the original research.
3. Distinguish observation, interpretation and speculation.
4. Use actual figures from the approved study, not numbers reconstructed from prose.
5. Every chart must retain its source, units, date range and meaningful caption.
6. No engagement bait, manufactured controversy or generic Bitcoin commentary.
7. No repetitive announcements across platforms.
8. Every post should offer standalone informational value.
9. Link to the original study, not just the homepage.
10. Flag anything that might materially change the interpretation for human approval.

**Story, not process (founder rule, December 10, 2026).** Posts built from a study follow the study page's layering: lead with what was discovered and how confidently to read it, and keep every qualification that changes the reading (rule 2). Protocols, timestamps, hashes, reviews and runs belong to methods posts and methods notes, not to finding posts; the outcome class ("confirmed, narrower") may appear as a short label.

**Outside review.** Once a night (04:07 UTC, 11:07 PM New York; founder decision, December 12, 2026, to cut cost), on every open pull request that changes the queue, the outside AI reviewer (`tools/distribute/review_posts.py`, workflow `distribution-review.yml`, the translation reviewer's model and capped key) checks each post against its published source and these rules, and commits `review.json` and `review.md` into the post's folder. Severity (founder decision, December 10, 2026): **critical blocks** the post in `check.py` until it is fixed or the finding is answered in `review.json` (`"responses": {"F1": "rejected: <reason>"}`). Critical covers false claims, materially misleading statements, incorrect figures, scope expansion, unsupported causal claims and omitted qualifications that change the meaning; a missing caveat that changes a finding's scope or population is always critical. **Major is a warning** the founder sees in the pull request: context or precision that would improve the post without its omission misrepresenting the finding (rule 10 flags land here). **Minor is advisory.** The reviewer judges each post as a standalone piece, with the whole study page (every layer) as its evidence. Posts are not rewritten until every warning disappears: that only bloats them. X versions carry no link by house rule, so a missing link on X is never a finding. It is an AI review, never called peer review. The nightly run sends its reviews through OpenAI's Batch API at half the price, with the same model, effort and input (founder, December 17, 2026), and commits them when the batch finishes, usually within minutes and always by the next hourly run; while `distribution/queue/_review_batch.json` is on a branch, `check.py` refuses the merge, because a batch merged before it is collected is paid for and lost. A manual run does the same for its branch: it sends a Batch and waits up to 90 minutes in the run for it (founder, December 20, 2026, to cut cost); add `-f 'inputs[urgent]=true'` for a synchronous review (about twice the price) only when the pull request must merge within the hour. Pushes send nothing to OpenAI, so finish all edits before the night. **A release is never blocked waiting for the night:** when a pull request must merge before the next nightly run (a same-day bank fill, a release-day post, any fix to a post due before 11 PM New York), run the review for that branch once, after the last edit (add `-f 'inputs[urgent]=true'` when the post is due within the hour or two; without it the run waits for a Batch, usually minutes, at most 90 minutes in the run): `gh api -X POST repos/theeconomicnode/theeconomicnode/actions/workflows/distribution-review.yml/dispatches -f ref=main -f 'inputs[branch]=<branch>'`. **Just in time (founder, December 17, 2026, to cut cost):** only posts within 8 days of their slot are reviewed, on pull requests and, for posts already merged, on main (reviews committed to `distribution/reviews/<post id>/`, outside the post's folder). A reserve post may merge unreviewed; `publish.py` never sends a post without a review of its current text, and the daily audit flags a post due within a day that is unreviewed or blocked by a critical finding (fix it, or answer the finding, in a pull request). Never send a post with no review of its current text. After an early review, fix every critical finding in one commit and dispatch once more for the fixed posts only; majors and minors never justify another run, and a branch should not need more than two early runs a day (founder, December 14, 2026: keep the outside review, cut repeat runs; on December 13 one branch ran eight in an hour).

**Deleting a post that went out (founder, December 16, 2026).** List it in `distribution/retract.toml` with the reason; the merge approves it, and `distribution-retract.yml` deletes it from Bluesky, X and Nostr (`tools/distribute/retract.py`). YouTube, Instagram, TikTok and Threads can't be deleted from here (upload-only token; Buffer deletes only its own copy): the record marks them "by hand" and the founder gets one list. A replacement is a new post id (`<date>-<slug>-<kind>-plain`); the old sent record stays, so the old text is never sent again.

## 7c. Audience and Language Standard (founder decision, December 10, 2026)

Applies to every study and article page, adopted word for word. Posts derived from a study keep its voice.
**Deleting a post that went out (founder, December 16, 2026).** List it in `distribution/retract.toml` with the reason; the merge approves it, and `distribution-retract.yml` deletes it from Bluesky, X and Nostr (`tools/distribute/retract.py`). YouTube, Instagram, TikTok and Threads can't be deleted from here (upload-only token; Buffer deletes only its own copy): the record marks them "by hand" and the founder gets one list. A replacement is a new post id (`<date>-<slug>-<kind>-plain`); the old sent record stays, so the old text is never sent again.

**Social posts too (founder, December 16, 2026).** Every post, Short and video description meets the same reading standard as the whole of layer 1: a reader who knows only what bitcoin is can repeat it to a friend. Jargon is said plainly or explained in brackets right where it appears ("outputs" → amounts; "median fee rate" → typical fee per unit of block space; "difficulty adjustment" → mining difficulty resets about every two weeks). `check.py` fails any post scheduled from December 17, 2026 that uses a term from `tools/plain_words.py` without a bracketed explanation straight after it. A Short whose spoken page sentences fail is held in `distribution/held/` until the page has plain sentences to read.

Full text:

### Audience and Language Standard — The Economic Node

**Intended audience**
Write primarily for curious general readers who want to understand Bitcoin, money and economics. Also serve Bitcoin users, technically knowledgeable readers and researchers.
Do not assume that readers are already familiar with Bitcoin terminology, but do not write as though they are unfamiliar with technology or economics either.
The main article should be understandable and interesting to someone who knows little about Bitcoin. A Bitcoin-literate reader should still find substantive analysis, original findings and meaningful implications. Researchers should be able to inspect the underlying technical work in the supporting layers.

**Editorial approach**
1. Lead with an interesting economic question, not a description of the analysis.
2. Explain what was discovered and why it matters before introducing detailed methodology.
3. Make the research feel like an investigation and discovery, not a technical report.
4. Explain Bitcoin concepts in terms of their economic significance, not merely their technical definition.
5. Use familiar examples and comparisons where they make abstract concepts easier to understand.
6. Explain specialist terminology when it first becomes necessary. Avoid introducing several unfamiliar terms in quick succession.
7. Use natural, direct language in the main article. Avoid unnecessary academic, bureaucratic or research-report phrasing.
8. Do not talk down to readers or oversimplify complex economic ideas.
9. Connect findings to broader questions about money, economic behaviour, incentives, institutions and monetary systems where the evidence supports it.
10. Treat Bitcoin advocates, sceptics and newcomers fairly. Do not write to persuade readers that Bitcoin is good or bad.

**Evidence and qualifications**
- Preserve the distinction between observation, interpretation and inference.
- Explain the most important limitation where it affects the reader's understanding.
- Do not bury essential qualifications in technical sections.
- Avoid repeating the same caveat in multiple places unless it serves a distinct purpose.
- Do not make a finding sound more certain, dramatic or general than the evidence permits.
- Explain why an unexpected result matters, including when it contradicts a popular Bitcoin narrative.
- A null result, limitation or inconclusive finding can be interesting, but do not manufacture significance.

**Layered presentation**
Main article: The question, explanation, principal findings, economic interpretation, important qualifications and implications. This should read naturally as an accessible piece of economic journalism.
Technical layer: Definitions, measurement choices, hypotheses, tests, detailed results, robustness checks, competing explanations and prior research.
Research materials layer: Data, code, protocols, hashes, reviews, reviewer responses and reproducibility information.
Keep technical detail available without making it a prerequisite for understanding the main article.

**Final editorial test**
Before completing a report, assess it from three perspectives:
1. Curious newcomer: Can someone without much Bitcoin knowledge understand the question, follow the explanation and appreciate the finding?
2. Bitcoin-literate reader: Does the article offer substantive insight beyond familiar Bitcoin commentary and market narratives?
3. Researcher: Can a specialist locate the definitions, evidence, methods, limitations and reproducibility materials needed to evaluate the claims?

Identify where the experience fails for each audience and propose improvements. Do not rewrite purely for the sake of changing words. Preserve effective passages, technical accuracy and the author's voice.
The objective is not to make every reader consume every layer. It is to make the main discovery accessible while allowing interested readers to go as deep as they wish.

The test to keep coming back to: could someone who knows very little about Bitcoin read the main article, understand what was discovered, and tell another person why it matters? Study #1's language level is the benchmark (no rewrite of #1).

### Voice: question first, then the answer, then how we know (founder decision, December 17, 2026)

Every article follows `distribution/VOICE.md` (examples: `distribution/VOICE-EXAMPLES.md`). Show the reader an interesting economic question, answer it with the evidence, then take them through how we know. In short:

- **The opening** (one short paragraph, usually under about 90 words) makes the reader care through tension, a puzzle, the stakes, a concrete trace or a rare view, built only from facts in the study, with no motive or cause the data can't show. It leads to the question as a question or a statement. The one-sentence finding answers it straight away. A default, not a template: don't rewrite what already pulls.
- **Headlines** say no more than the finding: no implied ability, cause or effect the study didn't establish, and the right subject (60 characters max, Bitcoin up front).
- **The body is easy to finish:** each section leads with its main point, and results sections with their result; say why each result matters before the next; examples for abstract results; limits explained with what each means for the reader; end on a real open question where one exists.
- **Comparisons and analogies** must be economically accurate, worded as comparisons and never presented as findings; the editorial reviewer checks each one.
- **Seven principles:** human interest, plain language, evidence boundary, natural voice, reader momentum, no artificial drama, never more than the evidence.

### Reading level and the three-reader target (founder decision, December 12, 2026)

Keep the current tone and reading level for every published, approved and future article. Reading level is part of what makes The Economic Node hard to copy: accessible writing on top of research that is not simplified. The articles read like specialist newspaper or magazine journalism supported by a technical research record, not like academic papers, and not like a basic Bitcoin explainer.

**The target.** A person who knows nothing about Bitcoin should be able to understand the question and the main finding. A Bitcoin professional should find the economic interpretation useful. A researcher should be able to inspect and challenge the evidence. School grades are a rough guide only (8 for pages, 6 for posts, VOICE.md section 4, from December 16 to 17, 2026), never a target or a block; the test is this three-reader target (WRITING-STANDARD.md section 3c).

**The benchmark.** Study #8's clarity in explaining a mechanism (the postage analogy gives the reader a mental model before the results arrive: the fee is priced by the envelope's size, not by what is inside, so a $20 and a $20,000 transfer pay the same), combined with Study #1's care about what the blockchain cannot establish (it describes how amounts are written, not what anyone thinks or prices in).

**Three things every article does.**
1. *Explain specialist terms at the point of use.* A reader should never need another tab to understand an important paragraph. Where a term such as block space, output (or coin), sat, fee rate, inscription, change, confirmation, regressive, power law or a statistical word (placebo, interval) first matters in layer 1, give a short plain gloss in the same sentence or the next one, as #9 does for outputs and sats and #6 does for outputs and change. A term used in a heading, a key-finding label or the opening paragraphs is explained there, not four paragraphs later. Don't stack several new terms in one sentence. Gloss a term once; don't redefine it in every section.
2. *Make the economic significance explicit.* The reader should finish knowing not just what the chart shows but why the finding matters: what it says about money, prices, costs, incentives or behaviour, within what the evidence supports. Where a mechanism drives the result, give the reader the mechanism (an analogy if it helps) before the numbers.
3. *Keep the three layers distinct.* Layer 1, the article, for a general audience: the question, the finding, the explanation, why it matters and the essential limitations. Layer 2, evidence and methods, for informed and professional readers: definitions, sample construction, tests, statistical results, alternative explanations and robustness. Layer 3, research materials, for researchers and technical users: protocols, code, datasets, replication materials, citations and review history. Not every reader needs every test; every reader needs to understand the finding, and the full evidence stays one click away.

**Plain top (founder, December 13, 2026; release check 24).** The title, "The finding in one sentence" and "In 30 seconds" are for the newcomer: someone who knows what bitcoin is and nothing else must get the question, the answer and the qualification that changes it from these alone. So no technical term there (velocity, turnover, output, stock, residual, interval, specification, threshold, median and the rest of PLAIN_TOP_TERMS in tools/release_check.py) unless it is explained on the spot and marked `<dfn>`; every number carries a plain gloss ("about one extra spend a year for every five or six coins", not only "+0.18 a year"); sentences stay under about 35 words (45 is a hard stop). Precision is kept, not dropped: the exact figure stays beside its gloss, and the technical wording moves to the technical summary in layer 2. This applies to every study, published and future; a published page whose top fails gets a revision (changelog entry, English edits batched so translations are re-reviewed once). Narration and videos read layer 1 only.

**Three editorial rules for the whole article (founder, December 13, 2026, on #16).** 1. *Main article:* explain the economic finding in ordinary language; a reader interested in Bitcoin understands it without knowing statistics or blockchain data structures. 2. *Technical terms:* introduce one only when necessary, explain it immediately, then use ordinary language ("how often existing coins are spent", not "spending velocity of the existing stock"; "compared with coins of the same age", not "age-standardised"; "the difference left over", not "residual"; "separate pieces of bitcoin (coins)", not "unspent transaction outputs"). 3. *Layer 2:* keep the specialist terms, equations, thresholds, statistical methods and detailed results: accessibility never at the expense of reproducibility. Rigour stays: an unresolved result is reported as unresolved. Corrections get a short plain explanation in the article and the full account in layer 2. The target reader is an interested general reader, not a Bitcoin analyst or statistician.

**What not to do.** Don't simplify an article until it sounds like a basic explainer: the publication stays intellectually substantial and only asks the reader to work less hard. Don't remove every unfamiliar concept: a newcomer may still need to learn what a transaction, an output or a sat is, and accessibility means making that learning manageable. Don't rewrite a page that already meets this standard; fix only specific gaps.


## 7d. Study-to-social content bank (founder standard, December 10, 2026)

**Announcements are at most three posts, carrying the charts** (founder, December 10, 2026), on every platform including X. The agent writes the announcement in the bank's `[announcement]` section (`[[announcement.part]]`: text, x_text, chart or card; `[[announcement.claims]]`). Without one, `package.py` builds three posts from the short answer with the key chart, the second chart with its caption, and the caveat with the link. `check.py` refuses a longer launch thread.

Applies to every social channel (Bluesky, X, Nostr and any added later). The aim is a steady stream of distinct economic insights, not a fixed number of posts per study, and not an account that only publishes links.

**For every published study** the agent writes a content bank, `distribution/bank/<slug>.toml`, before running `package.py`:

1. One announcement: the launch thread (section 7a, "the finding"), made by `package.py`.
2. Six or seven candidate supporting posts, each a distinct finding, comparison, change, method point, limit or implication that stands on its own. Types: main finding, secondary finding, historical change, unexpected result, methodological insight, limitation, broader economic implication (plus cross-study and open-question posts once there are several studies). Don't force a type the study doesn't support.
3. The strongest three or four are marked `initial`, with a `priority` (essential, high, optional). `package.py` queues them on free days after the launch, about two days apart. A candidate the launch thread or the data-discovery post already carries is recorded with `use = "announcement"` or `use = "discovery"` and never queued twice.
4. The rest are `reserve`. **Rolling queue:** each new launch releases one reserve post from an older study (`package.py`). An agent filling a quiet week releases more with `python3 tools/distribute/bank.py release --count N`, in a pull request. Between launches, cross-study posts (connecting findings, revisiting an earlier result) and open-question posts go into a bank the same way.

**Writing.** Supporting posts are written in natural, direct language for curious general readers and Bitcoin-literate readers, under section 7c. They are not copied sentences: lead with the interesting finding or question, say why it matters, keep the qualification that matters. No promotional tone, engagement bait or exaggeration. A post needn't name The Economic Node; the link and attribution do that. X variants go without the link, as on every X post.

**Graphics**, only where they improve understanding: first the published charts (SVG is rendered to PNG automatically), then cards built only from figures on the page (`card = {...}`, tools/cards/card.py), then a simple explanatory diagram. Every graphic carries units, dates, labels, the source and link, and the essential qualification. It must agree exactly with the study. Never decorative, never redrawn with altered values.

**Integrity, enforced by `bank.py check`** (also run in CI and by `package.py`):
- every figure in a post or card must appear on the published page;
- every post has a claim table pointing at the page;
- no post may overlap the announcement or another post of the bank by more than half its words;
- the counts must be 6–7 candidates and 3–4 initial;
- every post the bank can queue, and every announcement part, passes the same text rules as a queued post (`check.py`: plain words, standalone parts, no present-tense rule, banned and evidence-boundary wording). Until the study's launch is packaged these block; after it they warn, and `check.py` blocks the post when it is queued (founder, December 19, 2026, release-process audit);
- until the launch is packaged, the bank carries `standard = "<hash>"`, the writing rules it was last read against (WRITING-STANDARD.md, VOICE.md, EVIDENCE-WORDS.md and this playbook's sections 3 to 7). When any of them changes, re-read every post against the new rules, fix the bank (never the generated queue files), and restamp it: `python3 tools/distribute/bank.py stamp distribution/bank/<slug>.toml`.

Each queued post then gets the outside AI review (section 7b, `review_posts.py`) and `check.py`. The merge of the pull request that adds the bank, or releases from it, is the approval, as for any post: the agent merges it once no critical review finding is open (section 2). Never a new finding that hasn't passed the research process; never imply that outputs identify people, payments, intentions or motives; never turn a correlation into a cause.

**Myth vs. data** (type `myth-vs-data`, founder approval, December 10, 2026). A common claim about Bitcoin and money ("nobody spends bitcoin", "fees don't matter") is stated as a claim, in quotation marks or as "a common view is…", and answered with one published chart and a figure from the page. It answers the claim, never a person: no names, no quoting a particular account. The chart or card is required (`bank.py check`). The answer keeps the study's scope and caveat. If the study doesn't settle the claim, the post says so, or isn't written. When the answer is a null (founder, December 12, 2026), the post never overstates it: "no sign of an effect larger than X", never "debunked" or "doesn't happen", unless the study's outcome class is evidence against an effect, and then only within its stated bounds. No detectable effect, inconclusive and not observable are absence of evidence, not evidence of absence.

**Second life for posts that did well** (founder approval, December 10, 2026). `python3 tools/distribute/reshare.py --state <distribution-log>` names at most one post sent 60 to 90 days earlier that is in the top quarter for interactions (at least 5) and carried a chart. The agent writes a NEW post for it into the same bank: a different angle, sentence or chart, not the old text reworded. It gets `reshare_of = "<bank id | announcement | discovery>"`, `status = "reserve"`, a chart or card, and claims. `bank.py check` enforces one reshare per post, the chart, and the 50% overlap limit against every post including the original. Then `bank.py release --count 1` queues it ahead of other reserves on the next free day. Reshares sit outside the 6–7 count. They go through the same review and slots, with no extra days. The morning distribution session runs this on Mondays.

**Fit with the weekly slots (section 10).** Supporting posts are `follow-up` (initial) or `update` (released reserve) slots, so they use only free slots under the four-publication-days cap, up to three a day. In a week with four launches, three days stay free for supporting posts across all studies; the reserve waits for quieter weeks.

## 7f. The posting standard: one post, one idea (founder decision, December 18, 2026)

Our posts were accurate and hard to read on a feed: written like a methods section in 280 characters, with every qualifier before anything interesting, thread parts that meant nothing alone, and whole posts that were only a caveat. The founder adopted this standard, with his amendments, on December 18, 2026. It changes where the rigour appears, not how much of it there is: lead with the finding, state the population clearly, keep every qualification that changes the reading, and link to the full evidence. It applies to every post and thread part scheduled from December 19, 2026, and to `package.py` and the content banks.

1. **Every part stands alone** (hard rule). Hide the other posts: this one must still name its subject and make its point. A part that opens by pointing back ("That estimate...", "We'd need...", "Yet across...", "This is about...") fails `check.py`. The outside reviewer's brief is unchanged for now (its eval of December 18, 2026 failed with the new rules: they flagged almost every past post); `check.py` and the writer enforce this standard. Standalone does not mean context-free (founder, December 18, 2026): a part need not repeat every definition or qualification of the parts before it. The test is whether a newcomer can understand its point and how strong its evidence is without reading the earlier posts.
2. **The finding or the tension comes first.** The first line alone gives a newcomer a finding, a surprise or a meaningful question answered at once. Never a definition, a population list or a caveat first. The population goes in a short plain clause ("amounts under $100 in simple transactions"); the full definition stays on the page.
3. **Every qualification that prevents a misleading reading stays**, in plain words, near the end. Usually one; sometimes two. Secondary detail goes to the study. Accuracy is never subordinate to a character limit: if it doesn't fit, use a second part, never a weaker claim.
4. **Two numbers per part by default.** A three-way comparison may go in a compact list ("• 2014–19: about 54"). `check.py` warns above two figures outside a list (years, dollar and sat amounts that define the population are not counted).
5. **Three parts by default**; a longer thread only when every extra part adds something a reader would miss. A single post is often best.
6. **No standalone limits or method posts.** A caveat or counting rule supports a finding post as its qualification. Bank posts are findings, surprises, comparisons, what it means and real open questions.
7. **Charts when they help**, not by rule: use one when it makes the finding easier to understand.
8. **No routine process talk.** Bars set in advance, test thresholds, intervals and review steps stay out, unless the method is itself the interesting part or a reader needs it to interpret the finding (say it once, plainly: "below the 5% slowdown that would matter"). Explain uncertainty directly ("the likely range runs from barely lower to a third lower") rather than through our thresholds.
9. **No telegraphic fragments** ("Coins, not people."). Short sentences, yes; cryptic ones, no.
10. **Hooks never outrun the evidence.** Name what was measured ("fee rates", not "fees", when the study measures the fee per unit of block space). A consequence of something hypothetical is worded as hypothetical ("if miners slowed down..., mining would get easier"), never as something that happened.
11. **Engagement is a required check**, not decoration. The writer, and the outside reviewer once its eval set reflects this standard, asks: does a non-specialist understand the opening line; does it give a finding, a surprise or a meaningful question; is there a reason to read on; is the post accurate seen without its thread? An opening that is unclear, of no interest to a non-specialist, or misleading is rewritten before it is queued, like an inaccuracy. Engagement is a quality threshold, not a performance guarantee (founder, December 18, 2026): no post needs a dramatic hook, and some important findings are subtle. Clarity and genuine reader interest matter more than manufactured surprise. This never means outrage, bait or false certainty (section 7, VOICE.md section 7).
12. **Every post has a purpose**, and a next step when one adds value (founder, December 18, 2026): introduce a new reader, bring them to the study, explain a finding that is easy to misread, point to a related study, or build familiarity with our research. Make the natural next step easy (the study link, a related study); never force a call to action or a question at the end.
13. **Same evidence, platform-appropriate presentation.** The finding and its qualifications stay identical everywhere; format, length, visuals and links adapt to the platform (section 8): a thread where threads read well, one post where they don't, the right image crop and caption. Never paste one text everywhere unchanged when the platform reads differently.
14. **Graphics must make the evidence easier to understand.** House chart style (section 9), a plain finding as the title where it helps, labels legible on a phone, the source line, and alt text that gives the important information. A graphic is never decoration or an advert.

Not adopted on December 18, 2026: translated social posts (revisit at the March traffic check, once language pages have readers), daily engagement targets, posting on every platform by rule, hashtag quotas, questions at the end of posts, viral tactics and extra approval layers.

**Shape:** finding or tension, with one or two numbers → why it is interesting, if it adds something → the qualification that changes the reading → link (no link on X).

**Measuring it.** Judge the standard by impressions, engagement rate, profile visits, link clicks and readers who reach the research (section 13), not by likes. We are trying to attract serious readers, not reactions.

Worked before-and-after examples: the founder's audit of December 18, 2026, and the queue rewrite in the same pull request.

## 7e. Community feeds and the fediverse bridge (founder approval, December 10, 2026)

`distribution/communities.toml`, applied at send time by `tools/distribute/communities.py`:
- **Bluesky:** the first post of a thread gets `#EconSky` at its end, with a tag facet. That feed's published rule is "include #EconSky", and every post we send is economics. It's added only if the post stays within 300 characters, and only for study, note and video posts. There's at most one feed tag per post. Never tags reserved for data-release days, conferences, teaching or job posts.
- **Nostr:** the first note carries the topics `bitcoin` and `economics` as `t` tags. These are invisible in the text and read by hashtag feeds in clients.
- **X:** no tags.
- **Bridgy Fed:** our Bluesky account follows `@ap.brid.gy` once, so our Bluesky posts also appear on Mastodon, Threads and the rest of the fediverse (`tools/distribute/bridgy.py`, in the follows workflow; a no-op once bridged, never unfollows).

Off switches: `enabled = false` (or `[bridgy] enabled = false`) in the file, or the repository variable `COMMUNITY_TAGS=false`. Feeds that join by sign-up form (the Bluesky Data Viz feed) are directory targets, not tags.

## 7d. Link every source (founder rule, December 10, 2026)

Whenever a study, article or post names another report, page, author or source (for example Vijay Boyapati, BitMEX Research, a paper or a dataset), it links it inline, every time it is mentioned. Link the work itself: a DOI, arXiv, publisher or author page, or an open republication if the original is gone. For studies, study.json `mentions` lists them and release check 16 fails any unlinked mention. In a post with no room for several links, the link to our study, where every source is linked, is enough.

## 8. Platform rules

| | Bluesky | Mastodon | Nostr | X |
|---|---|---|---|---|
| Length per part | 300 characters | 500 (links count 23) | Keep under 600; check allows 2,000 | 280 weighted (links count 23) |
| Links | Made clickable automatically | Normal | Normal | **Each post with a link costs about $0.20 instead of $0.015.** One link per thread, in the last part; X also shows linked posts to fewer people. |
| Images | Up to 4, under 950 KB each, alt text required | Up to 4, alt text required | Linked from the site: each image needs the same file published on theeconomicnode.com (`url`) | Up to 4, alt text set through the media metadata endpoint (founder standard, December 10, 2026: charts go on every platform) |
| Threads | Replies to the first post | Replies, public | Replies (NIP-10) | Replies |
| Notes | Use the custom-domain handle once set | One hashtag at most | Profile is published from `distribution/profile.toml` | On (founder approved paying, Dec 9, 2026). One link per thread, last part only |

**Mirrored platforms: TikTok, Instagram, Threads, Facebook** (founder decision, December 12, 2026). They are never named in a
post file: `postqueue.mirror_platforms` sends each approved post to them as well, through Buffer (SETUP.md section 19).
TikTok takes only the vertical videos (captioned chart video, narrated Shorts); Instagram takes those videos as Reels and
posts with chart images; Threads takes the social posts as a thread (Bluesky's text) and the captioned video; Facebook
takes the social posts as one Page post with their images, and the vertical videos. The long narrated video stays on
YouTube. TikTok and Instagram captions end with `#Bitcoin #Economics #Research`; any AI-voice video says so in its caption.
A copy over the platform limit is skipped (check.py warns), never cut. No follows on these four: no API allows it.

**Nostr trial: a wording for readers who know Bitcoin** (founder, December 20, 2026; judged on real numbers at the reach review of about January 2, 2027, then kept, widened to X or dropped). Nostr's readers already know Bitcoin. Six simulated readers of that kind stopped most for an expectation and its turn (15 of 24) or the number first (14), and found the everyday comparison talking down to them in 10 of 24 reads. So a post may carry `[[variants.nostr.parts]]`: the same finding and the same limit, opened with the expectation and its turn or the number, in exact terms ("block space", "outputs"), with no explained basics and no everyday analogy, and the chart where it helps. The findings that were new to these readers were the ones worth the variant; a finding they already take for granted is not.

Use a per-platform variant (`[[variants.x.parts]]`) when a platform needs different text, typically shorter for X or without the link. The message must stay the same.

## 8a. Brand kit

Avatars, banners and post templates live in `static/brand/` and are made by `tools/cards/brand.py` in the site's fonts and colours (serif headings, the grey and orange wordmark, the chain-of-blocks motif). Use the same avatar and bio on every platform. Chart cards: `tools/cards/card.py`. Text cards for explainers, methods posts and announcements: `python3 tools/cards/brand.py text SPEC.json OUT.png`. Every image carries alt text (`ALT.txt`, or the `.alt.txt` file written next to it).

## 9. Charts and alt text

- **Charts** come only from a published study's own figures or its published data, unchanged in substance. Make them with `tools/cards/card.py` (1200×675 PNG, under 950 KB; see `tools/cards/README.md`), with the title as a plain statement, axis labels with units, the period, and a source line: "The Economic Node · theeconomicnode.com/research/<slug> · CC BY 4.0".
- No chart that the study doesn't contain; no cropped axes that exaggerate; no dual axes; no colour as the only carrier of meaning.
- **One chart style** (founder rule, December 16, 2026): cards, chart pages and embeds keep the house style of the study charts (type, colours, layout, source line), set out in `tools/STUDY-PACKAGE.md` "One chart style". The chart form still varies with the comparison ("Vary the chart form"); the style does not.
- **Alt text** is required on every image (the check needs at least 40 characters, at most 1,000). Write it for someone who will never see the chart:
  1. What it is: chart type and subject, for example "Line chart of <measure>, <first year> to <last year>."
  2. The axes and units.
  3. The pattern and the key values, in the study's evidence-stage wording, for example "The share falls from about <A>% in <year> to about <B>% from <year> onward."
  4. Nothing the image does not show, and no claim beyond the study.
  Don't start with "Image of"; don't repeat the post text word for word.
- On Nostr the chart is linked from the site, so publish the image on the site before the post goes out.
- **The link travels with the image** (founder approval, December 10, 2026). Every published chart rendered for social media (`package.py postable()`) gets a thin band underneath with our wordmark and the study's short address, `theeconomicnode.com/s/<study id>`. That's a redirect page built by `build.py` (noindex, canonical to the study). A screenshot shared without its post still leads back to the study. Cards already print the full study address.

## 10. Scheduling and cadence

- No minimum frequency for research posts. Post when there is published work to share; silence is better than filler.
- **No batches.** Posts are scheduled when their publication is prepared and ride in its pull request (section 2). A study's package covers its launch and the following two weeks.
- **Default times (UTC):** Bluesky and Mastodon 14:00 to 16:00; X 13:00 to 15:00; Nostr 15:00 to 17:00. These cover morning in the Americas and afternoon in Europe. Vary within the window rather than posting on the minute, and let the metrics (section 13) move the windows once there is enough data.
- **At most one thread per day per platform.** And **three posts a day, staggered** (founder, December 19, 2026, replacing the provisional one a day): morning (9:45 AM New York, the launch time), midday (12:30 PM) and the 4 PM post, every platform touched daily, drawn from the study banks. A release day keeps its morning slot for the launch; its midday and 4 PM slots take bank posts. The Dec 18 posting standard, the nightly review and just-in-time review are unchanged. `check.py` allows at most 3 slot posts a day, and `bank.py fill` spreads them across studies (no two posts of one study back to back). Review the cadence against reach and engagement two weeks after it starts (about Jan 2, 2027; section 13), then keep or change it. Supply is the limit: a day needs 3 posts and only bank posts that pass the standard count (no method or limits-only posts), so `fill` stops when the banks run out.
- **Fixed release days (founder decisions, December 10 and 11, 2026).** Four releases a week at most, on **Monday, Tuesday, Thursday and Saturday**, spread out so there is working time between them. Studies count as releases; methods notes do not (they are reference pages, published when approved). The launch thread goes out at 9 to 10 AM New York (14:45 UTC in winter; `check.py` accepts 13:00 to 16:00 UTC so summer time fits). Why these days: on X, Tuesday to Thursday mid-morning performs best, Monday is also strong, and Friday and Saturday are the weakest ([Buffer, 8.7 million posts](https://buffer.com/resources/best-time-to-post-on-twitter/); [Sprout Social 2026](https://sproutsocial.com/insights/best-times-to-post-on-twitter/)); on Bluesky, Saturday and Sunday perform best and Thursday is the weakest ([Buffer, 3 million posts](https://buffer.com/resources/best-time-to-post-on-bluesky/)). Let the metrics (section 13) revisit the days once there is enough data.
- **The release queue.** When the founder approves a publication, the agent runs `python3 tools/distribute/release_slot.py assign <slug> --title "<title>" --question "<the study's reader question>"`. The public release calendar (`/releases/`, with `calendar.ics` and `feed.xml`; founder approval, December 16, 2026) lists every scheduled entry with its title, date and that question, so write it in plain words and never with an internal study number; only approved publications are ever assigned. It reserves the next free release day in `distribution/releases.toml` and moves any smaller post already on that day. The publication pull request uses that date (study.json `date`, `package.py`) and is merged on the morning of the release day, before the launch window; afterwards `release_slot.py done <slug>`. No date is picked by hand. `check.py` refuses a release or launch on another weekday, two on one day, and a release still "scheduled" after its date.
- **Social posts never go out before the page is live.** A study's posts ride in its own pull request, so they reach the queue only when the page does, and `publish.py` refuses any post whose study is not in `studies.json` as published.
- **Smaller posts fill the days in between.** A post labelled `slot = "launch"` takes its release day. Follow-ups, bank posts and updates (`slot = "follow-up"` or `"update"`) fill the free slots, up to three a day (morning, midday, 4 PM New York; two on a release day, whose morning is the launch), including the weekend; `package.py` and `bank.py` place them, and a release moves any that sits on its day. `python3 tools/distribute/bank.py fill --days 14` releases reserve posts onto every free day in the next two weeks (today included when run before 12:30 UTC, so a release day whose release is on hold still gets a post), so there is something most days; the morning distribution session runs it. YouTube-only posts (the Shorts and the narrated video) and the weekly email don't take a slot.
- **Update posts.** When the weekly freshness check or the literature watch finds something that genuinely changes the context of a published study (new data beyond tolerance, a new paper that supports or challenges it, a new version), the studies workstream drafts one update post (`kind = "study"`, labels `format = "update"`, `angle = "update"`, `slot = "update"`) that says what changed and why the study matters again, from the published new version, reassessment note or Record entry only. It goes in a post-only pull request on a free slot, merged by the agent under section 2, step 4. If the update reflects a new study version, that version is published first, with the founder's "approve". Never a re-post of old text.
- **Study launch** (generated by `package.py`): the launch thread ("the finding") on publication day, with the same summary as a Nostr article; the captioned video the next day; the narrated video (page top) on day 2; the content bank's initial posts from day 3 on free slots, about two days apart (section 7d; the fixed follow-up formats only without a bank); the two narrated Shorts on days 4 and 9 (YouTube only). Subscribers get the study in the next weekly digest.
- **Evergreen re-shares.** A published study may be re-shared as a new chart card or single post, at most once a month per study and only with a reason: a new version, a related study published, or a chart not shared before. Never re-post the same text. Re-shares go through the same approval.
- **The Week on Chain:** one post a week, same day and hour each week (default Monday 15:00 UTC), so readers learn when to expect it.
- Posts expire 72 hours after their scheduled time by default, so a platform switched on late is not flooded with old posts. Only test posts may never expire.
- Scheduled times are in UTC in the post file (`scheduled = 2027-01-14T15:00:00Z`).

## 11. Replies and challenges

The accounts don't argue and don't reply. When someone challenges a result, the right answer is the challenge page (theeconomicnode.com/challenge/), which leads to a public, recorded response, and the account bios point there. Replies are never automated. The founder may reply by hand if they choose; nothing expects them to.

## 12. How a distribution agent works

1. Read START HERE, the operating rules, this playbook and `distribution/queue/README.md`.
2. Work inside the publication's own pull request: the source page is published by the same merge. For a study, `studies.json` has `published: true` in that pull request.
3. For a study, run `python3 tools/distribute/package.py studies/<slug>`. For a correction, write the posts in `distribution/queue/<id>/post.toml` (one folder per post), with images in the same folder.
4. Fill in the claim table from the published page, and the presentation labels (section 13). If the posts run an experiment, say so in the pull request.
5. Run `python3 tools/distribute/check.py --preview` until it passes. Read every warning and either fix the text or explain it in the pull request.
6. Put the claim table, the preview output, the schedule and, if X is on, the cost estimate in the publication pull request.
7. Merge a post-only pull request yourself once section 2, step 4, is met. Never merge a study before the founder's "approve". Never push posts straight to main (the publisher refuses them anyway).
8. After the posts go out, the sent records on the `distribution-log` branch show the links. A `failed` or `partial` record is handled by the next agent on the distribution workstream; it is never re-queued by hand.

## 12a0. Datawrapper charts (founder, December 15, 2026)

Every published study's charts go to Datawrapper automatically (`tools/distribute/datawrapper.py`, workflow `distribution-datawrapper.yml`), as public chart pages with "Get the data", image download and embed code, credited to The Economic Node with the study as source and CC BY 4.0. When a study publishes, the agent writes `distribution/datawrapper/<slug>.toml` (titles = the page's own chart headings; columns = the published CSV's columns as shown on the page, or, for a chart drawn from a bigger published JSON file, `source` plus the paths of exactly the values the page draws, nothing recomputed; `datawrapper.py check` runs in the distribution check). Datawrapper's River has no API, and the founder chose not to add charts there by hand. On while the secret `DATAWRAPPER_TOKEN` is set; off with `DATAWRAPPER_ENABLED=false`.

## 12a. Resource-list submissions

The founder lifted the 8-study gate on December 10, 2026 (free listings only: anything that charges is not a fit). **No bot account:** creating one got both it and the founder's GitHub account suspended (December 10, 2026); never create or ask for another account. Until a route without an extra account exists, verified targets and tailored entries are recorded and reported, not sent. The morning research session looks for free, maintained directories and resource lists that genuinely fit, checks each one's rules, records it in `distribution/targets.toml`, and queues one tailored entry per verified target. **List the website, not single studies** (founder, December 15, 2026): an entry names The Economic Node and links https://theeconomicnode.com/; a single study only where a list is purely topical and would not take a general site. Submissions to curated lists follow the standing decision in `CHANNELS.md` and are queued as `distribution/submissions/<id>.toml` in the weekly batch. One line, the study's own title, a description no stronger than its published summary, the list's own format. Check the target's contributing rules first and record them in `distribution/targets.toml`. A rejection is final.

## 12b. Study packages, video and email

`python3 tools/distribute/package.py studies/<slug>` writes a study's whole package from its published files only (`studies.json`, `study.json` and the chart files in `outputs/`): the launch thread in "the finding" format (Bluesky, Nostr, X without the link) and the Nostr article; the follow-up formats (section 7a) on free slots; a 30 to 60 second captioned vertical video; the narration (podcast and long video); and the two narrated Shorts. Captions and lines are sentences from the page; the tool refuses to cut a sentence that is too long rather than reword it.

- **Video** (`tools/distribute/video.py`): title card with the one-sentence finding, one frame per chart with its published caption, end card with the link. Narrated (founder, December 14, 2026): the podcast's disclosed AI voice reads exactly the words on screen, then a closing line that discloses the voice; no music, no AI presenter. Sent to Bluesky and X attached to the first post, with a second post under it linking the full study (Bluesky, Threads; X without the link, as always), in the caption on TikTok and Instagram, and to YouTube with the summary and link as its description, only while `VIDEO_ENABLED` is true.
- **Before release** (founder, December 19, 2026, release-process audit): `python3 tools/distribute/package.py --preflight studies/<slug>` runs every release-morning check that needs no new compute (editorial fields word for word on the page, the content bank and its standards stamp, the narrated video's estimated length, the Shorts' scripts). Release check 31 and the trust-checks workflow run it for every study whose launch is ahead. The narrated video is estimated at about 1.85 words a second and must stay under 85 s (cap 90 s). When a video still runs over after the voice is made, `video.py` drops only a slide marked `"optional": true` in study.json `video`, never the finding or its qualification; with nothing optional it fails.
- **Package manifest and fixes** (same decision): `package.py` writes `package.toml` next to the launch thread, listing every expected asset as `completed`, `skipped` (on purpose: `--no-video`, `--no-media` and `--no-shorts` need `--reason`) or `missing` (it failed or could not be made here). `check.py` lists every missing asset on each run until a follow-up pull request completes it or the release owner records it as skipped with the reason. Fix a post in its source (the bank, or study.json), never in the generated `post.toml`: a rerun refuses to overwrite a hand-edited file unless `--force`. Post times are New York time (launch 9:45 AM, videos 10 AM, the daily post 4 PM), written in UTC.
- **Where the clip data lives** (founder, December 19, 2026, release-process audit item 6): a study's video slides (`[video]`, `[[video.slides]]`) and Shorts scripts (`[[shorts]]`) are in `distribution/media/<slug>.toml`, outside the signed study package, so fixing a clip is a post-only change with no re-signing. Editorial research fields stay in the signed `study.json`. `package.py studies/<slug> --move-media` moves the blocks out of an older `study.json` (then re-sign); release check 32 warns while an upcoming study still has them.
- **Narrated video and podcast:** see 12c. Made only by CI (`media.yml`, after the release merges; founder, December 19, 2026). The podcast reads the whole article; the narrated video (the page top, about 3 minutes) goes to YouTube only, two days after the thread.
- **Short-clip rule** (founder, December 12, 2026; captioned videos and Shorts alike): a clip carries (1) the interesting finding, (2) the qualification that materially changes how it should be read, and (3) why it matters. That is enough: no methodology squeezed in. Use only page sentences that stay accurate when heard or read on their own, outside the article's context (a finding about outputs must not sound like one about people, holders or their intentions). Never make a clip because a sentence is catchy; make it because the finding stays accurate on its own. The aim is not to hide caveats but to make accurate findings worth watching. Pick the sentences in `study.json` `shorts` and `video` (`{"slides": [{"chart", "caption"}]}`, captions word for word from the page, checked by `package.py`); the plain-language finding sentence alone rarely qualifies. A clip that fails review is kept with its review in `distribution/held/` (post file renamed `post.toml.held`), never deleted.
- **Video and audio rules (founder, December 20, 2026, video and audio audit; 35 simulated sessions, newcomers and a Bitcoin-savvy panel).** For every study whose page has a published everyday comparison (`study.json` `hook`, word for word on the page, layer 1, fact-reviewed with the study; checked by `package.py`): (1) every Short and the narrated video opens on the comparison, in large words and in the voice together; still watching after 3 s, of 48 newcomers: comparison 43, plain line 18, formal question 5, number first 23 (wrong beliefs 9). (2) The finding Short is 40 s at most and carries one limit; no "Result:" line. (3) The AI-voice notice is never the opening card or first spoken line: the label stays on screen the whole time and one spoken line comes at the end (a notice card first held 3 of 24). (4) The "limits" Short is the comparison, "But what don't we know?" and one limit (21 of 24 stayed, against 3 for the verbatim list). (5) The narrated video is that comparison, the finding sentence and "What it doesn't show", about 35 to 40 s (24 of 24 finished; the 2-minute page top: none). (6) The podcast opens on the comparison and the finding sentence (15 s), then the disclosure, then the whole layer 1 (right say-backs 21 of 22, against 18). Not built, on purpose: a shortened episode, an on-screen key phrase per paragraph, a spoken-form rewrite of the text (only pronunciation changes: year ranges are said in full; `narration.py` `audio_warnings` lists ear-trips, long sentences and bracketed asides as WARN). The limit line plays within the first 40 s of any video. A study without a hook keeps the forms below until its page gets one. Existing uploads stay; only unposted media are remade.
- **Shorts** (`tools/media/shorts.py`, founder decision December 10, 2026; the forms below apply to a study without a hook): two narrated vertical Shorts per study, one complete idea each: "The finding" (since December 20, 2026: the study's plain line from `studies.json` in large words and spoken first, then the finding sentence, then "What it doesn't show", over the key chart, under the study's own title with no label before it; simulated viewers still watching after three seconds went from 4 of 36 with the formal question first to 32 of 36 with a plain sentence first. A study without a plain line keeps question, short answer and result type. A published everyday comparison, once the article has one, is the better first line: set it in `[[shorts]]`) and "What this study does not establish" (the study's limitations and its strongest alternative explanation). Every line is a published sentence; the podcast's disclosed AI voice reads it, subtitles are burned in, and "AI-generated voice" stays on screen. A study can pick other published sentences in `study.json` `shorts`. YouTube only, so they don't count against the social caps; uploads stay private until Google's audit passes.
- **Email: the weekly digest** (`tools/distribute/digest.py`, workflow `distribution-digest.yml`, Mondays 16:00 UTC, about an hour after the Monday release so that study is in the same day's email; founder decisions December 10 and December 20, 2026). One email a week to subscribers who opted in on `/subscribe/`, with that week's new studies (methods notes are left out; up to four at the current pace). The subject is the lead study's reader question. With two or more studies, a short menu of their questions opens the email. Each study has its question, finding sentence, key chart, the first sentence of "What this means for you" (`for_you`; `why_it_matters` when there is none), what it doesn't show, and the link. Subscribers read fewer than two items, so the order matters: slugs listed in `distribution/digest-order.txt` (one a line, most appealing to a general reader first; the release agent adds a study there when it is booked, from the reader-appeal lane) come first, the rest newest first. `why_it_matters` and `does_not_show` should each be one sentence of 25 words or fewer; `digest.py --preview` warns when they are not. Sent only in weeks with at least one study, only while `EMAIL_ENABLED` is true, and only for pages that arrived through a merged pull request. It replaced per-study emails; queue posts may carry `email` only for corrections. The promise to subscribers is one sentence (`digest.EMAIL_PROMISE`), and the sign-up box and the welcome email must say the same.

## 12c. One narration: podcast, long video, subtitles (founder decision, December 10, 2026)

Every study gets one narration (methods notes get none), and every audio and video asset comes from it: the podcast episode, the Listen line on the page, the 16:9 narrated YouTube video (studies), its burned-in subtitles, the transcript, captions files and chapters.

- **Two cuts (founder, December 13, 2026).** The podcast episode and the page's Listen line read the whole article (layer 1, about 15 minutes for a study): people choose to listen to a podcast, so they get the full story with its caveats. The narrated YouTube video reads only the top of the page, about 3 minutes: the title, "The finding in one sentence", "In 30 seconds" and "What it means", each section whole and word for word (`narration.py` `VIDEO_SECTIONS`; `narration.py script <slug> --top` shows it). Video viewers drop off fast, so the short cut gets watched to the end, and its closing points to the full study and the podcast. Layers 2 and 3 are never read aloud. The two Shorts are unchanged (the finding; what the study does not establish). Applies to every study, published and future: a video made from another cut is stale, and the catch-up remakes it (uploads stay private until approved). `tools/media/make_media.py` reads the page's own text, in order, with a free open-weight voice (Phonon 31M, Apache 2.0, voice Miles, founder choice December 12, 2026; no paid service; `tools/media/voice_samples.py` compares candidate voices), so nothing in audio or video can differ from the approved page: no rewording, no summary, no old number, no missing caveat. Left out: tables, code and anything marked `data-audio="skip"`.

- **Disclosure:** a fixed opening and closing say the voice is AI-generated and the words are the published text; the show and every episode description say it too (Apple Podcasts rule 1.11), and YouTube uploads set `containsSyntheticMedia`. Never present the voice as a person.
- **Approval:** the narration is made on the publication's pull request (workflow `media.yml`, or `package.py` for a study) into a draft release; the merge that publishes the page publishes it. `pages.yml` checks each file against `media/<id>/episode.json` before the feed lists it.
- **Hosting:** audio and video in GitHub releases (no bandwidth or size limit); the feed, transcripts and captions on our own domain, so the feed can move hosts without losing listeners.
- **Corrections:** a page whose text changes gets a new narration and a new release; published files are never replaced.

## 12d. Audience discovery and automated following (founder decisions, December 10, 2026)

The accounts follow a few people a day whose work is on what we publish, so the people most likely to care see the work. Following is the only automated interaction: no likes, replies, reposts, messages or outreach, ever. This feature was exempted from the "no outreach until 8 studies" rule. Tools: `tools/distribute/follows.py` (hourly, `distribution-follows.yml`) and `tools/distribute/audience.py` (daily, `distribution-audience.yml`); settings: `distribution/follows.toml`. Both workflows are started by the PC dispatcher.

- **How many:** at most 20 follows a day per platform (hard-coded; the settings can only lower it), spread at random moments across the day's runs, at most 3 per platform per hour. Fewer when there aren't enough genuine candidates: quality comes first.
- **Who:** an account that cited or discussed our work (a mention, reply or quote of our account, or a post linking theeconomicnode.com), or one with a post from the last 14 days on a topic we publish whose profile says it does research, economics, data, policy or journalism. Candidates come from topic searches (`follows.toml`, published studies only) and from **second-degree discovery**: the follows and followers of relevant accounts (accounts the tool followed, plus research publications in the private `follows/seeds.txt`), each still needing its own recent on-topic post. Smaller, emerging accounts get a small ranking bonus. Screened out: spam and promotion profiles, follow-farm accounts (following thousands, ten times their followers), Bluesky accounts under 50 followers or with moderation labels, accounts we blocked or that block us.
- **Never:** bought follows, anyone picked for private reasons, follow-then-unfollow, re-following anyone the tool followed before. The single unfollow is the founder's veto of an account the tool followed.
- **X: a daily list, followed by hand.** X removed following from every self-serve API plan on April 20, 2026, and its automation rules ban bulk or indiscriminate following, so the tool never operates X. Each morning `audience.py` picks up to 20 X accounts for the founder: X handles that relevant accounts published on their own Bluesky or Nostr profiles, and accounts found by the morning research session (`follows/x-research.jsonl`). Ranked, with a direct link, the reason, a category and a score, never repeated (`follows/x-recommended.jsonl`). Free only (founder, Dec 10): X's API is never called, so links are not tested against X.
- **Instagram, Threads and TikTok: short daily lists, followed by hand** (founder asked for automatic follows, Dec 14, 2026). None of them offers a follow endpoint (Instagram Graph API, Threads API, TikTok API scopes), and automating their apps breaks their terms and risks the accounts (our Facebook account is already permanently disabled), so the tool never follows there. `audience.py` adds up to 5 accounts a day for each (`[hand_queue]` in `distribution/follows.toml`), built like the X list: links that relevant accounts put on their own Bluesky or Nostr profiles, and accounts found by the morning research (`follows/<platform>-research.jsonl`), never repeated (`follows/<platform>-recommended.jsonl`). They go to the founder in the same daily thread as the X list.
- **Record, running list and veto:** every follow is logged the moment it happens with the post that justified it (`follows/log.jsonl`). `follows/FOLLOWS.md` is the running list, day by day, of accounts followed automatically and X accounts given to the founder. `follows/discovered.jsonl` is the audience record (every eligible account found, its fields of work, how it was found, any X handle). `follows/veto.txt` is read on every run. All of it is in the private research repository because it names people; the public Action logs show counts only.
- **Daily report:** `follows/reports/<date>.md` (A: X list; B: Bluesky and Nostr found, followed, follow-backs, warnings; C: directories; D: what is working, by source and field). Claude posts it in the project each morning.
- **Off switch:** `enabled = false` in `follows.toml`, or the variable `FOLLOWS_ENABLED=false`, or `DISTRIBUTION_ENABLED` not true.
- **Self-pausing:** a rate-limit answer pauses that platform for 48 hours; any other warning (refused sign-in, account restricted, a relay refusing us) pauses it until `follows/pause/<platform>.json` is deleted. The run fails, so GitHub emails the owner, and the next distribution agent checks before clearing the pause.
- **When a study is published,** its publication pull request may add a `[[topics]]` entry with a few searches drawn from the study's question. Topics and keywords only in this public repository; never a person or account.

## 13. Measuring and optimising

The aim is for more of the right people to read, use and cite the research. Optimisation may change **how and when** we say something. It never changes **what** we research, conclude or claim (operating rules, sections 5 and 8).

**What we measure, in order of importance**
1. Visits to study pages from each post: the public GoatCounter dashboard, Campaigns (each link carries `?ref=<platform>&campaign=<post id>` when `LINK_TAGGING` is on).
2. Downloads of data and code, citations and reuse (tracked in the monthly review).
3. Interactions on each platform (likes, reposts, replies, quotes; X impressions): the weekly metrics run, `metrics/REPORT.md` on the `distribution-log` branch and the run's summary page.

Follower counts and likes are not goals; they are a weak signal of reach.

**Guiding questions** (founder, December 11, 2026): progress is judged by three questions, which head the monthly report's moat section with a proxy each (`impact.py`, `moat`): (1) are new studies generating genuinely worthwhile research questions (next questions and connections posed, and taken up by later studies); (2) are connections between studies producing findings neither could establish alone (connections tested; studies that test, qualify, replicate, contradict or synthesise two or more earlier ones); (3) is the accumulated research making us better at answering important economic questions (public findings with status; reader questions with at least one study). Indicators, not targets.

**The moat** (founder, December 12, 2026): the competitive unit is the accumulated research programme, not the single article. Academics often publish one or several excellent papers on one aspect; few maintain a continuously updated, interconnected public programme across the Bitcoin economy. Our advantage, in order: (1) **accumulation**: a historical record, with consistent methods and transparent limitations, that lets findings be compared across market eras and grows more useful with every study; (2) **accessibility**: research that is understandable and useful beyond the specialist community; (3) **breadth**: a large, continuously expanding empirical programme across many connected dimensions of Bitcoin's economy; (4) **continuity**: full-time, sustained attention that follows developments instead of publishing one snapshot and moving on; (5) **connection**: relationships between findings across investigations. A large programme doesn't make each study distinctive: each still avoids unnecessary duplication and represents earlier findings accurately, but it needn't outperform every individual paper. Posts never claim any of this as being first or only (section 4).

**Describing TEN to outsiders** (founder decision, December 15, 2026, competitor map): fixing a test in advance no longer sets TEN apart (academics now freeze protocols in public and get press coverage for it). So whenever copy describes TEN to someone outside (the media kit's "Who we are", replies to enquiries, new profile or press text), the claims go in this order: (1) **nothing to sell**: TEN does not sell the financial, exchange, custody or analytics products it investigates and has no token; (2) **the dated record across Bitcoin's eras, nulls included**: findings compared across market eras, results that found nothing reported with what they rule out, every correction listed; (3) **writing for curious general readers**. Fixed-in-advance methods, timestamps, signatures and open data and code come after, as the proof underneath, not the lead. The About page is not rewritten for this (founder, December 15, 2026: its independence text stands). The programme moat above is unchanged; this is only the order of the public claims, and section 4 still applies (never "first" or "only").

**Moat indicators** (founder decision, December 10, 2026): the monthly impact report has a "Moat indicators" section, read from data we already hold: studies with timestamped protocols and versioned evidence, years of consistent series, declared cross-study relations, retests and replications, citations and reuse, and documented corrections (`tools/monitor/impact.py`, `moat`). They are indicators, not targets.

**Readers by channel, under five priorities** (founder decision, December 10, 2026): channels are judged by what they bring (new readers, returning readers, subscribers), not by activity. The monthly impact report has a "Readers by channel" section (`tools/monitor/readers.py`), organised under the five six-month priorities: (1) recognition of the research identity, (2) connected reading, (3) which channels bring new and returning readers, (4) external citation and dataset reuse, (5) a record of quality and independence. Visitors by channel come from GoatCounter (`GOATCOUNTER_API_TOKEN`, read-only; SETUP §7 step 5); without that token the report reads the public visitor counter (monthly visitors for the site and each page, no channels), subscribers by channel from Buttondown (the site's signup forms record the page and the referring channel in UTM fields). GoatCounter keeps no visitor identity, so "new" and "returning" are split by channel (follower channels: newsletter, feeds and podcast apps, direct; discovery channels: everything else); returning readers are measured directly only for email (opened or clicked in the month).

**Footprint at 8 studies** (founder decision, December 10, 2026): the milestone is 8 studies plus a measurable footprint. The footprint is a fixed set of measures defined now in `tools/monitor/readers.py` (`FOOTPRINT`): monthly readers, share of readers from discovery channels, channels that bring at least 5% of readers, email subscribers, returning email readers, citations of study DOIs, dataset downloads, and credited reuse plus outside mentions. Every monthly report shows them; at 8 studies `milestones.py` opens the task to report them to the founder. The definitions are never changed after the fact.

**Labels.** Each post may carry labels describing its presentation, which the weekly report groups by:

```toml
[labels]
format = "thread"          # thread | single | chart-card | week-on-chain | correction | re-share
hook = "question"          # how part 1 opens: question | number | finding | method
visual = "chart"           # chart | none
link_position = "last"     # first | last | none
experiment = "hook-2027q1" # optional: a named test (needs arm)
arm = "A"
angle = "finding"         # the editorial format (section 7a): finding | discovery | surprise | method | limits | next-question | update
slot = "launch"           # takes a weekly publication day (section 10): launch | follow-up | update
```

The report also groups by hour and weekday automatically.

**Experiments.** Within one approved batch, two presentations of the same published material can be compared, for example a question opener against a number opener on two chart cards from the same study.
- Both arms are drafted, checked and approved together. They make the same claims, at the same strength, from the same source. Only presentation differs: opener, order, chart or no chart, link position, time.
- Never test claim strength, emotional framing or anything the playbook forbids. A version that is less accurate never "wins".
- Name the experiment and say what you'll compare in the pull request. Conclude only once each arm has at least 8 posts on a platform. Below that, the report marks the group "too few" and the difference is noise.
- Write the result as a one-line change to this playbook (for example "open chart cards with the number") in a later pull request, so the founder approves the change.

**What results may change:** posting times, cadence within the limits above, formats, openers, chart use, link position, which platforms get which formats. **What results may not change:** topics, which studies get distributed, findings, claim wording, or the order of research. Engagement can break ties between ready posts, nothing more.

**Monthly.** The monthly portfolio review includes a short distribution summary: visits to study pages by platform, the best and worst three posts by visits, the state of any experiment, and any proposed playbook change. It opens with **one reach number: newsletter subscribers** (founder decision, December 15, 2026, competitor map): the active Buttondown count at the end of the month from the readers report (`tools/monitor/readers.py`, "Email subscribers", existing `BUTTONDOWN_API_KEY`), written as one line, "Newsletter subscribers: N (last month M, change +/-K)", with M from last month's review. It is the first line of the review's message to the founder. One number, tracked monthly, to see whether the weekly deposits are adding up; no dashboard and no other reach figure beside it.

## 14. Discoverability beyond the feeds

- **Atom feed:** `https://theeconomicnode.com/feed.xml` lists each published study and correction. Feed readers, aggregators and, later, a newsletter can all use it.
- **Newsletter:** Buttondown, with the signup form on `/subscribe/`. Sent from mail.theeconomicnode.com.
- **Verification:** footer links with `rel="me"` (Mastodon verification), the Bluesky handle `@theeconomicnode.com`, and `theeconomicnode.com` as a verified Nostr name. They are set in `site.json` once the accounts exist.
- **Profiles:** set once at setup, with identical bios. No recurring hand work such as pinning threads or asking for starter packs (founder decision, December 9, 2026).
- **Machine-readable corpus** (`tools/corpus.py`, built with the site): `/research/catalogue.json` is one JSON-LD index of everything published (question, short answer, finding sentence, result type, measure, limitations, strongest alternative, open questions, datasets, code, protocol, DOIs, charts, links between studies); `/feed.json` is a JSON Feed of new publications, datasets, new versions, data-through updates, corrections and methods notes; `llms.txt` points to both and to each study's data, code and protocol. No API, endpoint or dashboard.
- **Data and citations in the tools people already use** (founder decisions, December 10, 2026; `tools/reuse.py`, built with the site): `cite.bib` and `cite.ris` next to every study (the study and its dataset, so the data is citable on its own; linked from "Cite this study"); in the data API, a Frictionless `datapackage.json` with every column's type and meaning, a README with Python, R and DuckDB examples, and Parquet copies; `/data/charts.json`, a machine-readable index of every reusable chart (an index, not a gallery). Each study with data gets a "reproduce" notebook (`notebooks/<slug>.ipynb`, `tools/distribute/repro_notebook.py`) that loads the data and reruns the study's own code; it is pushed to Kaggle beside the dataset mirror, and study #1's carries an "Open in Colab" link as a pilot. The Zenodo deposit links the dataset (isSupplementedBy) and the code (isCompiledBy) as DataCite relations.
- **Finding card, facts file, badge, citations and change feed** (founder decisions, December 10, 2026; `tools/reuse.py`): each study with a `discovery` gets a static, versioned finding card (`/research/<slug>/embed/finding-v<version>.svg` plus an HTML snippet: number, sentence, "does not show" line, link, credit); a new version makes a new file and a published card never changes. `/data/<slug>/facts.json` states the finding word for word with its population, period and caveat (listed in the catalogue, the data API and `llms.txt`). The reuse package carries a "data: The Economic Node" badge with the dataset version (`/badge/<slug>-v<version>.svg`, markdown and HTML). "Cite this study" shows APA and Chicago text beside BibTeX and RIS. The data README adds Google Sheets `=IMPORTDATA` and Excel Power Query snippets. Every download is `<slug>-v<version>.zip` with the CSVs, README, `datapackage.json`, `CITATION.cff` and `LICENSE.txt` (source URL, version, licence, citation, methods link). `/data/feed.xml` and `/data/feed.json` list dataset releases, revisions, methodology changes and corrections (study.json `changelog`: `[{date, type, text}]`). Each per-chart embed link carries a quiet "Free to reuse with credit". Rejected: scoreboard, knowledge graph, daily endpoint, browser extension, dbt package, slides, display feed, public "used by" list; a CLI waits for 8 studies; a calendar feed comes with the event calendar at 8.
- **Google Scholar** (founder approval, December 10, 2026): after each build, `tools/study_pdf.py` prints every study page to `/research/<slug>/<slug>.pdf` with headless Chrome. All layers are opened, and navigation and media are hidden. The page itself is printed, with no separate text. Only once the PDF is verified does the page get `citation_pdf_url` and a "PDF" button next to BibTeX. Scholar reads that tag with the other citation_* tags. A failed PDF leaves the page without the tag.
- **Podcast soundbites:** each episode in `/podcast/feed.xml` carries a Podcasting 2.0 `podcast:soundbite`, a clip of up to 60 seconds that apps such as Fountain offer listeners to share. It's the surprising part of the study. It ends at a caption break. It's never the finding sentence alone, which drops the study's scope when heard on its own.
- **Embeddable charts:** every chart in `study.json` `charts` (and the key chart) gets an SVG with the attribution, study link, period and licence drawn into the image, the original PNG where there is one, and an HTML snippet. Its "Embed this chart" control sits directly under the chart (copy embed code, copy image URL, download SVG or PNG, data, HTML snippet, credit). There is no central embed section at the end of the page (founder decision, December 10, 2026: redundant with the per-chart controls).
- **Reuse next to the content (founder rule, December 10, 2026):** every distribution feature sits where a reader meets the thing it belongs to, never only at the bottom: embed controls under each chart, data copy under each chart, and a "Use this study" bar (cite, data download, reuse package, Ask your AI) shown before and again after the article; the citation formats and the AI menu open in the bar after the article (founder, December 12-13, 2026). `build.py --check` and the release check enforce the chart links. No tracking pixels; reuse shows up in referrer counts and the monthly impact report.
- **Search and link previews** are handled by the site (preview cards, sitemap, `llms.txt`). Google Search Console and Bing Webmaster Tools are verified, and IndexNow pings run after each deploy; see RUNBOOK.md, "Search engines".

## 14a. Automated checks and reports

| Report | When | What | Where |
|---|---|---|---|
| Site health (`tools/monitor/site_health.py`) | Mondays | Sitemap pages load, canonical URLs, metadata and structured data, internal links, feed, `llms.txt`, study records and DOIs | `monitor/site-health/` on `distribution-log`; a failure emails the repository owner |
| Indexing (`tools/monitor/indexing.py`) | Mondays | Per study: Google Scholar citation tags on the live page, OpenAlex and Semantic Scholar indexing, DataCite or Crossref DOI metadata, the Zenodo record and the GitHub links it names, and a study still without a DOI 7 days after publication. Reports only what is missing or wrong | `monitor/indexing/`; a problem emails the repository owner |
| Podcast health (`tools/monitor/podcast_health.py`) | Daily | Feed valid and complete, every episode's audio loads at the stated size, every merged narration in the feed, episodes listed on Spotify (and Apple once listed) within 3 days | `monitor/podcast/`; alerts only on failure: new problems, then weekly while they last |
| Impact (`tools/monitor/impact.py`) | 2nd of each month | Citations of study DOIs, Zenodo views and downloads, mentions without a DOI citation, GitHub reuse with and without credit, challenges; every occurrence classified (direct citation, uncited mention, independent corroboration, contradiction or competing explanation, possible misrepresentation, reuse of a chart, dataset or method; the middle three are provisional keyword matches to be read); Search Console internal-linking recommendations (`search.py`, only if its key is ever set) and the search-demand map (`search_demand.py`, founder Dec 19, 2026: real searches matched to published studies, plus searches no study answers with a weak-results check recorded in `monitor/search-demand/`; a reading list for idea intake, never a reason to pick research or write a generic article; first useful data needs about 30 days); a citation trend per study (OpenAlex and Semantic Scholar, month by month); and from Bing (`bing.py`): sites linking to us (new, broken, likely spam; intelligence only, never a link request) and searches with many views but few clicks, as suggestions for clearer titles that never change a claim | `monitor/impact/` |
| Readers by channel (`tools/monitor/readers.py`, inside the impact report) | 2nd of each month | Visitors by channel and top countries (GoatCounter), new subscribers by channel, returning email readers and each email's delivered, opened and clicked counts (Buttondown), under the five six-month priorities; the footprint table reported at 8 studies. The same month is also saved as data in `monitor/audience/<YYYY-MM>.json` (aggregates only), because email results and monthly audience figures cannot be rebuilt later (founder, December 16, 2026) | `monitor/impact/`, `monitor/audience/` |
| Discovery (`tools/monitor/discovery.py`) | 2nd of each month | New external research on Bitcoin economics (arXiv, OpenAlex) | `monitor/discovery/`; read by the studies workstream for idea generation and literature checks |

Reports count what happened. They never change what we research or conclude (section 13), and discovery is a reading list, not an agenda: no finding is shaped to join a trend.

## 15. Attribution and escalation

- **Uncredited reuse on GitHub** (a repository containing one of our published dataset files without referencing us) gets one standard, polite attribution request, opened as an issue from the institution's bot account, at most three a month and never twice to the same repository. It is on only while `ATTRIBUTION_REQUESTS_ENABLED` is true, and stays off until 8 studies are published.
- **Everything else is recorded, not chased:** scholarly works or sites that mention us without citing a DOI, and any reuse outside GitHub. Our datasets are CC0, so attribution is a courtesy, never a demand.
- **Escalation** is the only thing that reaches the founder: an issue labelled `escalation` on our repository when a repository with 100 or more stars still has no credit 60 days after our request, and the automatic email when the weekly site-health check fails.

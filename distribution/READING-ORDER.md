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

**Titles** (tested on the six published studies: 75 title versions in three rounds, each shown to twelve readers inside a list of six titles, as on the Research page). Readers tap one or two titles in a list and skip the rest, and the title decides it alone. What held up in every round:

- The title is the question a newcomer would ask, in everyday words. "Is bitcoin spent more or less than it used to be?" was tapped by 8 of 12; the title that stated the same finding ("Bitcoin: small coins move more, bitcoin overall moves less") by none. Titles that state the finding drew 0 to 4.
- No word a newcomer does not know. Every title with "coins", "blocks", "miners", "mining reset", "round to", "counted in", "sums" or "whales" drew 0 to 2 taps of 12. Say what the reader would say ("spent", "cheating the rules"), and only where the word names what the study measured: "busy" drew taps for a study of how fast blocks came, and all twelve readers then expected an article about how many people use Bitcoin.
- No claim about what people think, want or intend, even as a question. "Do people think in Bitcoin, dollars, euros or yen?" drew 12 of 12, and the study behind it counts amounts and cannot say what anyone thinks (EVIDENCE-WORDS.md). Ask about the thing measured: "Dollars, euros or yen: which shows up most in Bitcoin?".
- Readers expect a story about people from every title, whatever it says. So the lede and "In 30 seconds" say early what the record cannot show.
- The limits stay: 60 characters, Bitcoin in the title, never more conclusive than the finding, and the standalone test (WRITING-STANDARD.md section 3). The search title is separate and follows SEARCH-METADATA.md.
- Before a study is booked, five title versions go through the title test (`tools/reader_sim/README.md`, "Titles"), beside the current titles of published studies. A title that no reader taps, or that three or more readers name a word in, is rewritten. The same title can swing between lists, so a version counts as better only when it wins beside different neighbours.

**Reader questions and title wording** (tested on 68 study ideas and the 26 published, booked and open titles: each as a plain question inside lists of ten, read by twelve simulated newcomers twice and by six informed readers; twelve ideas in three wordings). The same idea moved from 1 of 24 taps to 12 with a different wording, so the wording is settled before the study is written, not after. This adds to "Titles" above:

- Every study carries one reader question from the moment it is proposed: the question a newcomer would ask, which the study can answer. The title is built from it. The research repository's question screen (`ranking/README.md`, "Question screen and reader lanes") tests it in at least two wordings.
- An everyday verb the reader does themselves: "pay", "spend", "lose", "send", "cost". "Does anyone actually use bitcoin to pay for things?" drew 16 of 24.
- A comparison the reader already knows (a card payment, a bank transfer, cash, gold) or a claim they have heard, named plainly ("People say bitcoin is ...; is it?").
- Something that can be counted. Questions with "how many", "how often" or "how much" drew no doubt; "Is bitcoin becoming ..." and "Is bitcoin safer ..." drew doubt from a third of readers or more.
- No metaphor and no insider noun. Besides the words listed under "Titles": "block space", "node", "custody", "holders", "fixed supply", "quantum" and "claims" each cost the title most of its taps.
- A wording counts only when it holds in two lists beside different neighbours. Never test beside one very strong title: it takes the taps from every other title in the list.
- A study that keeps the informed readers and loses the newcomers in two or more wordings is not reworded further. Its title is written for the reader who follows Bitcoin, and it is not the lead item of a week.
- The wording never widens the finding. A question about what people think, want or intend is not used when the record shows only coins and amounts.

**Voice** (simulated voice read of the six published studies, December 20, 2026: twelve newcomers and six professional readers per text, 30 panels). Readers called the writing careful and dry, and most could name nothing they would recognise again. Rewording openings moved little; these did, or guard against what made things worse:

- The opening paragraph starts with the concrete thing: an amount, a habit, a temptation, a common belief. A sentence about economics in general ("one of the oldest questions in economics") never comes first; if it is needed, it comes after the reader has the example. Readers' hooks were always the concrete line.
- "What this means for you" opens with the reader, and states the limit that most changes the reading by the second sentence. Never thin the limits to sound warmer: a warmer version with fewer limits doubled the readers who left believing a cause the study did not show (3 to 6 of 12).
- No general disclaimer in the article ("not a view on bitcoin as an investment", "not financial advice"). It was the sentence most often read as fine print. The site footer carries it once; limits in the article are about this finding.
- "The surprising part", "The strongest counterargument" and "What we can't tell" may carry their point after a colon ("The surprising part: the yen and the pound are missing"). The other headings stay exactly as written.
- Every study page opens with the same two sentences on who is talking, added by build.py from site.json. Professional readers' main reason not to return was not knowing who is behind a study; with the line, four of six heard "a curious person" where one had.
- The named devices keep the same names everywhere they appear, in the article, the email, posts and video: "The finding in one sentence", "In 30 seconds", "How to read this", "What it doesn't show". Readers who came back to them recognised them; they are the signature.
- The finding sentence is where newcomers trip most ("for the amount held", "beyond chance", "same-age coins"). Test several candidates on simulated readers before release, as with titles. The form that tested better is under "House voice" below.

**House voice for the article** (writing audit, December 20, 2026: the article top of three studies rewritten and read by the same twelve newcomers and six professional readers, 45 sessions; founder approval the same day). The article was correct and careful and sounded like a textbook. The same article in the same order, written the way a curious person talks, was said back correctly by 11 and 12 of 12 readers where 8 and 9 had managed it, and readers who would read another article went from 3 and 2 of 12 to 8 and 6. Wrong beliefs did not rise. This adds to "Voice" above and changes none of its points:

- Short sentences, most under 15 words. One idea each.
- The opening is a scene the reader can picture, then "we" going to look, then what we found. Each answer gets its own line when there are two or three ("We found the dollar. Clearly.").
- One number a point. A point of "In 30 seconds" or an article paragraph carries the one figure that makes it, plus what a worked example needs. Ranges, date windows and unit definitions go to "Methods and full results"; the article says "about". Release check "article voice" warns from the fifth figure in one point (years and the base of a worked example are not counted) and at a range in the article, as far as "Questions".
- "What this means for you" holds one comparison from the reader's own life that is exactly true to the mechanism ("the cash in your wallet moves; savings you have not touched in years do not"), and the limit by the second sentence, as "Voice" says.
- The finding sentence is a plain claim or an everyday comparison, with no unit and no method word. On two studies of four this form raised readers who would read on from 3 to 7 and to 6 of 12 and removed the top trip; on the other two nothing beat the current sentence. It still says what was measured and over which period, as WRITING-STANDARD.md section 3 requires of every reused text ("From 2016 to 2024, ..." is the scope; the standalone check asks for it). This governs study.json `finding_sentence`, which the page, the email and the deposits all reuse. The exact figures, with their ranges, sit in "In 30 seconds" and in "Methods and full results". The measured thing keeps its name where a plainer word would change it ("fee rate", not "fee"; "when blocks came slower", not "when Bitcoin was busy").
- Never fold a count into the finding sentence itself ("about 4 in every 100 are ..."). On one study that form raised readers who left with a wrong belief from 3 to 7 of 12. Counts belong in "In 30 seconds", inside a worked example.
- The plain voice drifts toward cause and toward what a person pays. A first rewrite in this voice read better and still failed its fact review on "why sending bitcoin costs more" and "a rare clean look". Every rewrite is read by the same readers before and after, and gets an independent fact review against the study's own figures, before a person sees it.
- The methods and materials layers keep their formal voice. Professional readers trusted the article top a little less in the plain voice (2.8 of 5 against 3.2), and all six still read on: what they wanted was the method one tap away, which the "For specialists" line and the "Study at a glance" card give.
- What the test can and cannot reach: a fixed yardstick text, a warm personal-finance post with no Bitcoin in it, scored 3.8 of 5 for warmth, 8 of 12 would read another and 3 of 12 would sign up. No study article will pass that, so the pass marks for the voice read are set against it (`tools/reader_sim/README.md`, "Voice read").
- Posts do not take the "we checked" voice wholesale. On four unsent posts it raised correct say-backs (27 to 36 of 48), stopped no more readers and raised wrong beliefs (4 to 11 of 48). Posts keep the rules under "Social posts": an everyday comparison first, one number, no unit up front.

**Methods notes and guides** (tested on the eleven notes and guides, six readers each, before and after). Newcomers arrive at a note with one question and leave within the first screen if it is not answered. With the four changes below, readers who could say what the page is about went from 77% to 91%, "written for someone like me" from 32% to 44%, and "found what I came for" from 23% to 35%. So every note and guide has:

- A title that is the plain question the reader has ("How can you check our numbers yourself?"), and a first paragraph that answers it in everyday words, with no term that needs explaining. The technical framing follows as the second paragraph.
- One worked example straight after the first paragraph, before any method ("you hold bitcoin worth $100 in one piece and pay a shop $30…"). It is exactly true to the note, and an analogy is used only where it is an accurate comparison (VOICE.md).
- The plain label "About this page: it explains how we work" (or "it shows how to use what we publish") ". It is not one of our studies and reports no new finding." The older label, "not an empirical finding", was the phrase readers most often left at.
- One "Read this next" link to a study at the end, with one sentence on why that study.

The title rules above apply to note titles too. Technical words further down a note (outputs, spending condition, Merkle tree, null hypothesis) still stop newcomers who read on; explain them where they first appear or leave them to the later sections.

**Charts** (tested on the twelve article charts, twelve readers each). Most readers take a chart from its title, a few from the shapes, and about half read only the first sentence of the note. So:

- The title states what the chart shows as a full plain sentence. Charts whose title did that were restated correctly by 11 or 12 of 12 readers; charts titled with a measure name ("Extra spends per coin", "timestamp shift") by 7.
- The first sentence of the note is the reading ("of every 100 amounts, about 2.6 more than luck would give…"). Anything else in the note is for the few who go on.
- No unit, code or statistical label on the chart itself: "sats", "beyond chance", "held out", "annualised", "tenth", "Fixed age mix" and "reset" were the labels readers stopped at. Use the words from the article, or say it in the title.
- Every chart has its numbers in a "Show the numbers" table. How the chart was made belongs in "Methods and full results".

A second test showed ten charts as shared pictures with no article around them, as a reader meets them in a feed, the chart gallery or a link preview (twelve readers each, published version against a redrawn one). It adds (`tools/STUDY-PACKAGE.md`, "Chart rules from the reader tests", has the full rules and the checks):

- The chart that travels is the simplest honest picture: a few bars or one line, with the number in the title. Bars with the number in the title stopped 12 of 12 readers and all restated it correctly; scatters, dot plots and several-line charts stopped 1 to 7, however they were relabelled. The number must need no baseline ("36% higher"); "2.6 more than luck gives" and "18 more per 100" tested worse than a plain title. Any other chart that leaves the page (card, gallery, post) is a simple picture too, or it is marked page-only: of five live charts shown alone, only the simplest line chart was restated correctly.
- A chart reads in the direction of its title, and its caption says it the same way round. No reversed axis.
- One title per chart, the same on the page, in the image, in the gallery and in search results (the chart page's browser title is the chart's own title, never a second, shorter one), and never stronger than the picture. A stronger verb in place of a qualifier ("net of chance") took wrong beliefs from 2 to 9 of 12.
- Readers turn coins and amounts into people. A chart about coins says "This counts coins, not people or purchases." where it will be read, not only in small print.
- An effect printed on a fitted line reads as a sure cause. Keep it in the note, with its scope.
- The note under the main chart is at most 60 words, best about 40, and starts with what to look at.
- Ordered periods or sizes are drawn in one colour from light to dark, not a different colour for each: that version stopped 4 of 12 readers against 1, with the same say-backs.

**Social posts** (tested on 27 unsent posts and eight rewrites, then, in the social voice audit of December 20, 2026, on seven first-line forms, five kinds of picture, four lengths, three video openings and three hashtag forms: twelve readers each, as a feed, 1,332 reads). Most posts were scrolled past by nearly everyone. What made the difference:

- An everyday comparison in the first line, or an expectation and its turn, with the finding by the second or third sentence. Of 48 reads per form, a comparison first line stopped 37 ("With cash, small notes get spent and big ones get saved. Bitcoin did not work that way."), an expectation and its turn 21, "We checked..." 19, a question answered at once 17, "If you..." 13, the number first 11 and a bare finding sentence 4. Rewrites that only swapped units for plain words did not help.
- One number, never first, and no unit, range or test phrase in the first part. The phrases readers left at: "than luck would give", "beyond chance", "typical fee rate", "less room than usual", "two-week periods", "right up to each reset", "coins (separate pieces of bitcoin)", "1,000 sats to under 0.01 BTC", "bitcoin spent per bitcoin held" (`plain_words.POST_FIRST_TRIPS`; `check.py` warns). If the finding cannot be said without one, lead with the comparison and keep the unit for the linked page.
- A picture on every post, and by default a card whose big line is the post's own claim in a few plain words. Under the same text a plain-sentence card stopped 34 of 48, a question card 24, a chart 21, no picture 18 and a big-number card 12. (An earlier run, against text-only posts that opened on the finding, had a big-number card stopping 10 of 12; beside a comparison-led text it no longer wins, and a bare number is read as a claim about people.) A card never shows a figure its post does not say. A chart makes a post "sound like a textbook" to newcomers: keep it for a launch thread's second part and for readers who know Bitcoin.
- One post, not a thread. A three-part thread was read to its end by 4 of 48; a single post, short or long, stopped about half. A thread's first part must carry the finding and its limit.
- The limit stays in the post's text, as one short sentence about the subject. With the limit only on the card, correct say-backs fell from 62% to 44%. About half of readers call any limit sentence fine print whatever its wording; that is accepted.
- Readers turn "coins" and "amounts" into people ("rich holders trade less", "people think in dollars"). A post about what miners or holders "would" do reads as what they did. Keep the subject the coin or the amount, and state incentives as incentives.
- A short video is decided in its first three seconds. Opening on a plain sentence in large words, spoken, kept 32 of 36 viewers past second three; the formal research question under a title card kept 4; the number first 16.
- Hashtags made no difference to who stopped (22 of 48 with none, with #Bitcoin, with three). The simulation cannot see discovery, so the hashtag rule is unchanged.
- Readers who already know Bitcoin (a panel of six) are different: they stopped most for an expectation and its turn or the number first, and found the everyday comparison talking down to them in 10 of 24 reads. Hence the Nostr trial wording (PLAYBOOK section 8).
- What carries over from the article voice: everyday words, one everyday comparison, one number, "we looked" as something we did, the coin or the amount as the subject, the limit stated plainly. What differs: the comparison comes before the finding, there are no fixed sections, and the limit is one sentence.
- One idea, read cold: the standalone test (WRITING-STANDARD.md section 3) applies in full, and the evidence boundary (EVIDENCE-WORDS.md) is unchanged.

Four real queued posts, rewritten to these lines and mixed into the same feeds as the originals: stopped 6 → 30 of 48, correct say-back 6 → 30, wrong belief 2 → 2. The rules are in `distribution/PLAYBOOK.md` 7f and 8.

**Coming back and signing up** (return, sign-up and trust audit, December 20, 2026: 61 sessions, 357 reads, on studies #6 and #16; founder approval the same day). What the simulation can and cannot judge comes first, because it sets how every number here is read:

- Simulated newcomers almost never give an email address and never come back by themselves, on our pages and on a warm personal-finance text alike (0 to 1 of 12 and 0 of 12 on every version). So no wording is chosen by simulated sign-ups, and no target is set for them. Sign-ups and returns are judged by real counts only: the weekly subscriber row, sign-ups by box position (the form's utm_campaign ends in `#mid` for the box inside the article) and the monthly report's "Return and sign-up" section.
- What the simulation can judge: whether readers reach the box, whether they would tap next week's link, whether they recognise the site at a third article, and whether an expert finds how to complain.
- The sign-up box sits where "What this means for you" ends, and a second one stays at the end of the page. At the end, 1 of 12 readers reached it; after "What this means for you", 8 to 10 of 12 did. A box straight after "In 30 seconds" did nothing. build.py places it (`add_mid_box`).
- The box offers the next booked study's reader question, never its result. A good question raised taps on next week's link from 3 to 6 or 7 of 12; a dull one did not. So every booked release carries a reader question that passed the question screen (`release_slot.py assign --question`), and build.py --check warns when the next one has none.
- Two guess buttons under that question were the only thing on any page a reader interacted with (3 to 4 of 12). They are a four-week trial judged by real taps: a booking gets `guess = ["first answer", "second answer"]` in `distribution/releases.toml`, both answers plain, neither one hinting at the result, and the buttons show only while site.json `newsletter.box_events` is on, which waits for the Privacy page to say such taps are counted. Never show what share of readers guessed what.
- One series line sits over every study headline (site.json `study_series`): by the third article readers recognised the site by it, and sign-ups by then went from 1 to 2 of 12. Its number is the study's place in the order of publication, never the internal study number.
- Tested and dropped: a monthly reader question, a "just this one answer" email, a sample email in the box.
- Trust while the founder stays unnamed: "Who answers for this study" opens "Research materials, code and data" on every study (build.py `who_answers_block`): author of record, how it was checked, how to challenge it, who pays (site.json `study_disclosure`, word for word), contact. With it 5 of 5 simulated experts found how to complain (before: 1 of 5); their trust score did not move. Never add a sentence about why no name is given: it lowered trust for 5 of 12 newcomers. Only a real outside name moved expert trust in the test, which is the founder's decision, never a wording change.

**Entrance and navigation pages** (tested on the home page and thirteen other pages, six or twelve readers each; reordered versions of four). Readers of these pages decide within about 100 to 200 words whether to tap something or leave. So:

- The first 100 words say, in everyday words, what the page is and what the reader can do next. A plain three-point opening on Methods raised "this is for someone like me" from 6 to 9 of 12 and correct say-backs from 8 to 11.
- A list of studies shows a plain question and a plain one-line answer for each (studies.json `plain`), never a taxonomy label ("Unit of account", "Velocity of money"). On the Research page this raised readers who tapped a study from 8 to 11 of 12.
- Moving sections around without rewording them changed nothing (home page), as with study articles.
- A page that answers a trust question (About, Independence, Support) answers it in the first two paragraphs: who is behind this, who pays, what AI does.
- Specialist words belong lower down or on specialist pages: "operational definitions", "frozen protocol", "datapackage", "null result", "DOI" were where readers left.

**Numbers an expert will check** (tested with a panel of five simulated experts on the six published studies, 30 reads; 43 of the 120 figures they tried to reconcile between the article and the deeper sections did not match at first read). Specialists read the article too, and compare it with the table under the chart and with "Methods and full results". So:

- A number in the article that is fitted, pooled or modelled says so in the same sentence in a few plain words ("fitted across all eight sizes"), or the "Show the numbers" table beside it shows that same statistic. An article sentence never describes a direction ("fell", "rose") that its own table contradicts.
- Where the article and a table use different cut-offs or periods for what reads as the same figure, the sentence names its cut-off.
- A subgroup or period that crosses the study's own bar is named in "What we can't tell" or linked from it, even when the pooled result does not cross it.
- A heading or a "Questions" answer says no more about what was fixed in advance than the audit trail records ("set before the test was run", not "fixed in advance and blind", when the data had been explored).
- One figure has one rounding everywhere on the page.
- The specialist's basics (sample size, interval, estimator, what was set in advance) are not added to the article. They sit in the "Study at a glance" card that opens "Methods and full results", one tap from the "For specialists" line (`tools/STUDY-PACKAGE.md`, "Expert layers").

**The simulation is a check for all of these.** A new or rewritten article, entrance page, chart text or batch of posts is read by twelve simulated newcomers before a person sees it (`tools/reader_sim/README.md` says how, and what blocks). It is a simulation: it points to where readers stop, and it does not replace the fact review, the outside reviews or the human editor. A study is also read by the five simulated experts before its preview: a figure they cannot reconcile, or a basic item they cannot find, blocks the preview (`tools/reader_sim/README.md`, "Expert panel").

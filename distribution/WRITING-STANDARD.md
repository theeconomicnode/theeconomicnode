# TEN writing standard: general readers, context and evidence

Founder decision, December 19, 2026. It adds to `distribution/VOICE.md`, `distribution/VOICE-EXAMPLES.md` and `distribution/EVIDENCE-WORDS.md`; it does not replace them. **Where any of them, or PLAYBOOK sections 6 to 9, disagree with this file, this file wins** until they are updated to match (VOICE.md changes only when the post-reviewer eval passes, so some of its lines lag; section 3c lists the known ones). It applies to every published, approved and future study, and to every derived text, including all pending and future social posts. Nothing already posted to social media is edited or deleted because of it.

**Purpose.** Make every TEN publication understandable and interesting to an intelligent, curious reader who may know little about Bitcoin, while keeping the precision and evidence standards researchers expect.

**The problem.** Not wrong words. Writing that assumes knowledge the reader lacks, drops needed context, or only makes sense beside its original headline or article.

**Guiding principle.** Make the reasoning accessible without making the evidence say more than it does.

## Two requirements

1. **General-reader requirement.** Every article is understandable and interesting to an intelligent general reader.
2. **Standalone requirement.** Every piece of text reused outside its original context makes complete sense on its own.

Neither replaces the other. A page can pass requirement 2 on every sentence and still be hard to follow; a clear page can still have a finding sentence that breaks on the homepage.

## 1. Primary audience

An intelligent adult curious about money and economics who may know little about Bitcoin and may not own any (founder, December 20, 2026: the promise is "Understanding money through Bitcoin"). They should not need to know Bitcoin terms or blockchain mechanics, have read another TEN study, understand the method before the question, or guess what a pronoun, comparison or reference points to. Specialist detail lives in the explained body and the methods and data layers. Precision is never traded for simplicity.

**Default: the simplest words that keep the claim true (founder, December 21, 2026).** Everything a newcomer reads first (titles, finding sentences, short answers, chart titles and captions, posts, video lines) is written in the simplest words that still say exactly what the evidence supports. Two limits. Accuracy: a simpler wording is kept only if newcomers say it back correctly with no misreading and the outside review has no critical finding; never simplify into an overclaim, and keep every qualification that changes the reading. Expert layers: layers 2 and 3 keep the exact technical terms, behind a plain lead that says the same thing in ordinary words.

## 2. General-reader test: the whole article

The article must answer, in whatever order serves this study:

1. What is the interesting economic question?
2. Why should an ordinary curious reader care?
3. What did TEN find?
4. How do we know, and how strong is the evidence?
5. What does it not establish?

Check that the opening earns the reader's attention: a newcomer should see why the economic question is worth their time before meeting technical detail, and it creates interest without assuming knowledge; the mechanism is explained before it is relied on; terms are explained when first needed; each section has a purpose and follows from the last; results come with plain language and examples where useful; comparisons and counterarguments are understandable; limits explain what the uncertainty means; and the reader sees why the finding matters for Bitcoin's economy and, where the study has a wider question, what it shows about money, markets or incentives, no further than the evidence goes. A technically correct article a newcomer cannot follow is not finished.

## 3. Standalone test (cold reader): every reusable text

Applies to any text that can appear without its page: headline, search title and description, finding sentence, short answer, "In 30 seconds" bullets, reader question, register and homepage summary, chart (title, subtitle, labels, caption, alt text), reading-path line, dataset description, email and digest text, **social posts, threads, Shorts, video and podcast titles and descriptions, scripts**, and the English source of translations.

Cut the text out of its page. Every reusable text names its subject and makes sense with nothing around it. What else it must carry depends on what it is; this is the minimum, not a sentence pattern, and no text has to repeat every definition the page gives.

| Text | Where it travels | Must carry, at least |
|---|---|---|
| Headline, search title, chart title | homepage, search results, chart gallery, social cards | the subject, and either the finding or the question the study answers (a question headline is fine; founder, December 19, 2026); a stated finding is no stronger than the study and in the right tense |
| Finding sentence, short answer, search description, register summary | homepage, register, search snippets, Zenodo and RePEc abstracts, dataset cards, AI tools, posts | the subject, what was measured, the finding, the period or scope, and how strong the evidence is |
| Chart caption and alt text | chart gallery, chartbook, embeds, videos | what the chart shows, its subject and period |
| A post, or each part of a thread | feeds and search, one part at a time | PLAYBOOK section 7f |
| Reader question | register, AI answers | a question that makes sense with no headline beside it |

**The short answer** (`short_answer` in study.json) is the study's abstract: Zenodo, the dataset cards and the research corpus reuse it, and it is where an outside reader decides what the study found. Two or three plain sentences that stand alone: the finding with its subject, the key number with its period, and the qualification that changes the reading. Never open with a bare answer ("Yes, strongly: ...", "Small coins, yes: ...", "Mostly the US dollar."); no hypothesis or outcome labels (H1, "class confirmed"); no test vocabulary. Where the site needs one standalone sentence for a study (the JSON-LD abstract, the fallback page description, RePEc), it uses the finding sentence.

It fails if it has: a reference that depends on surrounding text ("it", "this", "they", "the gap"); a bare answer to a question the reader can't see; a missing subject, period or scope where the table asks for one; unexplained technical language; a causal or general claim where the study found an association; people, payments or intentions where the record shows coins, outputs, blocks and fees; a private name (below); or specialist language before the reader understands the question.

**Tense carries strength.** Use the past tense for what happened in the period studied ("came slower, were higher"). Use the present only for definitions, for what is true by construction ("a fee is size times rate"), or for the latest period when the text names it ("in 2024–26, repeated amounts kept their dollar value more often"). A "When X, Y" sentence is in the past tense unless the study's design is causal.

**No private names.** A label we made up while doing the study ("the bar", "main measure", "the dollar side", "both tests", "every version", "era", "H1", "class confirmed", "payment-shaped", "Population B") never appears in a reusable text without being explained there. Say what it is in ordinary words, or leave it out. If the word came from the protocol, a results table or the code, it belongs in layer 2.

**Say what an insider number means.** When a number matters because of a convention or a rule of the network (six blocks, 2,016 blocks, 144 blocks a day, 1,000 sats), the text says why it matters, from what the study itself says, or uses the meaning instead of the number.

**Exception: the search term.** A search title may carry the one technical term people search for (UTXO, mempool), as `tools/STUDY-PACKAGE.md` asks, but only if the search description explains it in plain words.

Social posts already carry standalone and grade-6 rules (Dec 16-17). They are now covered by this same test, and posts are checked against the study's finding sentence, which must itself pass.

**Examples.**
- Fails: "Across 235 two-week periods since 2009, we found no sign that miners did it together: ..."
- Passes: "In 235 two-week periods since 2009, we found no sign miners eased the next difficulty reset: blocks did not meaningfully slow and block times were barely pushed."
- Fails: "When bitcoin blocks come slower, fees rise." Passes: "When bitcoin blocks came slower, fees were higher."
- Fails (short answer): "Yes, strongly: when blocks came 10% slower, the median fee rate was about 36% higher." Passes: "From 2016 to 2024, when Bitcoin blocks came 10% slower, the typical fee rate was about 36% higher, most of all for the cheapest transactions."
- Fails (caption): "Every era sits far below the 600 seconds that would matter." Passes: "In every era since 2009, Bitcoin's last block time before a mining reset was pushed far less than 600 seconds, the shift set in advance as meaningful."

## 3c. Where the older guides lag (this file wins)

- **VOICE.md section 3, "In 30 seconds"**: each bullet is a complete sentence that names its subject and leads with the result ("Small bitcoin coins were spent more often than..."), never a bare "Yes," "No," or "Partly:". The older line "each starting with its answer in a few words" is superseded.
- **Reading grades** (VOICE.md section 4; PLAYBOOK 7c): grade 8 for pages and 6 for posts are rough guides only, never a target or a block. The test is the three-reader target and this standard. `tools/distribute/check.py` warns only when a post is well above its guide.
- **Evidence words** (VOICE.md section 5 and EVIDENCE-WORDS.md overlap): EVIDENCE-WORDS.md is the binding list, and the rule above its table decides cases the table doesn't name.
- **Question headlines** stay (founder, December 19, 2026): a headline or search title may be a question, as VOICE.md section 3 allows, wherever it travels. There is no rule that every headline must state the finding; the finding sentence and short answer carry it.

## 3b. Chart presentation (founder, December 19, 2026)

Charts should be visually clear, attractive and easy to understand, including when shared outside the article.

Every chart needs:

- A clear title describing what is shown, in plain words, naming its subject.
- Clear labels and units for axes, series and comparisons, with the unit in full at least once ("percentage points", not "points"), and every plotted group that looks different (colour, marker, shading) named. No study shorthand ("confirmation", "the bar", "held out", "main test"): say it plainly.
- A time period and population or sample where these aren't already obvious.
- A short caption explaining what the reader is looking at (the subtitle inside the image; the caption and alt text beside it). The caption travels beside the chart in the gallery, chartbook, embeds and videos, so write it as one standalone sentence even where it also appears in the article: name the subject, say what the reader is looking at, about 25 words, no method or test language.
- A link or reference to the underlying study (the source line; the site adds the study's short link where it shows a chart).

Keep text minimal. Avoid repeating the article's explanation, methodology or limitations: the article carries them. Uncertainty is normally drawn (a line or band, explained once in the note), not written into the labels. Prioritise visual clarity, accuracy and aesthetics. One typeface; nothing is cut off or overlaps. A title is never stronger than the finding.

**Shared or page-only (founder, December 19, 2026).** A chart that shows a finding is shared: it can be embedded and appears on chart pages, cards, posts and videos. A chart that shows how a finding was checked (other ways of counting, other samples, an estimate split into parts, a result measured against a threshold set before the analysis) is page-only (study.json chart `"page_only": true`): it stays on the study page beside the paragraph that explains it and needs no standalone text. The key chart is the clearest shared chart.

**Plain-reader test for the title and subtitle (founder, December 21, 2026).** Read only the title and subtitle to someone who has never seen the study: they must be able to say what is counted, what it is compared with, and in which period, using everyday words. Never write "nearby ages predict", "hour-old coins", "extra spending", "bunching", "baseline", "placebo" or similar: say what was counted ("coins spent at about one hour old") and what it is compared with ("the number expected from neighbouring ages"), and give one worked reading of the unit when it is not obvious ("+25 = a quarter more"). `tools/standalone_check.py` fails these words in a chart title or subtitle; the list is a floor, not a definition, so the editorial review reads every chart title and subtitle cold as well.

**Test:** can someone understand what the chart displays without reading the article?

The chart's job is to make the evidence visible, not to reproduce the article.

`tools/standalone_check.py` checks the mechanical parts: a title and subtitle, a source line, the subject named, no title that points at the article, no cut-off text, and short text (title up to 80 characters, subtitle up to 120, note up to 170). On every chart, page-only included, it also fails text set in another typeface or running past the chart's edges. On shared charts it warns on study shorthand anywhere in the chart ("the bar" fails), on more than two ranges written into labels, and on "points" without "percentage"; a page-only key chart fails. Studies dated from Dec 19, 2026 fail on it; published studies warn until their next version. Each study's `code/standalone.py` holds its charts' title, subtitle, note and plain labels, applied by `code/rebuild.py`, so the published images rebuild byte for byte.

## 4. Evidence and meaning survive simplification

EVIDENCE-WORDS stays binding. Simplifying must not change the phenomenon measured, the sample, the period, the strength of the finding, association versus causation, or on-chain activity versus economic activity.

## 5. Review and enforcement

**Article review (before approval).** Read the complete article as a newcomer. List unexplained concepts, missing context, weak transitions and specialist-first passages. Check that a reader could explain the question, finding and limits.

**Reusable-text review.** Write the reusable texts last, from the finished article top, not from the protocol, results files or code: whoever has just spent hours in the data is the worst judge of what is insider language. Then quote each reused text on its own, apply section 3, check the evidence boundary. The editorial reviewer (`tools/review/brief-editorial.md`) returns the quotes, so a human sees what a cold reader sees.

**Independent comprehension check (covers both requirements).** A fresh AI session first gets each reusable text on its own, with nothing else, and says what each claims; any it cannot restate correctly fails requirement 2. Then, with only the reader-facing article text (no methods, no discussion), it states the question, finding and limits in its own words, and answers two more questions: *At what point, if any, did you lose interest or struggle to see why the information mattered?* and *Which explanation, example or transition would have helped you understand the discovery?* Its answers go on the approval card.

A **material failure** is a misunderstanding of the economic question, the main finding, the strength of the evidence or the principal limitation. Material failures are fixed before approval. Misreading a minor technical detail is noted and fixed when cheap, and never blocks.

**Automated checks (first filter, not judge).** `tools/standalone_check.py` (run by `build.py --check` and `release_check.py` check "standalone reused texts"), `tools/evidence_words.py` (now also over study.json reused fields, with revision logs exempt) and the posts check. They block only demonstrable violations: a reused text that opens with a pronoun or demonstrative pointing outside itself, a short answer that opens with a bare answer (both for the short answer only in studies dated from December 20, 2026), "did it" for an unnamed action, a headline or search title that states a present-tense rise, fall or cause as a rule (unless study.json says `causal_design`), and the evidence words. They warn, for the reviewer to decide: a bare-answer opening in any other reused text; missing scope in a finding sentence; a title, chart title or caption that opens "When/As/If" with no past-tense verb; a private name; a word for people, payments or decisions; a caption over 170 characters. Ambiguous cases (a pronoun with its noun in the same sentence, a short headline with no date) are left to the human reviewer, who sees each text quoted on its own. Environment variables `TEN_STRICT_EVIDENCE=0` and `TEN_STRICT_STANDALONE=0` downgrade a failure to a warning for an emergency only.

**Every public text kind gets a newcomer reader check, and the build enforces it (founder, Dec 24, 2026).** Besides the independent comprehension check above, every public text (study titles, findings, "In 30 seconds", chart text, page openings, glossary entries, answer pages, emails, listings, cards, posts, video and feed text) is read by six simulated newcomers and needs a passing record for its exact wording (`tools/comprehension_gate.py`; AGENTS.md "Newcomer reader check"). The site build fails on a new or changed text that has none. Write for it from the first draft (`tools/reader_sim/NEWCOMER-WRITING.md`), because about 6 in 10 texts written under these rules still fail their first read.

**Keeping it from becoming formulaic.** The comprehension check asks whether a reader can restate question, finding and limits. It does not prescribe sections, headings or order. VOICE.md already says structure varies by study; the check must never score structure, only restatement.

## 6. Scope over time

- All new studies: full standard.
- Approved and unpublished studies: before release.
- Older published articles: the body is not rewritten; correct specific material problems. Their reusable texts (finding sentence, short answer, search description, chart captions) meet this standard at the study's next version, or sooner where one is misleading out of context.
- Translations and derived material: covered, through the English source.

## 7. How we know it works

Not that a checklist passes, but that a curious newcomer can state the question, the discovery, why it matters, what the evidence supports and what remains unknown. TEN should sound like an excellent researcher explaining an interesting discovery to an intelligent person, not a technical team writing for technical teams.

## Where it lives

This file (not VOICE.md, whose edits must pass the post-reviewer eval first), with pointers from AGENTS.md, the editorial reviewer brief and the checks above. A twelfth question joins VOICE.md section 9 when the eval allows.

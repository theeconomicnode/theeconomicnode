# TEN writing standard: general readers, context and evidence

Founder decision, December 19, 2026. It adds to `distribution/VOICE.md` and `distribution/EVIDENCE-WORDS.md`; it does not replace them. It applies to every published, approved and future study, and to every derived text, including all pending and future social posts. Nothing already posted to social media is edited or deleted because of it.

**Purpose.** Make every TEN publication understandable and interesting to an intelligent, curious reader who may know little about Bitcoin, while keeping the precision and evidence standards researchers expect.

**The problem.** Not wrong words. Writing that assumes knowledge the reader lacks, drops needed context, or only makes sense beside its original headline or article.

**Guiding principle.** Make the reasoning accessible without making the evidence say more than it does.

## Two requirements

1. **General-reader requirement.** Every article is understandable and interesting to an intelligent general reader.
2. **Standalone requirement.** Every piece of text reused outside its original context makes complete sense on its own.

Neither replaces the other. A page can pass requirement 2 on every sentence and still be hard to follow; a clear page can still have a finding sentence that breaks on the homepage.

## 1. Primary audience

An intelligent adult curious about Bitcoin who has not studied it. They should not need to know Bitcoin terms or blockchain mechanics, have read another TEN study, understand the method before the question, or guess what a pronoun, comparison or reference points to. Specialist detail lives in the explained body and the methods and data layers. Precision is never traded for simplicity.

## 2. General-reader test: the whole article

The article must answer, in whatever order serves this study:

1. What is the interesting economic question?
2. Why should an ordinary curious reader care?
3. What did TEN find?
4. How do we know, and how strong is the evidence?
5. What does it not establish?

Check that the opening earns the reader's attention: a newcomer should see why the economic question is worth their time before meeting technical detail, and it creates interest without assuming knowledge; the mechanism is explained before it is relied on; terms are explained when first needed; each section has a purpose and follows from the last; results come with plain language and examples where useful; comparisons and counterarguments are understandable; limits explain what the uncertainty means; and the reader sees why the finding matters for Bitcoin's economy. A technically correct article a newcomer cannot follow is not finished.

## 3. Standalone test (cold reader): every reusable text

Applies to: headline, search title and description, finding sentence, "In 30 seconds" bullets, reader question, register and homepage summary, chart (title, subtitle, labels, caption, alt text), reading-path line, dataset description, email and digest text, **social posts, threads, Shorts, video and podcast titles and descriptions, scripts**, and the English source of translations.

Cut the text out of its page. A reader who has never seen the study must be able to say what is discussed, what was measured, what was found, over what period or scope, and how strong the claim is.

It fails if it has: a reference that depends on surrounding text ("it", "this", "they", "the gap"); a missing subject, period or scope; unexplained technical language; a causal or general claim where the study found an association; people, payments or intentions where the record shows coins, outputs, blocks and fees; or specialist language before the reader understands the question.

Social posts already carry standalone and grade-6 rules (Dec 16-17). They are now covered by this same test, and posts are checked against the study's finding sentence, which must itself pass.

**Examples.**
- Fails: "Across 235 two-week periods since 2009, we found no sign that miners did it together: ..."
- Passes: "In 235 two-week periods since 2009, we found no sign miners eased the next difficulty reset: blocks did not meaningfully slow and block times were barely pushed."
- Fails: "When bitcoin blocks come slower, fees rise." Passes: "When bitcoin blocks came slower, fees were higher."

## 3b. Chart presentation (founder, December 19, 2026)

Charts should be visually clear, attractive and easy to understand, including when shared outside the article.

Every chart needs:

- A clear title describing what is shown, in plain words, naming its subject.
- Clear labels and units for axes, series and comparisons, with the unit in full at least once ("percentage points", not "points"), and every plotted group that looks different (colour, marker, shading) named. No study shorthand ("confirmation", "the bar", "held out", "main test"): say it plainly.
- A time period and population or sample where these aren't already obvious.
- A short caption explaining what the reader is looking at (the subtitle inside the image; the caption and alt text beside it).
- A link or reference to the underlying study (the source line; the site adds the study's short link where it shows a chart).

Keep text minimal. Avoid repeating the article's explanation, methodology or limitations: the article carries them. Uncertainty is normally drawn (a line or band, explained once in the note), not written into the labels. Prioritise visual clarity, accuracy and aesthetics. One typeface; nothing is cut off or overlaps. A title is never stronger than the finding.

**Shared or page-only (founder, December 19, 2026).** A chart that shows a finding is shared: it can be embedded and appears on chart pages, cards, posts and videos. A chart that shows how a finding was checked (other ways of counting, other samples, an estimate split into parts, a result measured against a threshold set before the analysis) is page-only (study.json chart `"page_only": true`): it stays on the study page beside the paragraph that explains it and needs no standalone text. The key chart is the clearest shared chart.

**Test:** can someone understand what the chart displays without reading the article?

The chart's job is to make the evidence visible, not to reproduce the article.

`tools/standalone_check.py` checks the mechanical parts: a title and subtitle, a source line, the subject named, no title that points at the article, no cut-off text, and short text (title up to 80 characters, subtitle up to 120, note up to 170). On every chart, page-only included, it also fails text set in another typeface or running past the chart's edges. On shared charts it warns on study shorthand anywhere in the chart ("the bar" fails), on more than two ranges written into labels, and on "points" without "percentage"; a page-only key chart fails. Studies dated from Dec 19, 2026 fail on it; published studies warn until their next version. Each study's `code/standalone.py` holds its charts' title, subtitle, note and plain labels, applied by `code/rebuild.py`, so the published images rebuild byte for byte.

## 4. Evidence and meaning survive simplification

EVIDENCE-WORDS stays binding. Simplifying must not change the phenomenon measured, the sample, the period, the strength of the finding, association versus causation, or on-chain activity versus economic activity.

## 5. Review and enforcement

**Article review (before approval).** Read the complete article as a newcomer. List unexplained concepts, missing context, weak transitions and specialist-first passages. Check that a reader could explain the question, finding and limits.

**Reusable-text review.** Quote each reused text on its own, apply section 3, check the evidence boundary. The reviewer returns the quotes, so a human sees what a cold reader sees.

**Independent comprehension check.** A fresh AI session with only the reader-facing article text (no methods, no discussion) states the question, finding and limits in its own words, and answers two more questions: *At what point, if any, did you lose interest or struggle to see why the information mattered?* and *Which explanation, example or transition would have helped you understand the discovery?* Its answers go on the approval card.

A **material failure** is a misunderstanding of the economic question, the main finding, the strength of the evidence or the principal limitation. Material failures are fixed before approval. Misreading a minor technical detail is noted and fixed when cheap, and never blocks.

**Automated checks (first filter, not judge).** `tools/standalone_check.py` (run by `build.py --check` and `release_check.py` check "standalone reused texts"), `tools/evidence_words.py` (now also over study.json reused fields, with revision logs exempt) and the posts check. They block only demonstrable violations: a reused text that opens with a pronoun or demonstrative pointing outside itself, "did it" for an unnamed action, a headline or search title that states a present-tense rise, fall or cause as a rule (unless study.json says `causal_design`), and the evidence words. Missing scope in a finding sentence warns. Ambiguous cases (a pronoun with its noun in the same sentence, a short headline with no date) are left to the human reviewer, who sees each text quoted on its own. Environment variables `TEN_STRICT_EVIDENCE=0` and `TEN_STRICT_STANDALONE=0` downgrade a failure to a warning for an emergency only.

**Keeping it from becoming formulaic.** The comprehension check asks whether a reader can restate question, finding and limits. It does not prescribe sections, headings or order. VOICE.md already says structure varies by study; the check must never score structure, only restatement.

## 6. Scope over time

- All new studies: full standard.
- Approved and unpublished studies: before release.
- Live fixes: the miners homepage sentence and the fees headline.
- Older published articles: no automatic rewrite; correct specific material problems.
- Translations and derived material: covered, through the English source.

## 7. How we know it works

Not that a checklist passes, but that a curious newcomer can state the question, the discovery, why it matters, what the evidence supports and what remains unknown. TEN should sound like an excellent researcher explaining an interesting discovery to an intelligent person, not a technical team writing for technical teams.

## Where it lives

This file (not VOICE.md, whose edits must pass the post-reviewer eval first), with pointers from AGENTS.md, the editorial reviewer brief and the checks above. A twelfth question joins VOICE.md section 9 when the eval allows.

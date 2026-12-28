# Triage read: brief (one study per reader)

You are auditing ONE study of The Economic Node (independent research into Bitcoin as an economic system). You are read-only: change no file in any repository, commit nothing, push nothing, open no pull request, post nothing. Your only output is one report file (path given in your task; a report goes in the private research repository, never here) and a short final summary.

## Why this audit exists
A study (the first case: study #1, December 2026) passed outside reviews and still went live with three kinds of error:
(a) A finding sentence looser than its own tests table: "just as often round in bitcoin", while the 2025 figures in the study's own tables show a 1.90-point and a 1.67-point gap between the two shares.
(b) A robustness note that contradicts the code: the note said outputs above a cap were "counted as not round" and that this raised a share, but the rebuild script does something else, and counting things as not round cannot raise a share.
(c) A word the study's own protocol bans ("payments", where the protocol says outputs) in a chart title and a caption. Chart titles live in `content/chart-titles.json` and in each study's `code/standalone.py` (and inside the SVG files in `outputs/`), which earlier checks did not read.

Find the same and similar errors in your study. Be adversarial and exact. A finding must be something you verified against the package itself, not a style preference.

## What to read (fresh, in full; not only study.json)
In the study folder `studies/<slug>/` of the repository root given in your task:
- `study.json` (every field: title, reader_question, question, short_answer, finding_sentence, quote_line, does_not_show, why_it_matters, for_you, discovery, surprise, counterargument, hook, search_title, search_description, search_card, charts[] captions and alt text, key_chart, findings, robustness, limitations, open_questions, at_a_glance, what_it_adds, changelog)
- `index.html` (the published article: all three layers, every table, every chart note)
- `protocol/` (the frozen protocol and amendments: definitions, vocabulary rules, the tests fixed in advance, outcome rules)
- `code/` (rebuild.py, standalone.py, the study scripts, chart scripts: chart titles and labels are set in code)
- `outputs/` (tests/results tables as JSON/CSV, and the text inside each SVG: title, axis labels, annotations)
- `data/` (README and data files)
- `cards/` (share cards: read the text in the SVG/HTML sources; PNGs can be viewed with the Read tool)
- `reviews/` only to see what earlier reviews already raised
Outside the study folder, same repository root:
- `content/chart-titles.json` (entry for this slug), `content/claim-box/<slug>.json` if present
- `questions.json`, `research-index.json`, `measures.json`, `glossary.json`: entries that quote this study
- `distribution/bank/<slug>.toml` and queued posts under `distribution/queue/` that mention this slug (grep)
- `studies.json` (entry and corrections for this slug)
- Rules: `distribution/EVIDENCE-WORDS.md`, `distribution/WRITING-STANDARD.md` (section 3: what each reused text must carry), `AGENTS.md` line "Use precise terms: outputs, payments, transactions and entities are different things."

## The five checks
1. NUMBERS AND ORDERINGS. Every number, ratio, percentage, "more/less/most/half/twice/a seventh", rank order and date range in the finding sentence, quote line, short answer, "In 30 seconds", for_you, captions, alt text, chart titles (study.json, chart-titles.json, standalone.py, SVG text), cards, claim box, question answers and bank posts: check against the study's own tests/results tables. RECOMPUTE from the data files where you can (python3 with the files in `data/` and `outputs/`; run `python3 code/rebuild.py` or `code/standalone.py` into a temp directory under /tmp if it runs offline in under a few minutes; never write into the repository). Flag: a number that does not match; a rounding that changes the meaning; a verbal claim looser or stronger than the table ("just as often", "the same", "no difference", "always", "never", "most", "doubled"); a comparison whose direction is wrong; a number rounded twice; a pooled or fitted number presented as a direct count; text and chart that disagree with each other.
2. NOTES VS CODE. Every sentence that describes what the code or method does (robustness rows, limitations, methods text, chart notes, data README, at_a_glance): check it against the actual script. Flag descriptions the code contradicts, steps the code does not perform, thresholds/filters/windows that differ, and any described effect that is logically impossible given the described operation.
3. VOCABULARY AND EVIDENCE WORDS. Find the study's own unit and vocabulary rules in its protocol (e.g. outputs, not payments/people/prices; coins, not holders; blocks, not miners' intentions). Then search every reader-facing text, including chart titles, SVG text, alt text, cards and bank posts, for words the protocol rules out or that change the unit: payments, people, users, holders, owners, buyers, investors, prices, small coins vs small amounts, "first", "proves", "always", "never", "because", "causes", "explains", intent or identity words. Check EVIDENCE-WORDS.md rules for the study's claim type. A sentence that states the boundary ("outputs, not payments") is fine.
4. OVERCLAIM. Title, search title, for_you, why_it_matters, open_questions, discovery, surprise, hook, cards: does any claim more than the measured outcome and the protocol's outcome rule support (causal language on an association, a general rule from one period, a population wider than the sample, a failed or "not met" primary test presented as a finding)?
5. MISLEADING WHEN SHOWN ALONE, AND DATES. Each reused field read with nothing beside it: is the scope (period, population, unit) there, could it be misread? Partial-period labels (e.g. "2026" when data ends mid-year, "2023-25" for a window ending earlier), stale "latest" or "now" wording, data cut-off dates that differ between text, chart and data.

Also note (briefly) anything else of the same family: table cells that disagree with outputs files, chart axis labels in the wrong unit, a chart whose drawn values differ from the table, alt text describing a different chart.

## Already known
- Read the corrections already recorded in `studies.json` for the study, so a fixed item is not reported again; DO report it if the fix did not reach every copy of the text. Items listed in the grandfather files (`content/vocabulary-grandfathered.json`, `content/calendar-grandfathered.json`, `content/required-grandfathered.json`) are known: list one in a line marked KNOWN and spend no effort on it.

## Severity
- critical: a reader-facing statement that is false or contradicted by the study's own tables or code, or a finding/headline text that claims more than the tests support, on a text a reader actually sees (finding sentence, title, 30 seconds, key chart title/caption, card, short answer).
- major: a wrong or contradicted statement in a deeper layer (methods, robustness, limitations, alt text, data README), a protocol-banned word in any chart/card/caption, or a reused text that misleads when shown alone.
- minor: imprecise but not misleading; label or date-form issues; inconsistencies between copies with the same meaning.
Do not pad. If the study is clean on a check, say "clean" and say what you compared. Mark each finding VERIFIED (you checked the table/code/data yourself and quote the evidence) or SUSPECTED (say what would settle it).

## Report file format (markdown)
```
# <label> <slug>: triage
Status: published | approved, unpublished (branch). Version, date.
Package read: <files read in full; what was recomputed and whether it matched>
Protocol vocabulary rules found: <quotes with file names>

## Findings
| # | Location (file + field/line) | Quote | Why wrong (evidence: table/code/data, with file and numbers) | Severity | Verified? | Suggested fix (exact replacement wording) | Fix type |
```
Fix type is one of: "new version" (a finding, number or published article text inside the signed package changes), "English correction, re-sign" (wording inside the signed package, no finding or number changes), "unsigned text" (chart-titles.json, bank, queue, claim box, questions.json: no re-sign), "before release" (unpublished branch: fix in the branch). Say for each whether the text sits on a page that is translated (the study page itself, and any generated page it feeds).

Then:
```
## Checks that came back clean
## Recomputation log (what you ran, key numbers, any mismatch)
## Pattern notes (what kind of check would have caught these)
```
Suggested replacement wording must be plain, true to the tables, and keep the protocol's unit words.

## Final message
Return at most 250 words: counts by severity, the one-line gist of each critical and major finding with its location, and the report path. Nothing else.

## Rules
- Use only local files. No web access is needed.
- Scratch work only under `/tmp/audit-<label>/`. Run Python with `python3 -I`. Do not install packages.
- Do not start other agents.
- Never include machine details, addresses or names of private people in the report.

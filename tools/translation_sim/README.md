# Translation simulation

A standing test of a language's translations (rule R13 of the translation audit of December 20, 2026, approved by the human editor). Two parts, both run by AI sessions:

1. **Blind back-translation audit.** A bilingual auditor first translates the text back into English without seeing the original, then compares the result with the English and the glossary. Working blind is the point: it found hedges that had quietly become facts ("would explain" turned into "explains") and limits that had lost their "only", which a side-by-side read tends to miss.
2. **Six-reader test.** Six simulated native readers who know nothing about Bitcoin read an article opening and a short explainer in their language. They report where they stopped, what they now believe, how natural it reads and which phrase cost them most. The same six read the English as a control.

It is a simulation. Read the direction, not the decimals. It does not replace the number checks in `tools/translate/`, the outside translation review or the glossary.

## When to run it

- Once for a language when its glossary rows change (`translations/glossary/<lang>.json` or its table in `translations/GLOSSARY.md`).
- Before a language's first study release.
- Not per page: it is not a gate in the translation pipeline, and `translate.py` does not call it.

Cost is about 75,000 tokens per language for the audit and 45,000 for the readers.

## How to run it

1. Pick the texts: one study opening and one methods note that exist in the language. Save, in a work folder:
   - the translated segments, numbered (`S1`, `S2`, ... for the study, `N1`, ... for the note), one per line, and the same ids in English;
   - the two texts as a reader sees them (plain text, headings on their own lines), in the language and in English.
2. Fill the briefs:
   `python3 tools/translation_sim/make.py --lang de --translation a_de.txt --english a_en.txt --text-a r_de_study.txt --text-b r_de_note.txt --out OUT`
   and once for the control: `--lang en --text-a r_en_study.txt --text-b r_en_note.txt --out OUT`.
   The same seed gives the same six readers in every language.
3. Give each brief in `OUT` to one fresh AI session ("read this file and follow it exactly"). The audit needs the strongest model available, because it writes corrected wording in the language; a mid-tier model is enough for the readers. A session that has seen the English must not do the blind step.
4. `python3 tools/translation_sim/tabulate.py OUT`

## What to do with the result

- **Critical or major strength shift, or a boundary risk** (people instead of coins, intent, proof, a dropped limit): fix the translation, and turn each `rule_candidate` that repeats across segments into a glossary row, a line in the translation brief or an automatic check, so the next page cannot repeat it. Fixing one page without the rule is not enough.
- **Readers:** compare with the English control. A wrong belief that the English readers do not share, a phrase two or more readers call odd, or naturalness well below the control goes back to the glossary or the brief.
- **Register** ("too formal") is recorded, not acted on by this tool: the register of each language is a decision of the human editor.

Never let a fix change a number, widen a claim or soften a limit. English stays authoritative.

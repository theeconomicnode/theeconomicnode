# Translation simulation

A standing audit for a translated page in any of the ten languages (founder approved, Dec 20, 2026; built from the ten-language audit in project files `audits/translation-audit-2026-12-20/`). It is a simulation: AI readers and an AI auditor playing roles. Read the direction, not the decimals. It does not replace the outside review of each translation, and it is not a publication gate.

Two parts, both from `make_briefs.py`:
1. **Native readers** (`brief_readers.txt`). Six fixed readers per language (`tools/reader_sim/personas.py`, same seed as the newcomer test, localised), reading the article opening (about 580 words) then a short explainer. They report where they stopped, what they remember in English, whether they now believe something the text did not show (people instead of coins), what sounded translated, the register and whether they would read on. Run one fresh mid-tier session per language, plus an English control with the English text, so a translation is compared with its source and not with a perfect score. In the Dec 20 run the English opening itself left 3 of 6 readers with the wrong belief.
2. **Blind back-translation audit** (`brief_audit.txt`). A top-model bilingual back-translates every segment into English without seeing the English, then compares with it and with the glossary: strength shifts, boundary risks, term consistency, naturalness, repeating patterns with a rule candidate. One fresh session per language on the strongest model.

When: when a language's glossary rows change, and before a language's first study release. About 75,000 tokens per language for the audit and 45,000 for the readers.

What counts: a critical or major strength shift is fixed before the page goes live; a pattern that repeats across segments becomes a rule in GLOSSARY.md, `translation.py` or the reviewer brief, not only a fix to that page; a language whose readers hold a wrong belief more often than the English control has its "spent" and "coin" glosses checked first. Readers say "too formal" in most languages: that is a test (plain-polite wording on 12 readers), not a change.

Run:
```
python3 tools/translation_sim/make_briefs.py /tmp/sim --list --a research/<slug> --b methods/notes/<name>
python3 tools/translation_sim/make_briefs.py /tmp/sim --a research/<slug> --b methods/notes/<name> --seg-a 3,4,6,7 --seg-b 3,4,6,7
```
then "Read the file /tmp/sim/brief_reader_<lang>.txt and follow it exactly" in a fresh session per brief. Always check that the output has all 12 reader objects: two of ten sessions wrote only part of the file in the Dec 20 run.

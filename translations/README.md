# Translations

Spanish (`es`, at `/es/...`) and Brazilian Portuguese (`pt-BR`, at `/pt/...`) versions of published studies, research notes and methods notes. The English page is authoritative; every translated page says so at the top and links back to it.

## The rule

A translation is published only when, for the current English text:

1. **every segment is translated** and none is out of date (a changed English sentence makes its translation stale, and the translated page is withdrawn until it is redone);
2. **the mechanical check passes**: every number written in digits has the same value (written the way the language writes numbers), links, emphasis and inline code are unchanged, the title and description fit search limits, and nothing calls AI review "peer review";
3. **the outside AI review** (OpenAI, brief `tools/translate/brief-translation.md`) has read that exact text, and every critical or major finding is either fixed (which triggers a new review) or declined with a reason.

`build.py` enforces this: a translation that fails any step is simply not built, and the English page shows no link to it. There is no way to publish an unchecked translation by mistake.

## Files

```
translations/
  GLOSSARY.md                       fixed terms and number style for both languages
  <english path>/                   e.g. research/<slug>/ or methods/notes/<name>/
    es.json, pt-BR.json             one {"kind", "en", "tr"} pair per segment
    review-es.json, review-es.md    the outside review of the current es text (written by CI)
    review-pt-BR.json, .md          the same for Portuguese
```

Charts that are inline SVG get their labels translated (each `<text>` is a segment). Data, code, downloadable files and the site navigation stay in English. Translated pages are not part of a study's Zenodo deposit or its release check, so adding or fixing a translation never changes a study's version or DOI.

## Steps (done by the agent preparing the publication pull request; no founder step)

1. `python3 tools/translate/translate.py prepare /research/<slug>/` writes empty pairs for both languages.
2. Fill every `"tr"` (keep `"en"` untouched; keep HTML tags; follow `GLOSSARY.md`).
3. `python3 tools/translate/translate.py check` must show no FAIL.
4. Push. The *Translation review* workflow sends each translation to the reviewer and commits `review-<lang>.json/.md` to the branch, usually within minutes. A few cents per language.
5. Read each review. Fix the translation for findings you accept (push again; the new text is reviewed), or decline with a reason by adding `"responses": {"F2": "rejected: <reason>"}` to `review-<lang>.json`.
   The reviewer does not see its earlier rounds, so after the first round it tends to repeat declined points or reverse its own earlier fixes (first use, Dec 10, 2026: five rounds for one methods note, about $0.50 in all). From round 2 on, apply only findings that point to a real error; decline repeats, reversals and fixes that would break the title or description limits, with a reason. Aim to finish within three rounds.
6. `translate.py check --strict` passes when every translation is ready. The founder's merge publishes the study and its translations together.

If the English page is corrected later, its translations go offline automatically until step 1 to 5 are repeated for the changed sentences.

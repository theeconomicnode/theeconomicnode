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

## Weekly batch (founder rule, Dec 10, 2026; no founder step except the merge)

Translations are not time-sensitive, so they are made once a week for everything published since the last batch, in one pull request, never in a study's publication pull request. A scheduled task (Wednesdays, about 1:40 AM New York) does this:

1. `python3 tools/translate/translate.py todo` lists published pages whose translations are missing or out of date. If there are none, stop.
2. On a branch `claude/translations-<date>`, run `translate.py prepare <path>` for each and fill every empty `"tr"` (keep `"en"` untouched; keep HTML tags; follow `GLOSSARY.md`). `translate.py check` must show no FAIL.
3. Open one pull request, "Translations: week of <date>". The *Translation review* workflow reviews each translation (a few cents per language) and commits `review-<lang>.json/.md` to the branch within minutes.
4. **At most 3 review rounds per translation** (`review.py` enforces it). In each round, fix only findings that point to a real error. Decline repeats, reversals of earlier fixes and fixes that would break the title or description limits by adding `"responses": {"F2": "rejected: <reason>"}` to `review-<lang>.json`. The reviewer cannot see its earlier rounds, so it tends to repeat and reverse itself; on the first run (Dec 10, 2026) five rounds cost about $0.50 for one short note.
5. When `translate.py check --strict` passes, the pull request is ready. The founder's merge publishes the batch. Agents never merge.

A translation still blocked after 3 rounds is left out of the batch (restore its last reviewed text or drop its files) and tried again next week; the rest of the batch goes ahead.

If the English page is corrected later, its translations go offline automatically and the next weekly batch redoes the changed sentences.

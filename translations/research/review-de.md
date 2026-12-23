# Translation review: /de/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `bc1d64fbfed467e49dbe08fee7c7e71d94215c218f044b0ededa840cf13104fc`; 12048 tokens in, 2344 out; about $0.02.

## Verdict

Only after the fixes below. The translation changes which results the register says it lists, adds an unsupported detail about when data were held out, and overstates what the documentation establishes about protocol timing.

## Findings

- **F1** (major, segment 4): “Studien, die nichts oder weniger als erwartet gefunden haben” applies the qualification to whole studies. The English says that individual results that found nothing or less than expected are listed too, regardless of what else their studies found.  
  Proposed fix: Die neuesten Studien stehen zuerst, und wir führen auch Ergebnisse auf, bei denen wir nichts oder weniger als erwartet festgestellt haben.
- **F2** (major, segment 19): “bei der früheren Untersuchung zurückgehalten” says the data were held back during a particular earlier investigation. The English says only that the data were held out.  
  Proposed fix: <b>Die Frage und eine kurze Antwort,</b> mit dem Ergebnistyp, der angibt, ob der Test bereits untersuchte oder zurückgehaltene Daten verwendete.
- **F3** (critical, segment 21): “mit dem Nachweis, wann sie festgelegt wurden” presents the timing as established. The English says the study provides evidence of when the rules and tests were fixed, which may be only an internal record.  
  Proposed fix: mit Belegen dafür, wann sie festgelegt wurden

## Could not verify

Nothing listed.

# Translation review: /de/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `5a4e0512d521590c4452dea8209b623c4953c1e3db772fcccf06f3ca128e5567`; 9221 tokens in, 3251 out; about $0.03.

## Verdict

Only after the fixes below. The title changes when the tests are timestamped, and several passages alter the scope or meaning of the methodological disclosures.

## Findings

- **F1** (critical, segment 1): “Vor dem Ergebnis” says the tests are timestamped before the result exists. The English says they are timestamped before the authors look at the results. Those are different claims when results already exist but have not been examined.  
  Proposed fix: Warum wir unsere Tests mit einem Zeitstempel versehen, bevor wir die Ergebnisse ansehen
- **F2** (major, segment 2): “Tests jeder Studie” can read as some tests from each study rather than the study’s tests as a set. “Wo es uns misslang” leaves it unclear what failed and can imply that the procedure failed outright, rather than that the authors fell short in specific respects.  
  Proposed fix: Warum wir die Tests jeder Studie vor dem Bestätigungslauf schriftlich festhalten und auf Bitcoin mit einem Zeitstempel versehen, was das beweist und wo wir hinter diesem Anspruch zurückgeblieben sind.
- **F3** (major, segment 9): The feminine relative phrase “bei der ein Muster am stärksten wirkt” attaches only to “Vergleichsgruppe”. In the English, choosing what makes the pattern look strongest applies to all three choices: the window, the threshold and the comparison group.  
  Proposed fix: Werden die Tests erst gewählt, nachdem die Ergebnisse sichtbar geworden sind, ist es leicht, auch unbeabsichtigt das Zeitfenster, den Schwellenwert oder die Vergleichsgruppe so zu wählen, dass ein Muster am stärksten erscheint.
- **F4** (critical, segment 30): “Das zum gewünschten Ergebnis geführt hat” adds both a desired outcome and a claim that the protocol led to that outcome. The English describes selective publication of the protocol that worked without specifying anyone’s intention or claiming that the protocol caused the result.  
  Proposed fix: Jemand könnte mehrere Protokolle mit einem Zeitstempel versehen und nur dasjenige veröffentlichen, das funktioniert hat.

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not included, so their preservation could not be checked.

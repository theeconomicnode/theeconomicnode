# Translation review: /de/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `fd3e4723271ffda6ee98c85470784a1a9b2993e5bcc061c41199f7da49749c39`; 12522 tokens in, 2573 out; about $0.05.

## Verdict

Only after the fixes below. The translation shifts what the register says it lists, adds an unsupported detail about held-out data, and overstates what the documentation establishes about when the protocol was fixed.

## Findings

- **F1** (major, segment 4): “Studien, die nichts oder weniger als erwartet gefunden haben” applies the condition to whole studies. The English says that individual results that found nothing or less than expected are listed too.  
  Proposed fix: Die neuesten Studien stehen zuerst. Wenn wir nichts oder weniger als erwartet gefunden haben, führen wir auch diese Ergebnisse auf.
- **F2** (major, segment 19): “bei der früheren Untersuchung zurückgehalten” implies a specific earlier investigation in which the data were withheld. The English does not specify when or in which investigation the data were set aside.  
  Proposed fix: <b>Die Frage und eine kurze Antwort,</b> mit dem Ergebnistyp, der angibt, ob der Test bereits untersuchte oder zurückgehaltene Daten verwendete.
- **F3** (critical, segment 21): “mit dem Nachweis, wann sie festgelegt wurden” presents the date as established, even when the only evidence is the authors’ internal record. The English says what evidence is available, not that it proves the date.  
  Proposed fix: <b>Die Methode und ihr eingefrorenes Protokoll.</b> Die Tests und die Regeln dafür, wann ein Test als bestanden oder nicht bestanden gilt, dazu ein Beleg dafür, wann sie festgelegt wurden: falls vorhanden, ein vor der Durchführung der Analyse erstellter Bitcoin-Zeitstempel, andernfalls unsere interne Aufzeichnung. Die Studie gibt an, welcher Beleg vorliegt.

## Could not verify

Nothing listed.

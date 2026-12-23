# Translation review: /de/about/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `824a638f31e2dcca7b773b0b54c173e078341d66affc7f173d139f4a18f002fb`; 11532 tokens in, 2525 out; about $0.05.

Segments reviewed this round: [16, 18, 19, 24, 44, 47] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The disclosure in segment 19 narrows the type of investment the founder reports, and segments 24 and 44 do not clearly identify the confirming run as the point before which the protocol or tests were fixed.

## Findings

- **F1** (major, segment 19): «ist außerdem an Unternehmen mit Bitcoin-Bezug beteiligt» suggests an ownership stake. «Holds investments in» discloses current investments without specifying that they are equity holdings.  
  Proposed fix: Der Gründer hält Bitcoin; außerdem ist ein Teil seines Vermögens in Unternehmen mit Bitcoin-Bezug angelegt.
- **F2** (critical, segment 24): «bevor die Tests zur Überprüfung der Ergebnisse durchgeführt werden» can mean that the protocol was fixed before checks of results already obtained. The English sets the cutoff at the study’s confirming run itself and compares the timestamp with that same run, not with subsequent checks.  
  Proposed fix: <b>Tests vor der Durchführung festgelegt.</b> Das Protokoll jeder Studie wird vor dem Bestätigungslauf festgelegt und mit der Studie veröffentlicht. Wenn das Protokoll zusätzlich auf der Bitcoin-Blockchain mit einem Zeitstempel versehen wurde, zeigt der Nachweis, wann das geschah; die <a href="/methods/timestamps/">Zeitstempel-Übersicht</a> führt alle Protokolle auf, die wir eingefroren haben, und gibt an, ob der jeweilige Zeitstempel vor oder nach dem Bestätigungslauf gesetzt wurde. <a href="/methods/">Unsere Methoden</a> erklären, wie sich ein solcher Zeitstempel überprüfen lässt.
- **F3** (critical, segment 44): «bevor sie zur Überprüfung der Ergebnisse durchgeführt werden» reduces the confirming run to a check of results. This obscures the timing claim: the tests were fixed before the run intended to confirm the findings.  
  Proposed fix: <b>Überprüfbare Methoden</b><span>Die Tests werden vor dem Durchlauf zur Bestätigung der Ergebnisse festgelegt und anschließend von separaten KI-Systemen kritisch hinterfragt.</span>

## Could not verify

- Segment 18: «an early-stage investor in Bitcoin and technology companies» can refer to investments in Bitcoin companies and technology companies, or to investments in Bitcoin itself and in technology companies. The German selects the first reading.
- Segment 24: «verify one» does not specify whether «one» refers to a timestamp or to a timestamped protocol. The German selects the timestamp.

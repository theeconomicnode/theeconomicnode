# Translation review: /de/about/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `25478bdef533e2c3852af5bae93ba7908290ff283a96bceeced09952576bd302`; 12167 tokens in, 4131 out; about $0.07.

Segments reviewed this round: [10, 16, 18, 19, 24, 31, 35, 44, 46, 47] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to preserve the scope of the founder’s decisions and the disclosure of current investments, make clear when the tests were fixed, and avoid adding a requirement that something was demonstrated in practice.

## Findings

- **F1** (major, segment 16): “Fragen zum Studiendesign” limits the founder’s decision-making role to study design. The English does not restrict the design decisions referred to them to individual studies.  
  Proposed fix: Der Gründer und Forschungsleiter ist für das verantwortlich, was wir veröffentlichen, und entscheidet auch über die ihm vorgelegten Fragen zur Gestaltung der Forschungsarbeit.
- **F2** (major, segment 18): “Kreditprüfung” conveys assessment of credit applications but leaves out the credit decision involved in “credit underwriting.”  
  Proposed fix: Berufserfahrung in Vertrieb, Betrieb sowie Kreditprüfung und -entscheidung bei großen Finanzinstituten
- **F3** (critical, segment 19): “hat außerdem Geld … angelegt” says the founder invested money, but does not explicitly disclose that the founder still holds those investments. The English says “holds investments.”  
  Proposed fix: Der Gründer hält Bitcoin und ist außerdem in Unternehmen mit Bitcoin-Bezug investiert.
- **F4** (major, segment 24): “Lauf” and “Bestätigungslauf” leave a general reader guessing what was run. The point is that the protocol was fixed before the tests were carried out to check the results, and that the timestamp is compared with that same test run.  
  Proposed fix: <b>Tests vor der Durchführung festgelegt.</b> Das Protokoll jeder Studie wird festgelegt, bevor die Tests zur Überprüfung der Ergebnisse durchgeführt werden, und mit der Studie veröffentlicht. Wo es zusätzlich auf der Bitcoin-Blockchain mit einem Zeitstempel versehen wurde, zeigt der Nachweis, wann das geschah; die <a href="/methods/timestamps/">Zeitstempel-Übersicht</a> listet jedes von uns eingefrorene Protokoll auf und gibt an, ob der Zeitstempel vor oder nach der Durchführung dieser Tests gesetzt wurde. <a href="/methods/">Unsere Methoden</a> erklären, wie sich ein solcher Zeitstempel überprüfen lässt.
- **F5** (major, segment 44): “Bestätigungslauf” is unexplained jargon in this short summary. It does not clearly tell a reader encountering the text on its own that the tests were fixed before they were carried out to check the results.  
  Proposed fix: <b>Überprüfbare Methoden</b><span>Die Tests werden festgelegt, bevor sie zur Überprüfung der Ergebnisse durchgeführt werden, und danach von separaten KI-Systemen kritisch hinterfragt.</span>
- **F6** (major, segment 47): “was in der Praxis gezeigt wurde” adds a practical demonstration as the criterion for the third category. “What has been demonstrated” does not specify how it was demonstrated.  
  Proposed fix: Wir halten drei Dinge auseinander: was entworfen wurde, was gebaut wurde und was demonstriert wurde.

## Could not verify

- Segment 18: “investor in Bitcoin and technology companies” can mean an investor in Bitcoin companies and technology companies, as translated, or an investor in bitcoin itself and in technology companies. Segment 19 confirms that the founder holds bitcoin, but does not settle what the early-stage experience in segment 18 covers.
- Segment 24: The translation reads “verify one” as verifying a timestamp. The English does not explicitly name the object, and the linked methods text was not supplied to confirm the intended referent.

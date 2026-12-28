# Translation review: /de/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7c55d2f20fb30160f645a69358fcee8d7562d84c0ecaad14646e0f85bd46fad4`; 15188 tokens in, 5033 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to distinguish AI reviewers from human reviewers, preserve the scope of the financial disclosures and commitments, and make clear that test plans are fixed in advance rather than made inaccessible.

## Findings

- **F1** (major, segment 13): “Was die Prüfer kritisiert haben” reads as criticism by human examiners. The reviewers referred to here are the independent AI systems described in segment 8.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/materials/#reviews">Was die prüfenden KI-Systeme kritisiert haben</a>, im Wortlaut, mit unseren Antworten.
- **F2** (major, segment 19): “Ist … an Unternehmen mit Bitcoin-Bezug beteiligt” implies ownership stakes. The English discloses investments without specifying that they are equity holdings.  
  Proposed fix: Der Gründer hält neben Bitcoin auch Kapitalanlagen in Unternehmen mit Bitcoin-Bezug.
- **F3** (major, segment 20): “Börsenhandel” narrows “exchange” to trading on an exchange. The English commitment is not limited to exchange-traded products or services.  
  Proposed fix: The Economic Node verkauft keines der von ihm untersuchten Produkte aus den Bereichen Finanzen, Handel und Umtausch, Verwahrung oder Analyse.
- **F4** (major, segment 24): “Gesperrt” and “gesperrten Plan” can suggest that access to the plan was blocked. Here “locked” means that the plan was fixed before the run that confirms the result.  
  Proposed fix: <b>Tests vor der Durchführung festgelegt.</b> Der Testplan jeder Studie wird schriftlich dokumentiert und verbindlich festgelegt, bevor der Testdurchlauf beginnt, der das Ergebnis bestätigt. Anschließend wird der Plan mit der Studie veröffentlicht. Wenn wir zusätzlich einen datierten Nachweis des Plans im öffentlichen Hauptbuch von Bitcoin hinterlegen (einen Zeitstempel), zeigt der Nachweis, wann das geschehen ist. Die <a href="/methods/timestamps/">Zeitstempel-Übersicht</a> führt jeden von uns verbindlich festgelegten Plan auf und gibt an, ob sein Zeitstempel vor oder nach dem Testdurchlauf gesetzt wurde. <a href="/methods/">Unsere Methoden</a> erklären, wie sich ein solcher Zeitstempel überprüfen lässt.
- **F5** (major, segment 26): “Ergebnisse … die nichts ergeben haben” suggests that the analysis failed to produce a result. The English says that results were obtained and published even when the studies found nothing.  
  Proposed fix: <b>Ergebnisse ohne Befund werden veröffentlicht.</b> Das <a href="/research/">Forschungsregister</a> listet jedes Ergebnis auf, auch Ergebnisse ohne Befund, Ergebnisse mit einem engeren Befund und nicht eindeutige Ergebnisse.
- **F6** (critical, segment 39): “Was sich anhand der Bitcoin-Belege nachweisen lässt” describes what can be demonstrated. “What the Bitcoin evidence establishes” refers to what the evidence actually establishes, in contrast to what it might merely suggest.  
  Proposed fix: Bitcoin ist das Instrument; die Implikationen können weiter reichen. Jede Studie hält drei Dinge auseinander: was aufgrund der Belege zu Bitcoin feststeht, was diese Belege für die Wirtschaftswissenschaften im weiteren Sinne nahelegen könnten und welche Aussagen erst mit Belegen aus anderen Geldsystemen möglich wären.
- **F7** (major, segment 47): “Gesperrte Testpläne sind bereits in Betrieb” can suggest that the plans are inaccessible and treats them as machinery. The English says that plans fixed in advance are now in use, alongside the operating node and scans.  
  Proposed fix: Der Full Node und die Datenscans laufen derzeit, und die verbindlich festgelegten Testpläne sind im Einsatz.

## Could not verify

- Segment 18: “an early-stage investor in Bitcoin and technology companies” can refer to early investments in Bitcoin itself and in technology companies, or to early-stage investments in Bitcoin companies and technology companies. “Bitcoin- und Technologieunternehmen” commits to the second reading; the supplied text does not settle which was intended.

## Minimal-diff review, 2026-12-28

Segments [5, 24, 37, 44] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 24 should make clear that the test plan is locked against changes and identify what is run. Segment 37 should identify Bitcoin as the source of the public record and preserve the commitment to credit the sources used.

- **F8** (major, segment 24): “Gesperrt” on its own can suggest that access to the plan is blocked. The English says the plan is locked against changes before the run that confirms the result.  
  Proposed fix: Replace “schriftlich festgehalten und gesperrt” with “schriftlich festgehalten und gegen Änderungen gesperrt”.
- **F9** (major, segment 24): “Der Lauf” and “nach dem Lauf” leave a general reader to infer what was run. Here, the run is the execution of the tests, which is also the event the timestamp is compared with.  
  Proposed fix: Replace “bevor der Lauf stattfindet, der das Ergebnis bestätigt” with “vor dem Testdurchlauf, der das Ergebnis bestätigt”, and “vor oder nach dem Lauf” with “vor oder nach diesem Testdurchlauf”.
- **F10** (major, segment 37): “Anhand ihrer öffentlichen Aufzeichnung” can point to the people or to Bitcoin’s economy. “Its public record” refers to Bitcoin’s public record, not to records kept by the people whose claims are tested.  
  Proposed fix: Wir prüfen anhand der öffentlichen Aufzeichnung von Bitcoin, was Menschen über die Wirtschaft von Bitcoin sagen
- **F11** (major, segment 37): “Nennen die Daten und früheren Arbeiten” conveys mentioning them, but does not clearly say that the project credits them as sources.  
  Proposed fix: und geben die von uns verwendeten Daten und früheren Arbeiten als Quellen an.

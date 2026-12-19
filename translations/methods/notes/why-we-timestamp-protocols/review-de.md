# Translation review: /de/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0e50189e3f6588ffa981f167b81aeb9b6472ad7ae4252087ccca80fbf3ce2227`; 9044 tokens in, 3099 out; about $0.02.

## Verdict

Only after the fixes below. The translation omits Bitcoin from the description of the timestamping process, can misstate the scope of the statistical correction and the timing of protocol freezes, and mistranslates a cited study title.

## Findings

- **F1** (major, segment 1): «Warum Zeitstempel für unsere Tests» drops the explicit statement that the authors timestamp the tests. «Bevor wir Ergebnisse sehen» also loses the deliberate act of looking at the results.  
  Proposed fix: Warum wir unsere Tests mit einem Zeitstempel versehen, bevor wir die Ergebnisse ansehen
- **F2** (major, segment 2): «Mit Zeitstempel versehen» omits «on Bitcoin», leaving out where the tests are timestamped. «Unseren Standard verfehlten» also makes the English's broader acknowledgment of shortcomings refer to a specific standard.  
  Proposed fix: Warum wir die Tests jeder Studie vor dem Bestätigungslauf schriftlich festhalten und sie auf der Bitcoin-Blockchain mit einem Zeitstempel versehen, was das beweist und wo es bei unserer Umsetzung Defizite gab.
- **F3** (major, segment 15): «Mehrere Tests zugleich durchgeführt werden» can suggest that the correction depends on the tests being run simultaneously. The correction is for conducting multiple tests, regardless of whether they run in parallel.  
  Proposed fix: die Tests, die Schwellenwerte und die Korrektur für Mehrfachtests;
- **F4** (major, segment 36): «Preist irgendjemand in Bitcoin?» uses «preisen», which ordinarily means to praise, not to set prices in a currency.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Setzt irgendjemand Preise in Bitcoin fest?]
- **F5** (critical, segment 37): «Seit dem 10. Dezember eingefrorene Protokolle» can mean protocols that have been in a frozen state since December 10. The date instead marks the start of the period in which the protocols were frozen.  
  Proposed fix: Auch mehrere andere Protokolle, die ab dem 10. Dezember eingefroren wurden, erhielten ihren Zeitstempel erst nach dem jeweiligen Lauf.

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 are not included in the supplied segments.

# Translation review: /de/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `fb63dd2757ed8b50ef84bc26a81a891eb6bbef22247133d17cbf2ec4fba443cc`; 9219 tokens in, 3607 out; about $0.03.

## Verdict

Only after the fixes below. The description omits that the timestamping is done on Bitcoin, and several passages need to distinguish more clearly between the timing of a test, what a block proves, and what evidence a study provides.

## Findings

- **F1** (major, segment 1): “Warum Zeitstempel für unsere Tests, bevor wir Ergebnisse sehen” leaves out the action the title explains: the authors timestamp their tests before they look at the results. “Ergebnisse sehen” also shifts the emphasis from deliberately examining the results to simply seeing them.  
  Proposed fix: Warum wir unsere Tests mit einem Zeitstempel versehen, bevor wir uns die Ergebnisse ansehen
- **F2** (critical, segment 2): “Mit Zeitstempel versehen” omits “on Bitcoin,” removing the description’s distinction between a Bitcoin timestamp and a generic timestamp. “Unseren Standard verfehlten” also introduces a specific standard where the English says more generally “where we have fallen short.”  
  Proposed fix: Warum wir die Tests jeder Studie vor dem Bestätigungslauf schriftlich festhalten und über die Bitcoin-Blockchain mit einem Zeitstempel versehen, was das beweist und wo es bei der Umsetzung Mängel gab.
- **F3** (major, segment 15): “Die Korrektur dafür, dass mehrere Tests zugleich durchgeführt werden” can make the correction sound necessary only when tests run simultaneously. The correction is for conducting multiple tests, regardless of whether they run in parallel.  
  Proposed fix: die Tests, die Schwellenwerte und die Korrektur für Mehrfachtests;
- **F4** (major, segment 23): “Spätestens zu diesem Block” does not clearly express the temporal cutoff. The proof establishes that the file existed no later than the creation of the referenced block.  
  Proposed fix: dass die Datei spätestens bei der Erstellung dieses Blocks existierte
- **F5** (major, segment 39): “Welche Art von Nachweis sie hat” reuses the term for the Bitcoin proof where the English switches to the broader “evidence.” That obscures the distinction between a Bitcoin proof and other evidence, such as the dated commit in the internal record.  
  Proposed fix: Jede Studie gibt an, welche Art von Belegen vorliegt.

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 are not included, so their preservation could not be checked.

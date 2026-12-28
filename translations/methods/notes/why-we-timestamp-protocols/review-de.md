# Translation review: /de/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4f91ff2decd1089ab20447a327c19ad35e5e0176c4dbc398085db79502e845cb`; 16218 tokens in, 3988 out; about $0.07.

## Verdict

Only after the fixes below. The search description uses unexplained project jargon, and several passages blur when the plans were fixed, what readers can verify on the Bitcoin blockchain, or what the authors recorded about late timestamps.

## Findings

- **F1** (major, segment 2): The standalone description uses the unexplained term “Bestätigungslauf.” “Wo wir Mängel hatten” also makes the admission that the authors fell short sound like a vague reference to defects.  
  Proposed fix: Warum wir die Tests jeder Studie schriftlich festhalten und auf der Bitcoin-Blockchain mit einem Zeitstempel versehen, bevor wir die Ergebnisse mit diesen Tests überprüfen, was der Zeitstempel beweist und wo wir unseren eigenen Anforderungen nicht gerecht geworden sind.
- **F2** (major, segment 6): “Vor dem Spiel” explicitly modifies only the stamping in German. The analogy requires both sealing the prediction and stamping the date before the match.  
  Proposed fix: <b>Ein Beispiel:</b> Stellen Sie sich vor, noch vor dem Spiel geschieht Folgendes: Sie versiegeln Ihre Vorhersage in einem Umschlag, und jemand, den keine der beiden Seiten kontrolliert, stempelt das Datum auf den Umschlag.
- **F3** (major, segment 25): “Spätestens zu diesem Block” does not clearly express the time cutoff: the file already existed by the time the block was added.  
  Proposed fix: kann anhand der Block-Header von Bitcoin prüfen, dass die Datei spätestens bei der Aufnahme dieses Blocks in die Bitcoin-Blockchain existierte.
- **F4** (major, segment 32): “Dasjenige …, das funktioniert hat” can sound as though only one protocol was successfully timestamped. The risk described here is publishing only the protocol whose tests gave the hoped-for result.  
  Proposed fix: Jemand könnte mehrere Protokolle mit einem Zeitstempel versehen und nur dasjenige veröffentlichen, bei dem die Tests das erhoffte Ergebnis lieferten.
- **F5** (major, segment 38): In “sodass jeder sie anhand von Bitcoin überprüfen kann,” “sie” can refer to the study or to the listed deviations. This can imply that either can be verified on Bitcoin, rather than that readers can check the protocol against its timestamp proof.  
  Proposed fix: <b>Jetzt zur Prüfung offen:</b> Jede veröffentlichte Studie enthält ihr Protokoll, die Nachweisdatei und eine Erklärung dazu, ob das Protokoll genau befolgt wurde. Etwaige Abweichungen sind darin aufgeführt. So kann jeder das Protokoll und den zugehörigen Nachweis anhand der Bitcoin-Blockchain überprüfen.
- **F6** (major, segment 38): “how our methods work [wie unsere Methoden funktionieren]” treats ordinary descriptive link text as an English page title and leaves the German description outside the link.  
  Proposed fix: Unter <a href="/methods/">So funktionieren unsere Methoden</a> steht der vollständige Ablauf, den jede Studie durchläuft.
- **F7** (major, segment 39): “Internes Verzeichnis” suggests a directory rather than an internal record documenting when the protocol was frozen.  
  Proposed fix: Ihr Protokoll wurde zehn Sekunden vor dem Lauf durch einen datierten Commit in unserer internen Dokumentation eingefroren
- **F8** (major, segment 39): “Protokollverzeichnis” makes the public ledger sound like a directory of protocols, and “mit ihren tatsächlichen Daten” can be read as referring to the protocols' data rather than their actual dates. Both distinctions matter to the disclosure.  
  Proposed fix: Am 13. Dezember haben wir alle von uns eingefrorenen Protokolle in unser öffentliches Hauptbuch für Protokolle aufgenommen. Zu jedem Protokoll sind dort die tatsächlichen Datumsangaben verzeichnet sowie die Angabe, ob es vor oder nach dem Lauf mit einem Zeitstempel versehen wurde. Kein Datum wurde geändert.
- **F9** (major, segment 45): In “dem Nachweis veröffentlicht wurde, wann dieser Plan existierte,” the final clause is separated from “Nachweis” and can be misread as referring to when the study was published. The proof concerns when the plan existed.  
  Proposed fix: Bei dieser Studie veröffentlichten wir erstmals zusammen mit der Studie auch ihren Plan und den Nachweis dafür, wann der Plan bereits vorlag.

## Could not verify

- The two OpenTimestamps commands referred to in segments 26–27 were not supplied, so their code could not be compared.
- The linked pages were not supplied, so the bracketed German study titles could not be checked against the headings on those pages.

## Minimal-diff review, 2026-12-28

Segments [19, 25, 39, 42] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation needs to preserve the block-based time bound of the proof and clarify which data, records, and studies the English refers to.

- **F10** (major, segment 19): “Daten, die von der Exploration zurückgehalten wurden” can read as though the exploration itself withheld the data. The English says the data were kept out of the exploratory analysis.  
  Proposed fix: Einige spätere Studien verwendeten Daten, die für die explorative Auswertung nicht verwendet worden waren.
- **F11** (critical, segment 25): “spätestens bei der Aufnahme dieses Blocks in die Bitcoin-Blockchain” makes the deadline the block’s admission to the blockchain. The English anchors the bound to the block itself, without specifying a separate admission event.  
  Proposed fix: dass die Datei spätestens bei der Entstehung dieses Blocks existierte.
- **F12** (major, segment 39): “in unserem internen Verzeichnis” suggests a directory or index. The English says the dated commit was in the project’s internal record, without specifying that kind of storage.  
  Proposed fix: durch einen datierten Commit in unseren internen Aufzeichnungen
- **F13** (major, segment 42): “Die Vorgabe gilt für Studien” makes the requirement sound as though it applies to studies generally. The English refers specifically to clinical trials.  
  Proposed fix: Die Vorgabe gilt für klinische Studien, die am oder nach dem 1. Juli 2005 mit der Aufnahme von Teilnehmenden begonnen haben.

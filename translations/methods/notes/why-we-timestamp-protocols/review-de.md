# Translation review: /de/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e46e632fb5927c12f0a498a8b70c7132934672f2301233c6ede4bd1b3e8c9e42`; 9197 tokens in, 5369 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish a deadline proved by a timestamp from an exact date of existence, and make clear that the rules for examining confirmation data and results apply regardless of the outcome.

## Findings

- **F1** (major, segment 1): “wir Tests zeitstempeln, bevor wir Ergebnisse sehen” drops “our” and changes deliberately looking at the results to simply seeing them. It also departs from the fixed wording for “to timestamp.”  
  Proposed fix: Warum wir unsere Tests mit einem Zeitstempel versehen, bevor wir die Ergebnisse ansehen
- **F2** (major, segment 2): “vor dem bestätigenden Lauf” can imply that the run yields confirmation rather than tests for it. In “wo wir dem nicht gerecht wurden,” it is unclear what standard the authors fell short of.  
  Proposed fix: Warum wir die Tests jeder Studie vor dem Prüflauf nach dem Bestätigungsprotokoll schriftlich festhalten und auf Bitcoin mit einem Zeitstempel versehen, was das beweist und wo wir unsere eigenen Anforderungen nicht erfüllt haben.
- **F3** (major, segment 9): “nach Tageszeit” can mean broad periods such as morning or evening. The English specifies grouping by hour of the day.  
  Proposed fix: Teilt man es nach Jahr, nach Output-Größe, nach der Stunde des Tages oder nach script-Typ auf, wird irgendetwas überraschend aussehen.
- **F4** (critical, segment 10): “bevor die bestätigenden Daten untersucht werden” can mean before examining data that support the hypotheses. The rule applies to all data used for confirmation, regardless of what they show.  
  Proposed fix: bevor die Bestätigungsdaten untersucht werden
- **F5** (major, segment 17): “Alles, was beim Explorieren auffällt” narrows the rule to observations that stand out; it applies to anything observed during exploration. “Der bestätigende Lauf” can also suggest that the run confirms the result, rather than testing whether it holds.  
  Proposed fix: Alles, was wir bei der explorativen Auswertung beobachten, wird als Kandidatenbeobachtung behandelt, nicht als Befund. Der Prüflauf nach dem schriftlich festgelegten Bestätigungsprotokoll findet nur einmal statt.
- **F6** (critical, segment 27): “zu einem bestimmten Zeitpunkt existierte” presents the proof as establishing existence at a particular time. “Existed by” establishes a latest possible time, not an exact time of existence.  
  Proposed fix: Er beweist, dass genau dieses Dokument spätestens zu einem bestimmten Zeitpunkt bereits existierte.
- **F7** (major, segment 29): “dieses Protokoll” can be read as the confirmation protocol. The disclosure is that the log of what was examined and when is the project's own record.  
  Proposed fix: Wir halten Explorations- und Bestätigungsdaten getrennt und protokollieren, was wann untersucht wurde. Diese Aufzeichnung stammt jedoch von uns selbst.
- **F8** (major, segment 30): “nur dasjenige veröffentlichen, das funktioniert hat” can read as publishing the only technically workable protocol. The point is that someone could select which protocol to publish based on the result it produced.  
  Proposed fix: Jemand könnte mehrere Protokolle mit einem Zeitstempel versehen und nur dasjenige veröffentlichen, das zum gewünschten Ergebnis geführt hat.
- **F9** (critical, segment 33): “bevor die bestätigenden Ergebnisse untersucht werden” can limit the amendment deadline to results that support confirmation. It applies before the results of the confirming run are examined, whatever the outcome.  
  Proposed fix: Eine Korrektur ist eine neue, datierte Änderung mit eigenem Zeitstempel. Sie wird vorgenommen, bevor die Ergebnisse des Prüflaufs untersucht werden.
- **F10** (critical, segment 35): “ihre bestätigenden Daten” and “bevor bestätigende Ergebnisse untersucht wurden” can refer to supportive data and positive results only. The disclosure concerns when the designated confirmation data were examined and says the amendment preceded examination of any results from the confirming run.  
  Proposed fix: <b>Erledigt:</b> Die Bestätigungsprotokolle für unsere ersten Studien wurden im Dezember 2026 schriftlich festgehalten und mit einem Zeitstempel versehen, bevor die jeweiligen Bestätigungsdaten untersucht wurden. Für eines der Protokolle war bereits eine Änderung nötig. Sie wurde als separate Datei festgehalten und mit einem eigenen Zeitstempel versehen, ebenfalls bevor überhaupt Ergebnisse des Prüflaufs untersucht wurden.
- **F11** (major, segment 38): “Preist jemand in Bitcoin aus?” can suggest displaying or marking prices in Bitcoin. The English title asks whether anyone sets prices in Bitcoin, not whether they display them that way.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Setzt jemand Preise in Bitcoin fest?]
- **F12** (critical, segment 39): “zu diesem späteren Datum existierte” makes the later date sound like an exact date of existence. The proof establishes only that the protocol already existed by that date; it does not establish anything about whether it existed before the run.  
  Proposed fix: Dieser Nachweis zeigt nur, dass das Protokoll spätestens an diesem späteren Datum bereits vorlag.
- **F13** (major, segment 39): “Protokollverzeichnis” suggests a directory rather than the public ledger, and “mit seinen tatsächlichen Daten” can be read as including the underlying data. The English says the ledger records the protocols' actual dates.  
  Proposed fix: Am 13. Dezember haben wir alle bis dahin eingefrorenen Protokolle in unser öffentliches Hauptbuch für Protokolle aufgenommen. Für jedes Protokoll haben wir die tatsächlichen Datumsangaben festgehalten und vermerkt, ob sein Zeitstempel vor oder nach dem Lauf erstellt wurde. Kein Datum wurde geändert.

## Could not verify

- The two OpenTimestamps commands described in segments 24–25 are not included in the supplied segments, so their preservation could not be checked.

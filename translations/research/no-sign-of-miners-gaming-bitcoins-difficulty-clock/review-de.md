# Translation review: /de/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d79ff1b2c33c040a410f9a52dfc3404d8404f27ba527b060e50f7437539d1915`; 15211 tokens in, 6622 out; about $0.10.

Segments reviewed this round: [2, 25, 72, 95, 101, 121, 152, 208, 226, 228, 273, 274, 283, 284] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description drops a limitation and no longer identifies Bitcoin or the difficulty reset on its own. Several passages also need to distinguish more clearly between what was measured, what was compared and what was not checked.

## Findings

- **F1** (major, segment 2): “Miner” omits Bitcoin, and “die nächste Anpassung zu erleichtern” can mean making an unspecified adjustment easier to carry out, rather than aiming for a lower difficulty at the next reset. The description must make sense on its own.  
  Proposed fix: Kein Beleg dafür, dass Bitcoin-Miner von 2009 bis 2026 die Blockfolge verlangsamten oder Zeitstempel verschoben, um bei der nächsten Anpassung eine niedrigere Schwierigkeit für die Erzeugung neuer Blöcke zu erreichen
- **F2** (critical, segment 2): “Kleine Effekte bleiben möglich” drops “or isolated,” which is a separate limitation: an effect need not be small to occur only in isolated cases.  
  Proposed fix: Kleine oder nur vereinzelt auftretende Effekte lassen sich nicht ausschließen.
- **F3** (major, segment 72): “Wird an … gemessen, nicht auf die wahre Zeit” breaks the grammatical contrast and obscures that actual clock time was not the comparison reference.  
  Proposed fix: „Später als erwartet“ wird anhand zeitlich benachbarter aufgezeichneter Zeitangaben bestimmt, nicht anhand der tatsächlichen Uhrzeit.
- **F4** (major, segment 95): “Unterscheiden sich einzelne Mining-Pools … darin” makes this a question about whether pools differ from one another. The English asks whether individual pools show timing differences around the reset that the network-wide average masks, without specifying a between-pool comparison.  
  Proposed fix: Gibt es bei einzelnen Mining-Pools rund um die zweiwöchentliche Schwierigkeitsanpassung Abweichungen beim zeitlichen Ablauf der Blockerzeugung oder bei den gesetzten Zeitstempeln, die im Mittel für das gesamte Netzwerk nicht sichtbar sind?
- **F5** (major, segment 121): In “Schwierigkeitszeiträume e = Höhe ÷ 2.016,” the bare “Höhe” can be read as the difficulty level. The input is the block height.  
  Proposed fix: Schwierigkeitszeiträume e = Blockhöhe ÷ 2.016
- **F6** (major, segment 121): “Näherungswert” can present S as an approximate estimate of the actual clock shift. The English calls it a proxy: an indirect measure whose response to a clock shift is not necessarily one-to-one.  
  Proposed fix: S ist ein indirektes Maß in Sekunden, keine Messung einer tatsächlichen Verschiebung der Uhrzeit
- **F7** (critical, segment 121): In “Zielwerten der Schwierigkeit in den Block-Headern …, die wir nicht geprüft haben,” the relative clause can attach to “Block-Headern.” The unchecked items were the encoded target values, not the headers whose timestamps the study used.  
  Proposed fix: Das Verhältnis wird anhand der Zeitstempel in den Block-Headern und der Konsensregel berechnet. Es wird nicht den Zielwerten in den Block-Headern entnommen; diese Zielwerte haben wir nicht geprüft.
- **F8** (major, segment 228): “Die Blöcke folgten langsamer aufeinander und ihre Zeitstempel lagen später als erwartet” can read on its own as a blanket statement about the blocks and their timestamps. The English headline compares the sizes of two measured departures with what would matter.  
  Proposed fix: Bei Bitcoin blieben die Verlangsamung der Blockfolge und die Abweichung hin zu späteren Zeitstempeln jeweils weit unter der Schwelle für einen bedeutsamen Unterschied.
- **F9** (critical, segment 273): After “die Dauer des letzten Tages mit dem Trend … verglichen,” the word “davon” does not say whether the mid-period deviation is subtracted from the duration, the trend or the difference between them. It must be subtracted from the last-day deviation.  
  Proposed fix: Im Test wird zunächst die Abweichung der Dauer des letzten Tages vom Trend der fünf Tage davor bestimmt. Von dieser Abweichung wird die auf dieselbe Weise ermittelte Abweichung aus der Mitte des Zeitraums abgezogen. Das Testergebnis beträgt +1,6 %.
- **F10** (major, segment 284): “Einzelfall” can suggest an isolated exception, rather than one case examined. “Sagt nichts über andere Märkte aus” also loses the explicit distinction between examining one case and having evidence about other markets.  
  Proposed fix: Das ist ein einzelner untersuchter Fall, kein Beleg für Aussagen über andere Märkte.
- **F1@r1@r2@r3** (major, segment 1): “Gemeinsam bremsen” leaves the object unstated. In the standalone title, it is unclear whether the miners would slow their own operations or slow Bitcoin down.  
  Proposed fix: Bitcoins Miner könnten gemeinsam das Bitcoin-Netzwerk verlangsamen. Haben sie das getan?

## Could not verify

- Segment 274: “the earlier half” does not explicitly identify what makes that half earlier. The interleaved split in segment 121 supports a reading based on the order of analysis, not a simple chronological split, but the English does not explicitly say “the half explored first.”

## Minimal-diff review, 2026-12-28

Segments [27, 33, 104, 105, 106, 118] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. Both chart descriptions need to make clear what was 1,4 % slower, and the related-research entry needs to identify the difficulty adjustment unambiguously.

- **F12** (critical, segment 27): “Blöcke … wurden … langsamer” makes the blocks themselves sound slower, and “lag Tag 14 um 1,4 % langsamer” attaches the percentage to the day rather than clearly stating that new blocks arrived 1,4 % more slowly than usual.  
  Proposed fix: Blöcke (Bündel von Bitcoin-Zahlungen) kamen am Ende jedes Zweiwochenzeitraums etwas langsamer. An Tag 14 kamen sie im Mittel 1,4 % langsamer als üblich und damit am langsamsten von allen 14 Tagen. Die gestrichelte Linie dient nur zur Veranschaulichung der Größenordnung.
- **F13** (critical, segment 33): “Blöcke … wurden … langsamer” makes the blocks themselves sound slower, and “lag Tag 14 um 1,4 % langsamer” attaches the percentage to the day rather than clearly stating that new blocks arrived 1,4 % more slowly than usual.  
  Proposed fix: Blöcke (Bündel von Bitcoin-Zahlungen) kamen am Ende jedes Zweiwochenzeitraums etwas langsamer. An Tag 14 kamen sie im Mittel 1,4 % langsamer als üblich und damit am langsamsten von allen 14 Tagen. Die gestrichelte Linie dient nur zur Veranschaulichung der Größenordnung.
- **F14** (major, segment 106): “Beim Zurücksetzen” suggests something was reset to a previous or default state and does not identify the scheduled difficulty adjustment. “Schwierigkeitsperioden” also departs from “Schwierigkeitszeitraum,” the term used for the same interval in segment 165.  
  Proposed fix: dieselben Blöcke mit denselben zweiwöchigen Schwierigkeitszeiträumen; hier wurde geprüft, ob bei der Schwierigkeitsanpassung die Blöcke langsamer kamen und ob sich die Zeitstempel verschoben.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 15, 16, 27, 33, 44, 46, 48, 49, 50, 61, 72, 106, 211, 232] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The standalone description needs to name Bitcoin, distinguish recorded timestamps from block timing, and preserve the study’s stated limitation. Several chart and methods passages also need clarification.

- **F15** (major, segment 2): “In 235 Zwei-Wochen-Zeiträumen” omits “Bitcoin’s,” leaving the standalone description without its subject.  
  Proposed fix: In 235 Zwei-Wochen-Zeiträumen von Bitcoin (2009–2026)
- **F16** (critical, segment 2): “Relevant späte Blockzeiten” can be read as unusually late block arrivals rather than later-than-expected times written on the blocks. The description needs to distinguish the two measurements.  
  Proposed fix: fanden wir im Mittel weder eine Verlangsamung, die ins Gewicht gefallen wäre, noch nennenswert später als erwartet datierte Blöcke.
- **F17** (critical, segment 2): “Kleine/einzelne Effekte möglich” states a possibility but drops the explicit limit on what the study can rule out.  
  Proposed fix: Kleine oder vereinzelte Effekte lassen sich nicht ausschließen.
- **F18** (major, segment 15): “Denselben Vergleich” says the mid-period check repeated the preceding comparison. The English does not specify that it was the same comparison.  
  Proposed fix: bereinigt anhand einer Prüfung in der Mitte des Zeitraums.
- **F19** (major, segment 27): “Liefen Bitcoins Blöcke … langsamer” can suggest that individual blocks ran more slowly rather than that blocks came more slowly. The dangling “dem langsamsten der 14 Tage” makes the day comparison harder to follow, and “Größe” leaves unclear what the dashed line helps the reader gauge.  
  Proposed fix: Über die von uns getesteten Zwei-Wochen-Zeiträume hinweg kamen Bitcoins Blöcke (Bündel von Transaktionen) an Tag 14 im Mittel um 1,4 % langsamer als üblich. Das war der langsamste der 14 Tage. Die gestrichelte Linie dient nur dazu, die Größenordnung der Abweichung einzuordnen.
- **F20** (major, segment 33): “Liefen Bitcoins Blöcke … langsamer” can suggest that individual blocks ran more slowly rather than that blocks came more slowly. The dangling “dem langsamsten der 14 Tage” makes the day comparison harder to follow, and “Größe” leaves unclear what the dashed line helps the reader gauge.  
  Proposed fix: Über die von uns getesteten Zwei-Wochen-Zeiträume hinweg kamen Bitcoins Blöcke (Bündel von Transaktionen) an Tag 14 im Mittel um 1,4 % langsamer als üblich. Das war der langsamste der 14 Tage. Die gestrichelte Linie dient nur dazu, die Größenordnung der Abweichung einzuordnen.
- **F21** (major, segment 48): “Etwas zu spät datiert” implies that the block was dated too late by some rule or deadline. The chart title reports that the recorded time was slightly later than expected.  
  Proposed fix: In den getesteten Zwei-Wochen-Zeiträumen lag der Zeitstempel des jeweils letzten Bitcoin-Blocks im Mittel etwas später als erwartet
- **F22** (major, segment 49): “Der Block, der jeweils zwei Wochen beendet” makes it sound as though a block brings two calendar weeks to an end. The subtitle refers to the last block of each tested period.  
  Proposed fix: Um wie viele Sekunden der letzte Block jedes getesteten Zwei-Wochen-Zeitraums im Mittel später als erwartet datiert war, aufgeschlüsselt nach Jahresgruppen
- **F23** (major, segment 72): “Wird an … gemessen, nicht auf die wahre Zeit” obscures the contrast between the reference actually used and the one not used. Nearby recorded times, not the actual time, are the basis for comparison.  
  Proposed fix: Als Vergleichsmaßstab für „später als erwartet“ dienen die aufgezeichneten Zeitangaben in der Umgebung, nicht die tatsächliche Zeit.
- **F24** (major, segment 211): “Nach dem ersten Block jedes Zeitraums getrennt” can mean that a split occurs after each period’s first block. The height of that first block instead determines which era the whole period is assigned to.  
  Proposed fix: (die Epochengrenzen liegen bei den Blockhöhen 225.000, 500.000 und 700.000; für die Zuordnung eines Zeitraums zählt die Höhe seines ersten Blocks, sodass diese Epoche von Block 501.984 bis 701.567 reicht)
- **F25** (major, segment 211): “Über alle Zeiträume der getesteten Hälfte” adds an explicit claim that every period in that half entered the pooled test. The English identifies the pooled test as confirmatory without specifying that inclusion detail here.  
  Proposed fix: Der gepoolte Test liefert das Ergebnis der Bestätigungsprüfung

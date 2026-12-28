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

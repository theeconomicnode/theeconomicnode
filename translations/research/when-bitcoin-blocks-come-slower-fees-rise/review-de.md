# Translation review: /de/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `45c5a32d432fd0f6a3db43931868facd65f140ef58f222162110a9d1a9ae078d`; 27010 tokens in, 8261 out; about $0.07.

## Verdict

Only after the fixes below. The German needs to distinguish more clearly between what was resampled, what was specified before the test, and what the resulting intervals measure. Several passages also risk misdescribing how the study pools periods or tests the prediction associated with withholding block space.

## Findings

- **F1** (critical, segment 15): “aus verschiedenen Abschnitten … Stichproben gezogen werden” suggests drawing observations from within different stretches. The English says the stretches themselves are resampled.  
  Proposed fix: Diese Bereiche zeigen, wie stark sich jede Schätzung ändert, wenn zusammenhängende Abschnitte aus dem Zeitraum 2016–2024 als ganze Einheiten neu gezogen werden.
- **F2** (critical, segment 67): “einen Unterschied von null auszuschließen” can be read as ruling out a difference from zero. The limitation is the reverse: the estimate cannot rule out no difference at all.  
  Proposed fix: Die Schätzung ist zu unsicher, um auszuschließen, dass es überhaupt keinen Unterschied gibt.
- **F3** (major, segment 95): “bei einem Preissprung” narrows “during a price swing” to an abrupt price jump. The English does not require an abrupt change.  
  Proposed fix: etwa ein Aktivitätsschub während einer Preisschwankung
- **F4** (major, segment 96): “zur Vorhersage einer Beschränkung” can mean a prediction that withholding occurs. The check instead went against the direction predicted by the withholding hypothesis.  
  Proposed fix: Unser Test der Konzentration lieferte kein eindeutiges Ergebnis, und eine zusätzliche Prüfung, die den Zeitverlauf berücksichtigte, deutete auf das Gegenteil dessen hin, was bei einer Verknappung des Blockplatzes zu erwarten wäre.
- **F5** (major, segment 101): “misst den Zusammenhang … über jede zweiwöchige Periode” can be read as estimating a separate relationship within each period. The English describes a relationship estimated across the periods.  
  Proposed fix: Diese Studie misst den Zusammenhang zwischen dem Angebot an Blockplatz und den Gebührensätzen anhand aller zweiwöchigen Perioden von 2016 bis 2024, und zwar an drei Punkten des Gebührenmarkts,
- **F6** (major, segment 120): In “mit eigenem Runner und Regeln, die festgelegt werden”, the relative clause reads as applying only to the rules. The advance-setting commitment also covers the runner, as segment 140 makes explicit.  
  Proposed fix: Für den Test anhand der Perioden von 2027 werden ein eigenes Ausführungsskript und eigene Regeln festgelegt, bevor die Daten dieser Perioden eingesehen werden. Der Test wird als neue, datierte Version veröffentlicht; die vorliegende Version bleibt erhalten.
- **F7** (critical, segment 135): “nach Blockgewicht gewichtet” suggests weighting by the total weight of each block. These percentiles are calculated within each block, using transaction weight and excluding the coinbase transaction.  
  Proposed fix: getblockstats-Gebührensatz-Perzentile, die Bitcoin Core innerhalb jedes Blocks anhand der Gewichte der einzelnen Transaktionen berechnet, wobei die Coinbase-Transaktion ausgeschlossen bleibt
- **F8** (critical, segment 137): “vorab festgelegte Ergebnis” says the result itself was fixed in advance. What was fixed in advance was the check; the result was that the cheap-end finding was supported.  
  Proposed fix: Als Schlussfolgerung bleibt der Zusammenhang, präzisiert durch den gestützten Befund aus der vorab festgelegten Prüfung zum günstigen Ende des Gebührenmarkts (H1b).
- **F9** (critical, segment 140): “Intervalle … für den relativen Füllgrad” makes the interval sound like an estimate of block fullness. It is for the difference in fee-response slopes between fuller and less full periods, expressed relative to the magnitude of the median fee-rate slope.  
  Proposed fix: die Intervalle für die Steigungsdifferenz zwischen dem günstigen und dem teuren Ende und für die Steigungsdifferenz zwischen Perioden mit höherem und niedrigerem Füllgrad als Anteil des Betrags der Steigung für den Median-Gebührensatz
- **F10** (major, segment 145): “Neubepreisung der Wallets” can mean repricing the wallets themselves, rather than wallets adjusting their fee settings. “Gebührenerhöhung” also loses the specific meaning of fee-bumping: raising the effective fee of a transaction already submitted.  
  Proposed fix: Standardgebühren und Gebührenanpassungen durch Wallets, die Bündelung von Transaktionen durch Börsen und die Nachfrage nach Dienstleistungen, die nachträgliche Erhöhung der effektiven Gebühr bereits gesendeter Transaktionen und die Auswahl von Transaktionspaketen sowie Protokolländerungen wie SegWit
- **F11** (critical, segment 185): “über jede Schwierigkeitsperiode von neun Jahren” can attach the nine years to each difficulty period. The nine years are the span covered by all the periods together.  
  Proposed fix: geschätzt anhand aller Schwierigkeitsperioden in einem Zeitraum von neun Jahren statt anhand von zwei einzelnen Episoden
- **F12** (major, segment 186): “misst den Zusammenhang … über jede zweiwöchige Periode” can be read as estimating a separate relationship within each period. The English describes a relationship estimated across the periods.  
  Proposed fix: Diese Studie misst den Zusammenhang zwischen dem Angebot an Blockplatz und den Gebührensätzen anhand aller zweiwöchigen Perioden von 2016 bis 2024, und zwar an drei Punkten des Gebührenmarkts,
- **F13** (major, segment 191): “Kontrollen” can mean procedural checks. Here “controls” refers to statistical controls used in the analysis.  
  Proposed fix: Explorationssitzungen mit dem Gründer (Angebotsschocks; Kontrollvariablen und Einheiten; Füllgrad und Konzentration)

## Could not verify

- Segment 167: The English does not settle whether the “not supported” rule allows one concentration scenario to show the opposite direction and the other to show no material interaction, or requires both to fall in the same class. The German chooses the first reading; the protocol text was not supplied.
- Segments 38 and 44: The displayed axis scales cannot be checked without the charts. The German caption in each segment matches its own English source.

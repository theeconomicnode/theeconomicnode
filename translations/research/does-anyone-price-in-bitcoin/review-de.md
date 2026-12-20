# Translation review: /de/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `1e605066a1922a8a6365fe93cac5c0b3d68826ea5d1cd8966d3e4655f786619e`; 38449 tokens in, 10633 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to distinguish the measured shares from the rules used to calculate them, preserve the scope of the findings and limitations, and make the flagged chart titles understandable on their own.

## Findings

- **F1** (major, segment 2): “Jeder Block seit 2010, getestet mit … Vorhersagen” makes the blocks sound like the objects being tested. The study examined the blocks to test its predictions.  
  Proposed fix: Sind kleine Bitcoin-Beträge heute in Dollar oder in Bitcoin rund? Die Studie wertet jeden Block seit 2010 aus und prüft Vorhersagen, die vor dem Öffnen der Daten verbindlich festgelegt wurden.
- **F2** (critical, segment 8): “nach dem Hauptmaß für runde Bitcoin-Beträge” replaces the English plural “bitcoin’s main round units” with a single primary measure. The choice is consequential because the comparison reverses at the finer threshold.  
  Proposed fix: <b>Kleine im Bitcoin-Netzwerk erfasste Beträge sind heute häufiger in Dollar rund als in den wichtigsten runden Bitcoin-Einheiten, vor allem weil runde Bitcoin-Beträge deutlich seltener geworden sind.</b>
- **F3** (major, segment 16): “bei kleinen Outputs” leaves the standalone German title dependent on a technical English loanword without saying what an Output is.  
  Proposed fix: Bei kleinen Bitcoin-Outputs (von Transaktionen erzeugten Guthaben) sind runde Bitcoin-Beträge seltener geworden
- **F4** (major, segment 17): “Outputs …, die ein runder Betrag sind” identifies Outputs with amounts instead of saying that the amounts of those Outputs are round.  
  Proposed fix: Anteil der kleinen Outputs (unter 100 $) in einfachen Transaktionen, deren Betrag rund ist, nach Jahren, 2014–2026 (2026 bis zum 9. Dezember)
- **F5** (major, segment 25): “bei kleinen sind eher Dollarbeträge rund” can read as a finding about a separate group of amounts denominated in dollars. The same Bitcoin Outputs are assessed in both units. The standalone title also leaves “Outputs” unexplained.  
  Proposed fix: Bei großen Bitcoin-Outputs (von Transaktionen erzeugten Guthaben) waren die Beträge häufiger in Bitcoin rund, bei kleinen eher in Dollar
- **F6** (critical, segment 33): “runde Beträge in Dollar [übertreffen] das wichtigste Maß … zahlenmäßig” compares a number of amounts with a measure, rather than comparing the two shares obtained under their respective rules.  
  Proposed fix: Die Belege legen nahe, dass in Bitcoin runde Beträge unter kleinen Outputs auf der Bitcoin-Blockchain selten geworden sind und dass der Anteil in Dollar runder Beträge inzwischen über dem nach dem Hauptmaß ermittelten Anteil in Bitcoin runder Beträge liegt.
- **F7** (major, segment 34): “die beiden Maße könnten … verändern” lacks the reflexive “sich” and instead reads as though the measures could change something else. The counterargument is that the measured values themselves could be changing for reasons inherent in the measurement.  
  Proposed fix: Die beiden Messwerte könnten sich aber aus Gründen verändern, die im Messverfahren liegen und nicht im Verhalten der Menschen. Zwei Mechanismen sind dabei am wichtigsten.
- **F8** (critical, segment 39): “am deutlichsten erkennbar” makes the title a claim about how easily round amounts could be detected. The chart shows where the measured share was highest; it does not separate detection from differences in activity.  
  Proposed fix: An ruhigen Tagen war der Anteil in Dollar runder Bitcoin-Beträge am höchsten
- **F9** (major, segment 58): “Essay für Bitcoin” does not clearly identify the essay as advocacy, and “dann womit sie ausgeben” obscures the second stage, in which people use the money to pay.  
  Proposed fix: Ein einflussreicher Essay von <a href="https://nakamotoinstitute.org/mempool/the-bullish-case-for-bitcoin/">Vijay Boyapati</a> (2018), der für Bitcoin eintritt und sich auf <a href="https://mises.org/library/book/origins-money">Menger</a> und <a href="https://mises.org/library/book/theory-money-and-credit">Mises</a> stützt, vertritt die These, dass sich Geld in Stufen entwickelt: Zuerst sparen die Menschen darin, dann bezahlen sie damit und erst danach geben sie Preise darin an.
- **F10** (major, segment 66): “Dollar [liegen] in der Jahresauswertung vorn” introduces a reference to an unspecified annual analysis. On its own, the title does not say what the dollar lead measures and can be read as a result about exchange rates.  
  Proposed fix: Seit 2025 ist der Anteil in Dollar runder kleiner Bitcoin-Beträge höher als der Anteil exakter Vielfacher von 10.000 sats – sowohl über alle Tage hinweg als auch nur an Tagen mit geringen Kursschwankungen
- **F11** (critical, segment 77): “über dem Anteil des wichtigsten Maßes” attributes a share to the measure itself. The finding compares the chance-adjusted dollar share with the share of amounts that qualify as round under the primary Bitcoin measure.  
  Proposed fix: <b>Jetzt:</b> Wir können sagen, dass bei kleinen Outputs auf der Bitcoin-Blockchain der zufallsbereinigte Anteil in Dollar runder Beträge über dem nach dem Hauptmaß ermittelten Anteil in Bitcoin runder Beträge liegt.
- **F12** (major, segment 81): “Bleiben … Zahlungen … fest?” does not clearly ask whether the payment amounts stay constant; it can be read as asking whether the denomination remains fixed.  
  Proposed fix: Bleibt der Betrag wiederkehrender Zahlungen in Dollar oder in sats gleich?
- **F13** (critical, segment 89): “von der Gesamtzahl” introduces an unspecified total and invites the reader to subtract the expected chance count from all eligible Outputs. It must be subtracted from the count within the 1% band.  
  Proposed fix: Für die Messung zählen wir zunächst die Outputs, deren Dollarwert zum Schlusskurs des Tages höchstens 1 % von einer runden Dollarzahl (1, 2, 2,5 oder 5 × 10ⁿ Dollar) abweicht. Von dieser Anzahl ziehen wir die Zahl der Outputs ab, die in diesem Bereich zufällig zu erwarten sind.
- **F14** (critical, segment 95): “unter das Raster … fallen” can mean falling within the rule’s scope, the opposite of the stated limitation: a small Output can be below the first eligible multiple.  
  Proposed fix: Kleine Outputs können einen Betrag unter 10.000 sats haben, große dagegen nicht, und die Blockchain kann Ersparnisse nicht von Zahlungen oder Verschiebungen zwischen Konten unterscheiden.
- **F15** (major, segment 100): “Aufgegriffen von” says only that the later study took up the topic, not that it built on this study. “In welche Währungen runden Bitcoin-Beträge?” reads as though rounding converts the amounts into other currencies.  
  Proposed fix: <b>Darauf baut auf:</b> <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Which currencies do Bitcoin amounts round to?</a> [In welchen Währungen sind Bitcoin-Beträge rund?].
- **F16** (critical, segment 142): “zugeordnet nach Blockzeit” can refer to the time between blocks rather than the time of the individual block. The latter determines which daily closing price is matched to the Output.  
  Proposed fix: anhand des Zeitstempels des jeweiligen Blocks zugeordnet
- **F17** (critical, segment 151): “fielen mehr kleine Outputs unter dieses Raster” can mean that the rule covered more small Outputs. The English says that more of them fell below the threshold and therefore could not pass.  
  Proposed fix: Outputs unter 10.000 sats (etwa 10 $ bei einem Preis von 100.000 $) können ihn gar nicht bestehen. Als der Preis stieg, lagen mehr kleine Outputs unter dieser Schwelle.
- **F18** (critical, segment 154): “Vorsprung der Beträge bei 1.000 sats” can be read as a lead for amounts of approximately or exactly 1,000 sats, rather than for the share of exact multiples of 1,000 sats.  
  Proposed fix: Die Zufallskorrektur des Protokolls für sats, die von einer Gleichverteilung ausgeht (0,01 % bei 10.000 sats, 0,1 % bei 1.000 abziehen), kehrt kein Ergebnis um, verringert aber 2026 den Vorsprung des Anteils exakter Vielfacher von 1.000 sats gegenüber dem Anteil in Dollar runder Beträge auf 0,03 Prozentpunkte.
- **F19** (critical, segment 157): “ändert keinen Test” reads as a statement that the test procedure was unchanged. The robustness claim is that using the exact ratio changes no test outcome or ordering.  
  Proposed fix: Bei Verwendung des genauen Verhältnisses sinkt der Dollaranteil in jedem Jahr um etwa 0,1 Prozentpunkte (2025: von 3,94 % auf 3,82 %); kein Testergebnis und keine Rangfolge ändern sich.
- **F20** (critical, segment 159): “innerhalb von ±1 % einer runden Dollarzahl” can be read as a fraction of the round amount, not as a band centered on it.  
  Proposed fix: <b>Unbereinigte Dollaranteile.</b> Kleine Outputs in einfachen Transaktionen: der Anteil, dessen Dollarwert höchstens 1 % von einer runden Dollarzahl abweicht, der Anteil in den Zufallsbändern in 3–5 % Abstand davon und der auf dieser Seite verwendete Nettoanteil (Anteil im Nahband abzüglich der Hälfte des Anteils in den Zufallsbändern).
- **F21** (critical, segment 166): “am 9. Dezember in unserem Entscheidungsprotokoll und im Laufprotokoll festgehalten” can date both records to December 9. The English dates only the decision-log entry.  
  Proposed fix: Vor T1 wurde geprüft, dass die Preisdatei byteidentisch mit der des ersten Scans ist: Beide Scans verwendeten dieselbe Datei, SHA-256 <code>95c8d6aaa9b31a8fa11bd9ed557407f8ae75935914de4918e64b7802a640ca75</code>. Das ist im Entscheidungsprotokoll (Eintrag vom 9. Dezember) und im Laufprotokoll festgehalten.
- **F22** (major, segment 196): “wenn mehr als ein Drittel der Jahre außerhalb von 0,8–1,25 läge” leaves unclear what the range applies to. The rule is about the ratio of the calm-day Bitcoin share to the all-days Bitcoin share in each year, not the years themselves.  
  Proposed fix: Die letzte Spalte zeigt das Verhältnis des Bitcoin-Anteils an ruhigen Tagen zum Bitcoin-Anteil über alle Tage. Der in der Änderung definierte Hinweis auf eine veränderte Zusammensetzung würde ausgelöst, wenn dieses Verhältnis in mehr als einem Drittel der Jahre außerhalb des Bereichs von 0,8–1,25 läge. Das trifft auf kein Jahr zu.
- **F23** (critical, segment 245): “im Code verbindlich festgelegt und gesondert protokolliert” omits that the code choice was committed before the run and adds that the logging was separate. The commit and the log are the stated evidence of when the choice was made.  
  Proposed fix: Unser Code verwendete einfache Transaktionen als primäre Grundgesamtheit. Diese Wahl wurde vor dem Lauf per Commit festgehalten und protokolliert, steht aber nicht im eingefrorenen Text.
- **F24** (major, segment 260): “ausgedünnt” weakens the stated hypothesis: it suggests that the switch to batching merely reduced the simple-transaction group, rather than emptied it of the activity in question.  
  Proposed fix: Alle Formen außer Zusammenführungen zusammengefasst, für den Fall, dass der Wechsel der Börsen zu Batch-Transaktionen die Gruppe der einfachen Transaktionen geleert hat

## Could not verify

- Segment 8: The supplied material does not establish whether the English plural “bitcoin’s main round units” was intended to refer to both reported step sizes or only to the primary measure. The proposed wording preserves the plural rather than deciding that question in translation.
- Segment 130: Taken alone, “first lead in 2025” conflicts with the same sentence’s earlier calm-day leads. The surrounding passages support the German reading as the start of the sustained lead, but the isolated English wording does not state that qualification.
- Segment 300: The supplied text does not establish whether “outputs” is a literal directory name that must be left unchanged or a descriptive link label.

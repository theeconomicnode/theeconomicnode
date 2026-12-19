# Translation review: /de/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `517ab342f6245800a381daa74ed20225ea3e5a9bd4b37503abb3e29c58bbc627`; 39069 tokens in, 9287 out; about $0.09.

## Verdict

Only after the fixes below. The German needs to preserve which rounding measures are compared, distinguish observed shares from explanations, and state the scope of the protocol and review disclosures accurately.

## Findings

- **F1** (critical, segment 8): “Nach dem Hauptmaß für runde Bitcoin-Beträge” replaces the English plural “bitcoin’s main round units” with a single named-in-effect measure, narrowing the headline comparison.  
  Proposed fix: <b>Kleine im Bitcoin-Netzwerk erfasste Beträge sind heute häufiger in Dollar rund als in den wichtigsten runden Bitcoin-Einheiten, vor allem weil runde Bitcoin-Beträge deutlich seltener geworden sind.</b>
- **F2** (major, segment 25): “Bei kleinen sind eher Dollarbeträge rund” can suggest a separate group of dollar-denominated amounts. The comparison is between two ways of assessing the same Bitcoin outputs.  
  Proposed fix: Große Outputs sind häufiger in Bitcoin rund; kleine sind eher in Dollar rund
- **F3** (major, segment 33): “Runde Beträge in Dollar [übertreffen] das wichtigste Maß … zahlenmäßig” compares a count of amounts with a measure, rather than with the amounts that meet that measure.  
  Proposed fix: Die Belege legen nahe, dass bei kleinen On-Chain-Outputs in Bitcoin runde Beträge selten geworden sind und dass inzwischen mehr Beträge in Dollar rund sind, als nach dem Hauptmaß in Bitcoin als rund gelten.
- **F4** (major, segment 34): “Die beiden Maße könnten … verändern” leaves the verb without an object and obscures the counterargument: the measures themselves could be shifting for mechanical rather than behavioral reasons.  
  Proposed fix: Die beiden Maße könnten sich aber aus mechanischen Gründen verändern, ohne dass sich das Verhalten ändert. Zwei Mechanismen sind dabei besonders wichtig.
- **F5** (critical, segment 39): “Am deutlichsten erkennbar” frames the chart result as better detection. The heading describes the observed pattern; the study cannot separate better detection from differences in activity.  
  Proposed fix: An ruhigen Tagen ist der Anteil der in Dollar runden Beträge am höchsten
- **F6** (major, segment 61): “Outputs, keine Zahlungen” can be read as saying that the outputs exclude payments. The distinction is about the unit counted, not the exclusion of outputs that represent payments.  
  Proposed fix: <b>Wir zählen Outputs, nicht Zahlungen.</b>
- **F7** (major, segment 76): “Mit immer feinerer Genauigkeit geschrieben” can imply greater accuracy. The cited result concerns the increasing numerical granularity of the recorded amounts.  
  Proposed fix: zeigte, dass Bitcoin-Beträge mit immer feineren Abstufungen angegeben wurden
- **F8** (major, segment 77): “Über dem Anteil des wichtigsten Maßes” attributes a share to the measure itself instead of to the outputs meeting it.  
  Proposed fix: Wir können sagen, dass bei kleinen Outputs auf der Chain der zufallsbereinigte Anteil der in Dollar runden Beträge höher ist als der Anteil, der nach dem Hauptmaß in Bitcoin als rund gilt.
- **F9** (critical, segment 88): “Von der Gesamtzahl” can make the chance correction sound as if it is subtracted from all eligible outputs. The subtraction applies to the count within the rounding band.  
  Proposed fix: Gezählt werden Outputs, deren Dollarwert zum Schlusskurs des Tages höchstens 1 % von einer runden Dollarzahl (1, 2, 2,5 oder 5 × 10ⁿ Dollar) abweicht. Von dieser Anzahl wird abgezogen, wie viele Outputs in diesem Band durch Zufall zu erwarten sind.
- **F10** (critical, segment 111): “Ergebnisdateien” limits the disclosure about when the predictions were frozen and timestamped to files. The English refers to the second scan’s outputs without specifying their format.  
  Proposed fix: bevor die Ausgaben des zweiten Scans geöffnet wurden
- **F11** (critical, segment 113): “Ergebnisdateien” narrows the timing disclosure from the second scan’s outputs to result files.  
  Proposed fix: bevor die Ausgaben des zweiten Scans geöffnet wurden
- **F12** (critical, segment 115): “Ergebnisdateien” adds a file-format restriction to the disclosure about what had not been opened when the predictions were timestamped.  
  Proposed fix: bevor die Ausgaben des zweiten Scans geöffnet wurden
- **F13** (critical, segment 119): “Der Dollar-Vorsprung im Hauptvergleich” reduces the protocol’s “main crossover” to a lead. The condition is that dollars overtake Bitcoin in the main comparison, not simply that the dollar measure is ahead.  
  Proposed fix: Die Ergebnistabelle des Protokolls vergibt diese Bezeichnung, wenn sich im Hauptvergleich bestätigt, dass Dollar Bitcoin überholen, und sich der Rückgang bestätigt, nicht aber das Überholen beim feineren Bitcoin-Maß.
- **F14** (critical, segment 129): “Vorhersagen haben sich bestätigt, enger” leaves “enger” as a detached label rather than making clear that the predictions held only in a narrower form.  
  Proposed fix: Forschungsergebnis: Die Vorhersagen haben sich in engerer Form bestätigt (die Klasse &quot;bestätigt, enger&quot; des Protokolls; eine vorab festgelegte Prüfung an bereits untersuchten Daten).
- **F15** (critical, segment 131): “Dass die Beträge großer Outputs in Bitcoin rund sind” reads as a claim about large outputs as a class. The English refers to the rounding observed among large outputs, not to all their amounts being round.  
  Proposed fix: Die bei großen Outputs beobachteten runden Bitcoin-Beträge sind mit Verwahr-, Börsen- und Treasury-Bewegungen vereinbar, aber kein Beleg für Preisfestsetzung. Die Daten können diese Vorgänge nicht voneinander unterscheiden.
- **F16** (major, segment 140): “Zugeordnet nach Blockzeit” can be read as a match based on the interval between blocks. The daily price is matched using the time recorded for each block.  
  Proposed fix: zugeordnet anhand des Zeitstempels des jeweiligen Blocks
- **F17** (critical, segment 152): “Vorsprung der Beträge bei 1.000 sats” can refer to amounts of exactly 1,000 sats. The 0.03-percentage-point lead applies to the share of all exact multiples of 1,000 sats under the adjustment.  
  Proposed fix: ändert keines der Ergebnisse, verringert aber 2026 den Vorsprung des Anteils der exakten Vielfachen von 1.000 sats gegenüber dem Dollaranteil auf 0,03 Prozentpunkte.
- **F18** (critical, segment 164): “Ergebnisdateien” restricts the timestamping disclosure to result files, whereas the source refers to the second scan’s outputs generally.  
  Proposed fix: bevor die Ausgaben des zweiten Scans geöffnet wurden
- **F19** (major, segment 194): “Wenn mehr als ein Drittel der Jahre außerhalb … läge. Bei keinem ist das der Fall” does not make clear what falls outside the range. “Bei keinem” can be read as saying that no flag triggered, rather than that no year’s ratio was outside the range.  
  Proposed fix: Die in der Änderung vorgesehene Warnmarkierung zur Zusammensetzung würde gesetzt, wenn das Verhältnis in mehr als einem Drittel der Jahre außerhalb des Bereichs von 0,8–1,25 läge. Das Verhältnis liegt in keinem Jahr außerhalb dieses Bereichs.
- **F20** (major, segment 243): “Im Code verbindlich festgelegt und gesondert protokolliert” obscures the distinction between committing the code and logging the choice. “Verbindlich” and “gesondert” also add claims about the status of the decision and the logging procedure.  
  Proposed fix: Diese Wahl wurde vor dem Lauf in einem Code-Commit festgehalten und protokolliert, steht aber nicht im eingefrorenen Text.
- **F21** (major, segment 261): “Prüfung auf technische Artefakte” describes a search for technical distortions. The source describes a review of the technical artefacts, specifically a line-by-line review of the scan outputs.  
  Proposed fix: Bei einer Prüfung der technischen Artefakte wurden die Analyseergebnisse Zeile für Zeile durchgesehen, und anschließend prüfte ein separates KI-Red-Team den Seitenentwurf anhand des Protokolls, des Codes und der Analyseergebnisse.
- **F22** (major, segment 264): “Bis zur letzten Satoshi-Stelle ausgeschrieben” can suggest that the display merely printed all decimal places. “Ganze Bitcoin-Beträge sanken” also makes the amounts themselves, rather than their share of outputs, the thing that declined.  
  Proposed fix: Der Anteil der Beträge mit einer Abstufung bis auf einen satoshi stieg von etwa 40 % im Jahr 2012 auf über 70 % in den letzten Jahren (60,1 % über alle Jahre). Der Anteil der Outputs mit ganzzahligen BTC-Beträgen sank von etwa 10 % im Jahr 2012 auf etwa 0,6 % ab 2019.
- **F23** (critical, segment 267): “Das neue Ergebnis ist eng” can be read as a close numerical result. “The new result is narrow” limits the scope of the finding, not the size of the gap.  
  Proposed fix: Der neue Befund hat einen begrenzten Geltungsbereich.
- **F24** (major, segment 268): “Eine enge neue Messung” does not clearly convey that the scope of the new measurement is limited.  
  Proposed fix: Neu ist der methodische Beitrag mit einer neuen Messung von begrenzter Reichweite.
- **F25** (major, segment 284): “Prüfung auf technische Artefakte” labels the audit as a search for distortions rather than a review of the technical artefacts.  
  Proposed fix: Prüfung der technischen Artefakte
- **F26** (major, segment 366): “Absender” shifts “people sending” to the identity or role of senders. The revision note says the wording no longer describes people as sending the recorded amounts.  
  Proposed fix: Der Suchtitel, die Leserfrage, zwei Diagrammbeschriftungen und „Was das für Sie bedeutet“ beschreiben jetzt im Bitcoin-Netzwerk erfasste Beträge und deren Rundheit, statt von Zahlungen, von Menschen, die Beträge senden, oder von Preisfestsetzung zu sprechen.

## Could not verify

- Segment 128 says dollars “first lead in 2025” and also says they led on calm days in 2020–22. The German supplies “dauerhaft,” consistent with the rule in segments 65 and 242, but the authors would need to confirm that this is the intended reading of Finding 6.
- Segment 366 describes a title and reader-question revision away from pricing, but the supplied English titles in segments 1 and 4 still ask about setting prices in Bitcoin. The German follows those English titles; the intended live wording cannot be established from the supplied segments.
- The linked materials and live page were not supplied for inspection. The review checks the supplied text and markup, not the contents of the linked files or the live rendering.

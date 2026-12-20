# Translation review: /de/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `a51b8b1166a8d01d0d0c0ea4fc1e1758204e5f536f719e2083da03e4bb1229b3`; 38500 tokens in, 10418 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between amounts that look round in dollars and amounts denominated in dollars, describe the scope of the findings and review procedures precisely, and make the standalone chart text understandable to German readers.

## Findings

- **F1** (major, segment 2): The standalone description uses the unexplained research shorthand „mit vor dem Öffnen der Daten eingefrorenen Vorhersagen“. It does not plainly convey that the predictions were fixed and could no longer be changed before the data were opened.  
  Proposed fix: Sind kleine Bitcoin-Beträge heute in Dollar oder in Bitcoin rund? Wir haben jeden Block seit 2010 ausgewertet und dabei Vorhersagen geprüft, die schon vor dem Öffnen der Daten verbindlich feststanden.
- **F2** (major, segment 16): The standalone chart title leaves the German reader with „kleinen Outputs“ without saying what an Output is.  
  Proposed fix: Runde Bitcoin-Beträge sind bei kleinen Ausgabeposten (Outputs) seltener geworden
- **F3** (major, segment 17): The standalone subtitle leaves „kleinen Outputs“ unexplained and does not identify them as Bitcoin records.  
  Proposed fix: Anteil runder Beträge unter den kleinen Bitcoin-Outputs (einzelne Ausgabeposten unter 100 $) in einfachen Transaktionen, nach Jahr, 2014–2026 (2026 bis 9. Dezember)
- **F4** (major, segment 25): In the standalone title, „große Outputs“ and „bei kleinen“ rely on the reader already knowing what the size comparison is between.  
  Proposed fix: Große Bitcoin-Outputs (Ausgabeposten) sind häufiger in Bitcoin rund; kleine eher in Dollar
- **F5** (major, segment 26): The standalone subtitle leaves „Outputs“ unexplained. A reader could take the percentages to refer to whole transactions rather than to their individual outputs.  
  Proposed fix: Anteil der Bitcoin-Outputs (einzelner Ausgabeposten von Transaktionen), deren Beträge in der jeweiligen Währung rund sind; einfache Transaktionen im Jahr 2025, nach Größenklasse auf Basis des jeweiligen Tagesschlusskurses
- **F6** (major, segment 27): „Kräftiges Orange“ describes colour intensity, while „Solid orange“ identifies the bar by its solid fill.  
  Proposed fix: Der orangefarbene Balken mit durchgehender Füllung steht für exakte Vielfache von 10.000 sats, und der hellere Balken zählt auch exakte Vielfache von 1.000 sats.
- **F7** (critical, segment 37): „Runde Dollar-Beträge“ can mean round amounts denominated in dollars. The check concerns Bitcoin amounts that appear round after conversion to dollars.  
  Proposed fix: Für die Erkennung ist der Vergleich an ruhigen Tagen zu wiederholen, an denen der Preis weniger stark schwankt und weniger Beträge übersehen werden, die in Dollar rund sind (weniger, nicht keine).
- **F8** (critical, segment 39): „Der Anteil … ist … am höchsten“ states that the underlying share is highest. „Rounding shows most“ limits the title to what the measure detects, a distinction that matters because volatility affects detection.  
  Proposed fix: Bei geringen Schwankungen des Bitcoin-Kurses war der gemessene Anteil in Dollar runder Beträge am höchsten
- **F9** (major, segment 40): The standalone subtitle leaves „Outputs“ unexplained and does not say which price „der Preis“ refers to.  
  Proposed fix: Anteil der kleinen Bitcoin-Outputs (einzelne Ausgabeposten unter 100 $) in einfachen Transaktionen, deren Beträge in der jeweiligen Währung rund sind; 2025, aufgeteilt nach der Spanne zwischen Tageshoch und Tagestief des Bitcoin-Kurses
- **F10** (major, segment 67): The standalone subtitle uses „kleine Outputs“ without identifying them as individual Bitcoin transaction outputs. That makes the denominator hard to place.  
  Proposed fix: Anteil der kleinen Bitcoin-Outputs (einzelne Ausgabeposten unter 100 $) in einfachen Transaktionen, deren Beträge in Dollar rund sind (zufallsbereinigt), minus der Anteil mit Beträgen, die exakte Vielfache von 10.000 sats sind; in Prozentpunkten, 2018–2026
- **F11** (critical, segment 78): „Runde Dollarbeträge“ can suggest the amounts were denominated in dollars. Whether the Bitcoin amounts that look round in dollars came from prices or purchases is precisely what remains unknown.  
  Proposed fix: ob Beträge, die in Dollar rund sind, Preise oder Käufe darstellen
- **F12** (critical, segment 83): „Häufiger als runde Dollarbeträge“ can turn the comparison of two rounding criteria applied to the same Bitcoin amounts into a comparison with amounts denominated in dollars.  
  Proposed fix: Nach dem feineren Maß von 1.000 sats sind die erfassten Beträge weiterhin häufiger in Bitcoin rund als in Dollar.
- **F13** (major, segment 113): „Ergebnisdateien des zweiten Scans“ narrows the disclosure to files. The English refers to the scan's outputs without specifying how they were stored.  
  Proposed fix: bevor die Ausgaben des zweiten Scans geöffnet wurden
- **F14** (major, segment 115): „Ergebnisdateien des zweiten Scans“ adds a file-specific restriction to the statement about what had not yet been opened.  
  Proposed fix: bevor die Ausgaben des zweiten Scans geöffnet wurden
- **F15** (major, segment 117): „Ergebnisdateien des zweiten Scans“ narrows the timing disclosure from the scan's outputs generally to result files specifically.  
  Proposed fix: bevor die Ausgaben des zweiten Scans geöffnet wurden
- **F16** (critical, segment 121): „Der Dollar-Vorsprung im Hauptvergleich“ loses the crossover in „the main crossover“. A lead is not the same result as a change in which measure leads.  
  Proposed fix: Die Ergebnistabelle des Protokolls vergibt diese Bezeichnung, wenn sich der Führungswechsel zugunsten des Dollar-Maßes im Hauptvergleich und der Rückgang bestätigen, nicht aber der Dollar-Vorsprung beim feineren Bitcoin-Maß.
- **F17** (critical, segment 133): „Dass die Beträge großer Outputs in Bitcoin rund sind“ makes roundness sound like a property of large outputs generally. The English interprets the rounding observed among large outputs, only a fraction of which met the criterion.  
  Proposed fix: Der bei großen Outputs gemessene Anteil in Bitcoin runder Beträge ist mit Bewegungen im Zusammenhang mit Verwahrung, Börsen oder Treasury-Aktivitäten vereinbar. Er ist kein Beleg für Preisgestaltung; anhand der Daten lassen sich diese Arten von Bewegungen nicht unterscheiden.
- **F18** (major, segment 166): „Ergebnisdateien des zweiten Scans“ adds an unsupported restriction to files in the timing disclosure. The distinction later in the segment between opening the outputs and first looking at the results should remain intact.  
  Proposed fix: bevor die Ausgaben des zweiten Scans geöffnet wurden
- **F19** (major, segment 180): After „Kleine Outputs:“, the wording compares „Transaktionen in Batch-Form“ with „einfachen Transaktionen“, which can make the transactions themselves sound like the units being compared. T4 compares small outputs within those groups.  
  Proposed fix: Kleine Outputs in Transaktionen mit Batch-Form im Vergleich zu kleinen Outputs in einfachen Transaktionen (Ergebnisse werden berichtet, ohne Einstufung als bestanden oder nicht bestanden)
- **F20** (critical, segment 244): „Genau wie an allen Tagen“ can be read as a lead on each individual day. The result is about the crossover year in an analysis that pools all days, compared with one restricted to calm days.  
  Proposed fix: Nach der eingefrorenen Regel ist 2025 das Jahr, ab dem das Dollar-Maß in jedem späteren Jahr vorn liegt, sowohl in der Auswertung nur ruhiger Tage als auch in der Auswertung über alle Tage hinweg.
- **F21** (major, segment 263): „Prüfung auf technische Artefakte“ describes a search for technical artifacts or distortions. The English describes a review of the technical materials, with the analysis outputs checked line by line.  
  Proposed fix: Bei einer Prüfung der technischen Analyseartefakte wurden die Ergebnisse Zeile für Zeile durchgesehen. Anschließend glich ein separates KI-Red-Team den Seitenentwurf mit dem Protokoll, dem Code und den Analyseergebnissen ab.
- **F22** (major, segment 266): „Bis zur letzten Satoshi-Stelle ausgeschrieben“ suggests a display format, which could include trailing zeroes, rather than the precision of the amounts themselves.  
  Proposed fix: Der Anteil der Beträge, für deren genaue Angabe die letzte Dezimalstelle (ein satoshi) nötig war, stieg von etwa 40 % im Jahr 2012 auf über 70 % in den letzten Jahren (60,1 % über alle Jahre).
- **F23** (major, segment 267): „Wählt die Zahlung … als den Output aus“ reverses the direction of the classification. The rule starts with an output that meets the grid criterion and classifies it as the payment; it does not start with a known payment.  
  Proposed fix: Eine ihrer Regeln stuft den Output als Zahlung der Transaktion ein, dessen Betrag auf einem satoshi-Raster rund ist, das zum Preis des jeweiligen Tages auf etwa 1 $ skaliert ist.
- **F24** (major, segment 286): „Prüfung auf technische Artefakte“ labels the review as a search for artifacts rather than a review of the technical materials.  
  Proposed fix: Prüfung der technischen Analyseartefakte

## Could not verify

- The chart artwork was not supplied, so the visual match between the translated series descriptions and the plotted styles could not be checked.
- In segment 130, „first lead in 2025“ cannot mean the first lead ever without contradicting the same sentence's reference to earlier leads. The translation's reading as the start of the lasting lead is supported by segments 65 and 244.

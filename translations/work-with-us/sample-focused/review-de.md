# Translation review: /de/work-with-us/sample-focused/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5d1e844930f37cb88154e6cf4972eeb8c9a964ae43c4578e5526ff194f26f877`; 16036 tokens in, 9379 out; about $0.06.

## Verdict

Only after the fixes below. The translation obscures what is adjusted, what the tests measure, and which work was independently reproduced. It also omits the study’s publication status from the description and narrows parts of the disclosure.

## Findings

- **F1** (major, segment 1): “Miner vor dem Zurücksetzen” omits what is reset and changes “miners and the difficulty reset” to “miners before the reset.” As a standalone title, it does not identify the event.  
  Proposed fix: Beispiel für eine fokussierte Analyse: Bitcoin-Miner und die Anpassung der Mining-Schwierigkeit
- **F2** (major, segment 2): “Beispiel einer Fokussierten Analyse” omits that this is a sample report. “Miner … langsamer werden” leaves unclear what slows down, and “Zurücksetzen der Schwierigkeit” sounds like restoring an earlier value rather than adjusting mining difficulty.  
  Proposed fix: Beispielbericht für eine fokussierte Analyse: Ein Kunde fragt, ob Bitcoin-Miner vor der Anpassung der Mining-Schwierigkeit langsamer Blöcke erzeugen und, wenn ja, um wie viel.
- **F3** (critical, segment 2): “Beleg ist unsere Studie” omits that the study providing the evidence has been published.  
  Proposed fix: Als Beleg dient unsere eigene veröffentlichte Studie.
- **F4** (major, segment 4): “Eine beauftragte Forschungsfrage” makes the question itself sound like the commissioned deliverable. The commission is to investigate the question.  
  Proposed fix: Fokussierte Analyse · Beispielbericht · Ein Beispiel für eine Forschungsfrage, deren Untersuchung in Auftrag gegeben wird
- **F5** (major, segment 5): “Ein anschaulicher Bericht” describes the report as vivid or clear rather than identifying it as an example. “Eine Forschungsfrage beauftragt” again makes the question itself, rather than its investigation, the object of the commission.  
  Proposed fix: Ein Beispielbericht von The Economic Node für eine fokussierte Analyse. Er zeigt, was ein Kunde erhält, wenn er die Untersuchung einer Forschungsfrage in Auftrag gibt.
- **F6** (major, segment 5): “Umfang … eines Auftrags” turns the offered sizes into the scope of a single engagement, so the link no longer tells readers they can compare the available sizes.  
  Proposed fix: <a href="/work-with-us/">Auftragsgrößen und Ablauf ansehen</a>
- **F7** (major, segment 6): “Die Frage, die ein Kunde beauftragt hat” says the client commissioned the question itself, not work to answer it.  
  Proposed fix: Die Forschungsfrage, deren Untersuchung ein Kunde in Auftrag gegeben hat
- **F8** (major, segment 7): “Zurücksetzen der Schwierigkeit” suggests a return to a previous or default value. “Miner als Branche … langsamer werden” also obscures that the question concerns the industry-wide pace of block production.  
  Proposed fix: Für die Mining-Branche insgesamt scheint es einen Anreiz zu geben, vor der Anpassung der Mining-Schwierigkeit langsamer Blöcke zu erzeugen. Tun die Miner das, und wenn ja, um wie viel?
- **F9** (critical, segment 10): “Uns die Veröffentlichung untersagen” only denies the client the power to prohibit publication. The English says the client could not stop publication, whether by prohibition or otherwise.  
  Proposed fix: oder unsere Veröffentlichung zu verhindern.
- **F10** (critical, segment 10): “Rechnungslegungsberatung” narrows the disclaimer to financial reporting. “Accounting advice” covers the broader field of accounting.  
  Proposed fix: Keine Anlage-, Rechts- oder Sicherheitsberatung und keine Beratung zum Rechnungswesen.
- **F11** (critical, segment 14): In “spätere aufgezeichnete Zeiten, die groß genug wären,” the threshold appears to apply to the recorded times themselves rather than to the size of their shift. It is also unclear that the slowdown is subject to a threshold.  
  Proposed fix: Im Durchschnitt über das gesamte Netzwerk fanden wir weder Anzeichen für eine Verlangsamung in relevantem Ausmaß noch für eine Verschiebung der aufgezeichneten Blockzeiten in relevantem Ausmaß nach hinten.
- **F12** (major, segment 18): “Zweiwöchentliches Zurücksetzen” does not identify what is adjusted, and “Miner … gemeinsam langsamer werden” does not identify what slows down.  
  Proposed fix: Kurz gesagt: Die Frage ist, ob Miner kurz vor der alle zwei Wochen erfolgenden Anpassung der Mining-Schwierigkeit gemeinsam langsamer Blöcke erzeugen.
- **F13** (major, segment 18): “Der letzte Tag … lief … langsamer” makes the day itself run slower, and “Abzug des gleichen Vergleichs” says to subtract a comparison rather than the value obtained from it.  
  Proposed fix: In den 235 untersuchten Abschnitten kamen die Blöcke am letzten Tag im Durchschnitt 1,6 % langsamer als in den fünf Tagen davor, nach Abzug des Werts aus dem entsprechenden Vergleich in der Mitte des jeweiligen Abschnitts.
- **F14** (major, segment 31): “Das nächste Zurücksetzen der Schwierigkeit erleichtern” reads as making the adjustment process easier. In context, the question is whether the slowdown or shift would make mining easier when the next adjustment takes effect.  
  Proposed fix: <strong>Frage.</strong> Zeigen die Blöcke gegen Ende der Zweiwochenabschnitte eine Verlangsamung der Blockerzeugung oder eine Verschiebung der aufgezeichneten Zeiten nach hinten, durch die das Mining mit der nächsten Anpassung der Schwierigkeit leichter würde? Wenn ja, um wie viel? Geprüft wurde das im Durchschnitt über das gesamte Netzwerk, nicht für einzelne Miner.
- **F15** (major, segment 32): “Die öffentliche Blockchain, gelesen von unserer eigenen veröffentlichten Studie” makes the study the reader of the blockchain and obscures the source of the study’s data.  
  Proposed fix: <strong>Beleg.</strong> Grundlage ist die öffentliche Blockchain, aus der wir die Daten für unsere eigene veröffentlichte Studie ausgelesen haben. Zur Studie gehören das eingefrorene Protokoll, der Code und die Daten.
- **F16** (critical, segment 34): “Abstand in den letzten Block hinein” and “Abstand aus ihm heraus” do not identify the two time intervals used in the calculation. The wording leaves the endpoints of the metric unclear.  
  Proposed fix: Die zweite Messgröße ist die anhand der Zeitabstände berechnete Verschiebung der aufgezeichneten Zeit des letzten Blocks in Sekunden: die Hälfte der Differenz zwischen dem Zeitabstand vom vorletzten zum letzten Block und dem Zeitabstand vom letzten zum darauffolgenden Block, abzüglich des Durchschnitts derselben Größe für die übrigen Blöcke des Abschnitts.
- **F17** (critical, segment 36): “Bevor die getesteten Daten ausgeführt wurden” says that data were executed. It obscures the methodological safeguard: the tests and thresholds were fixed before the tests were run on those data.  
  Proposed fix: <strong>Das eingefrorene Protokoll gelesen</strong>, in dem die Tests und die kleinsten Effekte, die ins Gewicht fallen würden, festgelegt worden waren, bevor die Tests mit den betreffenden Daten durchgeführt wurden: eine Verlangsamung um 5 % am letzten Tag oder eine Verschiebung der aufgezeichneten Zeit des letzten Blocks um 600 Sekunden.
- **F18** (major, segment 38): “Geradzahlige Abschnitte” does not say what is even. The sample was selected by the assigned stretch numbers, not by the number of blocks in a stretch.  
  Proposed fix: <strong>Den eingefrorenen Code erneut ausgeführt</strong>, und zwar für die getestete Hälfte, also die Abschnitte mit gerader Nummer, und die erzeugte Datei mit der veröffentlichten verglichen.
- **F19** (major, segment 42): “Der letzte Tag lief 1,6 % langsamer” does not identify what slowed, and “Abzug des gleichen Vergleichs” does not identify the quantity subtracted. This is the sentence that gives the main estimate.  
  Proposed fix: Am letzten Tag kamen die Blöcke 1,6 % langsamer als in den fünf Tagen davor, nach Abzug des Werts aus dem entsprechenden Vergleich in der Mitte des Abschnitts. Das Intervall reicht von −0,7 % bis +3,9 %.
- **F20** (major, segment 43): “Kein Druck auf die aufgezeichneten Zeiten” reads as a claim about pressure applied to timestamps. The result is about the size of a measured shift toward later recorded times, not about what caused it.  
  Proposed fix: <strong>Keine Verschiebung der aufgezeichneten Zeiten nach hinten, die groß genug wäre, um ins Gewicht zu fallen.</strong>
- **F21** (major, segment 52): “Die andere Hälfte wurde ausgeführt” obscures what happened before the rules were frozen: the analysis was run on the other half of the data.  
  Proposed fix: Die andere Hälfte der Daten wurde ausgewertet, bevor die Regeln eingefroren wurden. Sie wird zum Vergleich gezeigt und ist kein Beleg.
- **F22** (major, segment 53): “Eine Gruppe von Jahren sah am letzten Tag langsamer aus” makes the group of years itself sound slower and can suggest the last day of that year group. “Nach demselben Abzugsmaß” also obscures that the same adjusted comparison was used for both halves.  
  Proposed fix: <strong>In einer Jahresgruppe schien die Blockerzeugung am letzten Tag der Abschnitte langsamer zu sein.</strong> Von 2018 bis 2021 kamen die Blöcke am letzten Tag in der getesteten Hälfte (49 Abschnitte) um 5,1 % langsamer als in den fünf Tagen davor und in der anderen Hälfte um 0,8 %, jeweils nach derselben Bereinigung.
- **F23** (major, segment 54): “Die getestete Hälfte neigt um 74 Sekunden zu später, die andere Hälfte neigt zu früher” does not identify what was earlier or later. The comparison is between estimates of the shift in recorded block times.  
  Proposed fix: Für die getestete Hälfte deutet der Schätzwert auf um 74 Sekunden spätere aufgezeichnete Zeiten der letzten Blöcke hin, für die andere Hälfte auf frühere.
- **F24** (major, segment 56): “Für die geradzahligen Abschnitte” again leaves the basis of the selection implicit. The stretch numbers were even.  
  Proposed fix: Wir haben das eingefrorene Skript mit der veröffentlichten Tabelle der Blockzeiten für die Abschnitte mit gerader Nummer erneut ausgeführt.
- **F25** (major, segment 58): “Keinen unabhängigen Neuaufbau aus der Blockchain” leaves unclear what was not rebuilt. The limitation concerns independently reconstructing the analysis from the blockchain, not rebuilding the blockchain itself.  
  Proposed fix: Wir haben das veröffentlichte Paket erneut ausgeführt, die Auswertung aber nicht unabhängig anhand der Blockchain von Grund auf wiederholt.
- **F26** (critical, segment 62): “Zwei Stunden vor der Uhr des Netzwerks” can be read as two hours earlier. The English says the block’s recorded time can be set ahead of the network clock.  
  Proposed fix: Die Zeitangabe eines Blocks kann so gesetzt werden, dass sie der Netzwerkuhr um bis zu etwa zwei Stunden voraus ist.
- **F27** (major, segment 64): “Sorgfältiges Lesen” sounds like advice to read the report carefully. The limitation is that a pattern observed at pool level would still require careful interpretation.  
  Proposed fix: Ein Pool ist kein einzelner Miner. Ein Muster auf Ebene der Pools müsste deshalb weiterhin sorgfältig interpretiert werden.

## Could not verify

Nothing listed.

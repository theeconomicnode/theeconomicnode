# Translation review: /de/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `81f0173c7194042ebe9bb4e057666c2f28986eab3c69b0ebd2eaca9b25a8fefe`; 37147 tokens in, 10477 out; about $0.09.

## Verdict

Only after the fixes below. The translation confuses spending by value with spending by count in several places, misidentifies the comparator for the small-coin result, and obscures parts of the methods and correction record.

## Findings

- **F1** (major, segment 1): “Kleine Coins” drops “bitcoin” from the name of the coins being studied. In a standalone title, this can mean small coins from any cryptocurrency.  
  Proposed fix: Kleine Bitcoin-Coins bewegen sich häufiger, Bitcoin insgesamt weniger
- **F2** (major, segment 2): “Bitcoin gesamt weniger” omits what decreased and can be read as saying there is less Bitcoin overall. “Wie viel an älteren Coins liegt” then has no clear reference to the slowdown.  
  Proposed fix: Insgesamt wird weniger Bitcoin ausgegeben. Wie viel von diesem Rückgang allein auf ältere Coins zurückgeht, ist ungeklärt.
- **F3** (major, segment 4): “Kleine Coins” omits that the first part of the headline is specifically about pieces of bitcoin.  
  Proposed fix: Kleine Bitcoin-Coins bewegen sich häufiger, Bitcoin insgesamt weniger
- **F4** (major, segment 19): “Die zweite Frage [kann] alles verlangsamen” makes the question itself the cause and adds “alles.” The cause in the English is an older stock of coins; the slowdown concerns spending.  
  Proposed fix: Ältere Coins werden seltener ausgegeben. Ein älterer Coin-Bestand kann daher die Ausgaberate senken, selbst wenn die Antwort auf die erste Frage „keine Veränderung“ lautet.
- **F5** (major, segment 20): “Bitcoin im Wert von 40 % von ihnen” does not clearly say that 40% refers to the Bitcoin value of the starting stock, not the number of coins.  
  Proposed fix: In diesem Tempo würde in einem Jahr Bitcoin im Umfang von 40 % des Gesamtwerts dieser Coins zu Quartalsbeginn ausgegeben.
- **F6** (critical, segment 38): “Vor der größeren der beiden anderen Gruppen” identifies the comparison group by its size. The gap is to whichever of the two other groups has the higher residual, as specified in segment 204.  
  Proposed fix: (bei kleinen Coins lag das Residuum pro Jahr um +0,22 über dem höheren der beiden Residuen der anderen Größenklassen; Spanne +0,14 bis +0,33)
- **F7** (critical, segment 38): “Das Ergebnis wäre unentschieden” suggests a tie. Under the alternative bootstrap setting, the evidence would leave the result unresolved.  
  Proposed fix: Hätten wir die Spanne aus Läufen mit vier statt zwei Quartalen berechnet, hätte das untere Ende bei 0,042 gelegen, und das Ergebnis wäre ungeklärt geblieben.
- **F8** (critical, segment 38): “Oder es werden heute andere Arten kleiner Coins erzeugt” states the final possible explanation in the indicative, dropping the explicit “might.”  
  Proposed fix: Oder es könnten heute andere Arten kleiner Coins erzeugt werden.
- **F9** (critical, segment 63): “Als Anteil dieser Coins” reads as a share of the number of coins. The chart divides the Bitcoin amount spent by the Bitcoin value of the existing coins.  
  Proposed fix: Pro Jahr aus bestehenden Coins ausgegebener Bitcoin-Betrag als Anteil ihres Gesamtwerts, 2012 bis 2026
- **F10** (major, segment 74): “Die Altersmischung der Coins von 2013–16 bleibt erhalten” can mean retaining the coins from those years. The comparison holds their period’s age distribution fixed, not the coins themselves.  
  Proposed fix: Die schwarze Linie zeigt den zweiten Vergleich mit unveränderter Altersverteilung: Die Altersverteilung des Coin-Bestands bleibt auf dem Stand von 2013–16, während sich die Ausgaberaten je Altersgruppe ändern können.
- **F11** (critical, segment 82): “Als Anteil dieser Coins” makes the denominator sound like the number of coins. The slowdown is in a value-based rate.  
  Proposed fix: der Rückgang betrifft den pro Jahr aus bestehenden Coins ausgegebenen Bitcoin-Betrag als Anteil des Gesamtwerts dieser Coins
- **F12** (critical, segment 88): “Als Anteil dieser Coins” makes the denominator sound like the number of coins. The slowdown is in a value-based rate.  
  Proposed fix: der Rückgang betrifft den pro Jahr aus bestehenden Coins ausgegebenen Bitcoin-Betrag als Anteil des Gesamtwerts dieser Coins
- **F13** (major, segment 94): “Mindest-Coin-Größen, die sich kaum unterscheiden” says the minimum sizes themselves are nearly the same. The English attachment is ambiguous, but segments 185 and 217 clarify that the thresholds differ and have little effect on the estimates.  
  Proposed fix: Jede Zeile steht für eine Altersgruppierung, jeder Punkt für einen Testlauf (mit drei verschiedenen Basiszeiträumen und drei Mindestgrößen für Coins; die Wahl der Mindestgröße ändert die Ergebnisse kaum).
- **F14** (critical, segment 100): In “352.633 Bitcoin, die nicht mehr existierten, mehr als jemals Bitcoin erzeugt wurde,” the final comparison reads as if 352.633 BTC alone exceeded all issuance. The technical summary identifies the inflated stock total as what exceeded issuance.  
  Proposed fix: Dadurch enthielt jede Bestandssumme ab 2010 noch 352.633 Bitcoin, die bereits ausgegeben worden waren. Jede dieser Summen lag damit über der bis dahin insgesamt erzeugten Bitcoin-Menge.
- **F15** (critical, segment 101): “Häufiger ausgegeben” makes the heading a claim about spending frequency. This section reports an increase in the share of Bitcoin value spent, not the share of coins spent.  
  Proposed fix: Bei alten Coins wird ein größerer Wertanteil ausgegeben als früher
- **F16** (critical, segment 102): “Ältere Coins werden häufiger ausgegeben” turns a descriptive value-based result into a count-based frequency claim. The 2% and 22% are shares of the Bitcoin held in the age group.  
  Proposed fix: Ein weiteres Muster, das wir nur beschreiben und das nicht Teil der Tests ist: Bei älteren Coins wird ein größerer Anteil des darin gehaltenen Bitcoin-Betrags ausgegeben als früher.
- **F17** (critical, segment 103): “Häufiger ausgegeben” gives the chart a count-based heading, although its lines show the share of value spent.  
  Proposed fix: Bei alten Coins wird ein größerer Wertanteil ausgegeben als früher
- **F18** (major, segment 105): “Logarithmische Linien” describes the lines as logarithmic rather than identifying the scale on which the rates are plotted.  
  Proposed fix: Liniendiagramm mit logarithmischer Skala: pro Jahr ausgegebener Wert geteilt durch den gehaltenen Wert, nach Coin-Alter, für 2013–16, 2017–21 und 2022–25.
- **F19** (major, segment 113): “Logarithmische Linien” describes the lines as logarithmic rather than identifying the scale on which the rates are plotted.  
  Proposed fix: Liniendiagramm mit logarithmischer Skala: pro Jahr ausgegebener Wert geteilt durch den gehaltenen Wert, nach Coin-Alter, für 2013–16, 2017–21 und 2022–25.
- **F20** (critical, segment 121): “Um das Zehnfache” does not clearly express a factor of ten between adjacent gridline values. “Seltene und häufige Ausgaben” also invites a reading based on the number of spends rather than the value-based rate on the axis.  
  Proposed fix: Je tiefer die Linie liegt, desto kleiner ist der ausgegebene Wertanteil. Jede Gitterlinie steht für das Zehnfache des Werts der darunterliegenden Linie. So passen niedrige und hohe Ausgaberaten in dasselbe Diagramm.
- **F21** (critical, segment 125): “Wie lange jemand ihn gehalten hat” refers to the individual coin. The limitation is that the blockchain does not show how long anyone held bitcoin, including through moves that replace the original coin.  
  Proposed fix: Die Blockchain zeigt nicht, wie lange jemand Bitcoin gehalten hat.
- **F22** (major, segment 130): “Weniger Ausgaben in jedem Alter” can mean fewer spending events. Here the alternatives explain the slowdown in the amount of Bitcoin moved.  
  Proposed fix: Beim bewegten Bitcoin-Betrag sind die Ergebnisse sowohl mit einem älteren Coin-Bestand als auch mit einem niedrigeren ausgegebenen Wertanteil je Altersgruppe vereinbar. Wie viel beide Faktoren jeweils erklären, lässt sich aus den Daten nicht ableiten.
- **F23** (major, segment 136): “Ob sich weniger bewegender Bitcoin zeigt, dass” obscures the opening research question, and “eine ungeklärte Hälfte” makes the revised estimate and its uncertainty unclear.  
  Proposed fix: Unsere Ausgangsfrage war, ob weniger Bitcoin bewegt wird, weil die Halter ihre Coins behalten. Ein erster Lauf deutete darauf hin, dass der Rückgang überwiegend auf ältere Coins zurückging. Als wir genau erfassten, welche Coins zu Beginn jedes Quartals bereits existierten, sank der geschätzte Anteil auf etwa die Hälfte. Wie groß er tatsächlich war, blieb ungeklärt. Der Befund zu den kleinen Coins blieb nach der Korrektur bestehen.
- **F24** (major, segment 141): “Ältere Coins, getestet an der ersten Hälfte von 2027” attaches the test to the coins rather than to the hypothesis and does not clearly identify the first-half data as the unseen test data.  
  Proposed fix: Wenn wir das anhand der Daten für das erste Halbjahr 2027 prüfen, die noch niemand gesehen hat: Erklären ältere Coins dann mindestens die Hälfte des Rückgangs?
- **F25** (critical, segment 143): “Nicht als deren größter Teil geklärt” obscures the limitation. The English says aging explains part of the slowdown, but it has not been established that it explains most of it.  
  Proposed fix: Bei den bereits vorhandenen Coins erklärt die Alterung einen Teil des Rückgangs. Ob sie den Rückgang überwiegend erklärt, bleibt ungeklärt.
- **F26** (critical, segment 150): “Coins jedes Alters seltener ausgegeben werden” implies lower frequency by coin count. The unresolved comparison here concerns the amount spent at each age relative to the value held.  
  Proposed fix: Bei den bereits vorhandenen Coins ließ sich nicht klären, wie viel des Rückgangs auf ältere Coins zurückgeht und wie viel darauf, dass je Altersgruppe ein geringerer Anteil des Bitcoin-Werts ausgegeben wird.
- **F27** (major, segment 162): “Die noch keine Studie getestet hat” can attach to “unseren früheren Studien,” making it sound as if the earlier studies, rather than the proposed links, have not been tested.  
  Proposed fix: Mögliche Zusammenhänge zwischen diesem Ergebnis und unseren früheren Studien. Keiner dieser Zusammenhänge wurde bisher in einer Studie geprüft. Jeder ist eine offene Frage, kein Befund; diese Fragen fließen in unsere Liste künftiger Studien ein.
- **F28** (critical, segment 178): In the formula, “÷ dieser Wert” points to “der im Quartal ausgegebene Wert,” which would divide the amount spent by itself. The denominator is the total starting value of the eligible outputs.  
  Proposed fix: 4 × im Quartal ausgegebener Wert aus den zu Quartalsbeginn vorhandenen Outputs ÷ Gesamtwert dieser Outputs zu Quartalsbeginn.
- **F29** (critical, segment 178): “Abstand zur größeren der anderen Größen” points to the size of the outputs. H3 compares the small-output residual with the higher of the other two residuals.  
  Proposed fix: Outputs unter 0,01 BTC +0,18, Abstand zum höheren Residuum der beiden anderen Größenklassen +0,22 (+0,14 bis +0,33)
- **F30** (major, segment 178): “Planmäßige Ausgabemenge” can be read as a scheduled spending amount, especially after “Ausgaben” has been used for spends. This is a comparison with cumulative Bitcoin issuance.  
  Proposed fix: und damit über der bis dahin laut Emissionsplan erzeugten Bitcoin-Menge liegt
- **F31** (major, segment 180): “Korrekturdatensatz” says a dataset replaced the first run. The first run was superseded by the published correction record based on the exact data, not by the dataset alone.  
  Proposed fix: Der erste Lauf mit einem Bin-Start-Proxy wurde durch einen Korrektureintrag abgelöst, der auf den exakten Daten zum Quartalsbeginn beruht. Beide sind veröffentlicht.
- **F32** (critical, segment 182): “Die Daten sind jeder Output” is not intelligible as a description of coverage. The point is that the intervals do not reflect sampling individual outputs: all eligible outputs are included.  
  Proposed fix: Diese Intervalle zeigen die Abhängigkeit von bestimmten Quartalen; die Daten umfassen sämtliche Outputs, die die Auswahlkriterien erfüllen.
- **F33** (major, segment 183): “Mit der Ausgabemenge abgeglichen” can mean checked against the amount spent. The missing validation was a reconciliation of the stock against Bitcoin issuance as of each quarter start.  
  Proposed fix: Die Bestandssummen wurden zu Quartalsbeginn nicht mit der bis dahin erzeugten Bitcoin-Menge abgeglichen. Bei diesem Abgleich wurde nach der Veröffentlichung der Loader-Fehler bei den Ausgaben aus dem Jahr 2009 entdeckt.
- **F34** (critical, segment 189): “Um +0,18 Mal häufiger” can be read as a relative increase, and “zur größeren der beiden anderen Größenklassen” selects a comparator by coin size. The estimate is an absolute difference in annual spends per output, and the gap is to the higher residual.  
  Proposed fix: Für Outputs unter 0,01 BTC betrug der Unterschied zwischen 2023–25 und gleich alten Outputs in 2013–16 +0,18 Ausgaben pro Output und Jahr (+0,10 bis +0,28); der Abstand zum höheren der beiden Residuen der anderen Größenklassen betrug +0,22 (+0,14 bis +0,33).
- **F35** (critical, segment 193): “Datierung … statt genau auf den Quartalsbeginn verschob … von 0,74 … auf 0,54” suggests that adopting the proxy lowered the estimate and that the alternative dates all outputs to quarter start. The correction instead determined which outputs were in stock at quarter start. The English construction is also ambiguous in isolation; the correction history establishes the direction.  
  Proposed fix: Der Wechsel von der Datierung der Outputs auf den Beginn ihres 1.000-Block-Bins zur exakten Bestimmung des Bestands zu Quartalsbeginn senkte den durch Alterung erklärten Anteil von 0,74 (gestützt) auf 0,54 (ungeklärt).
- **F36** (major, segment 228): “Die planmäßige Ausgabemenge übersteigt” can be read as exceeding planned spending. The stock exceeded scheduled issuance.  
  Proposed fix: und damit über der bis dahin laut Emissionsplan erzeugten Bitcoin-Menge liegt
- **F37** (critical, segment 228): “Drei Tage vor seinen Ausgaben endete” can mean the exposure ended three days before the quarter’s spending occurred. The comparison is between the end of the exposure period and the cutoff through which spending was counted.  
  Proposed fix: und dass der Beobachtungszeitraum für die Rate des letzten Quartals drei Tage vor dem Stichtag endete, bis zu dem die Ausgaben dieses Quartals erfasst wurden
- **F38** (major, segment 230): “Zulässiger Quartalsbeginn-Outputs” can mean outputs created at quarter start. The novelty claim concerns eligible outputs already in the stock at quarter start.  
  Proposed fix: Unter den Arbeiten, die wir gelesen haben, wendet keine eine referenzbasierte Altersstandardisierung auf den langfristigen Rückgang der Umschlagsrate von Outputs an, die zu Quartalsbeginn bereits vorhanden sind und die Auswahlkriterien erfüllen;
- **F39** (major, segment 232): “Korrekturdatensatz” promises a corrected dataset in place of the record documenting the correction. The data are already listed separately.  
  Proposed fix: die Dokumentation der Korrektur
- **F40** (major, segment 240): “Frühere Forschungsprüfungen” means research checks performed earlier. This audit entry is about checking prior research against the study at successive stages.  
  Proposed fix: Prüfung der bisherigen Forschung: Stufe A zu Beginn, Stufe B anhand des Ergebnisses, abschließende Prüfung des eigenen Forschungsbeitrags
- **F41** (major, segment 246): “Scan der Quartalsbeginne” suggests rescanning the quarter boundaries themselves. The rescan determines which outputs were in stock at those boundaries.  
  Proposed fix: Erneuter Scan zur exakten Bestimmung der Bestände zu Quartalsbeginn; derselbe eingefrorene Code wurde auf den korrigierten Daten erneut ausgeführt (eine Korrektur der Eingabedaten, keine Änderung von Protokoll, Hypothesen, Schwellen oder Testzeiträumen)
- **F42** (major, segment 254): “Ein loaderkorrigierter Begleitlauf … mit seiner Ausgabe” describes a run and its output, not the companion data and corresponding results available for download.  
  Proposed fix: die Begleitdaten aus dem korrigierten Loader (Ausgaben aus dem Jahr 2009 abgezogen; Version 2.1) mit den zugehörigen Laufresultaten
- **F43** (major, segment 285): “Begriffe und Daten für Leser werden aus dem Datensatz erzeugt” says both the terms and the data are generated from a dataset. The entry describes reader-facing terminology and dates generated from the revision record.  
  Proposed fix: <span class="muted">Grund: Website-Audit, Entscheidung des Gründers vom 13. Dezember 2026: verständliche Begriffe für Leser und Datumsangaben aus dem Änderungsprotokoll.</span>
- **F44** (major, segment 289): “Die planmäßige Ausgabemenge überstieg” can be read as exceeding planned spending. The inflated stock exceeded scheduled issuance.  
  Proposed fix: und damit über der bis dahin laut Emissionsplan erzeugten Bitcoin-Menge lag
- **F45** (critical, segment 290): “Feste Mischung 0,92 -&gt; 0,90” makes the numbers sound like changes to the fixed age mix. They refer to the spending velocity computed with that mix held fixed.  
  Proposed fix: Wert-Umschlagsrate bei fester Altersverteilung 0,92 -&gt; 0,90
- **F46** (major, segment 305): “Jede gelesene Quelle sagt nun auch” attributes statements about this study to the earlier sources themselves. The publication added a comparison for each source.  
  Proposed fix: Zu jeder gelesenen Quelle wird nun auch erläutert, wie sich das Ergebnis dieser Studie zu ihr verhält (Veröffentlichungsprüfung 29, im Forschungsindex aufgeführt).

## Could not verify

- Segment 139: The English can ask either whether fees affect when coins move or whether fee conditions change when coins move. The German chooses the first reading.
- Segment 305: The English describes alternatives as already run and recorded while also including ones never tested. The segments do not establish precisely what the table includes under untested alternatives.
- The rendered charts, linked materials and archive copies were not supplied; their contents could not be checked against the translated labels and descriptions.

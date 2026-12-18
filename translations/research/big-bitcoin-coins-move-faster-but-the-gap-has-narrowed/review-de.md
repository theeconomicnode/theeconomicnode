# Translation review: /de/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `ae538d3f9c0f421ec66eedfbd7be0703ec47f8b94afef9c53975d0e9799a906d`; 36172 tokens in, 10373 out; about $0.09.

## Verdict

Only after the fixes below. The translation drops a qualifier in the description and leaves several key references unclear, including which coins a reported age applies to, what spending the 54% is a share of, and how the fitted turnover ratios differ from a direct comparison of the two endpoint bands.

## Findings

- **F1** (critical, segment 2): „vom 54- auf das 6,5-Fache“ drops “about” from the starting ratio. The parenthetical „(2023–25)“ should clearly date the 6.5-fold endpoint.  
  Proposed fix: Große Coins hatten 2014–2025 eine viel höhere Umschlagshäufigkeit, doch der Abstand sank von etwa dem 54-Fachen auf das 6,5-Fache in den Jahren 2023–25.
- **F2** (major, segment 4): „bewegen sich schneller“ can be read as faster transfers or shorter processing times. The headline refers to more frequent movement, as segment 1 already makes clear.  
  Proposed fix: Große Bitcoin-Coins werden häufiger bewegt, aber der Abstand ist kleiner geworden
- **F3** (major, segment 5): „In der Chain“ introduces unexplained jargon in the opening instead of using the glossary term „Blockchain“. The same shorthand recurs in segments 14, 78, 191, 240, 244 and 310.  
  Proposed fix: Auf der Blockchain war es deutlich umgekehrt. Verwenden Sie auch in den genannten Segmenten „Blockchain“ statt „Chain“.
- **F4** (major, segment 17): „Die sich abzeichnende Regel“ suggests a rule that is emerging over time. “The apparent rule” describes what the data seem to show, not when the rule emerged.  
  Proposed fix: Die Regel auf den ersten Blick: Größere Coins werden häufiger bewegt
- **F5** (major, segment 18): „alle […] erzeugten und ausgegebenen Coins aufsummieren“ reads as adding both sets to get the balance. The English shorthand is ambiguous in isolation, but segments 183 and 248 specify that spending is subtracted.  
  Proposed fix: Wenn wir seit dem ersten Block die Beträge der erzeugten Coins addieren und die Beträge der ausgegebenen Coins abziehen, wissen wir, wie viel Bitcoin an jedem Tag in jedem Größenband lag.
- **F6** (major, segment 20): „ordneten sich die acht Bänder nach der Größe“ sounds as though the bands were merely sorted by size. The finding is that their turnover ranked in the same order as their sizes.  
  Proposed fix: Über den gesamten Zeitraum stieg die Umschlagshäufigkeit von einem Größenband zum nächstgrößeren: Bitcoin im größten Band wurde etwa 39-mal so häufig ausgegeben wie im kleinsten.
- **F7** (major, segment 21): „Ein starker Größenabstand“ reads as a difference in the sizes themselves, rather than a difference in turnover by coin size.  
  Proposed fix: Große Unterschiede in der Umschlagshäufigkeit nach Coin-Größe, Jahr für Jahr
- **F8** (major, segment 22): „Wenn jede Größe denselben Mix an Transaktionsarten erhält“ makes an analytical standardization sound like a change in the transactions the coins actually receive.  
  Proposed fix: Standardisiert man alle Größenbänder auf dieselbe Zusammensetzung nach Transaktionsarten, sinkt das Altersverhältnis von etwa 14 auf etwa 5.
- **F9** (major, segment 22): „Sendungen mit einem einzigen Coin“ can mean that one coin was sent or created. The check is restricted to simple transactions spending one input coin, as segments 196 and 296 clarify.  
  Proposed fix: In den Jahren 2023–25 waren kleine Coins bei der Ausgabe in den einfachsten Transaktionen, die nur einen Coin als Input verwendeten, nicht mehr die älteren.
- **F10** (major, segment 49): „ungefähr ungefähr denselben Faktor mehr an Umschlagshäufigkeit“ does not clearly explain how to read a step on the color scale: each step multiplies the rate by roughly the same factor.  
  Proposed fix: Mit jeder dunkleren Stufe steigt die Umschlagshäufigkeit um ungefähr denselben Faktor.
- **F11** (critical, segment 53): „der größte Zeitraum-Abstand […] des kleinsten“ leaves it unclear what the 6-to-11-fold comparison is between. It compares the highest and lowest turnover gaps across periods, not the lengths of the periods or the turnover levels themselves.  
  Proposed fix: Selbst wenn man berücksichtigt, wie stark einzelne Monate diese Werte verschieben können, ist das Verhältnis der Umschlagshäufigkeiten zwischen den größten und den kleinsten Coins im Zeitraum mit dem größten Abstand noch etwa 6- bis 11-mal so hoch wie im Zeitraum mit dem kleinsten Abstand.
- **F12** (major, segment 54): „Der Größenabstand wurde […] kleiner“ makes this standalone chart title sound like the coin sizes themselves converged. The plotted gap is in turnover.  
  Proposed fix: Der Abstand in der Umschlagshäufigkeit zwischen den Coin-Größen wurde nach 2022 kleiner
- **F13** (critical, segment 78): „Diese ausgegebenen Coins existierten im Schnitt 0,7 Tage“ can refer back to the 100 BTC or more band. The 0.7-day mean is for spent coins of 10,000 BTC or more, with each coin counted equally.  
  Proposed fix: Die ausgegebenen Coins von 10.000 BTC oder mehr waren bei der Ausgabe im Schnitt 0,7 Tage alt, wobei jeder Coin gleich gewichtet wurde. Daraus geht nicht hervor, wie viele innerhalb eines Tages ausgegeben wurden.
- **F14** (major, segment 93): „Aufzeichnungen, die auf Woche und Monat datiert sind“ does not clearly state the limitation: the time resolution of the records is too coarse to pin down the holdings of coins re-spent within hours.  
  Proposed fix: Bei Coins, die innerhalb von Stunden erneut ausgegeben werden, lässt sich ihr Bestand anhand von Aufzeichnungen mit nur wochen- beziehungsweise monatsgenauen Zeitangaben schwer bestimmen.
- **F15** (major, segment 98): „Das angepasste Verhältnis des größten zum kleinsten Band“ can be read as an adjustment to the observed ratio of the two endpoint bands. The numbers come from a fit across all eight bands.  
  Proposed fix: Die Linien nähern sich 2023-25 an: Aus der an alle acht Größenbänder angepassten Linie ergibt sich für die Umschlagshäufigkeit des größten gegenüber dem kleinsten Band das 54-Fache, das 38-Fache und schließlich das 6,5-Fache.
- **F16** (major, segment 107): „Angepasstes Verhältnis des größten zum kleinsten Band“ neither names the quantity being compared nor distinguishes the fitted estimate from a direct endpoint comparison.  
  Proposed fix: Verhältnis der Umschlagshäufigkeiten des größten und kleinsten Bands, aus der Anpassung über alle acht Größenbänder geschätzt: 54× in 2014–19, 38× in 2020–22, 6,5× in 2023–25.
- **F17** (major, segment 108): „Das angepasste Verhältnis des größten zum kleinsten Band“ can be read as an adjustment to the observed ratio of the two endpoint bands. The numbers come from a fit across all eight bands.  
  Proposed fix: Die Linien nähern sich 2023-25 an: Aus der an alle acht Größenbänder angepassten Linie ergibt sich für die Umschlagshäufigkeit des größten gegenüber dem kleinsten Band das 54-Fache, das 38-Fache und schließlich das 6,5-Fache.
- **F18** (major, segment 117): „Angepasstes Verhältnis des größten zum kleinsten Band“ neither names the quantity being compared nor distinguishes the fitted estimate from a direct endpoint comparison.  
  Proposed fix: Verhältnis der Umschlagshäufigkeiten des größten und kleinsten Bands, aus der Anpassung über alle acht Größenbänder geschätzt: 54×, 38×, 6,5×.
- **F19** (major, segment 118): „Jede Stufe auf der Skala vervielfacht“ is incomplete: it does not explain how the plotted value changes from one scale step to the next.  
  Proposed fix: Von einer Stufe zur nächsten steigt der Wert auf der Skala jeweils um einen festen Faktor.
- **F20** (major, segment 152): „große Inhaber“ does not say what makes the holders “big” and can suggest large institutions rather than holders with large Bitcoin balances.  
  Proposed fix: Dass große Coins bewegt werden, heißt nicht, dass Inhaber großer Bitcoin-Bestände Bitcoin ausgeben.
- **F21** (major, segment 155): The untranslated „unspent transaction output“ leaves the FAQ’s technical definition in English even though the glossary supplies the German terms for transaction and output.  
  Proposed fix: (Technisch gesprochen: ein „nicht ausgegebener Transaktions-Output“.)
- **F22** (major, segment 157): „ein erster Blick auf Jahreszahlen“ can mean a look at the calendar years themselves. The disclosure is that the authors had already seen annual results showing the peak before choosing the periods.  
  Proposed fix: Wir haben diese Zeiträume gewählt, nachdem eine erste Sichtung der Jahreswerte den Höhepunkt in den Jahren 2020–22 gezeigt hatte.
- **F23** (major, segment 158): „große Inhaber geben aus“ does not identify the people in question as holders of large balances and leaves what they are spending unstated.  
  Proposed fix: Heißt das, dass Inhaber großer Bitcoin-Bestände Bitcoin ausgeben?
- **F24** (major, segment 173): „jeder Befund […] erneut ausgeführt“ makes the finding itself sound executable. It is the analysis underlying the finding that is run again.  
  Proposed fix: <b>Sehen Sie, wie die Forschung abläuft.</b> <a href="/methods/">Unsere Methoden: wie wir jeden Befund testen, die zugrunde liegende Analyse erneut ausführen und den Befund prüfen.</a>
- **F25** (critical, segment 183): „nicht eine Stichprobe aus einer Grundgesamtheit“ says the intervals do not describe a sample. The statistical caveat is that they do not describe uncertainty from sampling a population.  
  Proposed fix: Die Intervalle beschreiben, wie empfindlich die Ergebnisse gegenüber einzelnen Monaten sind, nicht die Unsicherheit, die bei der Stichprobenziehung aus einer Grundgesamtheit entsteht.
- **F26** (major, segment 183): „das angepasste Verhältnis des größten zum kleinsten Band (exp von 7 × Steigung von ln Umschlagshäufigkeit über b1–b8)“ obscures what was fitted and does not clearly delimit the argument of exp.  
  Proposed fix: H2: Das aus der Anpassung über b1–b8 geschätzte Verhältnis der Umschlagshäufigkeiten des größten und kleinsten Bands, exp(7 × Steigung von ln(Umschlagshäufigkeit) über b1–b8), betrug 53,9, 38,5 und 6,5
- **F27** (major, segment 200): „Das angepasste Verhältnis der Umschlagshäufigkeit“ can mean a corrected observed endpoint ratio. F7 reports the endpoint ratio estimated from the fit across the bands.  
  Proposed fix: Das aus der Anpassung über alle acht Größenbänder geschätzte Verhältnis der Umschlagshäufigkeiten des größten und kleinsten Bands betrug 53,9 (2014–19), 38,5 (2020–22) und 6,5 (2023–25); Maximum ÷ Minimum: 8,3 (5,9–11,3).
- **F28** (critical, segment 201): „54 % des ausgegebenen Werts von 100+ BTC“ can make 100+ BTC sound like the amount spent. It is the minimum size of the coins in the denominator, which is the total value spent from that band.  
  Proposed fix: Coins, die bei ihrer Erzeugung mindestens 10.000 BTC umfassten, machten in den Jahren 2020–22 54 % des gesamten aus Coins von 100 BTC oder mehr ausgegebenen Bitcoin-Betrags aus
- **F29** (major, segment 231): „angepasstes Verhältnis des größten zum kleinsten Band (exp von 7 × Steigung von ln Umschlagshäufigkeit über b1–b8)“ does not clearly identify the fitted turnover ratio or show that the entire product is exponentiated.  
  Proposed fix: H2 Abhängigkeit vom Zeitraum: Das aus der Anpassung über b1–b8 geschätzte Verhältnis der Umschlagshäufigkeiten des größten und kleinsten Bands, exp(7 × Steigung von ln(Umschlagshäufigkeit) über b1–b8), unterscheidet sich zwischen den Zeiträumen mindestens um den Faktor 2 (gemessen an der unteren 95-%-Grenze von Maximum ÷ Minimum).
- **F30** (major, segment 246): „72 % des Rückgangs aus den Ausgaben“ does not clearly name the decline being apportioned. The 72% is the share of the turnover decline attributable to lower spending, not a percentage decline in spending.  
  Proposed fix: 1–10 BTC: Ausgaben −71 %, Bestand +60 % (72 % des Rückgangs der Umschlagshäufigkeit entfallen auf die niedrigeren Ausgaben)
- **F31** (major, segment 248): „aus einer beliebigen Transaktion einschließlich Coinbase“ can be read as a reference to the exchange Coinbase. The inclusion is of coinbase transactions, a transaction type.  
  Proposed fix: <b>Coin:</b> ein ausgebbarer Transaktions-Output von 1.000 sats oder mehr aus einer beliebigen Transaktion, auch aus einer Coinbase-Transaktion.
- **F32** (major, segment 282): „Konstruktionsprüfung“ in the standalone heading does not identify what is being checked and sounds like an engineering inspection. The check concerns how transactions are constructed. The same label appears in segments 243 and 308.  
  Proposed fix: Prüfung zum Transaktionsaufbau (P009b). Verwenden Sie auch in den Segmenten 243 und 308 „Prüfung zum Transaktionsaufbau“ statt „Konstruktionsprüfung“.
- **F33** (critical, segment 299): „um das Fünf- bis Zehnfache überzeichnen“ can express an excess of five to ten times the true value on top of the true value. The English gives the ratio of the overstated value to the true value.  
  Proposed fix: schätzt, dass allein Wechselgeld-Outputs den ausgewiesenen Übertragungswert auf das Fünf- bis Zehnfache des tatsächlichen Werts erhöhen können
- **F34** (major, segment 299): „offene Full-Node-Reihen“ sounds like series of nodes rather than publicly available data series derived from full-node data.  
  Proposed fix: veröffentlichte öffentlich zugängliche Datenreihen auf Basis von Full-Node-Daten zur Ruhezeit und zum Coin-Alter, ohne Einteilung in Größenbänder
- **F35** (major, segment 310): „Umschlag der gesamten Chain, Abstimmung“ obscures two audit-trail activities: estimating turnover from full-chain data and reconciling figures. „Abstimmung“ can suggest coordination or a vote rather than a data check.  
  Proposed fix: Explorationssitzungen mit dem Gründer (Umschlagshäufigkeit auf Basis der gesamten Blockchain, Datenabgleich, Bestand im Vergleich zu Ausgaben, die Episode 2020–22)

## Could not verify

- The rendered charts and tables, and the contents of linked pages, files and archive copies, were not supplied. Their labels and descriptions were checked as text only.

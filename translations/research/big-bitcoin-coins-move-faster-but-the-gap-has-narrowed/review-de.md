# Translation review: /de/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `66ea17baac58a5cc39195a2490cd100d46c498fbd3bda0e3e06a938980d85ebe`; 38934 tokens in, 11212 out; about $0.09.

## Verdict

Only after the fixes below. The translation should not be published as a labelled translation until it distinguishes amounts spent from turnover, clarifies which outputs enter the stock calculation, and restores the meaning of the monthly totals and the logarithmic breakdown.

## Findings

- **F1** (major, segment 2): The standalone description never names Bitcoin. “Große Coins schlugen … viel schneller um” also fails to make clear that the comparison is with smaller coins, and the parenthetical “(2023–25)” leaves the timing of the 6.5-to-1 ratio unclear.  
  Proposed fix: Lässt sich anhand der Größe eines Bitcoin-Coins vorhersagen, wie oft er bewegt wird? Von 2014 bis 2025 wurden große Bitcoin-Coins gemessen am jeweiligen Bestand viel häufiger bewegt als kleine. Das Verhältnis sank jedoch von etwa 54 zu 1 auf 6,5 zu 1 in den Jahren 2023–25.
- **F2** (major, segment 76): “Der Größenabstand” reads as the difference in coin sizes. The conclusion is about the difference in turnover between size bands.  
  Proposed fix: Wie viel häufiger sie ausgegeben wurden, änderte sich jedoch stark. Der Unterschied in der Umschlagshäufigkeit zwischen den Größenbändern ist also kein festes Merkmal des Systems.
- **F3** (major, segment 80): “Anteil der Ausgaben … mit ihrem mittleren Alter” does not clearly identify the share as a share of the Bitcoin amount spent or specify that the average age is for coins of 10,000 BTC or more.  
  Proposed fix: Anteil am ausgegebenen Bitcoin-Betrag aus Coins von 100 BTC oder mehr, der auf Coins von mindestens 10.000 BTC entfiel, und Durchschnittsalter dieser mindestens 10.000 BTC großen Coins bei der Ausgabe
- **F4** (major, segment 81): In the standalone alt text, “Anteil aller Ausgaben” can be read as a share of spending events, and “Ihr mittleres Alter” does not clearly identify which of the two size groups is averaged.  
  Proposed fix: Die Säulen zeigen, welcher Anteil des aus Bitcoin-Coins ab 100 BTC ausgegebenen Betrags auf Coins ab 10.000 BTC entfiel: 5 % in 2014–19, 54 % in 2020–22 und 14 % in 2023–25. Die Coins ab 10.000 BTC waren bei der Ausgabe in diesen Zeiträumen im Mittel 31 Tage, 0,7 Tage beziehungsweise 19 Tage alt.
- **F5** (major, segment 86): As in segment 81, “Anteil aller Ausgaben” obscures that the percentages refer to the amount spent, and “Ihr mittleres Alter” leaves the age group unclear.  
  Proposed fix: Die Säulen zeigen, welcher Anteil des aus Bitcoin-Coins ab 100 BTC ausgegebenen Betrags auf Coins ab 10.000 BTC entfiel: 5 % in 2014–19, 54 % in 2020–22 und 14 % in 2023–25. Die Coins ab 10.000 BTC waren bei der Ausgabe in diesen Zeiträumen im Mittel 31 Tage, 0,7 Tage beziehungsweise 19 Tage alt.
- **F6** (critical, segment 93): “Mindestens die Hälfte der Ausgaberate … ausmachen” presents the turnover rate as having an additive share attributable to those coins. The English distinguishes their share of the amount spent from the reduction in turnover when both their spending and their holdings are removed.  
  Proposed fix: Diese Coins machten also mehr als die Hälfte des ausgegebenen Bitcoin-Betrags aus. Die Daten können aber nicht belegen, dass die Umschlagshäufigkeit in diesem Zeitraum ohne diese Coins um mindestens die Hälfte niedriger gewesen wäre.
- **F7** (major, segment 118): “Jede Stufe auf der Skala vervielfacht” is incomplete in German and does not tell the reader how to interpret the scale.  
  Proposed fix: Gleich große Schritte auf der Skala entsprechen jeweils demselben Multiplikationsfaktor.
- **F8** (major, segment 122): “Die gemessene Rate [kehrte] nicht zur aktiven Phase zurück” confuses a rate with a period. The check showed that the rate did not return to its earlier high level; it did not test the full pattern anew.  
  Proposed fix: Die Prüfung war leicht zu bestehen: Der Wert für 2023–25 lag bereits weit unter der Schwelle. Die Prüfung zeigt also, dass die Umschlagshäufigkeit nicht wieder das Niveau der besonders aktiven Jahre erreichte; das Muster wurde damit nicht erneut geprüft.
- **F9** (major, segment 125): “Lollipop-Diagramm” leaves an unexplained English chart label in standalone German alt text. Describe the visual form directly.  
  Proposed fix: Diagramm mit Linien und Punkten an ihren Enden: Die jährliche Umschlagshäufigkeit von Bitcoin-Coins ab 100 BTC lag bei 43,7 in 2014–19, 74,4 in 2020–22, 16,8 in 2023–25 und 18,0 in 2026 bis zum 8. Dezember. Die Daten für 2026 wurden bis zum Test zurückgehalten.
- **F10** (major, segment 128): As in segment 125, “Lollipop-Diagramm” leaves an unexplained English chart label in standalone German alt text.  
  Proposed fix: Diagramm mit Linien und Punkten an ihren Enden: Die jährliche Umschlagshäufigkeit von Bitcoin-Coins ab 100 BTC lag bei 43,7 in 2014–19, 74,4 in 2020–22, 16,8 in 2023–25 und 18,0 in 2026 bis zum 8. Dezember. Die Daten für 2026 wurden bis zum Test zurückgehalten.
- **F11** (major, segment 131): In “ob es auf die Hälfte … fiel,” the nearest grammatical referent of “es” is “ein Jahr.” The threshold applies to turnover, not the year or the plotted point.  
  Proposed fix: Vorab war festgelegt worden zu prüfen, ob die Umschlagshäufigkeit 2026 höchstens halb so hoch war wie 2020–22.
- **F12** (major, segment 137): “Zahlungen auf zweiten Schichten” is a literal calque that obscures which payments are excluded from the data.  
  Proposed fix: Zahlungen über zusätzliche Netzwerkschichten von Bitcoin, etwa das Lightning Network, erscheinen in den Daten überhaupt nicht.
- **F13** (major, segment 146): “Den Größenabstand” suggests a numerical difference between coin sizes. The figure reported for 2014–2025 compared turnover across sizes.  
  Proposed fix: Zunächst haben wir den Unterschied in der Umschlagshäufigkeit zwischen den Größenbändern für 2014 bis 2025 als eine einzige Zahl angegeben.
- **F14** (major, segment 147): “Der Größenabstand … deutlich kleiner wurde” can be read as a finding that coin sizes converged rather than that their turnover rates converged. “In der … Literatur” also narrows “among the work we reviewed” to literature.  
  Proposed fix: <b>Was diese Studie ergänzt:</b> Unter den Arbeiten, die wir gesichtet haben, fanden wir keine Messung dazu, wie oft Bitcoin-Coins je nach Größe ausgegeben wurden, gemessen am jeweiligen Bestand, über die Geschichte von Bitcoin hinweg. Diese Studie liefert eine solche Messung für 2014–2025. Sie zeigt, dass der Unterschied in der Umschlagshäufigkeit zwischen den Größenbändern 2023–25 deutlich kleiner wurde. Sie gibt auch eine Obergrenze dafür an, wie viel vom Höhepunkt 2020–22 auf den allergrößten Coins beruht.
- **F15** (major, segment 152): “Dass große Inhaber ausgeben” does not clearly mean that holders with large Bitcoin balances are spending Bitcoin. That is the distinction from movements of large coins.  
  Proposed fix: Dass große Coins bewegt werden, ist nicht dasselbe wie die Ausgabe von Bitcoin durch Inhaber großer Bitcoin-Bestände. Ein Muster aus einem Zeitraum gilt im nächsten möglicherweise nicht.
- **F16** (major, segment 153): “Die Größe eines Geldstücks” and “je größer [eine Note] ist” suggest physical dimensions rather than the value of a piece of money or the denomination of a banknote.  
  Proposed fix: Wenn Sie Bitcoin nicht nutzen, stellt sich die allgemeinere Frage, ob der Wert eines einzelnen Stücks Geld etwas darüber verrät, ob es gespart oder ausgegeben wird. Bei Euro-Banknoten stellte die <a href="https://www.ecb.europa.eu/pub/economic-bulletin/articles/2021/html/ecb.ebart202102_03~58cc4e1b97.en.html">Europäische Zentralbank</a> fest, dass eine Banknote umso eher als Wertaufbewahrungsmittel gehalten wird, je höher ihr Nennwert ist.
- **F17** (major, segment 153): “Ein bewegter Coin kann einfach der Inhaber sein” equates a coin with its holder. The English says the movement may be a transfer between the holder’s own wallets.  
  Proposed fix: Wird ein Coin bewegt, kann das einfach bedeuten, dass sein Inhaber ihn zwischen den eigenen Wallets verschiebt.
- **F18** (major, segment 159): “Große Inhaber geben aus” does not identify what makes the holders large or what they are spending.  
  Proposed fix: Heißt das, dass Inhaber großer Bitcoin-Bestände Bitcoin ausgeben?
- **F19** (critical, segment 185): “Aus jedem erzeugten und ausgegebenen Output” reads as restricting the reconstruction to outputs that were both created and spent. The reconstruction counts creations and spendings separately, so unspent outputs remain in the stock.  
  Proposed fix: Gebiet: Monetäre Struktur · Studie · Bestand rekonstruiert aus allen Erzeugungen und Ausgaben von Outputs von Block 0 bis 979.414 (9. Dezember 2026); Tests an Größenbändern ab 1.000 sats für 2014–2025, wobei die Daten für 2026 bis zum 8. Dezember zurückgehalten wurden · Daten von unserem eigenen Full Node
- **F20** (major, segment 197): “Übertragungen von Diensten” can mean transfers of the services themselves. The possible mechanism is transfers made by service operators.  
  Proposed fix: Übertragungen durch Dienstanbieter, Wechselgeld, Coin-Auswahl und Gebühren sind mögliche Mechanismen.
- **F21** (major, segment 231): “Nicht die getestete Statistik” sounds like an entire set of statistics was or was not tested. The distinction is between the directly observed ratios and the fitted ratio used as the test statistic.  
  Proposed fix: Direkt beobachtete Verhältnisse zwischen dem größten und dem kleinsten Größenband (nicht die für den Test verwendete Kennzahl): 65,8, 114,5, 8,6
- **F22** (critical, segment 239): “Die Ausgaben … sind monatsgenau” describes monthly dating precision. The English says the spending totals are exact when aggregated by month, in contrast to the stock, which is only bounded.  
  Proposed fix: <b>Bestand der größten Coins:</b> Für Coins, die bei ihrer Erzeugung mindestens 10.000 BTC umfassten, sind die monatlich ausgegebenen Beträge exakt bekannt; ihr Bestand lässt sich nur eingrenzen, weil die Aufzeichnungen der gesamten Blockchain die Erzeugung einem Intervall von 1.000 Blöcken und die Ausgabe einem Monat zuordnen.
- **F23** (major, segment 242): “Konstruktionsprüfung” does not identify what was checked and reads as a design or engineering inspection. The block range belongs to the check of transaction construction.  
  Proposed fix: Prüfung zum Transaktionsaufbau: Blöcke 276.000–931.000 (2014–2025)
- **F24** (critical, segment 245): “72 % des Rückgangs der Umschlagshäufigkeit” explicitly makes the unlogged turnover decline the denominator. The breakdown is of the change in log turnover; the parenthetical shares refer to that change.  
  Proposed fix: 1–10 BTC: −71 %, +60 % (72 % des Rückgangs von ln(Umschlagshäufigkeit) entfallen auf die geringeren Ausgaben); 10–100 BTC: −66 %, +5 % (95 %); 100+ BTC: −81 %, +23 % (89 %).
- **F25** (major, segment 281): The heading “Konstruktionsprüfung” suggests a design inspection rather than a check of how transactions are built.  
  Proposed fix: Prüfung zum Transaktionsaufbau (P009b)
- **F26** (major, segment 297): “Der Größenabstand” points to a difference in size, not in turnover. “In der … Literatur” also narrows the scope of the stated search from the work reviewed to literature.  
  Proposed fix: Unter den Arbeiten, die wir gesichtet haben, fanden wir keine Messung der Umschlagshäufigkeit von Bitcoin-Coins nach Größe, bezogen auf den jeweiligen Bestand, über die Geschichte von Bitcoin hinweg. Diese Studie liefert eine solche Messung für 2014–2025. Sie zeigt, dass der Unterschied in der Umschlagshäufigkeit zwischen den Größenbändern 2023–25 deutlich kleiner wurde. Sie gibt auch eine Obergrenze dafür an, wie viel vom Höhepunkt 2020–22 auf den allergrößten Coins beruht.
- **F27** (major, segment 298): “Den Umschlag von Bitcoin” can mean the total amount turned over. The English identifies the prior measure as turnover, a frequency relative to holdings, rendered elsewhere as “Umschlagshäufigkeit.”  
  Proposed fix: <a href="https://arxiv.org/abs/1712.10287">Smith</a> maß die durchschnittliche Ruhezeit und die Umschlagshäufigkeit von Bitcoin ohne Aufteilung nach Größe
- **F28** (major, segment 303): “Scan-2-Stapel” reads as a physical stack and does not identify the data batch frozen with the protocol.  
  Proposed fix: Protokoll P09 zusammen mit dem Datenpaket des zweiten Scans eingefroren und auf der Bitcoin-Blockchain mit einem Zeitstempel versehen, bevor die Daten geöffnet wurden
- **F29** (major, segment 307): “Konstruktionsprüfung P009b” makes the audit entry sound like a design inspection rather than the check of transaction construction.  
  Proposed fix: Prüfung zum Transaktionsaufbau (P009b)
- **F30** (major, segment 322): The link label “Ausgaben” reads as spending on this page. Here “outputs” means the generated results that contain the tables and charts.  
  Proposed fix: in den <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#outputs">Ergebnisdateien</a>

## Could not verify

- The rendered charts and their page-only or shared designations were not supplied, so I could not check the visual placement of labels or where each chart text is reused.

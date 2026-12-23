# Translation review: /de/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a826eec7a566177a8ea0277a7b729f06ddc959140286fbfd55fe7bc2e1e4fc7c`; 51764 tokens in, 12672 out; about $0.23.

## Verdict

Only after the fixes below. The German title and several summaries blur the distinction between a decline in the largest coins’ spending rate and a narrowing of the gap between large and small coins. Other passages need to restore a qualification, clarify what a number measures, or keep an untested explanation from reading as an observed fact.

## Findings

- **F1** (critical, segment 1): “zuletzt weniger” can mean that large coins were recently spent less often, or even less often than small coins. The English says that the gap narrowed.  
  Proposed fix: 2014–25 wurden große Bitcoin-Coins öfter ausgegeben als kleine; zuletzt war der Abstand geringer
- **F2** (critical, segment 2): “vom 54- auf das 6,5-Fache (2023–25)” drops “about” before 54 and leaves the date looking as if it could qualify both figures. “Sagt die Größe” also obscures that the question is about prediction, and “Große” leaves the comparison implicit.  
  Proposed fix: Lässt sich aus der Größe eines Bitcoin-Coins vorhersagen, wie oft er bewegt wird? Von 2014 bis 2025 wurden große Bitcoin-Coins weit häufiger bewegt als kleine. Die Häufigkeit ging von etwa dem 54-Fachen auf das 6,5-Fache in 2023–25 zurück, jeweils im Vergleich zu kleinen Bitcoin-Coins.
- **F3** (critical, segment 4): “zuletzt aber weniger” can describe a fall in the rate for large coins alone rather than a smaller gap. The heading also says “Coins” without identifying them as Bitcoin coins.  
  Proposed fix: 2014–25 wurden große Bitcoin-Coins öfter ausgegeben als kleine; zuletzt war der Abstand geringer
- **F4** (major, segment 22): “Menschen mit großen Bitcoin-Beständen” restricts large holders to people. The English distinction also applies to organizations with large holdings.  
  Proposed fix: Dass große Coins bewegt werden, bedeutet nicht, dass Halter großer Bitcoin-Bestände Bitcoin ausgeben.
- **F5** (critical, segment 25): “Wie viel öfter” does not specify that the chart reports a multiple, rather than an absolute difference in frequency.  
  Proposed fix: Wie oft die größten Bitcoin-Coins im Vergleich zu den kleinsten ausgegeben wurden (als Vielfaches, geschätzt anhand von acht Größenklassen)
- **F6** (major, segment 26): “Coins auf Bitcoin nach Größe” is an unnatural opening for standalone alt text, and “wie der Abstand gezählt wird” obscures that the two methods calculate a ratio rather than count a gap.  
  Proposed fix: Zwei Balken vergleichen, wie oft die größten Bitcoin-Coins gegenüber den kleinsten ausgegeben, also bewegt, wurden. Das Verhältnis wurde anhand von acht Größenklassen geschätzt: etwa 54-mal so oft in 2014–19 und 6,5-mal so oft in 2023–25. Für 2020–22 hängt das Ergebnis davon ab, wie das Verhältnis berechnet wird.
- **F7** (major, segment 29): “Coins auf Bitcoin nach Größe” is an unnatural opening for standalone alt text, and “wie der Abstand gezählt wird” obscures that the two methods calculate a ratio rather than count a gap.  
  Proposed fix: Zwei Balken vergleichen, wie oft die größten Bitcoin-Coins gegenüber den kleinsten ausgegeben, also bewegt, wurden. Das Verhältnis wurde anhand von acht Größenklassen geschätzt: etwa 54-mal so oft in 2014–19 und 6,5-mal so oft in 2023–25. Für 2020–22 hängt das Ergebnis davon ab, wie das Verhältnis berechnet wird.
- **F8** (critical, segment 35): “bezogen auf den Bestand” leaves open whether the denominator is the number of coins or the amount of bitcoin in them. The English specifies the amount held.  
  Proposed fix: Geschätztes Verhältnis der Häufigkeit, mit der die größten und die kleinsten Coins ausgegeben wurden, bezogen auf die jeweilige Bitcoin-Menge im Bestand
- **F9** (critical, segment 43): “Bis 8. Dezember 2026” does not explicitly limit the observation to 2026, and “in den Vorjahren” can imply that the rate matched earlier years generally. “Lately” refers only to recent years.  
  Proposed fix: 2026 bis zum 8. Dezember: Große Bitcoin-Coins wurden so oft ausgegeben wie in den letzten Jahren
- **F10** (critical, segment 45): “Die Daten für 2026 haben wir … zurückgehalten” can read as a disclosure decision. The methodological point is that the authors did not use the 2026 data until the end of the work.  
  Proposed fix: Die Daten für 2026 haben wir erst am Ende unserer Arbeit ausgewertet.
- **F11** (critical, segment 48): “Die Daten für 2026 haben wir … zurückgehalten” can read as a disclosure decision. The methodological point is that the authors did not use the 2026 data until the end of the work.  
  Proposed fix: Die Daten für 2026 haben wir erst am Ende unserer Arbeit ausgewertet.
- **F12** (critical, segment 57): “dass das Muster angehalten hat” is ambiguous in German: “angehalten” can suggest stopping rather than continuing. The limitation concerns whether the pattern persisted.  
  Proposed fix: Ein einzelnes unvollständiges Jahr kann nicht zeigen, dass das Muster fortbestanden hat.
- **F13** (major, segment 76): The question heading uses “Coin” without saying Bitcoin, as the glossary requires for headings.  
  Proposed fix: Was ist hier mit einem Bitcoin-Coin gemeint?
- **F14** (critical, segment 81): “Wir messen, dass Coins verbraucht werden” says the study measures the fact that coins are used up. The English says it measures the use of coins, not who spends them or why.  
  Proposed fix: Wir erfassen, wenn Coins durch Transaktionen verbraucht werden, nicht, wer sie ausgibt oder warum.
- **F15** (major, segment 82): The question heading uses “Coins” without naming Bitcoin. “Im Höhepunkt” also makes the time reference unclear in German.  
  Proposed fix: Waren Bitcoin-Coins von 10.000 BTC oder mehr für den Höchststand in 2020–22 unbedeutend?
- **F16** (major, segment 83): “die Häufigkeit, mit der diese Gruppe ausgegeben wurde” reads as if the group itself were spent repeatedly. The 47% bound applies to the turnover rate for coins of 100 BTC or more.  
  Proposed fix: Ohne diese Coins wäre die Umschlagshäufigkeit der Coins von 100 BTC oder mehr um höchstens 47 % niedriger und bliebe damit unter dem von uns festgelegten Rückgang um die Hälfte.
- **F17** (critical, segment 103): “Coins, die bei 10.000 BTC oder mehr erzeugt wurden” does not clearly say that 10,000 BTC is the amount in each coin at creation. The following “54 % des … Ausgegebenen” should identify the denominator as the bitcoin amount spent from b8.  
  Proposed fix: H3 Das Herausnehmen von Coins, die bei ihrer Erzeugung 10.000 BTC oder mehr umfassten (54 % der in 2020–22 aus b8 ausgegebenen Bitcoin-Menge, mittleres Alter 0,7 Tage), senkt die Umschlagshäufigkeit von b8
- **F18** (major, segment 105): “Das Protokoll … sah vor, nach seinem Bitcoin-Zeitstempel zu laufen” makes the protocol sound like what was run and leaves the planned sequence unclear in an important disclosure.  
  Proposed fix: Laut Protokoll sollte der Test P009c erst ausgeführt werden, nachdem das Protokoll auf Bitcoin einen Zeitstempel erhalten hatte. Tatsächlich wurde der Test zuerst ausgeführt und der Zeitstempel erst danach gesetzt. Der Zeitstempel datiert daher nicht das Einfrieren des Protokolls; dessen Zeitpunkt geht aus dem internen Commit hervor.
- **F19** (major, segment 142): The heading uses “Coins” without identifying them as Bitcoin coins, as the glossary requires.  
  Proposed fix: Wie wir gemessen haben: Bitcoin-Coins, ihre Größen und wie oft sie je nach Größe ausgegeben werden
- **F20** (major, segment 146): “Umschlag nach Zeitraum” can mean the total volume moved. This section reports the turnover rate, called “Umschlagshäufigkeit” elsewhere.  
  Proposed fix: Umschlagshäufigkeit nach Zeitraum
- **F21** (critical, segment 230): “die Ausgabe auf einen Monat” can mean issuance rather than spending, particularly beside “Erzeugung.” “Aufzeichnungen der gesamten Blockchain” also suggests that the blockchain itself supplies only these coarse dates, rather than the records made from the full-chain scan.  
  Proposed fix: Ihr Bestand lässt sich nur eingrenzen, weil die Aufzeichnungen aus dem Durchlauf über die gesamte Blockchain die Erzeugung nur einem Intervall von 1.000 Blöcken und das Ausgeben nur einem Monat zuordnen.
- **F22** (critical, segment 231): “am Tag ihrer Erzeugung” limits the caveat to the same calendar day. “Within a day” is an elapsed-time condition and can include coins spent after midnight.  
  Proposed fix: Für Coins, die binnen eines Tages nach ihrer Erzeugung ausgegeben wurden, übersteigt die obere Bestandsgrenze den gesamten Bestand der Coins von 100 BTC oder mehr
- **F23** (critical, segment 273): “der Größenabstand” can mean that the amounts contained in the coins became more alike. The main finding is about the changing gap in turnover rates across coin sizes.  
  Proposed fix: Aber wie viel häufiger sie ausgegeben wurden, änderte sich stark. Der Unterschied in der Umschlagshäufigkeit zwischen den Coin-Größen ist also keine feste Eigenschaft des Systems.
- **F24** (critical, segment 300): “Einige große Betreiber ändern” makes a plain assertion that operators are changing their practices. The English names a possible, untested explanation.  
  Proposed fix: Änderungen bei der Wallet-Verwaltung durch einige wenige große Betreiber
- **F25** (major, segment 308): “das Ausgeben … in jedem Band” leaves the flow measure unspecified and can suggest that every band would be affected. The English names two quantities that could change in any given band.  
  Proposed fix: Sowohl die ausgegebene Bitcoin-Menge als auch der Bitcoin-Bestand, in einem beliebigen Größenband
- **F26** (critical, segment 316): “der Größenabstand … verengte” can be read as a narrowing of the coin sizes themselves. What narrowed was the gap in turnover rates.  
  Proposed fix: Sie zeigt, dass der Unterschied in der Umschlagshäufigkeit zwischen großen und kleinen Coins in 2023–25 deutlich kleiner wurde.
- **F27** (critical, segment 319): “Sendungen mit einem Coin” can mean that one coin was sent to a recipient. The restriction is to simple transactions that use one coin as an input, not transactions that produce one output or make one payment.  
  Proposed fix: In 2023–25 waren kleine Coins bei den einfachsten Transaktionen mit nur einem Coin als Input beim Ausgeben nicht mehr die älteren (eine einzelne Schätzung, 0,78).
- **F28** (major, segment 322): The standalone alt text opens with the unexplained loanword “Heatmap” and does not explicitly identify the columns as sizes of Bitcoin coins.  
  Proposed fix: Farbig abgestufte Tabelle mit einer Zeile pro Jahr von 2014 bis 2025 sowie einer Zeile für das bisherige Jahr 2026. Jede Spalte steht für eine Größe von Bitcoin-Coins. Je dunkler das Feld, desto häufiger wurden die Coins bezogen auf die Bitcoin-Menge im Bestand ausgegeben. Die Felder für die größten Coins (100 oder mehr Bitcoin) waren in den meisten Jahren am dunkelsten; der Höchstwert lag 2022 bei 106,8-mal pro Jahr.
- **F29** (major, segment 332): The standalone alt text opens with the unexplained loanword “Heatmap” and does not explicitly identify the columns as sizes of Bitcoin coins.  
  Proposed fix: Farbig abgestufte Tabelle mit einer Zeile pro Jahr von 2014 bis 2025 sowie einer Zeile für das bisherige Jahr 2026. Jede Spalte steht für eine Größe von Bitcoin-Coins. Je dunkler das Feld, desto häufiger wurden die Coins bezogen auf die Bitcoin-Menge im Bestand ausgegeben. Die Felder für die größten Coins (100 oder mehr Bitcoin) waren in den meisten Jahren am dunkelsten; der Höchstwert lag 2022 bei 106,8-mal pro Jahr.
- **F30** (major, segment 358): “trugen wesentlich dazu bei” can be read as a causal claim about why the period was unusually active. The English describes a large part of the activity observed. “54 % des gesamten Bitcoin” also fails to state the denominator naturally as a bitcoin amount.  
  Proposed fix: Einen großen Teil der Aktivität machten sehr große Coins aus, die bald nach ihrer Erzeugung ausgegeben wurden. In diesen drei Jahren entfielen 54 % der aus Coins von 100 BTC oder mehr ausgegebenen Bitcoin-Menge auf Coins von 10.000 BTC oder mehr, gegenüber 5 % in 2014–19.
- **F31** (major, segment 361): “Drei Balken” describes bars, whereas the English describes three columns. The alt text should not tell readers to expect a different chart structure.  
  Proposed fix: Drei Spalten vergleichen die Zeiträume. In 2020–22 entfiel mehr als die Hälfte der aus großen Bitcoin-Coins ausgegebenen Bitcoin-Menge auf die allergrößten Coins, in den beiden anderen Zeiträumen deutlich weniger. Erfasst werden Coins, keine Menschen.
- **F32** (major, segment 366): “Drei Balken” describes bars, whereas the English describes three columns. The alt text should not tell readers to expect a different chart structure.  
  Proposed fix: Drei Spalten vergleichen die Zeiträume. In 2020–22 entfiel mehr als die Hälfte der aus großen Bitcoin-Coins ausgegebenen Bitcoin-Menge auf die allergrößten Coins, in den beiden anderen Zeiträumen deutlich weniger. Erfasst werden Coins, keine Menschen.
- **F33** (major, segment 394): “Angepasster Abstand” can sound like a corrected gap and does not explain that the chart gives a ratio of spending frequencies estimated from all eight sizes.  
  Proposed fix: Wie oft die größten Coins gegenüber den kleinsten ausgegeben wurden, geschätzt anhand aller acht Größenklassen: 54-, 38- und dann 6,5-mal so oft.
- **F34** (major, segment 404): “Angepasster Abstand” can sound like a corrected gap rather than an estimate of how many times as often the largest coins were spent.  
  Proposed fix: Geschätzt wurden die größten Coins 54-, 38- und dann 6,5-mal so oft ausgegeben wie die kleinsten.
- **F35** (critical, segment 422): “Der Größenabstand verkleinerte sich” says or suggests that the coin sizes converged. The chart shows their spending frequencies converging.  
  Proposed fix: <b>Nach 2022 wurde der Abstand in der Umschlagshäufigkeit zwischen großen und kleinen Bitcoin-Coins kleiner.</b>
- **F36** (major, segment 426): “eine Frage, die für jedes Geld gilt” is immediately narrowed by “ob Bitcoin darin gespart oder ausgegeben wird.” In the English, the opening question is about money generally; Bitcoin is one case.  
  Proposed fix: Dahinter steht eine Frage, die sich bei jeder Währung stellt: Lässt sich an der Größe eines Geldstücks erkennen, ob es zum Sparen zurückgelegt oder ausgegeben wird?
- **F37** (critical, segment 428): “Größenabstand” suggests a gap in coin sizes rather than spending rates. “Ist seither viel kleiner” also makes a present-tense claim about the full gap beyond the 2014–2025 comparison.  
  Proposed fix: Zunächst hatten wir den Unterschied in der Umschlagshäufigkeit zwischen großen und kleinen Coins mit einer einzigen Zahl für 2014 bis 2025 angegeben. Die Auswertung nach Zeiträumen zeigte, dass sich dieser Unterschied veränderte: Vor 2023 war er sehr groß, in 2023–25 deutlich kleiner.
- **F38** (critical, segment 429): “wie oft jede Coin-Größe ausgegeben wird, bezogen auf den Betrag, den sie enthält” makes a size category sound like an individual coin with its own amount. “Größenabstand” then obscures that the result concerns the difference in turnover rates.  
  Proposed fix: <b>Was diese Studie ergänzt:</b> Unter den Arbeiten, die wir geprüft haben, fanden wir für 2014 bis 2025 keine Messung dazu, wie oft Coins der jeweiligen Größe ausgegeben wurden, bezogen auf die Bitcoin-Menge im Bestand der jeweiligen Größenklasse. Diese Studie liefert eine solche Messung für diese Jahre. Sie zeigt, dass der Unterschied in der Umschlagshäufigkeit zwischen großen und kleinen Coins in 2023–25 deutlich kleiner wurde. Sie grenzt auch ein, wie viel vom Höhepunkt 2020–22 auf den allergrößten Coins beruht.

## Could not verify

- Segment 232: “outside review” can mean that the check arose from an external review or that it took place outside the review. The supplied text does not establish which relationship is intended; “externe Prüfung” chooses a reading.
- Segments 456 and 464: The supplied excerpts do not identify what “its batch” refers to or what was opened “at opening.”
- The rendered charts and linked pages were not supplied. I could compare their supplied labels, captions, alt text and link markup, but could not verify chart layout, link destinations or the approved German titles of linked pages.

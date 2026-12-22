# Translation review: /de/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `40795690db9bfe12f83087832ebf63d45165d907de86956d768bf0f9476618e6`; 51328 tokens in, 18886 out; about $0.15.

## Verdict

Only after the fixes below. Several passages obscure whether the study measures a Bitcoin amount, a rate relative to the amount in stock, or a count of coins. The German also changes the time reference in the page title and makes some methodological limits and chart descriptions harder to understand.

## Findings

- **F1** (critical, segment 1): “Abstand schrumpft” turns the observed narrowing in “the gap has narrowed” into a claim that the gap is shrinking now.  
  Proposed fix: Große Bitcoin-Coins wurden öfter ausgegeben als kleine, doch der Abstand ist geschrumpft
- **F2** (major, segment 2): “Der Abstand sank von etwa 54- auf 6,5-mal” leaves the reader without a clear comparison: the multiples describe how often large coins moved relative to small ones.  
  Proposed fix: Lässt sich an der Größe eines Bitcoin-Coins ablesen, wie oft er bewegt wird? Von 2014 bis 2025 wurden große Bitcoin-Coins viel öfter bewegt als kleine. Anfangs wurden sie etwa 54-mal so oft bewegt wie kleine, 2023–25 noch 6,5-mal so oft.
- **F3** (major, segment 5): “Die Größe eines Scheins” naturally means its physical dimensions in German. The comparison concerns the banknote’s denomination.  
  Proposed fix: Beim Bargeld ist der Nennwert eines Scheins ein Anhaltspunkt. Die <a href="https://www.ecb.europa.eu/pub/economic-bulletin/articles/2021/html/ecb.ebart202102_03~58cc4e1b97.en.html">Europäische Zentralbank</a> hat geschätzt, dass Euro-Banknoten mit hohem Nennwert 2019 weithin als Ersparnisse aufbewahrt wurden. Ist das bei Bitcoin genauso?
- **F4** (major, segment 6): “Ein Coin ist Bitcoin” does not say that a Coin is one separate piece of Bitcoin. The first body use of “ausgegeben” also leaves readers to understand it as a payment until segment 8.  
  Proposed fix: Bitcoin liegt nicht als ein einziger Betrag vor, sondern in einzelnen <a href="/glossary/#coin">Coins</a>. Ein Coin ist ein separates Stück Bitcoin, das noch nicht ausgegeben wurde. „Ausgegeben“ heißt hier: auf der Blockchain, dem öffentlichen Transaktionsregister von Bitcoin, bewegt, nicht unbedingt an jemanden bezahlt. Eine Transaktion erzeugt den Coin, eine spätere verbraucht ihn vollständig. Ein Coin kann einen beliebigen Bitcoin-Betrag enthalten. Manche sind winzig, andere sehr groß.
- **F5** (major, segment 14): “Bitcoin für Bitcoin” does not explain that the 39-fold comparison uses equal amounts of Bitcoin, and “Ein Coin ist Bitcoin” again omits the separate unit. The bold lead also does not name Bitcoin when read on its own.  
  Proposed fix: <b>Große Bitcoin-Coins wurden weit öfter ausgegeben.</b> Ein Coin ist ein separates Stück Bitcoin, das noch nicht ausgegeben wurde. Bezogen auf dieselbe Bitcoin-Menge wurden die größten Coins 39-mal so oft ausgegeben wie die kleinsten.
- **F6** (major, segment 16): “Bitcoin für Bitcoin” leaves the denominator of the annual rate unclear; it does not mean that each large coin moved about 18 times.  
  Proposed fix: Große Bitcoin-Coins wurden zuletzt seltener ausgegeben. Bis Anfang Dezember 2026 lag die Rate, bezogen auf die Bitcoin-Menge im Bestand, bei etwa 18-mal pro Jahr, ähnlich wie in den letzten Jahren.
- **F7** (major, segment 22): “Dass große Inhaber ausgeben” does not identify what makes the holders ‘large’ or what they are spending. The distinction between large coins and people with large holdings is the point of the sentence.  
  Proposed fix: Dass große Coins bewegt werden, heißt nicht, dass Menschen mit großen Bitcoin-Beständen Bitcoin ausgeben.
- **F8** (major, segment 23): “Scheine in Ihrer eigenen Wallet” places physical cash in a Bitcoin wallet, and “Größe einer Banknote” suggests physical size rather than denomination.  
  Proposed fix: Denken Sie an die Geldscheine in Ihrer eigenen Geldbörse. Der Nennwert einer Banknote steht fest, wenn sie gedruckt wird.
- **F9** (major, segment 24): The chart title says only “Coins,” without naming Bitcoin as the glossary requires for standalone titles.  
  Proposed fix: Große Bitcoin-Coins wurden öfter ausgegeben als kleine, aber der Abstand schrumpfte
- **F10** (major, segment 25): “Wievielfaches der Häufigkeit der kleinsten Coins bei den größten Coins ausgegeben wurde” makes the multiple itself the thing spent. The subtitle does not intelligibly identify the ratio.  
  Proposed fix: Wie viel öfter die größten Bitcoin-Coins ausgegeben wurden als die kleinsten – geschätzt anhand von acht Größenklassen
- **F11** (major, segment 26): “Angepasster Abstand” does not explain that the ratio was estimated across the eight sizes, and “Die Jahre 2020–22 hängen davon ab” makes the years, not their result, depend on the measurement.  
  Proposed fix: Zwei Balken zeigen, wie oft die größten Bitcoin-Coins im Vergleich zu den kleinsten ausgegeben, also bewegt, wurden. Die Schätzung anhand von acht Größenklassen ergibt etwa das 54-Fache für 2014–19 und das 6,5-Fache für 2023–25. Für 2020–22 hängt das Ergebnis davon ab, wie der Abstand gemessen wird.
- **F12** (major, segment 29): “Angepasster Abstand” obscures the estimated ratio, and “Die Jahre 2020–22 hängen davon ab” misidentifies what depends on the method.  
  Proposed fix: Zwei Balken zeigen, wie oft die größten Bitcoin-Coins im Vergleich zu den kleinsten ausgegeben, also bewegt, wurden. Die Schätzung anhand von acht Größenklassen ergibt etwa das 54-Fache für 2014–19 und das 6,5-Fache für 2023–25. Für 2020–22 hängt das Ergebnis davon ab, wie der Abstand gemessen wird.
- **F13** (major, segment 32): “Eine Linie durch alle acht Größen” can read as a line passing exactly through all eight values, rather than a line fitted to estimate the ratio.  
  Proposed fix: Die Schätzungen beruhen auf einer Geraden, die an die Werte aller acht Größenklassen angepasst wurde, nicht nur auf den Werten der kleinsten und größten Klasse.
- **F14** (major, segment 35): “Angepasster Abstand” and “wievielmal so oft” do not clearly label an estimated multiplicative comparison of the two rates.  
  Proposed fix: Geschätztes Verhältnis: Wie oft wurden die größten Coins im Vergleich zu den kleinsten ausgegeben, bezogen auf die jeweilige Bitcoin-Menge im Bestand?
- **F15** (major, segment 38): “Die Coin-Größen rückten näher zusammen” says that the sizes converged. What converged was how often coins in those size groups were spent.  
  Proposed fix: Nach 2022 näherten sich die Umschlagshäufigkeiten der verschiedenen Coin-Größen einander an, und nicht nur bei den größten Coins.
- **F16** (major, segment 39): “Coins … wurden langsamer” can describe slower transfers rather than less frequent spending.  
  Proposed fix: Coins von 0,01 bis 1 Bitcoin wurden seltener ausgegeben. In 2023–25 wurden sie ein Fünftel bis ein Drittel so oft ausgegeben wie in 2014–19.
- **F17** (major, segment 40): “Die kleinsten Coins wurden schneller” can mean that the coins moved faster, rather than that their annual spending rate increased.  
  Proposed fix: Die kleinsten Coins wurden häufiger ausgegeben: statt weniger als einmal pro Jahr etwa zweimal pro Jahr.
- **F18** (major, segment 41): “Die größten wurden langsamer” suggests transfer speed, and “Coins … gingen … zurück” leaves the quantity that declined unnamed.  
  Proposed fix: Auch die größten Coins wurden seltener ausgegeben. Bei Coins von 100 Bitcoin oder mehr ging die Rate von 44-mal pro Jahr in 2014–19 und 74-mal in 2020–22 auf 17-mal pro Jahr zurück.
- **F19** (major, segment 43): The standalone title does not name Bitcoin, and “2026 … wie zuletzt” can make the comparison seem to point back to the same period.  
  Proposed fix: Bis zum 8. Dezember 2026 wurden große Bitcoin-Coins so oft ausgegeben wie in den jüngsten Vorjahren
- **F20** (major, segment 45): “2026 … liegt bei 18,0” and “Wir haben 2026 … zurückgehalten” leave the reader to infer that the first refers to a rate and the second to data.  
  Proposed fix: Das Diagramm zeigt, wie oft die größten Bitcoin-Coins (100 oder mehr Bitcoin) pro Jahr ausgegeben wurden, bezogen auf dieselbe Bitcoin-Menge. Für 2026 bis zum 8. Dezember beträgt die Jahresrate 18,0 und liegt damit nahe am Wert von 16,8 für 2023–25. Die Daten für 2026 haben wir bis zum Ende unserer Arbeit zurückgehalten.
- **F21** (major, segment 48): “2026 … liegt bei 18,0” leaves the annual rate implicit, and “Wir haben 2026 … zurückgehalten” names the calendar year rather than its data.  
  Proposed fix: Das Diagramm zeigt, wie oft die größten Bitcoin-Coins (100 oder mehr Bitcoin) pro Jahr ausgegeben wurden, bezogen auf dieselbe Bitcoin-Menge. Für 2026 bis zum 8. Dezember beträgt die Jahresrate 18,0 und liegt damit nahe am Wert von 16,8 für 2023–25. Die Daten für 2026 haben wir bis zum Ende unserer Arbeit zurückgehalten.
- **F22** (major, segment 51): “Der hohle Punkt ist 2026 … auf ein volles Jahr hochgerechnet” makes the period itself sound extrapolated. The plotted value is the annualized rate for the period.  
  Proposed fix: Der nicht ausgefüllte Punkt zeigt die auf ein volles Jahr hochgerechnete Rate für 2026 bis zum 8. Dezember. Sie liegt mit 18,0 nahe am Wert für 2023–25 (16,8) und weit unter dem Wert für 2020–22 (74,4).
- **F23** (major, segment 57): “2026 … ist vereinbar mit 2023–25” compares calendar periods without naming what is consistent. It is the rate in this size group, not Bitcoin activity in general.  
  Proposed fix: Bei Coins von 100 Bitcoin oder mehr ist die Rate für 2026 bis zum 8. Dezember mit der Rate für 2023–25 vereinbar. Ein einzelnes unvollständiges Jahr kann nicht zeigen, dass das Muster angehalten hat.
- **F24** (major, segment 60): “Veränderung jeder Größe” can mean that the size bands changed, rather than their turnover rates. “Wer eines von beidem getan hat” leaves the two activities unclear.  
  Proposed fix: Eine einfache Aufschlüsselung zeigt, wie sich die Umschlagshäufigkeit je Größenband zwischen 2016 und 2025 verändert hat und was davon auf die ausgegebene Bitcoin-Menge beziehungsweise den Bitcoin-Bestand entfällt. Sie steht unter <a href="#alternatives">Methoden und vollständige Ergebnisse</a>. Sie vergleicht zwei Jahre und zeigt deshalb nicht, wann die Veränderung eintrat. Sie kann auch nicht zeigen, wer Bitcoin ausgegeben oder gehalten hat. Damit bleibt offen: Spiegelt die Veränderung wider, wie sich einzelne Halter verhalten?
- **F25** (critical, segment 62): “Den Bitcoin addiert” and “durch den Bitcoin geteilt” obscure the numerator and denominator: both are amounts of Bitcoin, not individual bitcoins or counts of coins.  
  Proposed fix: Nehmen wir ein Größenband: Coins von 100 BTC oder mehr. Wir haben die Bitcoin-Menge addiert, die in einem Jahr aus Coins dieses Bands ausgegeben wurde. Diese Menge haben wir durch den durchschnittlichen täglichen Bitcoin-Bestand desselben Bands geteilt. Im Durchschnitt von 2014 bis 2025 ergab das etwa 45 pro Jahr.
- **F26** (critical, segment 63): “Der ausgegebene Bitcoin … das 45-Fache” fails to make clear what is 45 times what. The comparison is between the total Bitcoin amount spent in an average year and the Bitcoin amount in stock.  
  Proposed fix: In einem durchschnittlichen Jahr war die ausgegebene Bitcoin-Menge also etwa 45-mal so groß wie der Bitcoin-Bestand.
- **F27** (major, segment 67): “Wer ein Größenband hält oder warum es sich bewegt” makes the statistical category itself the thing that is held and moved.  
  Proposed fix: <b>Coins, nicht Menschen.</b> Wir können nicht sagen, wer die Coins eines Größenbands hält oder warum sie bewegt werden, und wir versuchen nicht, jemanden zu identifizieren.
- **F28** (major, segment 73): “Setzte sich … fest” suggests the Bitcoin became stuck or immobile. The question is why more Bitcoin came to be in coins in this size range.  
  Proposed fix: Warum entfiel nach 2020 so viel mehr Bitcoin auf Coins von 0,001 bis 1 BTC?
- **F29** (major, segment 74): “Wurden die kleinsten Coins … schneller” invites a reading about transaction speed, not more frequent spending.  
  Proposed fix: Wurden die kleinsten Bitcoin-Coins nach 2022 häufiger ausgegeben, weil die Gebührenlage es erlaubte, sie zu bewegen, oder lag es daran, wie sie erzeugt wurden?
- **F30** (major, segment 79): “Höhepunkt der größten Coins” does not say what peaked, and “2026 war nicht angesehen worden” does not clearly state that the 2026 data had not been examined.  
  Proposed fix: 2014–19 umfasst die früheren Daten, 2020–22 den Zeitraum mit der höchsten Umschlagshäufigkeit der größten Coins und 2023–25 die Jahre danach. Wir haben diese Zeiträume gewählt, nachdem eine erste Sichtung der Jahreswerte den Höchststand in 2020–22 gezeigt hatte. Wir haben sie samt den Regeln für ihre Beurteilung festgelegt, bevor wir den Zeitraumtest durchführten. Die Daten für 2026 hatten wir bis dahin nicht gesichtet.
- **F31** (critical, segment 103): “Wie viel vom Anstieg über 2014–19” can mean an increase during 2014–19, not an increase relative to that baseline. The scope of the H3 bound depends on that distinction. The unparenthesized “exp von 7 × Steigung” also leaves the scope of the exponent unclear.  
  Proposed fix: For H2, use “exp(7 × Steigung des natürlichen Logarithmus der Umschlagshäufigkeit über b1–b8)”. In the H3 parenthesis, use “Das begrenzt den möglichen Rückgang des Niveaus von 2020–22, nicht den Anteil dieser Coins am Anstieg gegenüber 2014–19.”
- **F32** (major, segment 105): “Konstruktion, Gefälle übersteht” is incomplete and does not convey that the age gradient persisted after accounting for transaction construction.  
  Proposed fix: P009b (Transaktionsaufbau: Das Gefälle bleibt nach Bereinigung um den Transaktionsaufbau bestehen)
- **F33** (major, segment 106): “Ungeklärt” is used in the definition of a formal result class. The fixed German label for “unresolved” is “nicht geklärt.”  
  Proposed fix: Unsere Begriffe: „gestützt“, „nicht geklärt“ und „nicht gestützt“ sind die Ergebnisklassen, die jedes Protokoll vor seinem Lauf festgelegt hat.
- **F34** (major, segment 108): “Erzeugungen und Ausgaben von Outputs” is unclear about what was counted and uses the prohibited “Ausgaben” for spending.  
  Proposed fix: Bestand rekonstruiert anhand aller Outputs, die von Block 0 bis 979.414 (9. Dezember 2026) erzeugt beziehungsweise ausgegeben wurden
- **F35** (major, segment 115): “Alter bei der Ausgabe” can mean age at issuance, which would make this finding about the wrong event. The study measures age when the coins were spent.  
  Proposed fix: Das mittlere Alter beim Ausgeben sank mit der Coin-Größe von 96 Tagen auf 7–8 Tage bei Coins von 10 BTC oder mehr (ρ −0,98).
- **F36** (major, segment 118): “Bei der Ausgabe” can be read as at issuance rather than when the coins were spent.  
  Proposed fix: Bei gleicher Verteilung der Transaktionsarten waren Coins von 1.000–9.999 sats beim Ausgeben 4,78-mal so alt wie Coins von 100 BTC oder mehr (95-%-Intervall 3,91–5,99; unbereinigt 13,9), und bei einfachen Transaktionen mit einem Input 4,40-mal so alt (2,89–7,16), 2014–2025.
- **F37** (critical, segment 123): “54 % des Werts der ausgegebenen 100+ BTC” can be read as a share of a single amount rather than of all Bitcoin spent from coins in the 100+ BTC band. “Anstieg über 2014–19” also obscures that 2014–19 is the baseline for comparison, not the period of the increase.  
  Proposed fix: Coins, die bei ihrer Erzeugung 10.000 BTC oder mehr umfassten, machten in 2020–22 54 % der Bitcoin-Menge aus, die aus Coins von 100 BTC oder mehr ausgegeben wurde (nach Coins gewichtetes mittleres Alter: 0,7 Tage). Werden sie herausgerechnet, sinkt die Umschlagshäufigkeit der Coins von 100 BTC oder mehr in 2020–22 um höchstens 47 % (Prüfung auf dem Tagesraster: 47,2 %). Das begrenzt die mögliche Senkung des Niveaus von 2020–22, nicht den Anteil dieser Coins am Anstieg gegenüber 2014–19. Der Rückgang bleibt unter der Schwelle von 50 %, und aus den Daten lässt sich keine Untergrenze für den Rückgang ableiten (H3 nicht gestützt).
- **F38** (critical, segment 129): “Nicht fest etabliert” weakens “is not established” to ‘is not firmly established.’ Also, “schnell wieder ausgegebene Coins” suggests the same coin can be spent twice, contrary to the study’s definition.  
  Proposed fix: <b>Zwei Kräfte in entgegengesetzte Richtungen.</b> Coins, die am selben Tag erzeugt und ausgegeben werden, erhöhen die ausgegebene Bitcoin-Menge, gehen aber nicht in den Tagesendbestand ein. Das erhöht die Rate bei Coins, die kurz nach ihrer Erzeugung ausgegeben werden. Verlorene oder lange unbewegte Coins bleiben im Bestand und senken dadurch die Rate. Welche Kraft in jedem Größenband überwiegt und wie sich das insgesamt auf den Abstand auswirkt, ist nicht geklärt.
- **F39** (major, segment 131): “Coinbase-Transaktion” is not glossed at first use and can be mistaken for a transaction involving the company Coinbase. “Alter bei der Ausgabe” can also be read as age at issuance.  
  Proposed fix: Use “aus einer beliebigen Transaktion, auch aus der Coinbase-Transaktion, mit der die Blockvergütung gutgeschrieben wird” and “<b>Mittleres Alter beim Ausgeben A:</b>”.
- **F40** (critical, segment 136): “Der … Bestand musste bis Block 979.414 zwischen … liegen” attaches the block height to the condition on the reconstructed stock. The height defines the cumulative issuance used as the denominator.  
  Proposed fix: <b>Eine in den Test eingebaute Prüfung:</b> Der aus der Tabelle rekonstruierte Bestand musste zwischen 99,9 % und 100 % der gesamten bis Block 979.414 geschaffenen Bitcoin-Menge liegen. Außerdem durfte die Coin-Anzahl in b1–b8 an keinem Tag negativ sein. Andernfalls wäre der Test abgebrochen worden. Der rekonstruierte Bestand lag bei 99,9996 %.
- **F41** (major, segment 140): “Die Aufzeichnungen der gesamten Blockchain” can be read as the raw blockchain records. The disclosure concerns the records from the full-chain extraction that were used to calculate the bounds.  
  Proposed fix: <b>Was nicht veröffentlicht wird:</b> die monatlichen Zusammenfassungen für die Prüfung zum Transaktionsaufbau und die beim Durchlauf über die gesamte Blockchain erstellten Aufzeichnungen, auf denen die Schranken beruhen. Beide Ergebnisse lassen sich in den eingefrorenen Ergebnisdateien nachlesen, aber nicht aus den veröffentlichten Dateien nachberechnen.
- **F42** (major, segment 142): “Wie oft jede ausgegeben wird” refers grammatically to “Größe,” though it is the coins in each group that are spent.  
  Proposed fix: Wie wir gemessen haben: Coins, ihre Größen und wie oft Coins jeder Größe ausgegeben werden
- **F43** (major, segment 143): “Wie viel Bitcoin jedes Band … hielt” assigns holding to a statistical group and departs from the glossary’s rule for Bitcoin contained in coins.  
  Proposed fix: Indem wir seit dem ersten Block die Beträge aller erzeugten Coins addieren und die der ausgegebenen abziehen, wissen wir daher, wie viel Bitcoin an jedem Tag auf jedes Größenband entfiel.
- **F44** (critical, segment 144): “Wie oft jede Größe ausgegeben wird” makes the size itself the thing spent. “Der … Bitcoin, geteilt durch den Bitcoin” does not clearly define the two Bitcoin amounts in the study’s main measure.  
  Proposed fix: Wir messen für jedes Größenband, wie oft seine Coins ausgegeben werden, bezogen auf die Bitcoin-Menge im Bestand. Dazu teilen wir die Bitcoin-Menge, die in einem Jahr aus Coins dieses Bands ausgegeben wurde, durch den durchschnittlichen täglichen Bitcoin-Bestand des Bands. Forschende nennen das <b><dfn>Umschlagshäufigkeit</dfn></b>.
- **F45** (major, segment 145): “Bei der Ausgabe” can mean when the coins were issued rather than when they were spent, reversing the event at which their age is measured.  
  Proposed fix: Das Alter beim Ausgeben sank tendenziell mit der Größe: Coins ab 10 BTC waren beim Ausgeben im Schnitt etwa eine Woche alt, die kleinsten etwa drei Monate.
- **F46** (major, segment 148): “Mittleres Alter bei der Ausgabe” can be read as age at issuance; this table reports age when spent.  
  Proposed fix: Wert-Umschlagshäufigkeit pro Jahr; mittleres Alter beim Ausgeben in Tagen (nach Coins gewichtet). Für ein Größenband und einen Zeitraum:
- **F47** (major, segment 149): “Jede Zelle ist eine Summe” suggests the reported ratios and mean ages are sums. The intended distinction is between including all coins in the size group and using a sample.  
  Proposed fix: Jede Zelle berücksichtigt alle Coins der jeweiligen Größe, nicht nur eine Stichprobe.
- **F48** (major, segment 152): The heading “Mittleres Alter bei der Ausgabe” can refer to issuance rather than spending.  
  Proposed fix: Mittleres Alter beim Ausgeben 2014–19 / 2020–22 / 2023–25
- **F49** (major, segment 169): The standalone chart title names “Coins” but not Bitcoin.  
  Proposed fix: Bis 2023–25 schrumpfte der Unterschied darin, wie oft große und kleine Bitcoin-Coins ausgegeben wurden
- **F50** (major, segment 171): “Jede von acht Coin-Größen … ausgegeben” and “große und kleine Coins liegen … näher beieinander” leave unclear that the chart compares spending rates, not the sizes themselves.  
  Proposed fix: Das Punktdiagramm zeigt für drei Zeiträume, wie oft Bitcoin-Coins in acht Größenklassen pro Jahr ausgegeben wurden. In 2023–25 lagen die Werte für große und kleine Coins deutlich näher beieinander.
- **F51** (major, segment 181): “Jede von acht Coin-Größen … ausgegeben” makes size the thing spent, and “Coins liegen … näher beieinander” does not identify the values that converged.  
  Proposed fix: Das Punktdiagramm zeigt für drei Zeiträume, wie oft Bitcoin-Coins in acht Größenklassen pro Jahr ausgegeben wurden. In 2023–25 lagen die Werte für große und kleine Coins deutlich näher beieinander.
- **F52** (major, segment 191): “Die acht Größen … näher beieinander” can mean physical or Bitcoin sizes changed. “Über alle acht Größen angepasst” also fails to say what was fitted to estimate the ratio.  
  Proposed fix: <b>So lesen Sie das:</b> In 2023–25 (die kräftigsten Punkte) lagen die Raten der acht Größenklassen von Bitcoin-Coins viel näher beieinander als zuvor. Jede Zeile steht für eine Coin-Größe und jeder Punkt für einen Zeitraum. Je weiter rechts ein Punkt liegt, desto häufiger wurden die Coins ausgegeben, bezogen auf die Bitcoin-Menge im Bestand. Anhand aller acht Größenklassen geschätzt, sank das Verhältnis zwischen der höchsten und der niedrigsten Größenklasse von etwa 54 zu 1 in 2014–19 auf 6,5 zu 1 in 2023–25.
- **F53** (major, segment 202): “Der … gehaltene Wert ausgegeben wurde” can suggest that the stock itself was repeatedly spent or that the measure uses a market value. It is spending relative to the Bitcoin amount in stock.  
  Proposed fix: Wie oft pro Jahr Bitcoin aus Coins jeder Größe ausgegeben wurde, bezogen auf die jeweilige Bitcoin-Menge im Bestand.
- **F54** (critical, segment 212): “Das Intervall wurde … festgelegt” can imply that the interval bounds were chosen in advance. The distinction is that only the tested statistic has an interval; the frozen result has none for individual periods.  
  Proposed fix: Nur für die getestete Kennzahl wurde ein Intervall bestimmt: größtes geschätztes Verhältnis geteilt durch kleinstes geschätztes Verhältnis, 8,3 (95-%-Intervall: 5,9 bis 11,3). Im eingefrorenen Ergebnis ist kein Intervall für das Verhältnis eines einzelnen Zeitraums angegeben.
- **F55** (major, segment 230): “Ausgaben von Coins” can mean costs, and “Alter bei der Ausgabe” can mean age at issuance. Both refer here to Bitcoin spent from already-existing coins.  
  Proposed fix: Use “Die Bitcoin-Menge, die aus Coins von ursprünglich mindestens 10.000 BTC ausgegeben wurde, ist für jeden Monat genau bekannt” and “mittleres Alter beim Ausgeben (jeder Coin gleich gewichtet)”.
- **F56** (major, segment 231): “Erneut ausgegeben” suggests that the same coin is spent more than once. “Nebenprüfung ungeklärt” also departs from the fixed result label.  
  Proposed fix: Use “Für Coins, die am Tag ihrer Erzeugung ausgegeben werden” and “Maßgeblich ist die schriftliche Entscheidungsregel: H3 nicht gestützt; Nebenprüfung nicht geklärt.”
- **F57** (critical, segment 232): “Externe Prüfung” tells readers the post-run check was external. If “outside review” marks the check as outside the scope of review, as the surrounding caveats suggest, this reverses a disclosure about what was reviewed.  
  Proposed fix: If the check was outside the scope of review: <b>Prüfung der Schranken nach dem Lauf (nicht Teil der Überprüfung):</b> Confirm the intended reading before publication.
- **F58** (major, segment 234): “Erzeugte und erneut ausgegebene Coins” suggests that an individual coin is spent more than once. The point is that a coin created and then spent within the same block bin appears to stay in stock longer than it did.  
  Proposed fix: Diese Aufzeichnungen setzen die Erzeugung jedes Coins an den Anfang seines Intervalls von 1.000 Blöcken. Coins, die im selben Intervall erzeugt und ausgegeben wurden, scheinen dadurch bis zu etwa eine Woche im Bestand zu liegen.
- **F59** (major, segment 235): “Ungeklärt” is used as the formal result label instead of the glossary’s “nicht geklärt.”  
  Proposed fix: <b>Nebenprüfung, nicht geklärt:</b>
- **F60** (major, segment 236): “Ausgaben” can be read as expenditure. The breakdown measures changes in the Bitcoin amount spent, distinct from changes in the stock.  
  Proposed fix: <b>Aufschlüsselung der Veränderung, 2016 bis 2025 (deskriptiv, kein Test):</b> Die Veränderung des natürlichen Logarithmus der Umschlagshäufigkeit wird in zwei Beiträge zerlegt: die Veränderung der ausgegebenen Bitcoin-Menge und die Veränderung des Bestands. 0,001–0,01 BTC: Bestand +357 %; 0,01–0,1 BTC: ausgegebene Bitcoin-Menge −50 %, Bestand +223 %; 0,1–1 BTC: −68 %, +173 %; 1–10 BTC: −71 %, +60 % (72 % des Rückgangs entfallen auf die ausgegebene Bitcoin-Menge); 10–100 BTC: −66 %, +5 % (95 %); 100+ BTC: −81 %, +23 % (89 %).
- **F61** (major, segment 244): “Mittleres Alter bei der Ausgabe” can label age at issuance instead of age when spent.  
  Proposed fix: Mittleres Alter beim Ausgeben
- **F62** (major, segment 276): “Einfach mit mehreren Inputs” merges “simple” and “multi-input,” which the English lists separately. That can change the categories used for standardization.  
  Proposed fix: If the comma separates two categories, use “(einfach mit einem Input, also mit einem Input und einem oder zwei Outputs; einfach, mit mehreren Inputs, Batch, Konsolidierung, Inskription, sonstige)”. Confirm the category labels against the protocol.
- **F63** (major, segment 289): “Gefälle übersteht die Konstruktion” does not explain what the result class says: the age gradient remains after accounting for transaction construction.  
  Proposed fix: Vorab festgelegte Ergebnisklasse: <b>Das Gefälle bleibt nach Bereinigung um den Transaktionsaufbau bestehen</b>.
- **F64** (major, segment 292): “Verändert die Ausgaben” suggests changes in expenditure rather than in the amount of Bitcoin spent from the coins.  
  Proposed fix: Manche dieser Faktoren verändern die ausgegebene Bitcoin-Menge, manche den Bitcoin-Bestand, manche beides. Keiner davon wird hier geprüft.
- **F65** (major, segment 298): “Alter bei der Ausgabe” can mean age at issuance. The test concerns age when coins were spent.  
  Proposed fix: Für das Alter beim Ausgeben geprüft (Prüfung zum Transaktionsaufbau): Das Altersverhältnis sinkt von 13,9 zu 1 auf 4,78 zu 1; der Altersunterschied bleibt aber bestehen
- **F66** (critical, segment 300): “Einige große Betreiber ändern” states the proposed change as something operators actually do. The English lists it as an untested explanation.  
  Proposed fix: Mögliche Änderungen bei der Wallet-Verwaltung einiger großer Betreiber
- **F67** (critical, segment 302): “Wie oft” substitutes a frequency for “spending,” the Bitcoin amount spent from the largest coins. The table distinguishes that amount from stock and turnover.  
  Proposed fix: Aus den größten Coins ausgegebene Bitcoin-Menge
- **F68** (critical, segment 305): “Wie oft” changes the measured quantity from the Bitcoin amount spent from the smallest coins to their spending frequency.  
  Proposed fix: Aus den kleinsten Coins ausgegebene Bitcoin-Menge
- **F69** (major, segment 312): “Schnittpunkte” suggests intersections. The alternative here is to use different dates to divide the periods.  
  Proposed fix: Andere Stichtage für die Abgrenzung der Zeiträume
- **F70** (major, segment 317): “On-Chain-Ausgaben” and “Ausgaben aufgeteilt nach Output-Größe” suggest expenditures and obscure the inclusion of operators’ internal movements.  
  Proposed fix: Use “Die unbereinigte Bitcoin-Menge, die auf der Blockchain ausgegeben wurde, umfasst auch interne Übertragungen von Betreibern:” before the Coin Metrics link, and “Kommerzielle Dashboards zeigen die ausgegebene Bitcoin-Menge auch nach Output-Größe aufgeschlüsselt.”
- **F71** (major, segment 320): The standalone title calls them “Coins” without naming Bitcoin.  
  Proposed fix: Große Bitcoin-Coins wurden in 8 von 12 Jahren am häufigsten ausgegeben
- **F72** (major, segment 321): “Jede Coin-Größe je Bitcoin im Bestand ausgegeben wurde” makes a size the thing spent and makes the normalization hard to parse in isolation.  
  Proposed fix: Wie oft Bitcoin-Coins je Größenklasse pro Jahr ausgegeben wurden, bezogen auf den Bitcoin-Bestand, 2014 bis 2025. Dunkler bedeutet häufiger.
- **F73** (major, segment 322): “Die größten Coins … waren … am dunkelsten” describes the coins rather than the cells, and “Höchstwert von 106,8-mal” does not clearly carry over the annual unit.  
  Proposed fix: Die farbcodierte Tabelle zeigt je eine Zeile pro Jahr von 2014 bis 2025 sowie für 2026 bisher und je eine Spalte pro Größenklasse von Bitcoin-Coins. Dunklere Felder zeigen, dass die Coins je Bitcoin im Bestand häufiger ausgegeben wurden. Die Felder für die größten Coins (100 oder mehr Bitcoin) waren in den meisten Jahren am dunkelsten. Ihr Höchstwert lag 2022 bei 106,8-mal pro Jahr.
- **F74** (major, segment 332): “Die größten Coins … waren … am dunkelsten” does not identify what is color-coded, and the unit of “106,8-mal” is unclear in isolation.  
  Proposed fix: Die farbcodierte Tabelle zeigt je eine Zeile pro Jahr von 2014 bis 2025 sowie für 2026 bisher und je eine Spalte pro Größenklasse von Bitcoin-Coins. Dunklere Felder zeigen, dass die Coins je Bitcoin im Bestand häufiger ausgegeben wurden. Die Felder für die größten Coins (100 oder mehr Bitcoin) waren in den meisten Jahren am dunkelsten. Ihr Höchstwert lag 2022 bei 106,8-mal pro Jahr.
- **F75** (major, segment 342): “Denselben Faktor schneller” leaves readers to guess whether color indicates speed, an additive increment, or a multiple of the spending rate.  
  Proposed fix: Mit jeder dunkleren Farbstufe steigt die Umschlagshäufigkeit ungefähr um denselben Faktor.
- **F76** (major, segment 354): “Der … gehaltene Wert ausgegeben wurde” makes the stock itself sound as if it was repeatedly spent. The stock is the denominator.  
  Proposed fix: Wie oft pro Jahr Bitcoin aus Coins jeder Größe ausgegeben wurde, bezogen auf die jeweilige Bitcoin-Menge im Bestand.
- **F77** (critical, segment 358): “Trugen wesentlich dazu bei” can make the descriptive observation sound like a demonstrated explanation of why the turnover rate peaked. The next figures establish a large share of the amount spent, not how much of the increase in the rate these coins caused.  
  Proposed fix: Ein großer Teil der ausgegebenen Bitcoin-Menge stammte aus sehr großen Coins, die kurz nach ihrer Erzeugung ausgegeben wurden.
- **F78** (major, segment 359): “Über die Hälfte des aus großen Bitcoin-Coins Ausgegebenen” leaves the standalone headline unclear about what the half refers to.  
  Proposed fix: In 2020–22 stammte mehr als die Hälfte der aus großen Bitcoin-Coins ausgegebenen Bitcoin-Menge aus besonders großen Coins
- **F79** (critical, segment 360): “Gezählt werden Coins” can make the chart sound like a share of the number of coins. The share is measured in Bitcoin; the closing distinction is that the study observes coins, not people.  
  Proposed fix: Anteil der Bitcoin-Menge aus den allergrößten Coins an der gesamten Bitcoin-Menge, die aus großen Bitcoin-Coins ausgegeben wurde. Die Messung bezieht sich auf Coins, nicht auf Personen.
- **F80** (major, segment 361): “Drei Balken” does not preserve the vertical columns, and “des gesamten … Ausgegebenen” leaves the alt text unclear about the quantity compared.  
  Proposed fix: Drei Säulen vergleichen die Zeiträume. In 2020–22 stammte mehr als die Hälfte der Bitcoin-Menge, die aus großen Bitcoin-Coins ausgegeben wurde, aus den allergrößten Coins. In den beiden anderen Zeiträumen war der Anteil viel kleiner. Die Messung bezieht sich auf Coins, nicht auf Personen.
- **F81** (major, segment 365): “Alter dieser Coins bei der Ausgabe” can be read as age when issued, not when spent.  
  Proposed fix: Zweite Zeile: mittleres Alter dieser Coins beim Ausgeben (einfacher Durchschnitt über die Coins).
- **F82** (major, segment 366): “Drei Balken” loses the vertical orientation, and “des gesamten … Ausgegebenen” does not identify the Bitcoin amount clearly in standalone alt text.  
  Proposed fix: Drei Säulen vergleichen die Zeiträume. In 2020–22 stammte mehr als die Hälfte der Bitcoin-Menge, die aus großen Bitcoin-Coins ausgegeben wurde, aus den allergrößten Coins. In den beiden anderen Zeiträumen war der Anteil viel kleiner. Die Messung bezieht sich auf Coins, nicht auf Personen.
- **F83** (major, segment 370): “Alter dieser Coins bei der Ausgabe” can be read as age at issuance.  
  Proposed fix: Zweite Zeile: mittleres Alter dieser Coins beim Ausgeben (einfacher Durchschnitt über die Coins).
- **F84** (major, segment 371): “Anteil an allem Bitcoin, das … der” leaves the numerator and denominator hard to distinguish. “Bei der Ausgabe” also risks referring to issuance.  
  Proposed fix: <b>So lesen Sie das:</b> Jede Säule zeigt, welcher Anteil der aus Coins von mindestens 100 BTC ausgegebenen Bitcoin-Menge aus Coins von mindestens 10.000 BTC stammte. Unter jeder Säule steht, wie alt diese besonders großen Coins beim Ausgeben im Durchschnitt waren. Dabei zählt jeder Coin gleich.
- **F85** (major, segment 374): “Anteil der Ausgaben aus Coins” can be read as expenditure rather than a share of the Bitcoin amount spent from the specified coin group.  
  Proposed fix: Anteil der aus Coins von 100+ BTC ausgegebenen Bitcoin-Menge, der aus Coins von 10.000+ BTC stammt
- **F86** (major, segment 380): “Ausgaben,” “Ausgaberate,” and “den Bitcoin, den sie hielten” obscure the distinction between spent Bitcoin, Bitcoin in stock, and their ratio. The coins do not hold Bitcoin in the sense that people do.  
  Proposed fix: Use “Rechnet man diese Coins sowohl aus der ausgegebenen Bitcoin-Menge als auch aus dem Bestand heraus, sinkt die Umschlagshäufigkeit der Coins von 100 BTC oder mehr in 2020–22 um höchstens 47 %, von 74 auf mindestens 39.” Later, use “der Bitcoin-Bestand in solchen Coins,” “mehr als die Hälfte der ausgegebenen Bitcoin-Menge” and “Umschlagshäufigkeit dieses Zeitraums.”
- **F87** (major, segment 384): “Jede Coin-Größe je Bitcoin im Bestand ausgegeben wurde” makes the unit of measurement difficult to recover in a standalone subtitle.  
  Proposed fix: Wie oft Bitcoin-Coins je Größenklasse pro Jahr ausgegeben wurden, bezogen auf den Bitcoin-Bestand in drei Zeiträumen
- **F88** (major, segment 385): “Steigungsdiagramm” leaves an unfamiliar chart label unexplained, and “die Linien laufen … zusammen” can imply that the rates became equal, not that they moved closer.  
  Proposed fix: Das Liniendiagramm zeigt für drei Zeiträume, wie oft Bitcoin-Coins je Größenklasse und je Bitcoin im Bestand pro Jahr ausgegeben wurden. Bei Coins von 100 oder mehr Bitcoin waren es 43,7, 74,4 und 16,8; bei den kleinsten Coins 0,66, 0,65 und 1,95. In 2023–25 näherten sich die Linien an.
- **F89** (major, segment 395): “Steigungsdiagramm” is opaque in standalone alt text, and “die Linien laufen … zusammen” can be read as the values meeting.  
  Proposed fix: Das Liniendiagramm zeigt für drei Zeiträume, wie oft Bitcoin-Coins je Größenklasse und je Bitcoin im Bestand pro Jahr ausgegeben wurden. Bei Coins von 100 oder mehr Bitcoin waren es 43,7, 74,4 und 16,8; bei den kleinsten Coins 0,66, 0,65 und 1,95. In 2023–25 näherten sich die Linien an.
- **F90** (major, segment 405): “Jeder Schritt auf der Skala multipliziert” is incomplete and does not tell readers how to interpret the scale.  
  Proposed fix: Gleich große Abstände auf der Skala entsprechen demselben Multiplikationsfaktor, nicht demselben absoluten Unterschied.
- **F91** (major, segment 416): “Der … gehaltene Wert ausgegeben wurde” obscures that the yearly rate is relative to the Bitcoin stock, not a market value or a claim that each coin is repeatedly spent.  
  Proposed fix: Wie oft pro Jahr Bitcoin aus Coins jeder Größe ausgegeben wurde, bezogen auf die jeweilige Bitcoin-Menge im Bestand.
- **F92** (major, segment 418): “Ausgaben,” “Betrag, den sie hielten” and “mittlere Größen … 39 bis 45 Tage alt” conflate amounts spent with expenditure, assign holding to coins, and assign ages to size categories.  
  Proposed fix: Use “ausgegebene Bitcoin-Menge und Bitcoin-Bestand” for the two components. For the closing comparison use: “Bei den kleinsten Coins stieg die Umschlagshäufigkeit, weil die ausgegebene Bitcoin-Menge stärker wuchs als der Bestand. Die Coins waren beim Ausgeben auch älter: Bei den mittleren Größen waren sie in 2023–25 im Durchschnitt 39 bis 45 Tage alt, gegenüber 10 bis 25 Tagen in 2014–19.”
- **F93** (major, segment 420): “Ausgaberate” can be read as an issuance or expenditure rate. Here it is the existing coins’ spending rate relative to stock.  
  Proposed fix: Lag die Umschlagshäufigkeit der Coins von 100 BTC oder mehr im Jahr 2026 bis zum 8. Dezember bei höchstens der Hälfte ihres Niveaus von 2020–22?
- **F94** (major, segment 422): “Diese Größe [hat sich] stark verändert” says the coin size changed. The distance between dots shows how much the spending rate for a fixed size changed. “Jeder Schritt … multipliziert” also leaves the scale explanation incomplete.  
  Proposed fix: Weit auseinanderliegende Punkte zeigen, dass sich die Umschlagshäufigkeit dieser Größenklasse stark verändert hat. Auf der Skala steigen die Werte um Faktoren, nicht um gleich große Beträge: 1, 3, 10, 30, 100. In 2023–25 (dunkle Punkte) liegen die Raten der verschiedenen Größenklassen viel näher beieinander als zuvor.
- **F95** (critical, segment 425): “Über seine gesamte Geschichte” expressly claims coverage of Bitcoin’s entire history. The English’s looser “across its history” should not turn the measured 2014–2025 relationship into a claim covering all years.  
  Proposed fix: Das betrifft Halter, nicht Coin-Größen. Unsere Studie betrachtet dagegen, wie sich die Bitcoin-Aktivität nach Coin-Größe im untersuchten Zeitraum unterschied.
- **F96** (critical, segment 428): “Ist seither viel kleiner” makes an explicit present-tense claim that the gap has stayed smaller since 2023. This passage reports the comparison across the studied periods; the partial 2026 check did not retest the full gap.  
  Proposed fix: Vor 2023 war der Abstand sehr groß, in den darauf folgenden untersuchten Jahren deutlich kleiner.
- **F97** (major, segment 450): “Ergebnisdateien” translates “outputs” rather than preserving it as the name of the referenced collection or directory.  
  Proposed fix: <b>Code (MIT):</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#code">die eingefrorenen Analyseskripte</a> und die Skripte zum Neuaufbau aller Tabellen und Diagramme unter <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#outputs">outputs</a>.
- **F98** (major, segment 461): “Gefälle übersteht die Konstruktion” does not tell readers that the gradient persists after accounting for how transactions are constructed.  
  Proposed fix: Erledigt (12. Dezember 2026): Das Gefälle bleibt nach Bereinigung um den Transaktionsaufbau bestehen
- **F99** (major, segment 471): “Nebenprüfung ungeklärt” uses a different label from the fixed “nicht geklärt” for the formal outcome.  
  Proposed fix: Erledigt (12. Dezember 2026, nach dem Lauf): H3 nicht gestützt; Nebenprüfung nicht geklärt
- **F100** (major, segment 472): “Prüfung auf technische Artefakte” means a check for artifacts, such as spurious effects. “Technical-artefact review” identifies the technical artifacts as the materials reviewed.  
  Proposed fix: Prüfung der technischen Arbeitsmaterialien, KI-Red-Team, externe KI-Prüfung der Methoden von Version 1.0 (KI-Prüfung, kein Peer-Review)
- **F101** (major, segment 481): The measure name “Mittleres Alter bei der Ausgabe” can refer to issuance rather than spending.  
  Proposed fix: <a href="/methods/measures/#age-at-spending">Mittleres Alter beim Ausgeben</a> <span class="muted">(Version 1)</span>

## Could not verify

- Segment 232: Whether “outside review” means outside the scope of review or a check performed by an external reviewer. The supplied text does not settle the reading.
- Segment 276: Whether “simple, multi-input” names two distinct transaction categories or contains a punctuation error. The protocol’s category definitions were not supplied.
- Segment 450: Whether “outputs” is a literal directory or collection name. The link anchor is visible, but the target is not supplied.
- The rendered charts and linked destination pages were not supplied. Chart orientation, label fit, and exact wording of titles and headings at those destinations could not be checked independently.

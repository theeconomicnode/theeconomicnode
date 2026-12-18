# Translation review: /de/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a6cea5c3e4a4bf10df37ee96bbd6ae189c0f8bba6bd35629a480c77c00b19c6a`; 35935 tokens in, 13700 out; about $0.10.

## Verdict

Only after the fixes below. The German version changes the time claim in the title, obscures several ratios and their denominators, and misstates parts of the test criteria and correction record. Some chart labels also confuse changes in turnover with changes in coin size.

## Findings

- **F1** (critical, segment 1): “Der Abstand schrumpft” asserts ongoing narrowing. The English reports that the gap has narrowed, without saying it is still narrowing. “Sind schneller” also leaves out what the coins do faster.  
  Proposed fix: Große Bitcoin-Coins werden häufiger bewegt, aber der Abstand ist kleiner geworden
- **F2** (critical, segment 2): “Von etwa 54 auf 6,5” drops the fact that both numbers are multiples. “Schlugen … viel schneller um” does not clearly name the measured frequency.  
  Proposed fix: Lässt sich aus der Größe eines Bitcoin-Coins vorhersagen, wie häufig er bewegt wird? Große Coins wiesen 2014–2025 eine weit höhere Umschlagshäufigkeit auf als kleine, doch das Verhältnis sank von etwa dem 54-Fachen auf das 6,5-Fache im Zeitraum 2023–25.
- **F3** (major, segment 12): “Legt man eine einzige Linie durch alle acht Größen” sounds as though the line passes through every point. The reported multiples come from one fitted line across all eight bands, not from the raw endpoints.  
  Proposed fix: Passt man eine gemeinsame Trendlinie an die Werte aller acht Größenbänder an, ergibt sich für 2014–19, dass Bitcoin in den größten Coins etwa 54-mal so häufig ausgegeben wurde wie in den kleinsten.
- **F4** (major, segment 17): “Scheinbare Regel” suggests the rule is illusory. “Bewegen sich mehr” leaves unclear whether the heading is about frequency or the amount moved.  
  Proposed fix: Die Regel, die sich abzeichnet: Größere Coins werden häufiger bewegt
- **F5** (major, segment 18): “Jeden Coin … in acht Größenbänder eingeteilt” reads as if each coin was divided into eight bands, rather than assigned to one of eight.  
  Proposed fix: Deshalb haben wir alle Coins ab 1.000 sats nach ihrer Größe acht Bändern zugeordnet, von 1.000–10.000 sats bis 100 BTC oder mehr.
- **F6** (critical, segment 20): “Der größte wurde … ausgegeben wie der kleinste” reads as a comparison of individual coins, not of turnover across bands. “Alter bei der Ausgabe” can also be read as age at issuance rather than age when spent.  
  Proposed fix: Über den gesamten Zeitraum stieg die Umschlagshäufigkeit mit der Größe der acht Bänder: Bitcoin im größten Band wurde etwa 39-mal so häufig ausgegeben wie Bitcoin im kleinsten. Je größer die Coins, desto jünger waren sie im Allgemeinen, als sie ausgegeben wurden: Coins ab 10 BTC waren dann im Schnitt etwa eine Woche alt, die kleinsten etwa drei Monate.
- **F7** (critical, segment 23): “Der Abstand schloss sich” can mean that the gap disappeared. The finding is that it narrowed.  
  Proposed fix: Jahr für Jahr: Die Umschlagshäufigkeit der mittleren Größenbänder sank, der Abstand wurde kleiner
- **F8** (major, segment 24): “Dunklere Zellen sind schneller” assigns speed to cells instead of saying what their shading encodes.  
  Proposed fix: Dunklere Zellen stehen für eine höhere Umschlagshäufigkeit.
- **F9** (major, segment 25): “Dunklere Zellen sind schneller” does not identify the encoded measure, and “verblassen die mittleren Größen” assigns the color change to the sizes rather than their cells.  
  Proposed fix: Dunklere Zellen stehen für eine höhere Umschlagshäufigkeit. … Ab 2020 werden die Zellen der mittleren Größenbänder (0,01 bis 1 BTC) heller, während die Zellen der kleinsten Größenbänder etwas dunkler werden.
- **F10** (major, segment 37): The repeated alt text “Dunklere Zellen sind schneller” does not identify the encoded measure, and “verblassen die mittleren Größen” assigns the color change to the sizes rather than their cells.  
  Proposed fix: Dunklere Zellen stehen für eine höhere Umschlagshäufigkeit. … Ab 2020 werden die Zellen der mittleren Größenbänder (0,01 bis 1 BTC) heller, während die Zellen der kleinsten Größenbänder etwas dunkler werden.
- **F11** (major, segment 49): “Dasselbe Vielfache an Geschwindigkeit” does not clearly convey that each step multiplies turnover by roughly the same factor.  
  Proposed fix: Mit jeder dunkleren Farbstufe steigt die dargestellte Umschlagshäufigkeit ungefähr um denselben Faktor.
- **F12** (critical, segment 53): “2023–25 [ist] weit kleiner” and “zwischen dem höchsten und dem niedrigsten Zeitraum” leave the comparison attached to the periods themselves. The roughly 6-to-11 multiple compares the largest and smallest estimated turnover gaps across periods.  
  Proposed fix: Die beiden früheren Zeiträume tauschen die Reihenfolge, aber bei beiden Berechnungsweisen ist der Abstand zwischen den Größenbändern 2023–25 viel kleiner. Selbst wenn man berücksichtigt, wie stark einzelne Monate diese Werte verschieben können, beträgt das Verhältnis des größten zum kleinsten periodenspezifischen Abstand weiterhin etwa das 6- bis 11-Fache.
- **F13** (critical, segment 74): “Dass sich diese Größe stark verändert hat” says that the coin size changed. The dots show changes in turnover for a fixed size band. “Jede Stufe … vervielfacht” also leaves the scale explanation incomplete.  
  Proposed fix: <b>So lesen Sie das:</b> Jede Zeile steht für ein Größenband. Jeder Punkt zeigt dessen Umschlagshäufigkeit in einem Zeitraum. Weit auseinanderliegende Punkte zeigen, dass sich die Umschlagshäufigkeit dieses Bands stark verändert hat. Die Skala steigt in multiplikativen Schritten: 1, 3, 10, 30, 100. In 2023–25 (dunkle Punkte) liegen die Umschlagshäufigkeiten der Größenbänder deutlich näher beieinander als zuvor.
- **F14** (critical, segment 78): “Die ausgegebenen existierten im Schnitt 0,7 Tage” leaves it unclear whether the age refers to all spent coins of 100 BTC or more or only the spent coins of 10.000 BTC or more.  
  Proposed fix: Die ausgegebenen Coins ab 10.000 BTC waren zum Zeitpunkt, an dem sie ausgegeben wurden, im Schnitt 0,7 Tage alt. Das ist ein einfacher Durchschnitt über diese Coins und sagt daher nicht, wie viele davon innerhalb eines Tages ausgegeben wurden.
- **F15** (critical, segment 93): “Im eigenen Bestand … schwer bestimmen” obscures that the records cannot pin down the holdings denominator for these coins. “Die Hälfte der Ausgaberate … ausmachen” then suggests an additive share of the rate instead of a reduction in the rate when both spending and holdings are removed.  
  Proposed fix: Bei Coins, die innerhalb von Stunden erneut ausgegeben werden, lässt sich der von ihnen gehaltene Bitcoin-Bestand anhand von Aufzeichnungen mit Wochen- und Monatsauflösung nur schwer bestimmen. Auf diese Coins entfiel also mehr als die Hälfte des ausgegebenen Bitcoin-Betrags. Die Daten können aber nicht belegen, dass die Umschlagshäufigkeit in diesem Zeitraum ohne diese Coins um mindestens die Hälfte gesunken wäre.
- **F16** (critical, segment 95): “Die Coin-Größen [näherten] sich einander an” suggests that the sizes themselves converged. The comparison is between the turnover rates of fixed bands.  
  Proposed fix: Nach 2022 näherten sich die Umschlagshäufigkeiten der Größenbänder einander an, und zwar nicht nur bei den größten Coins.
- **F17** (major, segment 96): “Große und kleine Coins näherten sich an” does not say what converged and can be read as a change in coin size.  
  Proposed fix: Die Umschlagshäufigkeiten großer und kleiner Coins näherten sich an
- **F18** (critical, segment 98): “Der angepasste Abstand zwischen oben und unten” does not identify the reported multiples as a ratio of fitted turnover rates for the largest and smallest bands.  
  Proposed fix: Die Linien nähern sich 2023–25 an: Das anhand der Trendlinie geschätzte Verhältnis der Umschlagshäufigkeit des größten zu der des kleinsten Größenbands beträgt das 54-Fache, das 38-Fache und schließlich das 6,5-Fache.
- **F19** (critical, segment 107): “Angepasster Abstand zwischen oben und unten” can read as an adjusted chart distance rather than a fitted ratio between the extreme size bands.  
  Proposed fix: Aus der Trendlinie geschätztes Verhältnis der Umschlagshäufigkeit des größten zu der des kleinsten Größenbands: 54× in 2014–19, 38× in 2020–22, 6,5× in 2023–25.
- **F20** (critical, segment 108): The repeated alt text “der angepasste Abstand zwischen oben und unten” does not identify the reported multiples as a ratio of fitted turnover rates for the largest and smallest bands.  
  Proposed fix: Die Linien nähern sich 2023–25 an: Das anhand der Trendlinie geschätzte Verhältnis der Umschlagshäufigkeit des größten zu der des kleinsten Größenbands beträgt das 54-Fache, das 38-Fache und schließlich das 6,5-Fache.
- **F21** (critical, segment 117): “Angepasster Abstand zwischen oben und unten” does not say what the three multiples compare or that they are fitted.  
  Proposed fix: Aus der Trendlinie geschätztes Verhältnis der Umschlagshäufigkeit des größten zu der des kleinsten Größenbands: 54×, 38×, 6,5×.
- **F22** (critical, segment 120): “Wuchs … um etwa das 2,7- bis 4,6-Fache” can mean that this multiple was added to the original stock. The English gives the new level as a multiple of the old one. “Das erklärt” also risks casting an accounting contribution as a causal explanation, which the preceding sentence rules out.  
  Proposed fix: Bei Coins von 0,001 bis 1 BTC stieg der gehaltene Betrag auf etwa das 2,7- bis 4,6-Fache. In der Aufschlüsselung entfällt darauf etwa die Hälfte oder mehr des Rückgangs ihrer Umschlagshäufigkeit.
- **F23** (critical, segment 122): “Sie zeigt also, dass es keine Rückkehr zur aktiven Phase gab” reads as ruling out a return altogether. The check shows no return in the measured rate for the period, and explicitly cannot rule out a short burst.  
  Proposed fix: Die Prüfung war leicht zu bestehen: Der Wert für 2023–25 lag bereits weit unter der Schwelle. Die Prüfung zeigt damit nur, dass die gemessene Rate nicht wieder das Niveau der aktiven Phase erreichte; sie prüft das Muster nicht erneut.
- **F24** (major, segment 125): “Was bis zum Test zurückgehalten wurde” can refer to the computed value of 18,0 rather than to the underlying 2026 data.  
  Proposed fix: Lollipop-Diagramm der jährlichen Umschlagshäufigkeit von Coins ab 100 BTC: 43,7 in 2014-19, 74,4 in 2020-22, 16,8 in 2023-25 und 18,0 für 2026 bis zum 8. Dezember. Die Daten für 2026 wurden bis zum Test zurückgehalten.
- **F25** (major, segment 128): In the repeated alt text, “was bis zum Test zurückgehalten wurde” can refer to the computed value of 18,0 rather than to the underlying 2026 data.  
  Proposed fix: Lollipop-Diagramm der jährlichen Umschlagshäufigkeit von Coins ab 100 BTC: 43,7 in 2014-19, 74,4 in 2020-22, 16,8 in 2023-25 und 18,0 für 2026 bis zum 8. Dezember. Die Daten für 2026 wurden bis zum Test zurückgehalten.
- **F26** (major, segment 135): “Wer ein Größenband hält oder warum es sich bewegt” treats a classification band as something a person holds or moves. The limitation concerns the coins in the band.  
  Proposed fix: Wir können nicht sagen, wer die Coins eines Größenbands hält oder warum diese Coins bewegt werden, und wir versuchen nicht, jemanden zu identifizieren.
- **F27** (major, segment 141): “Das könnten auch … sein” leaves the listed mechanisms without a clear referent. They are additional possible explanations for the narrowing, not alternatives for what the middle-sized coins are.  
  Proposed fix: Der kleinere Abstand könnte auch auf Standardeinstellungen von Wallets bei Coin-Auswahl und Wechselgeld, Batching, Konsolidierung (das Zusammenführen vieler kleiner Coins zu einem) oder Preisbewegungen zurückgehen, die Beträge über die Grenzen der festen Bitcoin-Größenbänder hinweg verschieben.
- **F28** (major, segment 144): “Geschätzte Akteure” can mean esteemed actors, not actors inferred from data. “Arbeitsguthaben” obscures the contrast with balances for making payments. “Große Scheine … gehalten werden” can mean physically large notes and shifts the 2019 comparison into the present.  
  Proposed fix: Use “wobei Banknoten mit hohem Nennwert häufig als Ersparnisse gehalten wurden”, “Guthaben für laufende Zahlungen von Ersparnissen zu unterscheiden” and “dass aus den Daten abgeleitete Akteure mit mehr Coins diese schneller bewegten”.
- **F29** (critical, segment 147): “Sie begrenzt auch, wie viel … beruht” sounds as if the study limits the effect itself. The study places an upper bound on the possible contribution.  
  Proposed fix: Sie gibt außerdem eine Obergrenze dafür an, in welchem Ausmaß die allergrößten Coins zum Höhepunkt 2020–22 beitrugen.
- **F30** (major, segment 155): “Unspent transaction output” leaves the technical definition in English even though “Output” and “Transaktion” have fixed German forms. A German reader should be able to see that this is a transaction output that has not yet been spent.  
  Proposed fix: (Technisch: ein noch nicht ausgegebener Transaktions-Output.)
- **F31** (critical, segment 160): “Coins von 10.000 BTC” reads as exactly 10.000 BTC. The question refers back to the cohort of coins of 10.000 BTC or more.  
  Proposed fix: Waren die Coins ab 10.000 BTC damals unwichtig?
- **F32** (critical, segment 165): “Vorab festgelegten Code-Läufen” says that the runs were fixed in advance. The English says that the code used in the runs was fixed in advance.  
  Proposed fix: Nein. Die veröffentlichten Zahlen stammen aus Läufen mit Code, der vorab festgelegt wurde.
- **F33** (major, segment 173): “Jeder Befund … erneut ausgeführt” assigns rerunning to a finding rather than to the analysis that produced it.  
  Proposed fix: <b>So wird die Forschung durchgeführt.</b> <a href="/methods/">Unsere Methoden: wie wir jeden Befund testen, die zugehörige Analyse erneut ausführen und den Befund prüfen.</a>
- **F34** (critical, segment 183): “Angepasstes Verhältnis zwischen oben und unten” does not name the bands or say that the ratio comes from a fit. “Coins, die mit 10.000 BTC oder mehr erzeugt wurden” can mean that this amount was used to create them, rather than that this was their value at creation.  
  Proposed fix: For H2, use “das aus der Trendlinie geschätzte Verhältnis der Umschlagshäufigkeit des größten zu der des kleinsten Größenbands (exp(7 × Steigung von ln(Umschlagshäufigkeit) über b1–b8))”. For H3, use “das Entfernen von Coins, die bei ihrer Erzeugung einen Betrag von mindestens 10.000 BTC hatten”.
- **F35** (critical, segment 185): “An untersuchten Daten” omits “bereits,” which is material to the distinction between prior exploration and held-out confirmation. “Konstruktion, Gefälle bleibt bestehen” does not identify the adjustment as accounting for transaction construction.  
  Proposed fix: Use “H1 und H2 sind daher vorab festgelegte Prüfungen an bereits untersuchten Daten, keine Bestätigung mit zurückgehaltenen Daten” and “P009b (Transaktionsaufbau: Das Altersgefälle bleibt bestehen, wenn der Transaktionsaufbau berücksichtigt wird)”.
- **F36** (critical, segment 188): “Keine wirtschaftlichen Übertragungen” can read as saying that economic transfers are excluded. The measure counts all coin movement and does not distinguish economic transfers from other movements.  
  Proposed fix: <b>Gemessen werden Coin-Bewegungen, nicht wirtschaftliche Übertragungen als solche:</b> Die Umschlagshäufigkeit schließt Übertragungen zwischen den Wallets eines Inhabers, Wechselgeld-Outputs und Konsolidierung ein.
- **F37** (major, segment 189): “Misst ihre Größe” in a passage about coin size can be read as measuring the size of the coins. P009c quantifies the previously discovered activity and checks its robustness.  
  Proposed fix: P009c misst das Ausmaß dieser Aktivität und prüft, wie robust der Befund ist; entdeckt wurde die Aktivität damit nicht.
- **F38** (major, segment 197): “Um die Konstruktion bereinigte” does not identify what the analysis adjusted for and can suggest the construction of the coins rather than that of the transactions.  
  Proposed fix: Der unter Berücksichtigung des Transaktionsaufbaus geschätzte Altersabstand sank vom 9,63-Fachen in 2014–2022 auf das 1,98-Fache in 2023–2025 (Verhältnis 0,21, 95-%-Intervall 0,15–0,30).
- **F39** (critical, segment 200): “Angepasstes Umschlagsverhältnis zwischen oben und unten” does not identify the statistic as the ratio of fitted turnover rates for the largest and smallest bands.  
  Proposed fix: Das aus der Trendlinie geschätzte Verhältnis der Umschlagshäufigkeit des größten zu der des kleinsten Größenbands betrug 53,9 (2014–19), 38,5 (2020–22) und 6,5 (2023–25); max ÷ min 8,3 (5,9–11,3).
- **F40** (critical, segment 201): “54 % des ausgegebenen Werts von 100+ BTC” does not clearly identify the denominator as all Bitcoin spent from the 100+ BTC band. “Mit 10.000 BTC oder mehr erzeugte” suggests a creation input rather than the coin's amount, and “Coin-gewichtet” does not make clear that each spent coin gets equal weight.  
  Proposed fix: Auf Coins, die bei ihrer Erzeugung mindestens 10.000 BTC umfassten, entfielen 54 % des Bitcoin-Betrags, der 2020–22 aus Coins ab 100 BTC ausgegeben wurde (mittleres Alter: 0,7 Tage, jeder ausgegebene Coin gleich gewichtet);
- **F41** (major, segment 204): “Bei der Ausgabe” can mean at issuance, and “Coin-gewichtet” does not make clear that each spent coin, rather than each sat, gets equal weight.  
  Proposed fix: Wert-Umschlagshäufigkeit pro Jahr; mittleres Alter der Coins zum Zeitpunkt, an dem sie ausgegeben wurden, in Tagen (jeder ausgegebene Coin gleich gewichtet).
- **F42** (major, segment 207): As a standalone column header, “Mittleres Alter bei der Ausgabe” can be read as age at issuance rather than age when spent. The same standalone label recurs in segments 255 and 331.  
  Proposed fix: Mittleres Alter der Coins zum Zeitpunkt, an dem sie ausgegeben wurden, 2014–19 / 2020–22 / 2023–25. Use the same wording without the periods in segments 255 and 331, keeping the link and version span in segment 331.
- **F43** (critical, segment 228): “Untere 95-%-Grenze der Umschlagshäufigkeit b8 ÷ b1” can attach the interval to a turnover rate. The threshold applies to the lower bound of the ratio of the two rates.  
  Proposed fix: H1 Größengefälle 2014–2025: untere 95-%-Grenze des Verhältnisses der Umschlagshäufigkeiten b8 ÷ b1 ≥ 2 und Spearman ρ ≥ 0,7
- **F44** (critical, segment 231): “Unterscheidet sich … um ≥ 2” reads as an absolute difference of at least 2. The criterion is a factor of at least 2, assessed using the lower bound of max ÷ min.  
  Proposed fix: H2 Zeitabhängigkeit: Das aus der Trendlinie geschätzte Verhältnis der Umschlagshäufigkeit des größten zu der des kleinsten Größenbands (exp(7 × Steigung von ln(Umschlagshäufigkeit) über b1–b8)) unterscheidet sich zwischen den Zeiträumen mindestens um den Faktor 2 (untere 95-%-Grenze von max ÷ min).
- **F45** (critical, segment 234): “Mit 10.000 BTC oder mehr erzeugten Coins” leaves it unclear whether the threshold is based on the amount used to create a coin or the amount of the newly created coin. The test uses the latter.  
  Proposed fix: H3 Empfindlichkeit gegenüber Extrem-Coins: Das Entfernen von Coins, die bei ihrer Erzeugung mindestens 10.000 BTC umfassten, senkt die b8-Umschlagshäufigkeit 2020–22 an der konservativen Bestandsgrenze um ≥ 50 %; nicht gestützt, wenn selbst die andere Grenze einen Rückgang von &lt; 50 % ergibt.
- **F46** (critical, segment 240): “Mit 10.000 BTC oder mehr erzeugt” obscures the cohort definition. “1.000-Block-Behälter” does not convey the resolution of the creation date, and “Coin-gewichtet” does not clearly indicate equal weighting per spent coin.  
  Proposed fix: Use “Für Coins, die bei ihrer Erzeugung mindestens 10.000 BTC umfassten, ist der ausgegebene Betrag monatsgenau bekannt. Ihr Bestand lässt sich nur eingrenzen, weil die Aufzeichnungen der gesamten Blockchain die Erzeugung nur einem Intervall von 1.000 Blöcken und das Ausgeben nur einem Monat zuordnen.” Use “mittleres Alter zu dem Zeitpunkt, an dem die Coins ausgegeben wurden (jeder ausgegebene Coin gleich gewichtet): 31, 0,7 und 19 Tage”.
- **F47** (critical, segment 241): “Keine endliche obere Umschlagshäufigkeit” does not state that there is no finite upper bound on turnover. That distinction is the substance of the correction.  
  Proposed fix: Die Ausgabe des eingefrorenen Laufs bleibt unverändert erhalten; data/p009c_correction.json hält die korrigierten maschinenlesbaren Werte fest und stellt klar: Bei einem nicht positiven Restbestand gibt es keine endliche Obergrenze für die Umschlagshäufigkeit; es ergibt sich daraus keine negative Umschlagshäufigkeit.
- **F48** (major, segment 244): “1.000-Block-Behälter” and “innerhalb eines Behälters” obscure the time-binning method that inflated the stock. “Grenzen zu den größten Coins” also leaves unclear what was bounded.  
  Proposed fix: Diese Aufzeichnungen setzen den Erzeugungszeitpunkt jedes Coins auf den Beginn des jeweiligen Intervalls von 1.000 Blöcken. Coins, die im selben Intervall erzeugt und erneut ausgegeben wurden, scheinen deshalb bis zu etwa eine Woche zum Bestand zu gehören. … Die Studie verwendet die Tagestabelle für die Umschlagshäufigkeit und die Kohortenaufzeichnungen nur, um den Bestand der größten Coins einzugrenzen.
- **F49** (critical, segment 250): “Der Ausgabe bei Block 979.414” can mean issuance in that block rather than total issuance through that block. “Kein negativer Band-Tag” does not say that the stock must be nonnegative on every day in every band.  
  Proposed fix: T0: Der rekonstruierte Bestand liegt zwischen 99,9 % und 100 % der bis einschließlich Block 979.414 insgesamt ausgegebenen Bitcoin-Menge, und an keinem Tag ist der Bestand eines Größenbands negativ; andernfalls Abbruch. Bestanden (99,9996 %).
- **F50** (critical, segment 283): “Ein interner Nachweis” casts an internal record as proof. “1-zu-100-Explorationsstichprobe” can mean odds of 1 to 100 rather than one transaction in every 100.  
  Proposed fix: Use “Per Commit eingefroren (eine interne Aufzeichnung)” and “für jede Nicht-Coinbase-Transaktion außerhalb der Explorationsstichprobe von 1 aus 100 Transaktionen”.
- **F51** (major, segment 296): “Gefälle übersteht die Konstruktion” is a literal rendering that does not convey the pre-set outcome: the age gradient remains after accounting for transaction construction.  
  Proposed fix: Vorab festgelegte Ergebnisklasse: <b>Das Altersgefälle bleibt bestehen, wenn der Transaktionsaufbau berücksichtigt wird</b>.
- **F52** (critical, segment 298): “Sie begrenzt auch, wie viel … beruht” makes the study sound as if it limits the contribution itself, rather than estimating an upper bound.  
  Proposed fix: Sie gibt außerdem eine Obergrenze dafür an, in welchem Ausmaß die allergrößten Coins zum Höhepunkt 2020–22 beitrugen.
- **F53** (critical, segment 299): “Um das Fünf- bis Zehnfache überzeichnen” can mean an excess of five to ten times on top of the true value, rather than a reported value five to ten times as high. “Eigen-Umwälzung” also obscures that Coin Metrics classifies these movements as internal reshuffling.  
  Proposed fix: Schätzt, dass allein Wechselgeld-Outputs dazu führen können, dass der Übertragungswert mit dem Fünf- bis Zehnfachen seines tatsächlichen Werts angesetzt wird, und behandelt Coins, die innerhalb von etwa einer Stunde erneut gesendet werden, als interne Umschichtungen desselben Akteurs.
- **F54** (critical, segment 300): “Per Zeitstempel gesicherte Protokolle” implies that timestamping secures the protocols. The English says only that they were timestamped.  
  Proposed fix: <span class="lt">Forschungsmaterialien, Code und Daten</span><span class="ld">Die Daten, der Code, die mit Zeitstempeln versehenen Protokolle und alle Prüfungen mit unseren Antworten sowie die Zitierweise dieser Studie.</span>
- **F55** (critical, segment 308): “Ein interner Nachweis” gives the commit stronger evidentiary status than “an internal record.” The source distinguishes that record from the later Bitcoin timestamp.  
  Proposed fix: Prüfung des Transaktionsaufbaus P009b per Commit eingefroren (eine interne Aufzeichnung), bevor die Bestätigungsdaten erhoben wurden, und auf Bitcoin mit einem Zeitstempel versehen, während der Lauf noch Daten erhob und bevor sein Ergebnis geöffnet wurde; einmal ausgeführt
- **F56** (major, segment 309): “Gefälle übersteht die Konstruktion” does not convey the named outcome of the transaction-construction check.  
  Proposed fix: Erledigt (12. Dezember 2026, 19:08 UTC): Das Altersgefälle bleibt bestehen, wenn der Transaktionsaufbau berücksichtigt wird
- **F57** (critical, segment 316): “Kein Ersatz für ein bestätigendes Ergebnis” says the file cannot substitute for confirmation. The disclosure is that the correction is not itself a new confirmatory result replacing the frozen result.  
  Proposed fix: Korrekturvermerk zur maschinenlesbaren Ausgabe von P009c (data/p009c_correction.json): eine gesonderte Datei, kein neuer Lauf und kein neues Bestätigungsergebnis, das das ursprüngliche Ergebnis ersetzt.
- **F58** (major, segment 319): “Jeder Befund beantwortet” uses the label for a research finding where the source refers to points raised by the external review. The glossary calls these “Anmerkungen.”  
  Proposed fix: Erledigt (10.–11. Dezember 2026); externe KI-Prüfung dieser Version (12. Dezember 2026), jede Anmerkung wurde beantwortet
- **F59** (major, segment 333): “Ob sie die Schlussfolgerung betrifft” asks whether a revision concerns the conclusion. The log discloses whether the revision affects it.  
  Proposed fix: Jede Änderung an dieser Studie nach der Veröffentlichung, mit Grund und der Angabe, ob sie sich auf die Schlussfolgerung auswirkt.
- **F60** (major, segment 338): “Betrifft die Schlussfolgerung?” asks whether the change relates to the conclusion, not whether it affects the conclusion.  
  Proposed fix: Wirkt sich die Änderung auf die Schlussfolgerung aus?
- **F61** (major, segment 349): “Zitate korrigiert” says quotations were corrected. The revision corrected bibliographic references, specifically authors and titles.  
  Proposed fix: Quellenangaben korrigiert:

## Could not verify

- The rendered chart and table contents outside the supplied segments were not available; the review covers the supplied labels, captions and alt text.
- The supplied material does not establish whether the link text in segment 172 is the destination page's official title or descriptive navigation text. The glossary's bilingual-title rule applies if it is an official title.

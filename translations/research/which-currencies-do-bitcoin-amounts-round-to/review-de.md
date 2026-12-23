# Translation review: /de/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `040d8bd8e5f9912e2d0c6084cee16880f2f93a6c694b9bf3aa72495e28af1881`; 23788 tokens in, 11818 out; about $0.17.

Segments reviewed this round: [2, 7, 12, 15, 17, 24, 27, 33, 39, 46, 52, 53, 56, 61, 66, 83, 89, 90, 95, 105, 106, 118, 120, 126, 127, 129, 133, 138, 139, 141, 145, 158, 160, 186, 193, 199, 297, 299, 300, 301, 304, 305, 307, 311, 318, 330, 332, 344, 349, 364, 365, 366, 369, 370, 373, 397, 405, 414, 420] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The German needs to distinguish the estimated excess from the observed count, the exchange rate and the value of the currency itself. It also needs to state the secondary-result rule accurately and clarify what was excluded from the analysis.

## Findings

- **F1** (major, segment 7): “Den Dollar fanden wir deutlich” makes the dollar itself the object of the finding. The English says the dollar pattern was clear.  
  Proposed fix: Beim US-Dollar war das Muster klar: Von je 100 Beträgen unter 10.000 $ entfielen etwa 2,7 mehr auf runde Dollarwerte, als anhand der benachbarten Werte zu erwarten war.
- **F2** (critical, segment 27): “Je 100 Beträge lagen bei runden Dollarbeträgen um 2,57 mehr” does not clearly say that 2.57 is an excess count per 100 Bitcoin amounts, not a difference in dollar value. “Also gar kein Plus” should apply explicitly to the yen and pound only.  
  Proposed fix: Balkendiagramm zu Bitcoin-Beträgen unter 10.000 $, 2023 bis November 2026. Je 100 Beträge entfielen 2,57 mehr auf runde Dollarwerte, als anhand der benachbarten Werte zu erwarten war. Beim Euro betrug die Differenz 0,19, beim Yuan 0,15 (zu wenig für eine sichere Aussage). Beim Yen (−0,01) und beim Pfund (−0,09) gab es keinen Überschuss.
- **F3** (critical, segment 33): “Je 100 Beträge lagen bei runden Dollarbeträgen um 2,57 mehr” does not clearly say that 2.57 is an excess count per 100 Bitcoin amounts, not a difference in dollar value. “Also gar kein Plus” should apply explicitly to the yen and pound only.  
  Proposed fix: Balkendiagramm zu Bitcoin-Beträgen unter 10.000 $, 2023 bis November 2026. Je 100 Beträge entfielen 2,57 mehr auf runde Dollarwerte, als anhand der benachbarten Werte zu erwarten war. Beim Euro betrug die Differenz 0,19, beim Yuan 0,15 (zu wenig für eine sichere Aussage). Beim Yen (−0,01) und beim Pfund (−0,09) gab es keinen Überschuss.
- **F4** (major, segment 89): “Nimmt ihre Zahl … zu” makes the question specifically about the raw count. The English “growing” leaves open how the increase is measured.  
  Proposed fix: Folgt die Häufigkeit runder Dollarbeträge den Wechselkursschwankungen des Dollars? Treten solche Beträge zum Beispiel häufiger auf, wenn der Dollar stärker wird?
- **F5** (major, segment 90): “Wie viel der Dollar-Muster” refers to multiple patterns. The English asks what share of one observed dollar pattern comes from these services.  
  Proposed fix: Wie viel vom Dollar-Muster geht auf Zahlungsdienste zurück, die auf Dollar lautende Rechnungen in Bitcoin umrechnen?
- **F6** (critical, segment 106): “Nicht unbedingt bezahlt” can mean that the coins themselves were not necessarily paid for. The limitation is that moving them on the blockchain does not necessarily constitute a payment.  
  Proposed fix: früher ausgegeben (das heißt: auf der Blockchain bewegt, nicht unbedingt als Zahlung)
- **F7** (critical, segment 120): “Die Untergrenze von 1.000 sats … aus den nutzbaren Breiten herausgenommen” reads as removal of the boundary itself. The eligible range includes 1,000 sats; what is excluded from usable widths is the region below that floor.  
  Proposed fix: erwartete Zahl im Nahband = Zahl in den Hintergrundbändern × Verhältnis der nutzbaren Breiten; bei den nutzbaren Breiten bleiben Bereiche unter 1.000 sats und bei Nicht-Dollar-Währungen zusätzlich Bereiche innerhalb von 5 % um einen runden Dollarbetrag unberücksichtigt (aus dem Datenpool dieser Währungen werden außerdem Vielfache von 0,001 BTC entfernt).
- **F8** (critical, segment 120): “Der Euro … erreicht sie; keine andere Zelle erreicht sie” makes “sie” refer unambiguously to the 0.1-percentage-point floor. The English “meets it” is ambiguous in isolation, but the stated results show that the yuan also exceeds the floor and fails the comparison-rate check. Only the euro meets the full rule.  
  Proposed fix: Die Kriterien erfüllt der Euro unter 10 Tsd. $ in 2023–26 (0,19 Prozentpunkte, 95-%-Intervall 0,12 bis 0,27); keine andere Zelle erfüllt sie.
- **F9** (major, segment 126): “Der Dollar-Wert (H1)” can mean the value of the dollar or a value converted to dollars. H1 repeats a measure of the excess at round dollar amounts, not a measure of the dollar's value.  
  Proposed fix: Für H1 haben wir den Überschuss bei runden Dollarbeträgen auf derselben Blockchain erneut gemessen, diesmal mit einem verfeinerten Schätzverfahren und anhand aller Outputs statt nur anhand einfacher Transaktionen. Die frühere Messung wurde in <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Wird irgendetwas in Bitcoin bepreist, oder alles in Dollar?] veröffentlicht. Die erneute Messung ist daher eine Konsistenzprüfung, kein neuer Beleg.
- **F10** (major, segment 297): “Obergrenze über der Untergrenze” can be read as a comparison between the upper and lower endpoints of the same interval. The comparison is between the interval's upper endpoint and the minimum effect threshold.  
  Proposed fix: „Intervallobergrenze über dem Schwellenwert“ kennzeichnet Zellen, in denen sich ein Muster in Höhe des Schwellenwerts nicht ausschließen lässt.
- **F11** (major, segment 301): “Er ist daher nicht von Placebos zu unterscheiden” leaves “er” pointing to the yuan itself or to the immediately preceding comparison estimate. The conclusion is about the estimate obtained with the real yuan rate.  
  Proposed fix: <b>Der Yuan, 2023–26, unter 10.000 $:</b> Der Schätzwert beträgt 0,15 Punkte. Drei der 16 Vergleichskurse liefern einen mindestens ebenso hohen Wert. Der mit dem tatsächlichen Yuan-Kurs ermittelte Wert lässt sich daher nicht von den Vergleichswerten unterscheiden.
- **F12** (critical, segment 318): “Der Wert des Dollars lag … zwischen 1,9 % und 3,2 %” attributes the range to the dollar's value rather than to the annual excess of Bitcoin amounts at round dollar values. “Kein Ausreißer eines einzelnen Jahres” also obscures the point that the pattern appeared in more than one year.  
  Proposed fix: Der Überschuss bei runden Dollarbeträgen lag in jedem Jahr von 2020 bis 2026 zwischen 1,9 % und 3,2 %. Das Muster war also nicht auf ein einzelnes Jahr beschränkt.
- **F13** (major, segment 330): “Behandelt Beträge, die in Dollar rund sind, bei den anderen Währungen gesondert” could mean that those amounts were analyzed as a separate group. The study instead sets them aside when counting round amounts for the other currencies.  
  Proposed fix: Diese Studie liefert einen solchen Test für 2020 bis 2026 und klammert Beträge, die in Dollar rund sind, aus den Zählern der anderen Währungen aus.
- **F14** (critical, segment 344): “Der echte Wert des Euro, 0,19 %” makes the statistic sound like a value of the euro itself. “Rechts von allen 16 seiner erfundenen Kurse” then compares that statistic to exchange rates rather than to the estimates obtained with those rates. The same ambiguity affects the yuan, yen and pound comparisons.  
  Proposed fix: Der mit dem tatsächlichen Euro-Kurs ermittelte Wert von 0,19 % liegt knapp rechts von den Ergebnissen aller 16 erfundenen Vergleichskurse. Die 0,15 % beim Yuan liegen innerhalb der Spanne seiner Vergleichswerte (drei davon sind mindestens ebenso hoch), die −0,01 % beim Yen ebenfalls innerhalb seiner Vergleichsspanne. Die −0,09 % beim Pfund liegen unter allen 16 Vergleichswerten.
- **F15** (critical, segment 364): “Der Wert des Dollars” and “das 13-Fache des Euro” can be read as statements about the currencies' values. The percentages and the factor of about 13 refer to the estimated excess at round values in each currency.  
  Proposed fix: (Der Überschuss bei runden Dollarbeträgen beträgt 2,7 % für 2020 bis 2026 und 2,57 % für den späteren Zeitraum.) Alle fünf Währungen sind für 2023 bis November 2026 dargestellt, weil sich für diesen Zeitraum der Überschuss für jede von ihnen messen lässt. Der Überschuss beim Dollar ist in diesem Zeitraum etwa 13-mal so groß wie beim Euro.
- **F16** (critical, segment 366): “Den Anteil der runden Beträge, der über dem … erwarteten Anteil liegt” can mean a fraction of the round amounts, or merely a share that exceeds the expectation. Each dot measures the difference between the observed and expected shares of all amounts in the chart's scope.  
  Proposed fix: Jeder Punkt zeigt für ein Jahr die Differenz zwischen dem beobachteten und dem durch Zufall erwarteten Anteil runder Beträge. Bei runden Dollarbeträgen lag diese Differenz in jedem Jahr von 2020 bis 2026 zwischen 1,9 % und 3,2 %, mit einem Rückgang 2024.
- **F17** (critical, segment 369): “Große Beträge … neigen” turns a finding from an earlier study into a present-tense tendency. “Zu den eigenen runden Einheiten von Bitcoin” also blurs the distinction between round numerical values and units of measurement.  
  Proposed fix: Sie stellte fest, dass große Beträge eher auf runde Werte in Bitcoin fielen.
- **F18** (major, segment 370): “Das Bündeln mehrerer Zahlungen” narrows batching to payments. The English names a transaction-construction mechanism without classifying the batched transfers as payments.  
  Proposed fix: das Bündeln mehrerer Übertragungen in einer Transaktion (Batching)
- **F19** (major, segment 373): “Beim etwa 13-Fachen des Euro” leaves the comparison quantity unstated, and “hebt sich der Euro … von seinen erfundenen Kursen ab” compares the currency itself with exchange rates. Both sentences concern the excess at round amounts and the estimates obtained with comparison rates.  
  Proposed fix: Der Überschuss bei runden Dollarbeträgen war 2023 bis 2026 etwa 13-mal so groß wie der entsprechende Überschuss beim Euro. […] In den 99 % der Daten außerhalb der Entdeckungsstichprobe liegt der nach der vorab festgelegten Regel ermittelte Euro-Wert für 2023 bis 2026 über den Werten der erfundenen Vergleichskurse, aber nur knapp.
- **F20** (major, segment 420): “Abzüglich des Zufalls” does not tell a reader what is subtracted. The measure subtracts the frequency expected by chance, not chance itself.  
  Proposed fix: <a href="/methods/measures/#round-currency-net-masked">Runde Beträge in einer Währung: beobachtete minus durch Zufall erwartete Häufigkeit (unter Berücksichtigung ausgeklammerter Bereiche)</a> <span class="muted">(Version 1)</span>
- **F32@r1** (critical, segment 157): “Was wir getestet haben, bevor wir hinsahen” puts the act of testing before inspection. The heading introduces what was specified before the confirmation data were examined.  
  Proposed fix: Welche Tests wir vor der Datensichtung festgelegt haben

## Could not verify

- Whether first-use glosses occur at the first relevant occurrence on the full German page; the supplied segments omit intervening text.
- Whether the revised label in segment 297 matches the corresponding German table label, and whether the link text in segment 420 matches the heading at the linked methods entry.

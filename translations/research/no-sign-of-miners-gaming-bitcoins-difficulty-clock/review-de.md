# Translation review: /de/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `bb89b5c90ee036b2e57370ef1a1f0399805850f72a5b6daf606e26b8e6ed8065`; 27451 tokens in, 9525 out; about $0.08.

## Verdict

Only after the fixes below. The title leaves the main finding incomplete, the description blurs a stated limitation, and several passages make the direction, interpretation, or classification of results unclear.

## Findings

- **F1** (major, segment 1): “Bitcoins Anpassung” does not identify the mining difficulty adjustment, and “kein Hinweis darauf” leaves unstated what the study found no sign of: miners acting on the temptation.  
  Proposed fix: Bitcoins Schwierigkeitsanpassung bringt Miner in Versuchung. Kein Hinweis, dass sie nachgeben
- **F2** (critical, segment 2): “Kleine oder einzelne Effekte bleiben offen” does not clearly say that small or isolated effects cannot be ruled out. The description also omits “Bitcoin” before “Miner” and replaces the next difficulty adjustment with “die nächste Schwierigkeit.”  
  Proposed fix: Kein Beleg dafür, dass Bitcoin-Miner von 2009 bis 2026 das Mining verlangsamten oder Zeitstempel verschoben, um das Mining nach der nächsten Schwierigkeitsanpassung zu erleichtern; kleine oder vereinzelte Effekte lassen sich nicht ausschließen.
- **F3** (critical, segment 26): “Um zwei Stunden nach vorne verschoben” can mean moved two hours earlier in German. The English refers to a later timestamp.  
  Proposed fix: Der Zeitstempel eines einzelnen Blocks dürfte wie bisher einen um zwei Stunden späteren Zeitpunkt angeben.
- **F4** (critical, segment 42): “Ein Test gilt als "ausgeschlossen"” makes it sound as though the test itself is excluded. The English uses shorthand for the result classification, as the decision rules in segment 172 make clear.  
  Proposed fix: Das Testergebnis lautet „ausgeschlossen“, wenn das gesamte Intervall links von der gestrichelten Linie liegt.
- **F5** (major, segment 79): “Der letzte Tag läuft in den ersten Block des nächsten Zeitraums hinein” does not clearly identify that first block as the endpoint of the last-day window, as defined in segment 184.  
  Proposed fix: Der letzte Tag reicht bis zum ersten Block des nächsten Zeitraums.
- **F6** (critical, segment 79): “Die der letzte Tag selbst nach oben zieht (+1,4 %)” can attach the number to the amount by which the fitted line is pulled up. Likewise, “abzüglich desselben Maßes aus der Zeitraummitte (+1,6 %)” can attach the number to the mid-period measure. The percentages are the results of the two comparisons, and the mid-period measure is subtracted from the last-day deviation, not from its trend.  
  Proposed fix: Dieses Profil ist deskriptiv und misst etwas anderes als der Test: Hier wird der letzte Tag mit einer Geraden durch alle vierzehn Tage verglichen, die der letzte Tag selbst nach oben zieht. Die Abweichung beträgt +1,4 %. Im Test wird die Abweichung des letzten Tages vom Trend der fünf Tage davor ermittelt. Davon wird die entsprechend berechnete Abweichung aus der Zeitraummitte abgezogen. Das ergibt +1,6 %.
- **F7** (critical, segment 86): “Die Zahlen zeigen also keine Veränderung” can be read as a finding that miners' behaviour did not change. The English says the figures do not establish that it changed.  
  Proposed fix: Aus diesen Zahlen lässt sich also nicht ableiten, dass sich das Verhalten der Miner in jüngerer Zeit geändert hat.
- **F8** (critical, segment 122): “Oder einige Pools verschoben Zeitstempel, die meisten nicht” drops the second “suppose” and can read as a report of observed pool behaviour rather than a hypothetical example.  
  Proposed fix: Oder angenommen, einige Pools hätten Zeitstempel verschoben, die meisten aber nicht.
- **F9** (major, segment 145): “Dennoch profitieren” can mean receiving some benefit even if it does not cover the cost of switching off. “Come out ahead” means the miner can be better off on net.  
  Proposed fix: In einem Modell kann sich das Abschalten für einen ausreichend großen Miner auch im Alleingang unter dem Strich lohnen.
- **F10** (major, segment 237): “Beide Hälften lesen sich bei beiden Tests als "ausgeschlossen"” makes the data halves sound as if they were excluded. The classification applies to the specified effects; the exploration half is not a second test.  
  Proposed fix: Legt man dieselben Entscheidungsregeln an, ergibt sich in beiden Hälften für beide Tests die Einstufung „ausgeschlossen“; die Explorationshälfte ist kein zweiter Test.
- **F11** (critical, segment 238): “Der mittlere Überschuss am letzten Tag […] betrug 5,1 % langsamer” does not clearly state what the 5.1% quantifies. It is the slowdown corresponding to the mean last-day excess on the H1 measure in the tested subgroup.  
  Proposed fix: In der Epoche 2018 bis 2021 (Blöcke 500.000 bis 699.999; Epochen sind durch die Blockhöhen 225.000, 500.000 und 700.000 abgegrenzt) entsprach der mittlere Überschuss am letzten Tag nach dem H1-Maß in der getesteten Hälfte einer Verlangsamung um 5,1 % (49 Zeiträume).

## Could not verify

- Whether the link text in segment 157 is the linked page’s official title or a descriptive label. The destination page was not supplied, so the bilingual title requirement could not be checked for that link.

# Translation review: /de/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8fb0ef6383c83c7c27ac0e13efa603372365bfd86dfcbdf481e41b38d5b9e0c1`; 28108 tokens in, 8233 out; about $0.07.

## Verdict

Only after the fixes below. The German title leaves the main finding unclear, and several passages obscure the direction of the timestamp shift or blur the distinction between what the study measured and what it can conclude.

## Findings

- **F1** (critical, segment 1): In “Bitcoins Anpassung reizt Miner, doch kein Hinweis darauf”, “darauf” can refer to the temptation itself. The absence of evidence concerns whether miners act on the temptation. “Anpassung” also leaves out what is adjusted.  
  Proposed fix: Bitcoins Schwierigkeitsanpassung bringt Miner in Versuchung. Kein Hinweis darauf, dass sie der Versuchung nachgeben
- **F2** (critical, segment 2): “Kleine oder einzelne Effekte bleiben offen” does not explicitly preserve the limitation that small or isolated effects cannot be ruled out. “Die nächste Schwierigkeit zu senken” also leaves the next adjustment implicit.  
  Proposed fix: Kein Beleg dafür, dass Bitcoin-Miner von 2009 bis 2026 das Mining verlangsamten oder Zeitstempel verschoben, um bei der nächsten Schwierigkeitsanpassung eine niedrigere Schwierigkeit zu erreichen; kleine oder vereinzelte Effekte lassen sich nicht ausschließen.
- **F3** (critical, segment 8): “Kaum vorverschoben” can be read as moved to an earlier time. The measured shift was toward later recorded times.  
  Proposed fix: Replace “und die aufgezeichneten Zeiten wurden kaum vorverschoben” with “und die aufgezeichneten Zeitpunkte waren nur geringfügig nach hinten verschoben”.
- **F4** (critical, segment 14): “Was sich nicht erkennen lässt” makes the limitation sound general. “What it can't see” refers to this study.  
  Proposed fix: <b>Was diese Studie nicht erfassen kann:</b> was einzelne Miner oder Pools taten, vereinzelte Manipulationen oder Effekte unterhalb der von uns festgelegten Schwellen.
- **F5** (critical, segment 26): “Um zwei Stunden nach vorne verschoben” can mean moved two hours earlier in German. The allowance described here is for a later timestamp.  
  Proposed fix: Ein um zwei Stunden später angesetzter Zeitstempel für einen einzelnen Block wäre im Normalfall weiterhin zulässig.
- **F6** (critical, segment 79): In “mit dem Trend der fünf Tage davor verglichen, abzüglich desselben Maßes aus der Zeitraummitte”, the subtraction can be read as modifying the trend. The test subtracts the mid-period measure from the result of the last-day comparison.  
  Proposed fix: Replace the clause beginning “im Test” with “im Test wird zunächst die Abweichung des letzten Tages vom Trend der fünf vorhergehenden Tage berechnet. Davon wird die entsprechend berechnete Abweichung für die Mitte des Zeitraums abgezogen (+1,6 %).”
- **F7** (critical, segment 86): “Die Zahlen zeigen also keine Veränderung” can be read as evidence that behavior stayed unchanged. The English says only that these descriptive figures do not establish a recent change.  
  Proposed fix: Aus diesen Zahlen lässt sich daher nicht ableiten, dass sich das Verhalten der Miner in jüngerer Zeit verändert hat.
- **F8** (critical, segment 122): “Oder einige Pools verschoben Zeitstempel, die meisten nicht” drops the explicit hypothetical framing and can read as a report of what pools did. “Einige” also loses the emphasis on a few pools.  
  Proposed fix: Oder nehmen wir an, einige wenige Pools hätten Zeitstempel verschoben, die meisten aber nicht.
- **F9** (critical, segment 238): “Betrug der mittlere Überschuss … 5,1 % langsamer” leaves the percentage without a clear grammatical referent. “Kein Ergebnis der Bestätigungsanalyse” suggests the value did not come from analysis of the confirmation half. It did; it is descriptive and is not a result of a confirmation test.  
  Proposed fix: Für 2018 bis 2021 (Blöcke 500.000 bis 699.999; Epochen sind durch die Blockhöhen 225.000, 500.000 und 700.000 abgegrenzt) entsprach der mittlere Überschuss am letzten Tag in der getesteten Hälfte einer Verlangsamung um 5,1 % (49 Zeiträume). Das ist ein deskriptiver Teilgruppenmittelwert ohne Intervall und ohne Test, kein Ergebnis eines Bestätigungstests: Das Protokoll prüft nur die gemeinsame Schätzung über die gesamte Bestätigungshälfte.
- **F10** (major, segment 246): “Ob Miner … langsamer minen oder Zeitstempel auf einen späteren Zeitpunkt setzen” frames the test as identifying miners’ actions. The English describes testing for a slowdown or a timestamp shift in blockchain data, without attributing either to miners.  
  Proposed fix: Unter den von uns geprüften Arbeiten fanden wir keinen auf Blockchain-Daten gestützten Test darauf, ob rund um Bitcoins Schwierigkeitsanpassungen Blöcke langsamer aufeinanderfolgten oder Zeitstempel zu späteren Zeitpunkten hin verschoben waren; diese Studie liefert einen solchen Test für jede infrage kommende Anpassung vom 30. Dezember 2009 bis 12. Dezember 2026, mit vorab festgelegten kleinsten relevanten Effekten.

## Could not verify

- Rendered chart text and table cells not included in the supplied segment list.
- Contents of linked pages, downloadable research materials, and archive copies.

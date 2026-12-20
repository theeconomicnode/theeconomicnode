# Translation review: /de/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `d7d6fedc1bf1b2bd36bd45c01b4fb7782f0d3e2b7057ee7c9c7d4e0239f0baf1`; 30850 tokens in, 10265 out; about $0.08.

## Verdict

Only after the fixes below. The German translation needs to restore what the headline and description say was tested, make the direction and basis of the timing comparisons clear, and distinguish descriptive results from confirmatory findings.

## Findings

- **F1** (major, segment 1): “Bitcoins Anpassung” does not say what is adjusted, and “kein Hinweis darauf” can refer back to the temptation itself rather than to miners acting on it.  
  Proposed fix: Bitcoins Anpassung der Mining-Schwierigkeit bringt Miner in Versuchung. Kein Hinweis, dass sie nachgeben
- **F2** (critical, segment 2): The standalone description omits Bitcoin, reduces “ease the next difficulty reset” to “die nächste Schwierigkeit zu senken,” and leaves the limitation vague with “kleine oder einzelne Effekte bleiben offen.” The English says those effects cannot be ruled out.  
  Proposed fix: Kein Beleg dafür, dass Bitcoin-Miner von 2009 bis 2026 das Mining verlangsamten oder Zeitstempel auf einen späteren Zeitpunkt setzten, um das Mining nach der nächsten Schwierigkeitsanpassung zu erleichtern. Kleine oder vereinzelte Effekte lassen sich nicht ausschließen.
- **F3** (critical, segment 8): “Kaum vorverschoben” can mean moved to an earlier time. The measured shift was toward later recorded times.  
  Proposed fix: Die Blöcke kamen nicht nennenswert langsamer, und die aufgezeichneten Zeiten lagen nur geringfügig später als erwartet.
- **F4** (major, segment 19): “Wie lange diese Blöcke gedauert haben” describes how long the blocks lasted, rather than how long it took to produce them. This is the comparison that explains how the adjustment works.  
  Proposed fix: wie lange es gedauert hat, diese Blöcke zu erzeugen
- **F5** (major, segment 22): “Das macht es zu einem ungewöhnlich klaren Ort zum Hinschauen” is a literal rendering that obscures the point: the preceding facts make Bitcoin a particularly clear case in which to examine coordination.  
  Proposed fix: Deshalb lässt sich bei Bitcoin ungewöhnlich gut untersuchen, ob sich konkurrierende Miner trotzdem koordinieren.
- **F6** (major, segment 30): In the standalone alt text, “Bestätigung” can read as a confirmed result rather than a label for the tested half. “Explorationshälfte” does not explain which data are meant, and “langsamerer letzter Tag” does not say that it was the blocks that came more slowly.  
  Proposed fix: Bitcoin-Schwierigkeitsanpassungen: Punkte und Intervalle zeigen die Schätzungen als Anteil am jeweils kleinsten relevanten Effekt. In der getesteten Hälfte der Zeiträume: Verlangsamung der Blockfolge am letzten Tag +1,6 % (−0,7 % bis +3,9 %); letzter Zeitstempel +74 s später als erwartet (+18 bis +132 s). In der zuerst untersuchten Hälfte lagen die entsprechenden Werte bei −0,8 % und −48 s. Eine gestrichelte Linie markiert 100 %.
- **F7** (major, segment 36): The duplicate alt text has the same standalone ambiguity: “Bestätigung” can be read as a result, “Explorationshälfte” leaves the data subset unexplained, and “langsamerer letzter Tag” leaves the measured quantity unclear.  
  Proposed fix: Bitcoin-Schwierigkeitsanpassungen: Punkte und Intervalle zeigen die Schätzungen als Anteil am jeweils kleinsten relevanten Effekt. In der getesteten Hälfte der Zeiträume: Verlangsamung der Blockfolge am letzten Tag +1,6 % (−0,7 % bis +3,9 %); letzter Zeitstempel +74 s später als erwartet (+18 bis +132 s). In der zuerst untersuchten Hälfte lagen die entsprechenden Werte bei −0,8 % und −48 s. Eine gestrichelte Linie markiert 100 %.
- **F8** (major, segment 42): “Ein Test gilt als ‘ausgeschlossen’” makes it sound as though the test itself was excluded. The quoted word is the classification assigned to the result under the stated rule.  
  Proposed fix: Das Testergebnis lautet „ausgeschlossen“, wenn das gesamte Intervall links von der gestrichelten Linie liegt.
- **F9** (major, segment 66): “Wie viel langsamer oder schneller die Blöcke … kamen als der eigene Trend” compares the blocks to a trend without stating the quantity the trend predicts. The caption should make the comparison clear on its own.  
  Proposed fix: Wie viel länger oder kürzer die Erzeugung der Blöcke an jedem Tag dauerte, als nach dem Trend des jeweiligen Zwei-Wochen-Zeitraums zu erwarten war, gemittelt über die 235 getesteten Zeiträume (jeder zweite Zeitraum, Dezember 2009 bis November 2026)
- **F10** (critical, segment 79): “Mit dem Trend der fünf Tage davor verglichen, abzüglich desselben Maßes” can attach the subtraction to the trend rather than to the deviation from that trend. “Läuft in den ersten Block … hinein” also obscures where the final day’s measurement ends.  
  Proposed fix: Replace “Der letzte Tag läuft in den ersten Block des nächsten Zeitraums hinein” with “Der letzte Tag endet mit dem ersten Block des nächsten Zeitraums.” Replace the clause starting “im Test wird er” with “im Test wird zunächst die Abweichung vom Trend der fünf Tage davor berechnet. Davon wird die entsprechende Abweichung aus der Mitte des Zeitraums abgezogen (+1,6 %).”
- **F11** (critical, segment 86): “Die Zahlen zeigen also keine Veränderung” can read as a finding that miners’ behavior remained unchanged. The English says these untested figures do not establish that behavior changed.  
  Proposed fix: Aus diesen Zahlen lässt sich daher nicht ableiten, dass sich das Verhalten der Miner in jüngerer Zeit verändert hat.
- **F12** (major, segment 88): “Vorwärtsverschiebung … nach Epoche” does not tell a standalone reader whether the recorded time was earlier or later than expected, or that the estimates are grouped by time span.  
  Proposed fix: Um wie viele Sekunden der letzte Zeitstempel eines Zeitraums im Mittel später lag als erwartet, nach Zeitabschnitt und im Vergleich zu den 600 Sekunden, die wir vorab als kleinste relevante Verschiebung festgelegt hatten
- **F13** (major, segment 89): “Mittlere Vorwärtsverschiebung des letzten Zeitstempels nach Epoche” leaves the direction of the shift and the role of the listed time spans unclear in the standalone alt text.  
  Proposed fix: Replace “Säulendiagramm der mittleren Vorwärtsverschiebung des letzten Zeitstempels nach Epoche” with “Säulendiagramm dazu, um wie viele Sekunden der letzte Zeitstempel eines Zeitraums im Mittel später lag als erwartet, aufgeschlüsselt nach Zeitabschnitten”.
- **F14** (major, segment 100): The duplicate alt text also leaves the direction and grouping unclear with “mittlere Vorwärtsverschiebung … nach Epoche.”  
  Proposed fix: Replace “Säulendiagramm der mittleren Vorwärtsverschiebung des letzten Zeitstempels nach Epoche” with “Säulendiagramm dazu, um wie viele Sekunden der letzte Zeitstempel eines Zeitraums im Mittel später lag als erwartet, aufgeschlüsselt nach Zeitabschnitten”.
- **F15** (major, segment 130): “Sie kann” has no clear antecedent in the German. The preceding sentence names the results, which are plural, and the nearest feminine singular noun is “Schwierigkeitsuhr.” The limitation applies to the study.  
  Proposed fix: Die Studie kann weder vereinzelte Manipulationen durch einen einzelnen Miner oder Pool noch Effekte unterhalb der vorab festgelegten Schwellen ausschließen.
- **F16** (major, segment 139): “Timen … ihre Blöcke oder Zeitstempel” is unnatural and blurs two distinct possibilities: when pools produce blocks and what times they record in them.  
  Proposed fix: Gehen einzelne Mining-Pools rund um die Anpassung alle zwei Wochen bei der zeitlichen Planung der Blockerzeugung oder beim Setzen von Zeitstempeln anders vor, ohne dass dies im netzwerkweiten Mittel sichtbar wird?
- **F17** (major, segment 236): “Beide Hälften lesen sich … als ‘ausgeschlossen’” makes the data halves sound like the things being excluded. It is the results that fall into that category; the exploration half is not a second test.  
  Proposed fix: Nach den Entscheidungsregeln fallen die Ergebnisse für beide Messgrößen in beiden Datenhälften in die Kategorie „ausgeschlossen“; die Explorationshälfte ist jedoch kein zweiter Test.
- **F18** (critical, segment 237): “Kein Ergebnis der Bestätigungsanalyse” implies that the subgroup figure did not come from the analysis of the confirmation half. It did come from that half, but it was descriptive, not a confirmatory test result.  
  Proposed fix: Das ist ein deskriptiver Teilgruppenmittelwert ohne Intervall und ohne Test, kein Ergebnis des Bestätigungstests: Das Protokoll prüft nur die gemeinsame Schätzung über die gesamte Bestätigungshälfte.
- **F19** (major, segment 245): “Ob Miner … Zeitstempel auf einen späteren Zeitpunkt setzen” recasts a test for timing patterns in blockchain data as a test of whether miners actually set later timestamps. The study does not identify who or what caused the shift.  
  Proposed fix: Unter den von uns geprüften Arbeiten fanden wir keinen Test anhand von Blockchain-Daten auf eine langsamere Blockfolge oder eine Verschiebung der Zeitstempel zu späteren Zeitpunkten bei Bitcoins Schwierigkeitsanpassungen. Diese Studie liefert einen solchen Test für jede infrage kommende Anpassung vom 30. Dezember 2009 bis 12. Dezember 2026; die kleinsten relevanten Effekte wurden vorab festgelegt.

## Could not verify

- The supplied segments do not show which charts are configured as page-only or whether the rendered graphics provide context not present in the extracted text.

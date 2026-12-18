# Translation review: /de/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `34a27ac91629582d185a3e62672d3d68da7036a006263766304a5adfcb72be67`; 27255 tokens in, 11768 out; about $0.09.

## Verdict

Only after the fixes below. The German text needs to distinguish a shift in the recorded timestamp from an observed change to a clock, state the timestamp rules without reversing their direction, and make clear which results are exploratory and which come from the confirmation test.

## Findings

- **F1** (major, segment 1): “Bitcoins Anpassung lockt Miner” can mean that an unspecified change attracts miners to Bitcoin. The English says the mining difficulty reset presents an opportunity that miners might be tempted to exploit.  
  Proposed fix: Bitcoins Schwierigkeitsanpassung bringt Miner in Versuchung. Kein Hinweis, dass sie der Versuchung nachgeben
- **F2** (major, segment 2): “Bitcoins nächste Anpassung ... erleichtern” reads as making the adjustment itself easier, rather than making mining easier after the next difficulty reset.  
  Proposed fix: Für 2009 bis 2026 gibt es keinen Beleg dafür, dass Bitcoin-Miner das Mining verlangsamen oder Zeitstempel verschieben, damit die Schwierigkeit bei der nächsten Anpassung geringer ausfällt. Kleine oder vereinzelte Effekte lassen sich nicht ausschließen.
- **F3** (major, segment 4): “lockt Miner” suggests attracting miners rather than tempting them to act, and “es” in “dass sie es ausnutzen” has no clear referent.  
  Proposed fix: Bitcoins Schwierigkeitsanpassung bringt Miner in Versuchung. Kein Hinweis, dass sie der Versuchung nachgeben
- **F4** (major, segment 5): “wie lange die letzten zwei Wochen gedauert haben” reads as the length of two calendar weeks. The variable is the time it took to produce the preceding period’s blocks.  
  Proposed fix: Etwa alle zwei Wochen macht Bitcoin diese Arbeit leichter oder schwerer, je nachdem, wie lange es gedauert hat, die Blöcke des vorherigen Zeitraums zu erzeugen.
- **F5** (major, segment 9): “Zentrale Ergebnisse” labels this section as results rather than key findings; the glossary term for a finding is “Befund”.  
  Proposed fix: Zentrale Befunde
- **F6** (critical, segment 12): “Verschiebung der Uhr” makes the finding sound like a measurement of a clock adjustment. The measured quantity concerns the final recorded timestamp.  
  Proposed fix: <b>Keine nennenswerte Verschiebung des letzten Zeitstempels:</b>
- **F7** (major, segment 18): “Bitcoins Chain” uses an untranslated term for the blockchain instead of the glossary term.  
  Proposed fix: den nächsten Block an Bitcoins Blockchain anzuhängen
- **F8** (major, segment 22): “gemeinsam gewinnen könnten, wenn sie sich zurückhalten” attaches the collective element to the gain. The English explicitly contrasts everyone benefiting if they hold back together with one competitor bearing the cost of holding back alone.  
  Proposed fix: Dasselbe Rätsel zeigt sich überall dort, wo alle Konkurrenten profitieren könnten, wenn sie sich gemeinsam zurückhielten, aber jeder, der sich allein zurückhält, dafür selbst die Kosten trägt.
- **F9** (major, segment 24): “dauerte der letzte Tag ... länger” can read as a calendar day becoming longer. The comparison is between the times needed to produce the blocks in the final day-sized window and in earlier windows.  
  Proposed fix: Würden viele Miner nachlassen, würde die Erzeugung der Blöcke am letzten Tag eines Zeitraums länger dauern als an den Tagen davor.
- **F10** (critical, segment 25): “bis zu zwei Stunden vor der Uhr des Netzwerks” and “vorzudatieren” can be read as assigning an earlier time. The rule described permits a timestamp up to two hours later than the network clock.  
  Proposed fix: Der zweite Hebel ist billiger. Für die Anpassung zählt der Zeitstempel des letzten Blocks, und nach Bitcoins Regeln darf der Zeitstempel eines Blocks bis zu zwei Stunden später liegen als die Zeit, die die Netzwerkuhr anzeigt. Ein späterer Zeitstempel für den letzten Block lässt den Zeitraum länger erscheinen, ohne dass etwas abgeschaltet werden muss.
- **F11** (critical, segment 26): “die Daten ... niedrig halten” does not identify timestamps, and “weit vordatieren” leaves the direction unclear. “Verschiebung eines Blocks” also changes the object of the permitted two-hour shift from the timestamp to the block itself.  
  Proposed fix: Wenn Miner mit der Mehrheit der Rechenleistung diesen zweiten Hebel bis zum Äußersten nutzen, entsteht der „Time-Warp“-Angriff: Sie halten die Zeitstempel während eines Zeitraums niedrig, geben nur dem letzten Block einen deutlich späteren Zeitstempel und senken so die Schwierigkeit von Zeitraum zu Zeitraum. Eine vorgeschlagene Regeländerung, das <a href="https://bips.dev/54">Consensus Cleanup (BIP 54)</a>, würde diesen Angriff verhindern: Der Zeitstempel des ersten Blocks eines Zeitraums dürfte höchstens zwei Stunden früher liegen als der des unmittelbar vorhergehenden Blocks. Der Zeitstempel eines einzelnen Blocks dürfte wie bisher um zwei Stunden nach vorne verschoben werden. Diese Studie misst, wie sich das Netzwerk tatsächlich verhalten hat. Sie testet nicht, ob ein Time-Warp-Angriff durch eine Mehrheit der Rechenleistung möglich ist.
- **F12** (critical, segment 27): “ein letzter Tag, der um 5 % langsamer ist” does not clearly identify the block-production duration as the quantity measured. “600 Sekunden später gesetzter Zeitstempel” can refer to when the timestamp was written rather than to the time it records.  
  Proposed fix: Für das Bremsen: eine um 5 % längere Dauer der Blockerzeugung am letzten Tag gegenüber dem Trend; unter sonst gleichen Bedingungen würde das die Schwierigkeit bei der nächsten Anpassung um etwa 0,36 % senken (5 % eines von vierzehn Tagen). Für die Uhr: ein Zeitstempel, der im Mittel einen um 600 Sekunden späteren Zeitpunkt angibt; das entspricht dem üblichen Abstand zwischen zwei Blöcken.
- **F13** (critical, segment 30): In the chart description, “letzter Zeitstempel später gesetzt” can mean the act of setting it happened later. The estimate concerns a shift in the recorded time.  
  Proposed fix: Verschiebung des letzten Zeitstempels: +74 s (+18 bis +132 s)
- **F14** (critical, segment 33): “Letzter Zeitstempel später gesetzt” labels the estimate as later setting of the timestamp rather than a shift in the recorded time.  
  Proposed fix: <tspan font-weight="650">Verschiebung des letzten Zeitstempels, Bestätigung:</tspan> +74 s (+18 bis +132 s)
- **F15** (critical, segment 35): “Letzter Zeitstempel später gesetzt” asserts a later setting even though the estimate is negative. The label needs to name the signed shift, not assert a direction or an act of setting.  
  Proposed fix: <tspan font-weight="650">Verschiebung des letzten Zeitstempels, Explorationshälfte:</tspan> −48 s (−103 bis +5 s)
- **F16** (critical, segment 36): In the chart description, “letzter Zeitstempel später gesetzt” can mean the act of setting it happened later. The estimate concerns a shift in the recorded time.  
  Proposed fix: Verschiebung des letzten Zeitstempels: +74 s (+18 bis +132 s)
- **F17** (critical, segment 39): “Letzter Zeitstempel später gesetzt” labels the estimate as later setting of the timestamp rather than a shift in the recorded time.  
  Proposed fix: <tspan font-weight="650">Verschiebung des letzten Zeitstempels, Bestätigung:</tspan> +74 s (+18 bis +132 s)
- **F18** (critical, segment 41): “Letzter Zeitstempel später gesetzt” asserts a later setting even though the estimate is negative. The label needs to name the signed shift, not assert a direction or an act of setting.  
  Proposed fix: <tspan font-weight="650">Verschiebung des letzten Zeitstempels, Explorationshälfte:</tspan> −48 s (−103 bis +5 s)
- **F19** (critical, segment 52): “Letzter Zeitstempel später gesetzt” makes the seconds sound like a delay in setting the timestamp, rather than a shift in the time recorded.  
  Proposed fix: Verschiebung des letzten Zeitstempels (Sekunden)
- **F20** (critical, segment 58): “Letzter Zeitstempel später gesetzt” presupposes a later setting. This row reports a signed shift in the exploration data.  
  Proposed fix: Verschiebung des letzten Zeitstempels (Sekunden)
- **F21** (major, segment 63): “In der Hälfte, die wir zuerst untersucht haben” identifies only which half came first, not that its −0.8% figure came from exploration rather than a second test.  
  Proposed fix: In der Hälfte, die wir zuerst explorativ untersucht haben, lag der Wert bei −0,8 %.
- **F22** (major, segment 64): “Jeder Tag liegt weicht” leaves two conflicting verbs in the sentence that states how far the daily values depart from the trend.  
  Proposed fix: Tag für Tag betrachtet ist das Zwei-Wochen-Profil nahezu flach: Jeder Tag weicht um höchstens etwa 1,5 % vom Trend des Zeitraums ab.
- **F23** (major, segment 79): “die zulässt, dass die Rechenleistung ... wächst” says the fitted line permits computing power to grow. The point is that the comparison accounts for possible growth during the period.  
  Proposed fix: verglichen mit einer Geraden durch alle vierzehn Tage (damit wird ein möglicher Anstieg der Rechenleistung während des Zeitraums berücksichtigt)
- **F24** (major, segment 84): “Ein kleiner Schub an der Uhr” suggests a physical clock adjustment. This section reports a small shift in the recorded timestamp, without identifying a cause.  
  Proposed fix: Eine kleine Verschiebung des letzten Zeitstempels
- **F25** (critical, segment 86): “zuerst untersucht” omits the exploratory status of the −12-second comparison. “Keine jüngste Änderung” can also suggest the most recent of a series of changes, rather than no evidence of a change in recent years.  
  Proposed fix: In der Hälfte, die wir zuerst explorativ untersucht haben, lag der Wert für 2022 bis 2026 bei −12 Sekunden. Die Zahlen zeigen also keine Veränderung im Verhalten der Miner in jüngerer Zeit.
- **F26** (major, segment 125): “Blockzahlen” can be read as block numbers or heights. The proposed check needs counts of blocks by pool, along with the corresponding timestamps.  
  Proposed fix: Was diese Möglichkeiten unterscheiden könnte: die Anzahl der Blöcke je Pool rund um jede Anpassung und die zugehörigen Zeitstempel, verglichen mit den Ankunftszeiten der Blöcke, die andere Nodes unabhängig aufgezeichnet haben.
- **F27** (major, segment 127): “eine gemeinsame Belohnung” can be read as a shared block reward, a term already used in the article. The shared benefit here is easier mining; the cost falls on the miners who slow down.  
  Proposed fix: Wenn Miner gemeinsam langsamer minen, profitieren nach Bitcoins Schwierigkeitsregel alle Miner vom leichteren Mining. Die Kosten tragen jedoch diejenigen, die tatsächlich langsamer minen.
- **F28** (major, segment 134): “Die Bereiche behandeln jeden Zeitraum als unabhängig” does not clearly identify the intervals or their assumption. “Bewegen sich benachbarte Zeiträume gemeinsam” describes the periods themselves as moving, rather than their measurements varying together.  
  Proposed fix: <b>Abhängigkeit zwischen Zeiträumen.</b> Bei der Berechnung der Intervalle wird jeder Zeitraum als unabhängig behandelt. Wenn die Messwerte benachbarter Zeiträume gemeinsam schwanken, ist die tatsächliche Unsicherheit etwas größer.
- **F29** (major, segment 145): “Ein um 5 % langsamerer letzter Tag” leaves unclear what takes 5% longer. “Solange sie aus sind” refers grammatically to the miners, although it is their machines that are off.  
  Proposed fix: Braucht die Erzeugung der Blöcke am letzten Tag 5 % länger, würde die Schwierigkeit bei der nächsten Anpassung unter sonst gleichen Bedingungen um etwa 0,36 % sinken, sodass jede Arbeitseinheit zwei Wochen lang etwas mehr Blöcke findet. Miner, die ihre Maschinen abschalten, verzichten auf die Blöcke, die sie während der Stillstandszeit selbst finden könnten; der Großteil des Gewinns geht an alle anderen.
- **F30** (major, segment 152): In “unseren früheren Studien, die noch keine Studie getestet hat”, the relative clause can attach to the earlier studies. It is the proposed connections that have not been tested.  
  Proposed fix: Noch keine Studie hat diese möglichen Verbindungen zwischen dem vorliegenden Ergebnis und unseren früheren Studien geprüft. Jede davon ist eine Frage, kein Befund. Die Fragen fließen in unsere Liste künftiger Studien ein.
- **F31** (major, segment 158): “jeder Befund ... erneut durchgeführt” treats the finding itself as something performed a second time. What is rerun is the analysis behind it.  
  Proposed fix: <b>Sehen Sie, wie die Forschung abläuft.</b> <a href="/methods/">Unsere Methoden: Wie wir jeden Befund testen, die zugrunde liegende Analyse erneut ausführen und den Befund prüfen.</a>
- **F32** (critical, segment 168): “ln der Dauer des letzten Fensters minus des Werts” can put the subtraction inside the logarithm. H1 subtracts the fitted value from the log duration. In the period formula, “Höhe” should also explicitly name the glossary quantity “Blockhöhe”.  
  Proposed fix: Schwierigkeitszeiträume e = Blockhöhe ÷ 2.016; Endüberschuss = ln(Dauer des letzten Fensters) minus der für Fenster 14 geschätzte Wert der an die Fenster 9 bis 13 angepassten Geraden
- **F33** (critical, segment 178): “widerlegen” raises the bar for changing a finding’s status: the English requires later evidence to contradict the finding, not conclusively refute it. “Chain” also departs from the glossary.  
  Proposed fix: Eine Beobachtung zählt, was die Blockchain zeigt. Der Status ändert sich nur, wenn spätere Belege einen Befund replizieren, einschränken oder ihm widersprechen; dieser Bericht wird nie umgeschrieben.
- **F34** (major, segment 184): “einer ... teilbaren Höhe” leaves the block-height reference implicit, and “sie erhöht” does not clearly say what a later timestamp increases. It increases the defined measure, not the true time.  
  Proposed fix: beginnend bei einer durch 2.016 teilbaren Blockhöhe; sodass ein Zeitstempel, der eine spätere als die tatsächliche Zeit angibt, diesen Messwert erhöht.
- **F35** (critical, segment 185): “Was wir getestet haben, bevor wir hinsahen” says the tests were run before the researchers looked. The sequence below says the tests were fixed before the confirmation data were examined, then run on those data.  
  Proposed fix: Welche Tests wir vor der Sichtung der Bestätigungsdaten festgelegt haben
- **F36** (critical, segment 187): “vor jeder Analyse” can mean the split was made again before each analysis. The English records one split, before any analysis had taken place.  
  Proposed fix: <b>14. Dezember, 21:21:</b> Noch bevor irgendeine Analyse stattfand, wurde die Aufteilung in einer datierten Datei festgehalten: ungerade Zeiträume zur Exploration, gerade Zeiträume zur Bestätigung.
- **F37** (critical, segment 238): “der gepoolte Test ist das bestätigende Ergebnis” can imply that the pooled test confirms the era-specific slowdown. The English says only the pooled result is confirmatory; the era estimate is descriptive and untested.  
  Proposed fix: Das ist ein deskriptiver Teilgruppenmittelwert, ohne Intervall und ohne Test, und kein Ergebnis der Bestätigungsanalyse: Das Protokoll prüft nur die gemeinsame Schätzung über die gesamte Bestätigungshälfte. In der explorativ untersuchten Hälfte lag der Wert für dieselbe Epoche bei 0,8 %. Schätzungen für einzelne Epochen sind mit viel Zufallsschwankung behaftet; allein der Test über die gesamte Bestätigungshälfte liefert das Bestätigungsergebnis.
- **F38** (major, segment 245): “Chain-Daten” does not use the glossary term for the blockchain and obscures the distinction between public blockchain data and the model used in the cited work.  
  Proposed fix: sie untersuchten keine Daten aus der Blockchain.
- **F39** (major, segment 246): “Zeitstempel-Verschiebung” drops the forward direction of the behavior covered by the literature search, and “Chain-Daten” departs from the glossary.  
  Proposed fix: Unter den von uns geprüften Arbeiten fanden wir keinen Test anhand von Blockchain-Daten dazu, ob Miner vor Bitcoins Schwierigkeitsanpassungen langsamer minen oder Zeitstempel auf einen späteren Zeitpunkt setzen.
- **F40** (major, segment 269): “Höhe und Header-Zeit jedes Blocks, öffentliche Chain-Daten” does not use the glossary terms for block height and blockchain in the description of what the published table contains.  
  Proposed fix: die Blocktabelle (Blockhöhe und Zeitstempel aus dem Header jedes Blocks, öffentliche Blockchain-Daten)
- **F41** (major, segment 279): “ob sie die Schlussfolgerung betrifft” asks whether a change concerns the conclusion, not whether it affects it. A wording edit can concern the conclusion without affecting it.  
  Proposed fix: Jede Änderung an dieser Studie nach der Veröffentlichung, mit Grund und der Angabe, ob sie sich auf die Schlussfolgerung auswirkt.
- **F42** (major, segment 284): “Betrifft die Schlussfolgerung?” labels the column by subject matter rather than by whether the revision affects the conclusion.  
  Proposed fix: Wirkt sich die Änderung auf die Schlussfolgerung aus?

## Could not verify

- The rendered charts, table cells not included in the supplied segments, and the contents of linked files and pages were not available for comparison.

# Translation review: /de/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `81fc3160353f963d6bc413c598de6158df7fe2385b668b89b76b4c40892f8c15`; 17141 tokens in, 8035 out; about $0.11.

Segments reviewed this round: [2, 23, 25, 46, 72, 91, 95, 101, 103, 121, 136, 141, 152, 208, 226, 228, 230, 236, 268, 273, 274, 283, 284, 311] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description drops part of the study’s limitation, the methods heading weakens what was fixed before looking, and one caption can attach the test result to the wrong quantity.

## Findings

- **F1** (critical, segment 2): “kleine Effekte nicht ausgeschlossen” drops “or isolated.” The limitation covers isolated effects as well as small ones.  
  Proposed fix: Kleine oder vereinzelte Effekte lassen sich nicht ausschließen.
- **F2** (major, segment 2): “Blöcke bremsten” sounds as if miners slowed the blocks themselves, and “um die Anpassung zu erleichtern” sounds as if they made the adjustment process easier. It also omits that this was the next difficulty adjustment.  
  Proposed fix: Kein Beleg dafür, dass Bitcoin-Miner von 2009 bis 2026 die Blockfolge verlangsamten oder Zeitstempel verschoben, um bei der nächsten Anpassung eine niedrigere Mining-Schwierigkeit zu erreichen.
- **F3** (major, segment 25): “Transaktionsstapeln” introduces a computing term that does not plainly explain to a standalone reader that a Bitcoin block bundles transactions.  
  Proposed fix: Am letzten von 14 Tagen waren die Abstände zwischen Bitcoin-Blöcken, in denen Transaktionen gebündelt werden, 1,4 % länger als üblich.
- **F4** (major, segment 72): “eine Gruppe von Jahren” can mean a selection of nonconsecutive years; “one stretch of years” means a contiguous span.  
  Proposed fix: Jede Säule zeigt den Mittelwert für einen zusammenhängenden Abschnitt von mehreren Jahren in der getesteten Hälfte; dieser Abschnitt wurde nicht separat getestet, und die andere Hälfte ergab andere Werte (−12 Sekunden für 2022–26).
- **F5** (major, segment 72): “nahe aufgezeichnete Zeiten” does not make clear that the recorded times are close to one another in time, rather than recorded nearby.  
  Proposed fix: Als Maßstab für „später als erwartet“ dienen zeitlich benachbarte aufgezeichnete Zeitangaben, nicht die tatsächliche Zeit.
- **F6** (major, segment 95): “ihre Blöcke zeitlich abstimmen” suggests coordination or alignment. The English asks whether individual pools time their own blocks or timestamps differently, without implying coordination.  
  Proposed fix: Unterscheiden sich einzelne Mining-Pools rund um die zweiwöchentliche Anpassung darin, wann sie ihre Blöcke erzeugen oder welche Zeitstempel sie setzen, ohne dass diese Unterschiede im Mittelwert für das gesamte Netzwerk sichtbar werden?
- **F7** (major, segment 101): “den netzwerkweiten mittleren Zeitverlauf” suggests an average trajectory over time. The English describes timing averaged across the network and measured across the tested periods.  
  Proposed fix: Wir haben in den getesteten Zeiträumen die zeitlichen Abläufe im Mittel für das gesamte Netzwerk gemessen und keine nennenswerte durchschnittliche Verschiebung festgestellt.
- **F8** (critical, segment 121): “Aufteilung vor jeder Sichtung” can mean that a split was made before each inspection. The English says the split was made before the first look.  
  Proposed fix: Aufteilung vor der ersten Sichtung der Daten:
- **F9** (critical, segment 152): “vor der Auswertung der Bestätigungsdaten” replaces “before looking” with the weaker condition “before analysing the confirmation data” and supplies a data subset the heading does not name.  
  Proposed fix: Was wir prüften – vor der Sichtung festgelegt
- **F10** (major, segment 208): “Einzelne Epochen sind verrauscht” can mean that some eras are noisy. The limitation applies to estimates based on any one era, not to a subset of eras or to the eras themselves.  
  Proposed fix: Schätzwerte für jeweils nur eine Epoche sind anfällig für Zufallsschwankungen.
- **F11** (major, segment 226): “weit in die Zukunft” makes the present time the reference point for “far ahead.” The English does not say that the last block is dated far into the future relative to the current time.  
  Proposed fix: nur dessen letzten Block auf einen deutlich späteren Zeitpunkt datieren
- **F12** (major, segment 228): “weit unter der jeweiligen Schwelle” leaves a standalone reader to guess what the thresholds mean. The English says both measures fell well short of a level that would matter.  
  Proposed fix: Bei Bitcoin blieben sowohl die Verlangsamung der Blockfolge als auch die Verschiebung zu späteren Zeitstempeln weit unter dem jeweils als bedeutsam angesetzten Wert.
- **F13** (critical, segment 273): In “im Test wird er … verglichen, abzüglich desselben Maßes aus der Mitte des Zeitraums (+1,6 %)”, “er” can refer to the descriptive +1,4 % result, and +1,6 % reads as the mid-period value being subtracted. The test compares the last day’s duration with a different trend, and +1,6 % is the result after subtraction.  
  Proposed fix: Hier wird die Dauer des letzten Tages mit einer Geraden durch alle vierzehn Tage verglichen, die der letzte Tag selbst nach oben zieht. Die Abweichung von dieser Geraden beträgt +1,4 %. Im Test wird die Dauer des letzten Tages mit dem Trend der fünf Tage davor verglichen; davon wird die auf dieselbe Weise ermittelte Abweichung aus der Mitte des Zeitraums abgezogen. Das Testergebnis beträgt +1,6 %.
- **F14** (major, segment 274): “an nahen aufgezeichneten Zeiten” does not clearly identify the comparison as one with other recorded times that are close in time.  
  Proposed fix: Als Maßstab für „später“ dienen zeitlich benachbarte aufgezeichnete Zeitangaben, nicht die tatsächliche Zeit.
- **F15** (major, segment 283): “soll diesen Angriff verhindern” can point back to an unspecified attack on the rule. The English identifies BIP 54 as a proposed fix for the specific time-warp attack, not for attacks on the rule in general.  
  Proposed fix: Die vorgeschlagene Regeländerung <a href="https://bips.dev/54">BIP 54</a> soll den Time-Warp-Angriff verhindern; diese Studie prüft die vorgeschlagene Änderung nicht.
- **F16** (major, segment 284): “kein Beleg für andere Märkte” can read as a claim about whether other markets exist. The English limits what this single case can tell us about those markets.  
  Proposed fix: Das ist ein einzelner untersuchter Fall; er sagt nichts über andere Märkte aus.
- **F1@r1@r2** (major, segment 1): “Gemeinsam bremsen” leaves the object unstated. In the standalone title, it is unclear whether the miners would slow their own operations or slow Bitcoin down.  
  Proposed fix: Bitcoins Miner könnten gemeinsam das Bitcoin-Netzwerk verlangsamen. Haben sie das getan?

## Could not verify

- Segment 152 does not specify exactly what “looking” refers to. The proposed wording leaves that scope open rather than naming a data subset.

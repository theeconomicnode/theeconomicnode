# Translation review: /de/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `eb7c37183e9afc4c5a96c79dbd1f20ddd9c9786af137dda8eef5eb7df6368166`; 15994 tokens in, 6945 out; about $0.05.

## Verdict

Only after the fixes below. The translation needs to distinguish what the studies found from what they cannot show, explain the on-chain meaning of spending, and preserve the comparisons about coin movement and block timing.

## Findings

- **F1** (critical, segment 2): “Was unsere Studien ergaben und nicht zeigen können” makes the two verbs share one object, suggesting that the studies cannot show what they found. “Geldfrage” also omits “plain,” and “aufbewahrt” gives the sense of keeping bitcoin in custody rather than saving it. The standalone description does not explain the technical sense of “ausgegeben.”  
  Proposed fix: Neu hier? Beginnen Sie mit einer einfachen Frage zum Thema Geld, etwa ob Bitcoin ausgegeben (im öffentlichen Transaktionsregister von Bitcoin bewegt, nicht unbedingt als Zahlung) oder gespart wird. Lesen Sie, was unsere Studien ergeben haben und was sie nicht zeigen können.
- **F2** (major, segment 8): At the first visible use of “ausgegeben,” readers are not told that it includes movements that are not payments. Keep the linked question unchanged so it still matches the heading.  
  Proposed fix: <a href="#spent">Wird Bitcoin ausgegeben oder gespart?</a> „Ausgegeben“ heißt hier: im öffentlichen Transaktionsregister von Bitcoin bewegt, nicht unbedingt als Zahlung.
- **F3** (major, segment 15): “Werden die Regeln … eingehalten” asks whether miners comply with the rules. “Do the rules hold” asks whether the rules withstand the incentive to break them, including when miners exploit them without an outright violation.  
  Proposed fix: Halten die Regeln auch dann stand, wenn es sich lohnt, sie zu brechen?
- **F4** (major, segment 19): “Nur Coins” introduces the term without explaining that the study counts separate pieces of bitcoin of any size, not whole bitcoins or currencies.  
  Proposed fix: Ist Bitcoin vor allem ein Zahlungsmittel oder ein Wertspeicher? In den Daten sehen wir keine Menschen, sondern nur Coins, also einzelne Stücke Bitcoin: Wir sehen, wie oft sie bewegt werden und wie groß sie sind. Das liefert Hinweise, aber nicht die ganze Antwort.
- **F5** (major, segment 28): “Kleine Coins bewegen sich mehr, der Gesamtbestand bewegt sich weniger” can read as a claim about the volume moved or the stock moving as one. The study compares how often bitcoin is moved. “Gesamtbestand” also replaces the glossary term “Bitcoin insgesamt.”  
  Proposed fix: [Bitcoin: Kleine Coins werden häufiger bewegt, Bitcoin insgesamt seltener]
- **F6** (major, segment 44): “Als Bitcoin-Blöcke langsamer kamen” makes the standalone title sound like it describes one episode. The finding compares fees across different intervals between blocks.  
  Proposed fix: [Bei größeren Abständen zwischen Bitcoin-Blöcken waren die Gebühren höher]
- **F7** (major, segment 45): “10 % langsamer eintrafen” can be read as a 10% increase in the time a block takes to reach a recipient. The figure describes the pace at which successive blocks came.  
  Proposed fix: Von 2016 bis 2024 lag der typische Gebührensatz etwa 36 % höher, wenn die Blöcke in einem um 10 % langsameren Takt aufeinanderfolgten. Bei den günstigsten Transaktionen änderten sich die Gebührensätze am stärksten.
- **F8** (major, segment 48): “Kleine Coins bewegen sich mehr, der Gesamtbestand bewegt sich weniger” can read as a claim about the volume moved or the stock moving as one, rather than how often bitcoin is moved.  
  Proposed fix: [Bitcoin: Kleine Coins werden häufiger bewegt, Bitcoin insgesamt seltener]
- **F9** (major, segment 49): “Jede Ausgabe zahlt eine Gebühr” reads as an expenditure paying a fee. Here a spend is a movement of coins, not necessarily a purchase, and the glossary rules out “Ausgabe” for this sense.  
  Proposed fix: <b>Warum sie in diesem Pfad steht:</b> Sie zeigt, wie oft kleine Coins ausgegeben werden. Jeder Vorgang, bei dem Coins ausgegeben werden, ist mit einer Gebühr verbunden. Diese Studie misst jedoch keine Gebühren.
- **F10** (major, segment 51): “Werden die Regeln … eingehalten” narrows the heading from whether the rules withstand the incentive to break them to whether miners comply with them.  
  Proposed fix: Halten die Regeln auch dann stand, wenn es sich lohnt, sie zu brechen?
- **F11** (major, segment 53): “Ihren Spielraum auszunutzen” can mean using discretion the rules expressly allow. “Bending them” asks whether miners would stretch or twist the rules themselves.  
  Proposed fix: Die Regeln von Bitcoin erwarten von anonymen, miteinander konkurrierenden Minern, dass sie sich korrekt verhalten. Wenn die Regeln einen Anreiz bieten, sie zurechtzubiegen, tun die Miner das dann?
- **F12** (critical, segment 56): “Die alle zwei Wochen erfolgende Anpassung” presents the reset as an exact calendar schedule. “Two-week difficulty reset” names the reset by its approximate interval.  
  Proposed fix: <b>Warum sie in diesem Pfad steht:</b> Sie prüft, ob Miner zusammenarbeiteten, um die etwa alle zwei Wochen stattfindende Anpassung der Mining-Schwierigkeit zu manipulieren.
- **F13** (major, segment 58): “Als Bitcoin-Blöcke langsamer kamen” makes the repeated title sound like it describes one episode rather than a comparison across different intervals between blocks.  
  Proposed fix: [Bei größeren Abständen zwischen Bitcoin-Blöcken waren die Gebühren höher]
- **F14** (major, segment 59): “Wenn Blöcke langsamer eintrafen” can suggest that the blocks took longer to reach users. The finding concerns longer intervals between successive blocks.  
  Proposed fix: <b>Warum sie in diesem Pfad steht:</b> Sie betrachtet die zeitlichen Abstände zwischen Blöcken aus Sicht der Nutzer: Bei größeren Abständen waren die Gebührensätze höher.

## Could not verify

- Whether the German attribute strings in segments 13–15 replace the English title attributes in segment 12 on the rendered page.

# Translation review: /de/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `8b294075b81e1782f36b9c09d11733faf676fbe24d487f703b712a826d49a920`; 37047 tokens in, 11358 out; about $0.09.

## Verdict

Only after the fixes below. The search title changes what was measured, and the search description drops the same-age comparison that defines the main finding. Several chart texts also obscure what the plotted values represent, and one research question needs clarification before the German can be finalized.

## Findings

- **F1** (major, segment 1): “Kleine Coins häufiger ausgegeben” drops Bitcoin as the subject of the first clause and changes “move” to “ausgegeben.” The standalone title should name Bitcoin in both parts and preserve the distinction between movement and spending.  
  Proposed fix: Kleine Bitcoin-Coins werden häufiger bewegt, insgesamt wird weniger Bitcoin bewegt
- **F2** (critical, segment 2): “häufiger ausgegeben als 2013-16” omits that the comparison is with coins of the same age. “Insgesamt wird weniger ausgegeben” also leaves what is spent less unstated in a standalone description.  
  Proposed fix: Bitcoin-Coins unter 0,01 BTC werden häufiger ausgegeben als gleich alte Coins in den Jahren 2013–16. Insgesamt wird weniger Bitcoin ausgegeben; wie viel dieses Rückgangs allein auf ältere Coins zurückgeht, ist ungeklärt.
- **F3** (major, segment 25): “Zusätzliche Ausgaben pro Coin und Jahr” can read as extra expenditure per coin rather than a difference in the number of times coins were spent.  
  Proposed fix: Unterschied bei der Zahl der Ausgaben pro Coin und Jahr gegenüber gleich alten Coins in den Jahren 2013–16, nach Coin-Größe, 2014 bis 2026
- **F4** (major, segment 26): “Anzahl-Residuum” is an unexplained technical calque. Read on its own, the alt text does not tell a German reader what zero or +0,18 means.  
  Proposed fix: Das Liniendiagramm zeigt für 2014 bis 2026 nach Größe der Bitcoin-Coins, wie die Zahl der Ausgaben pro Coin und Jahr von derjenigen gleich alter Coins in den Jahren 2013–16 abwich. Bei Coins unter 0,01 BTC lag die Differenz ab 2018 über null, in den Jahren 2023–25 bei etwa +0,18. Bei größeren Coins lag sie nahe null oder darunter.
- **F5** (major, segment 31): “Anzahl-Residuum” leaves the comparison and the unit of +0,18 unexplained in the standalone alt text.  
  Proposed fix: Das Liniendiagramm zeigt für 2014 bis 2026 nach Größe der Bitcoin-Coins, wie die Zahl der Ausgaben pro Coin und Jahr von derjenigen gleich alter Coins in den Jahren 2013–16 abwich. Bei Coins unter 0,01 BTC lag die Differenz ab 2018 über null, in den Jahren 2023–25 bei etwa +0,18. Bei größeren Coins lag sie nahe null oder darunter.
- **F6** (critical, segment 38): “pro Jahr mindestens 0,05 häufiger” leaves the unit of the test threshold unclear and can be read as a relative increase. The threshold is an absolute difference in spends per coin per year.  
  Proposed fix: Der Test verlangte außerdem, dass bei gemeinsamer Betrachtung aller Größenklassen und Einzelzählung der Coins die Zahl der Ausgaben pro Coin und Jahr um mindestens 0,05 höher lag, als allein aufgrund des Alters der Coins zu erwarten gewesen wäre.
- **F7** (major, segment 64): “Wertumschlagsrate” leaves the unit of the plotted values unexplained, and “reine Alterungsprognose” can read as a forecast rather than a comparison under an assumption about the coins’ ages.  
  Proposed fix: Das Diagramm zeigt drei Linien für 2012 bis 2026. Der jährlich ausgegebene Anteil der in bestehenden Bitcoin-Coins enthaltenen Bitcoin sank von etwa 0,99 (2016–17) auf 0,63 (2023–25). Hätte sich nur die Altersverteilung geändert, wäre der Anteil von 0,79 auf 0,60 gesunken. Bei unveränderter Altersverteilung wäre er weniger stark gesunken.
- **F8** (major, segment 69): “Wertumschlagsrate” does not explain what the values are shares of, and “reine Alterungsprognose” obscures that the line is a conditional comparison, not a forecast.  
  Proposed fix: Das Diagramm zeigt drei Linien für 2012 bis 2026. Der jährlich ausgegebene Anteil der in bestehenden Bitcoin-Coins enthaltenen Bitcoin sank von etwa 0,99 (2016–17) auf 0,63 (2023–25). Hätte sich nur die Altersverteilung geändert, wäre der Anteil von 0,79 auf 0,60 gesunken. Bei unveränderter Altersverteilung wäre er weniger stark gesunken.
- **F9** (major, segment 74): “was ältere Coins ergeben hätten” does not say what the blue line measures, and “die Ausgaben je Alter” can read as spending amounts rather than the rate allowed to change in each age group.  
  Proposed fix: Die gestrichelte blaue Linie zeigt den ersten Vergleich: wie hoch der ausgegebene Anteil gewesen wäre, wenn sich nur die Altersverteilung geändert hätte und Coins jedes Alters so oft ausgegeben worden wären wie in den Jahren 2013–16. Die schwarze Linie zeigt den zweiten Vergleich: Die Altersverteilung von 2013–16 bleibt unverändert, während sich die Ausgaberate in jeder Altersgruppe ändern kann.
- **F10** (major, segment 82): “Halbwegs-Schwelle” does not tell the reader what the dashed line marks. It marks half of the measured decline, not a midpoint in time or along the plotted range.  
  Proposed fix: Die gestrichelte Linie markiert die Schwelle bei der Hälfte des Rückgangs.
- **F11** (major, segment 84): “Erste 3 Monate getrennt” can read as the first three calendar months of the analysis rather than a separate group of coins younger than three months.  
  Proposed fix: Coins unter 3 Monaten als eigene Gruppe
- **F12** (major, segment 85): “Erste 6 Monate getrennt” can read as a separate observation period rather than a group of coins younger than six months.  
  Proposed fix: Coins unter 6 Monaten als eigene Gruppe
- **F13** (major, segment 88): “Halbwegs-Schwelle” leaves the reference of the dashed line unclear. The threshold is half of the measured decline.  
  Proposed fix: Die gestrichelte Linie markiert die Schwelle bei der Hälfte des Rückgangs.
- **F14** (major, segment 90): “Erste 3 Monate getrennt” does not say that the label refers to the coins’ age, not the first three months of a study period.  
  Proposed fix: Coins unter 3 Monaten als eigene Gruppe
- **F15** (major, segment 91): “Erste 6 Monate getrennt” does not identify the separate group as coins younger than six months.  
  Proposed fix: Coins unter 6 Monaten als eigene Gruppe
- **F16** (major, segment 99): “samt ihren schnellen Ausgaben” can suggest fast transaction processing. The point is that the coins were spent soon after creation and those spends were included in the count.  
  Proposed fix: Einige Coins, die kurz nach Beginn eines Dreimonatszeitraums erzeugt wurden, wurden gezählt, als hätten sie schon zu dessen Beginn existiert. Dabei wurde auch mitgezählt, dass sie kurz nach ihrer Erzeugung ausgegeben wurden.
- **F17** (major, segment 104): “nach dem Alter seines Coins” makes the measured share hard to identify, and “jede Gitterlinie ist das Zehnfache der darunter” does not clearly say that the tenfold relation is between scale values.  
  Proposed fix: Jährlich ausgegebener Anteil der Bitcoin in Coins der jeweiligen Altersgruppe, für drei Zeiträume (jede Gitterlinie steht für den zehnfachen Wert der Linie darunter)
- **F18** (major, segment 105): “Linien ... des pro Jahr ausgegebenen Werts geteilt durch den gehaltenen Wert” obscures the denominator in standalone alt text. The chart compares the share of the bitcoin in each age group that was spent per year.  
  Proposed fix: Das Liniendiagramm zeigt auf einer logarithmischen Skala, welcher Anteil der Bitcoin in Coins jeder Altersgruppe pro Jahr ausgegeben wurde. Es vergleicht die Zeiträume 2013–16, 2017–21 und 2022–25. Bei vier bis acht Jahre alten Coins waren es in den Jahren 2013–16 etwa 2 % pro Jahr und in den Jahren 2022–25 22 %.
- **F19** (major, segment 113): “ausgegebenen Werts geteilt durch den gehaltenen Wert” does not clearly identify what is being compared in each age group.  
  Proposed fix: Das Liniendiagramm zeigt auf einer logarithmischen Skala, welcher Anteil der Bitcoin in Coins jeder Altersgruppe pro Jahr ausgegeben wurde. Es vergleicht die Zeiträume 2013–16, 2017–21 und 2022–25. Bei vier bis acht Jahre alten Coins waren es in den Jahren 2013–16 etwa 2 % pro Jahr und in den Jahren 2022–25 22 %.
- **F20** (critical, segment 121): “springt ... um das Zehnfache” can mean a tenfold increase added to the previous value. The scale has a factor of ten between adjacent gridlines.  
  Proposed fix: Jede Gitterlinie steht für den zehnfachen Wert der Linie darunter, damit kleine und große Anteile in ein Diagramm passen.
- **F21** (major, segment 139): “verändern Gebührenbedingungen, wann sie bewegt werden?” commits to a causal question about whether fees change the timing of coin movements. The English can also ask whether fee conditions change when the coins move. The two readings ask different research questions.  
  Proposed fix: If the question is about fee conditions at the time of movement: “Welche Arten von Transaktionen geben kleine Coins häufiger aus als früher, und ändern sich die Gebührenbedingungen, wenn diese Coins bewegt werden?” If the authors confirm the causal reading: “Welche Arten von Transaktionen geben kleine Coins häufiger aus als früher, und beeinflussen die Gebührenbedingungen, wann diese Coins bewegt werden?”
- **F22** (major, segment 164): In “dieselbe Veränderung wie die häufigeren Ausgaben kleiner Coins, als ihr Alter erwarten lässt,” the final comparison is grammatically detached. The question compares two observations, one of which is spending more frequent than predicted by age.  
  Proposed fix: Beschreiben der Anstieg der Umschlagsrate in den kleinsten Coin-Größenklassen nach 2022 und die Beobachtung, dass kleine Coins häufiger ausgegeben wurden, als ihr Alter erwarten ließe, dieselbe Veränderung?
- **F23** (critical, segment 182): “fehlende vorherige Outputs” can be read as any missing earlier outputs. The validation limitation concerns missing outputs referenced by transaction inputs. The same wording recurs in the description of the outstanding reconciliation.  
  Proposed fix: Replace “fehlende vorherige Outputs werden übersprungen, nicht gezählt” with “fehlen Outputs, auf die Transaktionseingänge verweisen, werden sie übersprungen und nicht mitgezählt”; replace “der Quartalsgrenzen, vorherigen Outputs und des vollständigen Snapshots” with “der Quartalsgrenzen, der von Transaktionseingängen referenzierten Outputs und des vollständigen Snapshots.”
- **F24** (major, segment 214): “seine Exposition endet” does not clearly distinguish the period used to annualize the rate from the period through which spends were counted. That distinction explains the possible overestimate.  
  Proposed fix: Die Zeile 2026 ist in Version 2.1 korrigiert: Für das letzte Quartal wurden Ausgaben bis Block 979.718 (11. Dezember) gezählt. Der für die Hochrechnung angesetzte Zeitraum endet nun am 11. Dezember um 01:44 UTC, dem Zeitpunkt des letzten früheren Blocks, den wir verifizieren konnten. Block 979.718 folgte später am selben Tag; deshalb kann die Rate des letzten Quartals um bis zu etwa 1 % zu hoch sein. Die eingefrorene Programmausgabe, die für die Hochrechnung den 6. Dezember als Enddatum ansetzte, ergab 0,66, 0,63, 0,92 und +0,04; die Testzeiträume enden 2025 und sind nicht betroffen.
- **F25** (major, segment 226): “Zugehörigkeit zum Quartalsbeginn” can read as assignment to a date. The review finding concerned which outputs belonged in the stock already present at the beginning of the quarter.  
  Proposed fix: 13. Dezember 2026: externe Prüfung study-16-v1-r1 (17 Anmerkungen; Anmerkung 11: Welche Outputs gehörten zum Anfangsbestand des Quartals?).
- **F26** (major, segment 229): “75 % des realen Volumens” can be read in economic German as inflation-adjusted volume. “Real volume” here means the volume tied to economically meaningful transactions.  
  Proposed fix: etwa 75 % des Volumens wirtschaftlich bedeutsamer Transaktionen sind mit Börsen oder ähnlichen Intermediären verbunden
- **F27** (major, segment 229): “zulässiger Outputs” can suggest outputs valid under Bitcoin’s rules. “Eligible” refers to the outputs that meet the study’s selection criteria.  
  Proposed fix: auf den langfristigen Rückgang der Umschlagsrate von Outputs, die zu Quartalsbeginn bereits vorhanden waren und die Auswahlkriterien der Studie erfüllten,
- **F28** (major, segment 249): “vorherige Outputs” does not identify the objects to be reconciled: outputs referenced by transaction inputs, not earlier outputs in general.  
  Proposed fix: Abgleich auf Node-Ebene: Quartalsgrenzen, von Transaktionseingängen referenzierte Outputs, vollständiger Snapshot
- **F29** (major, segment 260): “Wert-Ausgabe-Umschlagsrate” obscures the distinction between the measure based on bitcoin amounts and the measure based on counts in the next link.  
  Proposed fix: <a href="/methods/measures/#value-velocity-existing-stock">Umschlagsrate des bestehenden Bestands nach ausgegebenem Bitcoin-Betrag</a> <span class="muted">(Version 1)</span>
- **F30** (major, segment 261): “Anzahl-Ausgabe-Umschlagsrate” does not clearly say what is counted. This measure counts spent outputs rather than weighting them by their bitcoin amounts.  
  Proposed fix: <a href="/methods/measures/#count-velocity-existing-stock">Umschlagsrate des bestehenden Bestands nach Zahl der ausgegebenen Outputs</a> <span class="muted">(Version 1)</span>
- **F31** (major, segment 262): “reine Alterung und feste Mischung” leaves the two comparison scenarios unclear, especially what is held fixed in the second one.  
  Proposed fix: <a href="/methods/measures/#age-standardised-velocity">Altersstandardisierte Umschlagsrate (wenn sich nur die Altersverteilung ändert und wenn die Altersverteilung unverändert bleibt)</a> <span class="muted">(Version 1)</span>

## Could not verify

- Segment 100: The attachment of “more than all the bitcoin ever created” is ambiguous in isolation. Segments 177 and 227 support the German reading that each inflated total exceeded issuance, not that the 352,633 BTC alone did.
- Segment 139: The supplied English does not settle whether the authors mean that fee conditions change at the time of movement or that fee conditions affect the timing of movement.

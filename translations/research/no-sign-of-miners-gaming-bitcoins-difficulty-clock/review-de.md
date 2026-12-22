# Translation review: /de/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `11a3f1f03a57b4533836ae8ff02acd3c02ef5c74d908f1eb870027c6506a16cd`; 39977 tokens in, 12033 out; about $0.10.

## Verdict

Only after the fixes below. The German description drops a key limitation, several chart texts obscure what was measured, and some passages blur the distinction between a pattern in recorded times and an actual change in block timing or miner behavior.

## Findings

- **F1** (major, segment 1): “Gemeinsam bremsen” leaves the object unstated. In the standalone title, it is unclear whether the miners would slow their own operations or slow Bitcoin down.  
  Proposed fix: Bitcoins Miner könnten gemeinsam das Bitcoin-Netzwerk verlangsamen. Haben sie das getan?
- **F2** (critical, segment 2): “Kleine Effekte bleiben möglich” drops isolated effects, which need not be small. “Die nächste Anpassung zu erleichtern” makes the adjustment itself sound easier rather than the mining that follows it.  
  Proposed fix: Für 2009 bis 2026 gibt es keinen Beleg dafür, dass Bitcoin-Miner die Blockerzeugung verlangsamten oder Zeitstempel verschoben, damit das Mining nach der nächsten Schwierigkeitsanpassung leichter würde. Kleine oder vereinzelte Effekte lassen sich nicht ausschließen.
- **F3** (major, segment 8): “Den Gewinn teilen” suggests that miners divide up a profit or payout. The English says that all the other miners benefit.  
  Proposed fix: Der Haken: Ein <a href="/glossary/#miner">Miner</a>, der abschaltet, gibt seine eigenen Chancen auf eine Belohnung auf, während alle anderen Miner davon profitieren.
- **F4** (major, segment 12): In isolation, “Blockzeiten” can mean the timestamps themselves, making the two measures sound like the same thing.  
  Proposed fix: <b>In 235 der Zwei-Wochen-Zeiträume von Bitcoin zeigte sich im netzwerkweiten Mittel weder bei den Zeitabständen zwischen den Blöcken noch bei den in den Blöcken eingetragenen Zeiten ein Muster, das groß genug wäre, um ins Gewicht zu fallen.</b>
- **F5** (critical, segment 16): “74 Sekunden zu spät datiert” can be read as a measured error against the true time. The 74 seconds are a difference from the expected timestamp.  
  Proposed fix: Wie viel später als erwartet lagen die in den Blöcken eingetragenen Zeiten? Im Mittel lag der Zeitstempel des letzten Blocks eines Zwei-Wochen-Zeitraums 74 Sekunden später als erwartet. Als relevante Verschiebung hatten wir 600 Sekunden festgelegt.
- **F6** (major, segment 17): “Eine Gruppe von Jahren sah am letzten Tag langsamer aus” makes it sound as though the group of years had a last day. The reported percentages concern the last day of the two-week periods within that group.  
  Proposed fix: In einer Gruppe von Jahren schien die Blockerzeugung am letzten Tag der jeweiligen Zwei-Wochen-Zeiträume langsamer zu sein: um 5,1 % in der getesteten Hälfte und um 0,8 % in der anderen Hälfte. Diese Gruppe haben wir nicht separat getestet.
- **F7** (major, segment 23): “Einen solchen Angriff schließen” is a literal rendering that obscures what the proposal aims to do. “Großteil” can also suggest substantially more than the majority specified in the English.  
  Proposed fix: Eine vorgeschlagene Regeländerung, <a href="https://bips.dev/54">BIP 54</a>, soll einen solchen Angriff verhindern, bei dem Miner mit der Mehrheit der Rechenleistung Blöcke falsch datieren.
- **F8** (critical, segment 25): “Blockstapel” denotes a stack of blocks, not a batch of transactions. The 1.4% refers to the pace at which Bitcoin's batches of transactions arrived.  
  Proposed fix: Bitcoins Transaktionspakete kamen am letzten von 14 Tagen 1,4 % langsamer als üblich
- **F9** (critical, segment 46): “Innerhalb von etwa 1,5 % des Trends” can read as a fraction of the trend value rather than as a maximum deviation from it.  
  Proposed fix: Tag für Tag betrachtet, ist das Zwei-Wochen-Profil nahezu flach: An keinem Tag weicht der Wert um mehr als etwa 1,5 % vom Trend des Zeitraums ab.
- **F10** (major, segment 48): “Bitcoins letzte Blöcke eines Zeitraums” suggests several final blocks in one unspecified period. The chart concerns one last block per period. “Zu spät datiert” leaves the comparison unclear when the title is reused alone.  
  Proposed fix: Letzter Bitcoin-Block je Zwei-Wochen-Zeitraum: Zeitstempel 32 bis 131 Sekunden später als erwartet
- **F11** (major, segment 49): “Mittlere Verspätung” can describe when a block actually arrived. The chart concerns the time recorded in the block.  
  Proposed fix: Letzter Bitcoin-Block jedes Zwei-Wochen-Zeitraums: um wie viele Sekunden der Zeitstempel im Mittel später lag als erwartet, nach Gruppen von Jahren
- **F12** (critical, segment 50): In the standalone alt text, “zu spät datiert” can present the values as errors against the actual time rather than deviations from the expected recorded time.  
  Proposed fix: Balkendiagramm. Der Zeitstempel des jeweils letzten Bitcoin-Blocks eines Zwei-Wochen-Zeitraums lag im Mittel später als erwartet: bis 2012 um 35 Sekunden, von 2013 bis 2017 um 73 Sekunden, von 2018 bis 2021 um 32 Sekunden und von 2022 bis 2026 um 131 Sekunden. Die gestrichelte Linie bei 600 Sekunden markiert die Verschiebung, die ins Gewicht fallen würde. Jeder Balken liegt weit darunter.
- **F13** (critical, segment 61): The repeated alt text again uses “zu spät datiert,” which can make a deviation from the expected recorded time sound like a measured error against the actual time.  
  Proposed fix: Balkendiagramm. Der Zeitstempel des jeweils letzten Bitcoin-Blocks eines Zwei-Wochen-Zeitraums lag im Mittel später als erwartet: bis 2012 um 35 Sekunden, von 2013 bis 2017 um 73 Sekunden, von 2018 bis 2021 um 32 Sekunden und von 2022 bis 2026 um 131 Sekunden. Die gestrichelte Linie bei 600 Sekunden markiert die Verschiebung, die ins Gewicht fallen würde. Jeder Balken liegt weit darunter.
- **F14** (major, segment 72): “Jede Säule mittelt einen Abschnitt von Jahren” makes the years themselves sound like the values being averaged. The bars average the measured timestamp shifts for periods in each group of years.  
  Proposed fix: Jede Säule zeigt die mittlere Zeitstempelverschiebung für eine Gruppe von Jahren in der getesteten Hälfte. Keine dieser Gruppen wurde separat getestet; die andere Hälfte ergab andere Werte (−12 Sekunden für 2022–26). „Später als erwartet“ bezieht sich auf die aufgezeichneten Zeiten benachbarter Blöcke, nicht auf die tatsächliche Zeit.
- **F15** (critical, segment 81): The second scenario starts with the unqualified indicative “Oder einige Gruppen von Minern verschoben …”. After the preceding hypothetical sentence has ended, this can read as something the study found rather than another supposition.  
  Proposed fix: Oder nehmen wir an, einige Gruppen von Minern hätten aufgezeichnete Zeiten verschoben, die meisten aber nicht.
- **F16** (major, segment 85): “Den Abstand bis zum letzten Block” does not say where that interval starts and can be read as the time from the start of the period. The comparison uses the two intervals immediately adjoining the last block.  
  Proposed fix: Für den Test der Zeitstempel haben wir den Zeitabstand vom unmittelbar vorhergehenden Block zum letzten Block des Zeitraums mit dem Zeitabstand von diesem letzten zum unmittelbar folgenden Block verglichen.
- **F17** (critical, segment 91): “Bis zu etwa zwei Stunden vor der Uhr des Netzwerks” can be read as two hours earlier. The allowance in the English is for a timestamp later than the network clock.  
  Proposed fix: <b>Genaue Zeiten.</b> Der Zeitstempel eines Blocks darf bis zu etwa zwei Stunden später liegen als die von der Netzwerkuhr angezeigte Zeit und kann auch früher liegen. Dieser Spielraum ist kein gemessener Fehler, und Fehler an den beiden Enden eines Tages müssen sich nicht ausgleichen.
- **F18** (major, segment 95): “Bei der zeitlichen Planung ihrer Blöcke” adds deliberate planning. The research question is whether timing differs, not whether a pool planned it.  
  Proposed fix: Unterscheiden sich einzelne Mining-Pools rund um die zweiwöchentliche Schwierigkeitsanpassung darin, wann ihre Blöcke entstehen oder welche Zeiten sie darin eintragen, ohne dass dies im netzwerkweiten Mittelwert erkennbar ist?
- **F19** (major, segment 101): “Den Time-Warp-Angriff … schließen” obscures that the proposal aims to prevent the attack. “Großteil” can suggest a larger share than the majority in the English.  
  Proposed fix: Der Vorschlag <a href="https://bips.dev/54">BIP 54</a> soll den Time-Warp-Angriff durch Miner mit der Mehrheit der Rechenleistung verhindern. Ein solcher Angriff könnte die Schwierigkeit über viele Zeiträume hinweg senken. Diese Studie untersucht weder den Angriff noch die Frage, ob der Vorschlag wirken würde.
- **F20** (critical, segment 103): “Die Ergebnisse sind festgelegt” suggests the results were stipulated. The English says that the results of this version are fixed and will not be overwritten.  
  Proposed fix: Die Blockdaten reichen bis zum 12. Dezember 2026, die getestete Hälfte endet am 27. November 2026, und die Ergebnisse dieser Version bleiben unverändert.
- **F21** (critical, segment 121): “10.000 Ziehungen” can refer to 10,000 individual draws of periods. The count is of bootstrap resamples, each of which is a sample of periods.  
  Proposed fix: Die Schätzungen sind Mittelwerte über Zeiträume; die 95-%-Intervalle wurden mit dem Perzentil-Bootstrap über Zeiträume berechnet (10.000 Bootstrap-Stichproben, Seed 19).
- **F22** (major, segment 136): “Ungeklärt” replaces the glossary's fixed German status label for “Unresolved” in the finding register.  
  Proposed fix: Replace <b>Ungeklärt</b> with <b>Nicht geklärt</b> and use “ist nicht geklärt” in the closing clause.
- **F23** (critical, segment 141): The repeated “bis zu etwa zwei Stunden vor der Uhr des Netzwerks” can reverse the direction of the allowance.  
  Proposed fix: <b>Genaue Zeiten.</b> Der Zeitstempel eines Blocks darf bis zu etwa zwei Stunden später liegen als die von der Netzwerkuhr angezeigte Zeit und kann auch früher liegen. Dieser Spielraum ist kein gemessener Fehler, und Fehler an den beiden Enden eines Tages müssen sich nicht ausgleichen.
- **F24** (major, segment 144): “Abstand bis zum letzten Block” and “Abstand nach ihm” leave the endpoints of the two intervals unspecified. In this definition, both intervals are between adjacent blocks.  
  Proposed fix: <b>Zeitstempel-Verschiebung:</b> die Hälfte der Differenz zwischen dem Zeitabstand vom unmittelbar vorhergehenden zum letzten Block des Zeitraums und dem Zeitabstand von diesem letzten zum unmittelbar folgenden Block. Der zweite Abstand wird auf die alte Schwierigkeit skaliert. Ein Zeitstempel, der später als die tatsächliche Zeit liegt, erhöht den Messwert.
- **F25** (critical, segment 152): “Vor der Sichtung der Bestätigungsdaten” turns the English heading's unspecified “before looking” into an explicit claim about when the confirmation data were first inspected. The study specifically limits what its recorded chronology establishes about inspection.  
  Proposed fix: Was wir für die Tests vorab festgelegt haben
- **F26** (critical, segment 157): “In Bitcoin-Block 980.194 festgehalten” can mean the manifest timestamp itself was written into that block. The English says that the block attests to it.  
  Proposed fix: <b>Eine Minute nach dem Einfrieren:</b> Der Zeitstempel des Manifests wurde eingereicht. Etwa 35 Minuten später wurde er durch Bitcoin-Block 980.194 belegt.
- **F27** (critical, segment 163): “10.000 Neuziehungen” can refer to individual draws rather than the 10,000 resampled datasets used to construct the intervals.  
  Proposed fix: Die Intervalle sind 95-%-Perzentil-Bootstrap-Intervalle über Zeiträume (10.000 Bootstrap-Stichproben).
- **F28** (critical, segment 208): “Höhenbereiche bei 225.000, 500.000 und 700.000” does not identify those heights as boundaries between ranges. “Lag der mittlere Überschuss … bei 5,1 % langsamer” also leaves it unclear whether 5.1% is the H1 measure or a raw comparison.  
  Proposed fix: <b>Eine Epoche über 5 % beim H1-Maß:</b> In den Jahren 2018 bis 2021 (Blöcke 500.000 bis 699.999; die Epochen sind durch die Blockhöhen 225.000, 500.000 und 700.000 voneinander abgegrenzt) ergab das H1-Maß für den letzten Tag in der getesteten Hälfte im Mittel eine Verlangsamung um 5,1 % (49 Zeiträume).
- **F29** (major, segment 209): “Kein reiner Geschwindigkeitsunterschied” does not preserve the specific distinction between the adjusted comparison and a raw difference in block pace.  
  Proposed fix: Das ist ein beschreibender Vergleichswert, kein unbereinigter Unterschied im Blocktempo.
- **F30** (major, segment 228): “Zeitverspätung” is unclear in a standalone chart title and can suggest that blocks arrived late. The second measure concerns the times recorded in blocks.  
  Proposed fix: Bei Bitcoin blieben die Verlangsamung der Blockerzeugung und die Verschiebung der in Blöcken eingetragenen Zeiten deutlich unter den jeweiligen Schwellen.
- **F31** (critical, segment 229): “Anteil” drops the explicit unit “percent.” The subtitle needs to distinguish percentages of two different thresholds from percentage changes in the underlying measurements.  
  Proposed fix: Wie viel Prozent des jeweils relevanten Effekts wurden erreicht? Ergebnisse aus 235 getesteten Zeiträumen.
- **F32** (major, segment 230): “Vergleichen Sie also keine der beiden” has no clear referent and may be read as referring to the units. The warning is not to compare the two percentages with each other.  
  Proposed fix: Jeder Balken zeigt, wie viel Prozent der jeweils vorab festgelegten Schwelle erreicht wurden. Die gestrichelte Linie markiert 100 %. Die langsamere Blockerzeugung erreichte 32 % ihrer Schwelle, die spätere Datierung der Blöcke 12 % ihrer Schwelle. Vergleichen Sie die beiden Anteile nicht miteinander: Die zugrunde liegenden Messgrößen haben unterschiedliche Einheiten.
- **F33** (major, segment 236): The repeated “vergleichen Sie also keine der beiden” again leaves unclear what the reader must not compare.  
  Proposed fix: Jeder Balken zeigt, wie viel Prozent der jeweils vorab festgelegten Schwelle erreicht wurden. Die gestrichelte Linie markiert 100 %. Die langsamere Blockerzeugung erreichte 32 % ihrer Schwelle, die spätere Datierung der Blöcke 12 % ihrer Schwelle. Vergleichen Sie die beiden Anteile nicht miteinander: Die zugrunde liegenden Messgrößen haben unterschiedliche Einheiten.
- **F34** (critical, segment 246): “Mit seinem eigenen Balken” points the reader to a graphical bar. Here “its own bar” means the threshold set for that measure.  
  Proposed fix: Die beiden Tests verwenden unterschiedliche Messgrößen (die Verlangsamung in Logarithmen, die Zeitstempelverschiebung in Sekunden). Vergleichen Sie daher jeden Punkt nur mit der für seine Messgröße festgelegten Schwelle.
- **F35** (critical, segment 268): The repeated “innerhalb von etwa 1,5 % des Trends” can be read as a fraction of the trend instead of a deviation from it.  
  Proposed fix: Tag für Tag betrachtet, ist das Zwei-Wochen-Profil nahezu flach: An keinem Tag weicht der Wert um mehr als etwa 1,5 % vom Trend des Zeitraums ab.
- **F36** (critical, segment 271): “Sie zeigen also keine jüngste Veränderung” can be read as showing that no recent change occurred. The English says the figures do not establish that a recent change occurred.  
  Proposed fix: Aus diesen Zahlen lässt sich daher keine Veränderung in jüngerer Zeit ableiten.
- **F37** (critical, segment 273): “Die berücksichtigt, dass die Rechenleistung während des Zeitraums wächst” states that computing power grew. The English says that the fitted line allows for such growth, not that growth was observed.  
  Proposed fix: … gegenüber einer Geraden durch alle vierzehn Tage (die einen möglichen Anstieg der Rechenleistung während des Zeitraums berücksichtigt).
- **F38** (major, segment 274): “Die frühere Hälfte” can mean the chronologically earlier periods. The two halves alternate; the reference is to the half explored first.  
  Proposed fix: Die Werte nach Epochen sind rein beschreibend. Die Epochen wurden nicht separat getestet, und in der zuerst explorierten Hälfte ergaben sich andere Werte.
- **F39** (critical, segment 276): “Oder einige Pools verschoben Zeitstempel” again lets a hypothetical alternative read as an observation.  
  Proposed fix: Oder nehmen wir an, einige Pools hätten Zeitstempel verschoben, die meisten aber nicht.
- **F40** (critical, segment 279): “Unterscheiden könnte” weakens “what would tell these apart.” The following sentence, not this one, qualifies what the comparison could uncover.  
  Proposed fix: Den Unterschied würde folgender Vergleich zeigen: die Zahl der Blöcke je Pool und ihre Zeitstempel rund um jede Anpassung, verglichen mit den von anderen Knoten unabhängig aufgezeichneten Ankunftszeiten der Blöcke.
- **F41** (major, segment 283): “Zielt darauf ab” has no clear object after the statement that an attack is not impossible. The proposal is aimed at preventing the time-warp attack.  
  Proposed fix: Die vorgeschlagene Regeländerung <a href="https://bips.dev/54">BIP 54</a> soll den Time-Warp-Angriff verhindern. Diese Studie prüft den Vorschlag nicht.
- **F42** (critical, segment 284): “Wenn eine Gruppe gewänne, würden sich alle ihre Mitglieder zurückhalten” reverses the condition: the English says that all members holding back would benefit the group, not that the group benefiting would make everyone hold back.  
  Proposed fix: Die Frage dahinter ist viel älter als Bitcoin: Wenn eine Gruppe davon profitieren würde, dass sich alle ihre Mitglieder zurückhalten, jedes einzelne Mitglied aber mehr davon hätte, sich nicht zurückzuhalten, halten sie sich dann trotzdem zurück?
- **F43** (critical, segment 311): “Der Nachweis ist in Bitcoin-Block 980.194 festgehalten” can say that the OpenTimestamps proof file is stored in the block. The English says it is attested through that block.  
  Proposed fix: Der Nachweis wurde durch Bitcoin-Block 980.194 belegt, noch vor dem Durchlauf auf der Bestätigungshälfte.

## Could not verify

- Exact correspondence with headings and official German titles on linked pages not included in the supplied segments.
- Chart rendering, visual placement of labels and the fit of corrected wording in chart images.
- The procedural wording for carrying out the time-warp attack in segment 226 was not reviewed or revised.

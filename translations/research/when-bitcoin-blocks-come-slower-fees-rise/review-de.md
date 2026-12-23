# Translation review: /de/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `86ab5c14d366cef6dcc884aa5af086205011fd6c6dfb5765f649efba2d85b2a5`; 16591 tokens in, 8562 out; about $0.12.

Segments reviewed this round: [2, 23, 25, 30, 53, 68, 88, 110, 130, 139, 141, 142, 164, 165, 173, 186, 193, 197, 231, 242, 248, 254, 276, 319] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The German description drops context needed to understand the finding on its own, and several passages change what a statistic refers to or add assumptions about the analysis or miners’ intentions.

## Findings

- **F1** (major, segment 2): „Gebühr je Platzeinheit“ and „günstigster Platz“ do not tell a reader what the space is for, and the explanation that blocks are groups of transactions is missing. „Volle Blöcke, Großminer: offen“ uses an unexplained label and drops the question of whether either factor mattered.  
  Proposed fix: Von 2016 bis 2024 stiegen bei Bitcoin die Gebühren je Einheit an Platz für Transaktionen, wenn Blöcke (Gruppen von Transaktionen) seltener eintrafen, und sanken, wenn sie häufiger eintrafen. Am stärksten war das beim günstigsten Platz für Transaktionen. Ob volle Blöcke oder große Betreiber, die Bitcoin-Blöcke erzeugen, dabei eine Rolle spielten, blieb offen.
- **F2** (critical, segment 53): „Im Verhältnis zur Periode davor“ adds a specific reference period to the description of the horizontal axis. The English says only that dots farther right represent slower periods.  
  Proposed fix: Punkte weiter rechts stehen für Perioden, in denen Bitcoin-Blöcke seltener eintrafen.
- **F3** (critical, segment 68): „Im Verhältnis zur Periode davor“ adds a specific reference period to the description of the horizontal axis. The English says only that dots farther right represent slower periods.  
  Proposed fix: Punkte weiter rechts stehen für Perioden, in denen Bitcoin-Blöcke seltener eintrafen.
- **F4** (major, segment 88): „Gängige Knappheit“ suggests a common type of shortage rather than ordinary scarcity as distinct from space being withheld. „Irgendein Miner Platz beschränkt hat“ does not clearly say that the question concerns a restriction on the supply of block space.  
  Proposed fix: Use „Um gewöhnliche Knappheit an Blockplatz davon zu unterscheiden, dass Blockplatz zurückgehalten wird, haben wir zwei Vorhersagen getestet.“ and „Offen bleibt also, ob irgendein Miner das Angebot an Blockplatz eingeschränkt hat, und warum.“
- **F5** (major, segment 130): „Über das Blockgewicht … berechnet“ does not clearly convey that the fee-rate percentiles are determined by transaction weight within each block, excluding the coinbase transaction.  
  Proposed fix: getblockstats-Gebührensatz-Perzentile, die Bitcoin Core nach dem Gewicht der Transaktionen im Block bestimmt, ohne die Coinbase-Transaktion (die erste Transaktion des Blocks) einzubeziehen
- **F6** (critical, segment 130): „Median-Steigung“ can mean the median of multiple slopes. Both reported values are slopes for the median fee rate.  
  Proposed fix: Replace both instances of „Median-Steigung“ with „Steigung für den medianen Gebührensatz“.
- **F7** (critical, segment 130): „Füllgrad-Differenz“ makes −49 % sound like a difference in block fullness. H2 reports a difference in slope by fullness, expressed relative to the absolute slope.  
  Proposed fix: H2 Steigungsdifferenz nach Füllgrad, ausgedrückt als Anteil von |Steigung|: -49 % (-144 % bis +14 %): <b>nicht geklärt</b>.
- **F8** (critical, segment 130): „Untere Grenze“ and „obere Grenze“ can be read as interval endpoints. Each is a concentration bound with its own estimate and interval.  
  Proposed fix: H3 Konzentrationsinteraktion über den HHI-Interquartilsabstand, ausgedrückt als Anteil von |Steigung|: bei der unteren Konzentrationsgrenze +44 % (-13 % bis +148 %), nicht geklärt; bei der oberen Konzentrationsgrenze +28 % (+12 % bis +199 %), entgegengesetzte Richtung; insgesamt <b>nicht geklärt</b>.
- **F9** (major, segment 141): „Bündelung von Transaktionen durch Börsen“ describes grouping transactions rather than combining payments in a transaction. „Erhöhen der Gebühr bereits gesendeter Transaktionen“ can also narrow fee-bumping to raising the original transaction’s own fee, although the English does not specify a method.  
  Proposed fix: Use „das Bündeln mehrerer Zahlungen in einer Transaktion durch Börsen“ and „nachträgliche Gebührenanhebungen“.
- **F10** (critical, segment 141): „Die Preisrendite der zweiten Periode“ omits Bitcoin, the asset whose price return is used as the control variable.  
  Proposed fix: Die Bitcoin-Preisrendite der zweiten Periode ist keine Kontrolle für Transaktionsnachfrage, Volatilität oder Regimewechsel, gemeinsame Nachfrageschocks oder Unterschiede zwischen Epochen.
- **F11** (critical, segment 142): „Keine Stichprobenintervalle einer Grundgesamtheit“ obscures the limitation: all eligible periods are included, so these intervals do not measure uncertainty from sampling a population. „Nach der Untersuchung derselben Geschichte“ also makes it hard to see that the model and thresholds were chosen after exploring the very same data.  
  Proposed fix: Die Intervalle zeigen, wie stark die Schätzungen von bestimmten Abschnitten des Untersuchungszeitraums abhängen (Blöcke von etwa 16 Wochen). Alle Perioden, die die Kriterien erfüllen, sind enthalten. Die Intervalle geben daher nicht die Unsicherheit an, die bei einer Stichprobe aus einer Grundgesamtheit entsteht. Das Resampling gleicht auch nicht aus, dass Modell und Schwellenwerte erst nach der explorativen Auswertung derselben historischen Daten gewählt wurden.
- **F12** (critical, segment 142): „Rangdefiziente Schätzungen“ attributes rank deficiency to the estimates rather than to the draws, and „2,5 % undefinierte Bootstrap-Schätzungen“ changes what the protocol counts from draws to estimates.  
  Proposed fix: Bei einer Prüfung, die die 2.000 Bootstrap-Ziehungen (und die Varianten für Blocklänge und Füllgrad) erneut durchspielte, gab es weder Ziehungen mit undefiniertem Ergebnis noch Ziehungen mit Rangdefizit. Die 2,5-%-Regel des Protokolls für undefinierte Ziehungen griff daher nicht, und keine Ergebnisklasse änderte sich.
- **F13** (major, segment 164): „Über das Blockgewicht gebildet“ leaves the weighting of the fee-rate percentiles unclear, and „seine Zeit“ does not clearly identify the block time returned by the call.  
  Proposed fix: <b>Extraktion:</b> Ein Standardaufruf je Block, <code>getblockstats</code>, liefert die Gebührensatz-Perzentile des Blocks in sats pro virtuellem Byte (nach dem Gewicht der Transaktionen im Block bestimmt, ohne die Coinbase-Transaktion), sein Gewicht, die Zahl seiner Transaktionen und seinen Zeitstempel.
- **F14** (critical, segment 186): „Absichtlich zurückgehaltener Blockplatz“ adds an inference about intent to a decision rule that refers only to the predicted direction under restriction. „Konsistent“ also leaves unstated what the result must agree with.  
  Proposed fix: H3: Veränderung der Steigung über den HHI-Interquartilsabstand, ausgedrückt als Anteil von |Steigung|, für jede Konzentrationsgrenze (negative Werte entsprechen der Vorhersage bei einer Einschränkung des Blockplatzangebots). Fünf einander ausschließende Klassen je Grenze; insgesamt „mit der Vorhersage vereinbar“ nur, wenn beide Grenzen eine relevante Interaktion in der bei einer Einschränkung vorhergesagten Richtung zeigen; „nicht gestützt“ nur, wenn beide in die entgegengesetzte Richtung weisen oder keine relevante Interaktion zeigen; andernfalls nicht geklärt.
- **F15** (critical, segment 193): „Absichtlich zurückgehaltenem Blockplatz“ adds intent to the restriction prediction. The bare labels „untere Grenze“ and „obere Grenze“ also risk being read as interval endpoints rather than concentration bounds with separate estimates.  
  Proposed fix: Bei der unteren Konzentrationsgrenze: +102 % (+16 % bis +293 %); bei der oberen Konzentrationsgrenze: +31 % (+8 % bis +198 %). Beide Intervalle liegen über null, also in der entgegengesetzten Richtung zu der, die bei einer Einschränkung des Blockplatzangebots vorhergesagt wird. Diese Sensitivitätsprüfung ändert die Einstufung nach dem eingefrorenen Protokoll nicht.
- **F16** (critical, segment 197): „Ihr Kehrwert“ refers grammatically to „Steigung“ rather than to „Betrag“. The reported positive reciprocal, about 0.35, is the reciprocal of the magnitude, not of the negative slope reported earlier.  
  Proposed fix: Der Betrag der für den medianen Gebührensatz geschätzten Steigung liegt mit 2,9 über diesem Bereich (der Kehrwert dieses Betrags, etwa 0,35, ergibt sich rein rechnerisch und ist keine identifizierte Nachfrageelastizität)
- **F17** (major, segment 197): „Dies ist keine erste Schätzung“ can sound as if the estimate is not preliminary. The English says that the relationship had already been estimated before this study.  
  Proposed fix: Der Zusammenhang zwischen Blockangebot und Gebühren wurde also schon zuvor geschätzt.
- **F18** (critical, segment 231): „Perioden mit langsameren Blöcken“ can mean that individual blocks took longer to process. The finding is about how frequently blocks arrived.  
  Proposed fix: In diesen Jahren lagen die Gebührensätze in Perioden, in denen die Blöcke seltener eintrafen, deutlich höher; das ist ein Zusammenhang, kein Nachweis dafür, dass das seltenere Eintreffen der Blöcke den Gebührenanstieg verursacht hat.
- **F19** (major, segment 242): „Einige wenige große Miner die meisten fanden“ leaves an unexplained loanword in standalone alt text and can suggest that the operators discovered blocks that already existed, rather than producing most of them.  
  Proposed fix: Die Gebühren stiegen nicht eindeutig stärker, wenn die Bitcoin-Blöcke (Gruppen von Transaktionen) voller waren oder wenige große Betreiber die meisten Blöcke erzeugten.
- **F20** (major, segment 248): „Einige wenige große Miner die meisten fanden“ leaves an unexplained loanword in standalone alt text and can suggest that the operators discovered blocks that already existed, rather than producing most of them.  
  Proposed fix: Die Gebühren stiegen nicht eindeutig stärker, wenn die Bitcoin-Blöcke (Gruppen von Transaktionen) voller waren oder wenige große Betreiber die meisten Blöcke erzeugten.
- **F21** (major, segment 254): „Mit ihrem Bereich“ attaches the range to the usual fee response rather than to the estimated change in that response. „Oberes/unteres Zuordnungsszenario“ also introduces an unexplained assignment scenario where the English refers to two measures of concentration.  
  Proposed fix: Use „Jeder Punkt zeigt, wie stark sich die übliche Gebührenreaktion ändert, zusammen mit dem Bereich für diese Veränderung.“ Replace „das obere Zuordnungsszenario“ and „das untere Zuordnungsszenario“ with „das obere Konzentrationsmaß“ and „das untere Konzentrationsmaß“.
- **F22** (major, segment 276): „Während Blöcke teilweise leer bleiben“ describes unused space without preserving the distinction that the blocks were left partly empty while transactions were waiting. That distinction matters because this is proposed evidence for telling scarcity from restriction, not a finding of the study.  
  Proposed fix: Um beides zu unterscheiden, könnte man etwa prüfen, ob die Gebühren steigen, während Blöcke teilweise leer gelassen werden und Transaktionen auf ihre Aufnahme warten – das hat diese Studie nicht geprüft – und ob der Effekt mit der Konzentration der Mining-Pools stärker wird.
- **F23** (major, segment 319): „Redaktionelle Freigabe“ names a type of approval but does not preserve the attribution to the editor who approves publication.  
  Proposed fix: Freigabe zur Veröffentlichung durch die redaktionell verantwortliche Person

## Could not verify

- Without the chart or its axis label, I could not verify whether the horizontal axis in segments 53 and 68 actually uses the immediately preceding period as its reference.
- The English in segment 186 does not specify unambiguously whether one bound pointing in the opposite direction and the other showing no material interaction together qualify as “not supported.” That case would need to be checked against the protocol.

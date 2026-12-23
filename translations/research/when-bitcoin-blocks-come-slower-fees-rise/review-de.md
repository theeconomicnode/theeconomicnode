# Translation review: /de/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ee0eeea9643c98322dfd7ec8069336a65ac873ba844ecac8f44802a813b1d6f3`; 15552 tokens in, 6551 out; about $0.10.

Segments reviewed this round: [2, 53, 68, 88, 130, 141, 142, 164, 186, 193, 197, 231, 242, 248, 254, 276, 319] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description loses context needed to stand alone, the chart alt text is unclear about what the 95% refers to, and several methods and results passages obscure what was calculated or what remained unresolved.

## Findings

- **F1** (major, segment 2): “Die Gebühr je Platzeinheit” omits Bitcoin, and “bei selteneren Blöcken” drops the explanation that blocks are batches of transactions. “Volle Blöcke, große Miner: offen” names two factors but does not say what remained unresolved about them.  
  Proposed fix: 2016–2024 stiegen die Bitcoin-Gebühren je Einheit Platz im Block, wenn die Blöcke (Bündel von Transaktionen) seltener eintrafen, und sanken, wenn sie häufiger eintrafen. Beim günstigsten Platz war die Veränderung am stärksten. Ob volle Blöcke oder große Betreiber, die Blöcke erzeugen, dabei eine Rolle spielten, ist nicht geklärt.
- **F2** (major, segment 130): “Nach dem Gewicht der Transaktionen im Block bestimmt” does not make clear that transaction weight is used to weight the fee rates when computing the percentiles, not to rank the transactions.  
  Proposed fix: getblockstats-Gebührensatz-Perzentile, bei deren Berechnung Bitcoin Core die Gebührensätze nach dem Gewicht der jeweiligen Transaktion gewichtet und die Coinbase-Transaktion (die erste Transaktion des Blocks) ausschließt
- **F3** (major, segment 130): In “Median über die Blöcke der Periode des q-ten Perzentil-Gebührensatzes des Blocks,” the nested phrases obscure the order of calculation: first take the q-th percentile within each block, then take the median across blocks in the period.  
  Proposed fix: Gebührensatz q = Median der Gebührensätze, die in den einzelnen Blöcken der Periode jeweils dem q-ten Perzentil entsprechen (q = 10, 50, 90).
- **F4** (major, segment 141): “Zusammensetzung der Gebührensätze” can be read as the components that make up a fee rate. The English refers to the distribution of fee rates across confirmed transactions.  
  Proposed fix: die Verteilung der Gebührensätze bestätigter Transaktionen
- **F5** (critical, segment 142): “Eine Prüfung, die … erneut durchspielte, gab es weder Ziehungen …” leaves the sentence without a verb reporting what the audit found and can initially be read as saying there was no audit. “Keine Klasse ändert sich” also obscures that none of the result classifications changed.  
  Proposed fix: Bei einer Prüfung, die die 2.000 Bootstrap-Ziehungen (und die Varianten für Blocklänge und Füllgrad) erneut durchspielte, fanden sich weder Ziehungen mit undefiniertem Ergebnis noch Ziehungen mit Rangdefizit. Die 2,5-%-Regel des Protokolls für undefinierte Ziehungen griff daher nicht, und keine Einstufung änderte sich.
- **F6** (major, segment 164): “Nach dem Gewicht der Transaktionen im Block bestimmt” leaves unclear that the fee rates are weighted by transaction weight when calculating the percentiles.  
  Proposed fix: (bei der Berechnung werden die Gebührensätze nach dem Gewicht der jeweiligen Transaktion gewichtet; die Coinbase-Transaktion bleibt unberücksichtigt)
- **F7** (major, segment 197): “Dieser Test wurde nicht geklärt” makes the test itself sound unclear. The English says the test did not settle whether the fee response strengthened with concentration.  
  Proposed fix: Wir testen eine Vorhersage ihres Mechanismus, nämlich dass die Reaktion der Gebühren auf das Angebot mit der Konzentration stärker wird. Mit diesem Test wurde die Frage nicht geklärt.
- **F8** (major, segment 242): “Bereichen, deren wir uns zu 95 % sicher sind” leaves a standalone reader unsure what the 95% describes and invites a reading as a probability that the true value is in the range. Segment 142 identifies these as 95% intervals and explicitly rules out that reading.  
  Proposed fix: Punkte mit Unsicherheitsbereichen (95-%-Intervallen), 2016–2024: Die Bitcoin-Gebühren stiegen nicht eindeutig stärker, wenn die Blöcke (Bündel von Transaktionen) voller waren oder wenn wenige große Betreiber die meisten Blöcke erzeugten. Keiner der Bereiche klärt eine dieser Fragen.
- **F9** (major, segment 248): “Bereichen, deren wir uns zu 95 % sicher sind” leaves a standalone reader unsure what the 95% describes and invites a reading as a probability that the true value is in the range. Segment 142 identifies these as 95% intervals and explicitly rules out that reading.  
  Proposed fix: Punkte mit Unsicherheitsbereichen (95-%-Intervallen), 2016–2024: Die Bitcoin-Gebühren stiegen nicht eindeutig stärker, wenn die Blöcke (Bündel von Transaktionen) voller waren oder wenn wenige große Betreiber die meisten Blöcke erzeugten. Keiner der Bereiche klärt eine dieser Fragen.
- **F10** (major, segment 276): “Unser Test der Konzentration wurde nicht geklärt” says the test itself was not clarified rather than that its result left the concentration question unresolved.  
  Proposed fix: Mit unserem Test wurde nicht geklärt, ob der Effekt mit der Pool-Konzentration wächst. Eine zusätzliche Prüfung mit einem Term für das Produkt aus Angebot und Jahr (der Zeiteffekte nicht beseitigt) deutete in die entgegengesetzte Richtung zu der, die bei zurückgehaltenem Blockplatz zu erwarten wäre.

## Could not verify

- Segment 88: “the middle of the years studied” supports a median reading but does not specify which observations enter that median.
- Segment 186: “both are opposite or no material interaction” does not make explicit whether a mixed pair qualifies for “not supported.” The German permits a mixed pair.
- First-use glosses across the full page cannot be verified from the follow-up excerpts alone.

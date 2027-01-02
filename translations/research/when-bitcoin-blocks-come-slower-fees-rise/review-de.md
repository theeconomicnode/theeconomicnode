# Translation review: /de/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `e27999f672c06569a717fda92cebcd6c1a5627889b46c0ffe11305a1a773f55a`; 14230 tokens in, 6689 out; about $0.10.

Segments reviewed this round: [2, 130, 141, 142, 164, 197, 242, 248, 276] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The German description omits where the fee response was strongest, the methods text assigns a more specific meaning to two reported bounds than the English provides, and both alt texts replace a plain-language statement of certainty with a technical label.

## Findings

- **F1** (critical, segment 2): The translation stops at «sanken bei häufigeren» and omits «most for the cheapest space». The stronger response at the low end of the fee distribution applies to both rises and falls.  
  Proposed fix: 2016–2024 stiegen die Bitcoin-Gebühren pro Einheit Blockplatz, wenn Blöcke (Bündel von Transaktionen) in größeren Abständen eintrafen, und sanken, wenn sie in kürzeren Abständen eintrafen. Am stärksten war diese Reaktion bei den niedrigsten Gebührensätzen.
- **F2** (major, segment 2): «Volle Blöcke, große Miner: offen» names two topics but does not tell a reader seeing the description on its own what remains open: whether either factor mattered for the fee response.  
  Proposed fix: Ob volle Blöcke oder große Blockproduzenten bei dieser Gebührenreaktion eine Rolle spielten, ist nicht geklärt.
- **F3** (critical, segment 130): «bei der unteren Konzentrationsgrenze» and «bei der oberen Konzentrationsgrenze» make +44 % and +28 % sound like estimates evaluated at two concentration levels. The English reports results for a «lower bound» and an «upper bound» without identifying them as concentration levels at which the estimates were evaluated.  
  Proposed fix: H3 Konzentrationsinteraktion über den HHI-Interquartilsabstand, ausgedrückt als Anteil von |Steigung|: untere Schranke +44 % (-13 % bis +148 %), nicht geklärt; obere Schranke +28 % (+12 % bis +199 %), entgegengesetzte Richtung; insgesamt <b>nicht geklärt</b>.
- **F4** (major, segment 141): «Der Füllgrad selbst folgt der Nachfrage» can read as a directional or lagged response. «Tracks demand» says that fullness reflects demand, without specifying a lag or establishing causation.  
  Proposed fix: Der Füllgrad selbst spiegelt die Nachfrage wider.
- **F5** (major, segment 141): «ist keine Kontrolle für» is an English calque that can be read as a statement about monitoring or controlling demand. The limitation is that using the price return in the model does not statistically account for the listed factors.  
  Proposed fix: Mit der Bitcoin-Preisrendite der zweiten Periode als Kontrollvariable werden weder die Transaktionsnachfrage noch die Volatilität, Regimewechsel, gemeinsame Nachfrageschocks oder Unterschiede zwischen Epochen statistisch berücksichtigt.
- **F6** (critical, segment 242): «Unsicherheitsbereichen (95-%-Intervallen)» retains the number but turns «ranges we are 95% sure of» into a technical interval label. A standalone reader no longer gets the English statement about what the 95 % refers to.  
  Proposed fix: Punkte mit Bereichen, bei denen wir uns zu 95 % sicher sind, 2016–2024: Die Gebühren stiegen nicht eindeutig stärker, wenn die Blöcke (Gruppen von Transaktionen) voller waren oder einige wenige große Miner die meisten Blöcke erzeugten. Keiner der Bereiche liefert darauf eine klare Antwort.
- **F7** (critical, segment 248): «Unsicherheitsbereichen (95-%-Intervallen)» retains the number but turns «ranges we are 95% sure of» into a technical interval label. A standalone reader no longer gets the English statement about what the 95 % refers to.  
  Proposed fix: Punkte mit Bereichen, bei denen wir uns zu 95 % sicher sind, 2016–2024: Die Gebühren stiegen nicht eindeutig stärker, wenn die Blöcke (Gruppen von Transaktionen) voller waren oder einige wenige große Miner die meisten Blöcke erzeugten. Keiner der Bereiche liefert darauf eine klare Antwort.

## Could not verify

- The excerpts do not define exactly what the lower and upper H3 bounds in segment 130 represent.
- Segment 197 does not explicitly say that 2.9 is an absolute value; segment 130 reports the signed estimate as −2.89, which supports the German reading.
- The excerpts do not show whether «sats» was glossed at its first use on the page.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 10, 13, 14, 15, 17, 21, 23, 24, 26, 27, 28, 31, 32, 33, 35, 38, 40, 44, 48, 53, 68, 79, 87, 117, 118, 119, 120, 121, 122, 123, 124, 125, 133, 143, 166, 174, 214, 230, 232, 239, 241, 243, 249, 250, 251, 257, 278, 283, 284] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Publish as a labelled German translation only after the fixes below. The current wording changes what is counted in two places, obscures an unresolved question in the standalone description, and makes some statistical qualifications harder to recover.

- **F8** (major, segment 2): “Bei langsameren Blöcken” can suggest that individual blocks were slower to process. The finding concerns how often new blocks arrived.  
  Proposed fix: 2016–2024 lagen die Bitcoin-Gebühren tendenziell höher, wenn seltener neue Blöcke hinzukamen; niedrige Gebühren stiegen prozentual am stärksten.
- **F9** (critical, segment 2): “Volle Blöcke, große Mining-Gruppen: offen” names two topics but omits what remained unresolved: whether either played a role. The description must convey that limitation on its own.  
  Proposed fix: Ob volle Blöcke oder große Gruppen von Minern eine Rolle spielten, blieb ungeklärt.
- **F10** (major, segment 23): In a standalone chart title, “mittlere Gebühr” can be read as the arithmetic mean. “Mid-range” refers to the typical fee, as the chart labels specify.  
  Proposed fix: Die typische Bitcoin-Gebühr lag bei 10 % weniger Transaktionsbündeln pro Tag etwa 36 % höher
- **F11** (major, segment 119): “Bitcoins Miner könnten gemeinsam bremsen” leaves out what they could slow down. In the English title, “it” refers to Bitcoin, not to the miners’ own activity.  
  Proposed fix: [Die Miner von Bitcoin könnten das Netzwerk gemeinsam verlangsamen. Haben sie es getan?]
- **F12** (major, segment 120): The link replaces “On Bitcoin, small coins carry far more fees than value” with German. The glossary requires the exact English title followed by the German translation in square brackets. The current German wording can also be read as saying that the fees exceed the coins’ value, rather than comparing shares.  
  Proposed fix: <b>Gibt Kontext zu:</b> <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [Bei Bitcoin ist der Anteil kleiner Coins an den Gebühren weit größer als ihr Anteil am Wert].
- **F13** (critical, segment 124): “Mehr Bitcoin ausgegeben” changes a finding about how often large coins were spent into a finding about the amount of bitcoin spent. “Im genannten Zeitraum” also drops 2014–25 from the German title and can point to 2023–25 in the preceding question.  
  Proposed fix: [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, zuletzt war der Unterschied aber geringer].
- **F14** (critical, segment 125): “Coins unter 0,01 BTC” replaces the specified unit of analysis, transaction outputs, with coins.  
  Proposed fix: Werden Outputs unter 0,01 BTC in den zweiwöchigen Perioden mit den niedrigsten Gebührensätzen häufiger ausgegeben, wenn man ihr Alter berücksichtigt?
- **F15** (major, segment 239): “Nacheinander jedes Jahr … weggelassen” can suggest that removals accumulated. “Die gemeinsame Schätzung” does not make clear that the check concerns the estimate for the full period, not separate annual estimates.  
  Proposed fix: Auch wenn wir jeweils eines der Jahre von 2016 bis 2024 wegließen, lagen die Gebührensätze weiterhin höher, wenn Blöcke langsamer kamen. Damit prüfen wir die Schätzung für den gesamten Untersuchungszeitraum; das sind keine Schätzungen für einzelne Jahre.
- **F16** (critical, segment 278): “Eine Reaktion nahe null und unsicher” makes “unsicher” sound like a quality of the fee’s actual response. The English qualifies the estimate: it was near zero and uncertain.  
  Proposed fix: In diesen beiden Jahren wurde die Reaktion der typischen Gebühr auf das Blocktempo auf einen Wert nahe null geschätzt, allerdings mit Unsicherheit (26 Periodenpaare; etwa 0 % je 1 % Änderung, grob −1 bis +1), und 24 der 26 Paare stammen aus 2025.
- **F17** (major, segment 278): “Keine der beiden Zahlen” leaves readers to pick two values from several counts and percentage estimates. The English refers specifically to the two counts. “Es zeigt nicht” then leaves the subject of the limitation unclear.  
  Proposed fix: Keine der beiden Zählungen zeigt, dass eine Untergrenze bindend war. Aus den Zählungen geht weder hervor, dass die Gebühren nicht hätten reagieren können, noch dass die Untergrenze die geschätzte Reaktion nahe null verursacht hat.

## Minimal-diff review, 2027-01-01

Segments [121, 125, 294, 295] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The German title in segment 125 omits the period covered by the finding.

- **F18** (critical, segment 125): The German title, “Große Bitcoin-Coins wurden häufiger ausgegeben, zuletzt war der Unterschied aber geringer”, omits “In 2014–25”. The dates appear in the English link text, but the German title does not say which period the comparison covers.  
  Proposed fix: [Im Zeitraum 2014–25 wurden große Bitcoin-Coins häufiger ausgegeben; zuletzt war der Unterschied aber geringer]

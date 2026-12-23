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

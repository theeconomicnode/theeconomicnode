# Translation review: /de/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `bb1d5e6ce89d81bd05af459ed9b10ffba64f4ebf24cadc38aef326522964c4fd`; 15863 tokens in, 6985 out; about $0.10.

Segments reviewed this round: [2, 101, 105, 118, 121, 131, 182, 192, 195, 201, 269, 303] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The German needs to distinguish the amount of bitcoin moved from how often outputs were spent, preserve the date range in both translated citations, and state the test threshold and chart denominator without inviting a different reading.

## Findings

- **F1** (major, segment 2): In the standalone description, „kleine Coins“ does not identify the coins as pieces of bitcoin when they are introduced, and „als gleich alte 2013–16“ leaves the comparison group implicit.  
  Proposed fix: Zuletzt wurden kleine Bitcoin-Coins öfter ausgegeben als gleich alte Bitcoin-Coins in den Jahren 2013–16. Insgesamt wurde weniger Bitcoin ausgegeben; wie viel das Alter erklärt, ist nicht geklärt.
- **F2** (major, segment 101): The German title gloss replaces the explicit period with „im untersuchten Zeitraum“. The dates survive in the English link text but are missing from the German rendering.  
  Proposed fix: [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, zuletzt war der Unterschied aber geringer]
- **F3** (major, segment 101): „Wie stark Coins jeder Größe bewegt werden“ does not clearly identify how much bitcoin moves. That distinction matters here because the next clause switches to how often coins were spent at a given age.  
  Proposed fix: Die verlinkte Studie misst, wie viel Bitcoin in jeder Coin-Größenklasse bewegt wird;
- **F4** (major, segment 105): The German title gloss replaces „2014–25“ with „im untersuchten Zeitraum“, leaving German readers without the stated period in the translated title.  
  Proposed fix: [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, zuletzt war der Unterschied aber geringer]
- **F5** (major, segment 105): „Wie stark Coins der kleinsten Größen … bewegt werden“ obscures the question's contrast between a rise in how much bitcoin moves and a rise in how often small coins are spent relative to what their age predicts.  
  Proposed fix: Ist der Anstieg der bewegten Bitcoin-Menge in den kleinsten Coin-Größenklassen nach 2022 dieselbe Veränderung wie die höhere Häufigkeit, mit der kleine Coins gegenüber der allein aufgrund ihres Alters erwarteten Häufigkeit ausgegeben werden?
- **F6** (major, segment 118): „Die bereits 2009 ausgegebenen Bitcoin-Beträge … vom Bestand abgezogen“ describes subtracting amounts rather than removing spent outputs from the stock. In an age-based calculation, the distinction matters: the error left previously spent outputs in the starting stock.  
  Proposed fix: Der eingefrorene Loader hat die 2009 ausgegebenen Outputs nie aus dem Bestand entfernt, sodass jeder veröffentlichte Bestand ab 2010 noch 352.633 BTC in bereits ausgegebenen Outputs enthält und über der bis dahin planmäßig erzeugten Bitcoin-Menge liegt;
- **F7** (major, segment 118): „Die eingefrorene Ausgabe“ can mean a frozen edition of the publication. Here it is the original computed results that were retained alongside the corrected results.  
  Proposed fix: Die eingefrorenen Berechnungsergebnisse bleiben so erhalten, wie sie veröffentlicht wurden.
- **F8** (critical, segment 121): „Erreichen oder überschreiten“ explicitly allows equality in the general definition of the threshold. The English says the interval had to „clear“ it. The inclusive ≥ rule explicitly stated for H1 in segment 118 should not be generalized to every test.  
  Proposed fix: Eine „Schwelle“ ist der Wert, den das Intervall einer Schätzung nach der jeweiligen Prüfregel überschreiten musste.
- **F9** (major, segment 182): „What survives the alternatives“ is left in English even though it identifies a table readers need to find on this page, not the title of a cited work.  
  Proposed fix: Use the exact German table heading here. If it has not yet been set, use „Was bei alternativen Auswertungen Bestand hat“ both here and on the table.
- **F10** (major, segment 192): „Das gesonderte Anzahl-Ergebnis“ does not tell a German reader what is counted. The separate result is based on counting outputs rather than weighting them by their bitcoin amounts.  
  Proposed fix: sowie das gesonderte Ergebnis, bei dem Outputs einzeln gezählt statt nach ihrem Bitcoin-Betrag gewichtet wurden.
- **F11** (major, segment 201): „Der Wert pro Jahr“ does not identify +0,22 as a difference in spending frequency, and „um mindestens 0,05 öfter“ leaves the unit of the second threshold unclear. Neither number is a bitcoin amount or a percentage increase.  
  Proposed fix: Use „bei kleinen Coins lag die Häufigkeit des Ausgebens um +0,22 pro Jahr höher als in der größeren der beiden anderen Größenklassen, Spanne +0,14 bis +0,33“ and „Der Test verlangte außerdem, dass Coins aller Größen zusammengenommen und einzeln gezählt im Schnitt mindestens 0,05 Mal pro Jahr häufiger ausgegeben wurden, als allein aufgrund ihres Alters zu erwarten gewesen wäre.“
- **F12** (major, segment 269): „Anteil ihres Bitcoin-Betrags“ can be read as the fraction of each individual coin that was spent. The denominator is the combined bitcoin amount in the four-to-eight-year age group. „Zuvor … nicht ausgegeben“ also states a period without spending rather than making the age group explicit.  
  Proposed fix: Innerhalb eines Jahres ausgegebener Anteil am gesamten Bitcoin-Betrag in vier bis acht Jahre alten Bitcoin-Coins
- **F13** (major, segment 303): „Der Vergleich … übernimmt die Gewohnheiten jener Zeit“ sounds as if the comparison adopts those habits. The limitation is that the habits of 2013–16 are already reflected in the baseline used for comparison.  
  Proposed fix: Und in die Vergleichswerte für 2013–16 gehen die Gewohnheiten jener Zeit bereits ein.

## Could not verify

- Whether „Validierungsgrenzen“ in segment 118 and the table reference in segment 182 match the exact German headings on the page.
- Whether required first-use glosses occur at the first use on the full page; the intervening segments were not supplied.
- Whether „the larger of the other sizes“ in segments 118, 131 and 201 means the physically larger size class or the class with the higher measured result. The German chooses the former, a reading supported by the wording of segment 131, but the protocol definition was not supplied.

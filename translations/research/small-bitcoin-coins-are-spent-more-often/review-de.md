# Translation review: /de/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d0febe052ed9ec713f8ca17d6feecd85017f3165ed1716edf5f22dc1179f6f13`; 15359 tokens in, 5176 out; about $0.08.

Segments reviewed this round: [2, 101, 105, 118, 121, 182, 192, 201, 269, 303] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The linked study’s title turns a comparison of bitcoin amounts into one of spending frequency, and the explanation of the +0,22 result obscures that it is a difference between age-adjusted rates.

## Findings

- **F1** (major, segment 2): In the standalone description, „ausgegeben“ can be read as payment rather than movement on the blockchain, and „als gleich alte 2013–16“ leaves the earlier comparison group implicit.  
  Proposed fix: Zuletzt wurden kleine Bitcoin-Coins öfter ausgegeben (auf der Blockchain bewegt) als gleich alte Coins im Zeitraum 2013–16. Insgesamt wurde weniger Bitcoin ausgegeben; wie viel das Alter erklärt, ist nicht geklärt.
- **F2** (critical, segment 101): In the German translation of the linked title, „häufiger ausgegeben“ says that large coins were spent more often, but the linked study measures how much bitcoin moves. „Im untersuchten Zeitraum“ also omits the explicit 2014–25 period from the German title.  
  Proposed fix: Replace the bracketed wording only: [2014–25 wurde bei großen Bitcoin-Coins mehr Bitcoin ausgegeben, zuletzt war der Unterschied aber geringer].
- **F3** (critical, segment 105): „Häufiger ausgegeben“ in the bracketed title turns the linked study’s amount-based result into a frequency result, blurring the very distinction the question asks about. „Im untersuchten Zeitraum“ also omits 2014–25 from the German title.  
  Proposed fix: Replace the bracketed wording only: [2014–25 wurde bei großen Bitcoin-Coins mehr Bitcoin ausgegeben, zuletzt war der Unterschied aber geringer].
- **F4** (major, segment 192): „Verknüpften die Blockchain von Bitcoin mit Börsen“ can be read as a technical integration. The study linked activity recorded on the blockchain to exchanges and other intermediaries.  
  Proposed fix: Replace „verknüpften die Blockchain von Bitcoin mit Börsen und anderen Intermediären“ with „ordneten Aktivitäten auf der Bitcoin-Blockchain Börsen und anderen Intermediären zu“.
- **F5** (critical, segment 201): „Die Häufigkeit des Ausgebens [lag] um +0,22 pro Jahr höher“ presents +0,22 as a difference in observed spending frequency. It is the gap between the groups’ deviations from the rates expected on the basis of age alone, as specified in segment 118.  
  Proposed fix: Replace the parenthesis with „(bei kleinen Coins war die Abweichung von der allein aufgrund des Alters erwarteten Rate um +0,22 pro Jahr größer als in der größeren der beiden anderen Größenklassen; Spanne +0,14 bis +0,33)“.
- **F6** (critical, segment 269): „In vier bis acht Jahre alten Bitcoin-Coins“ does not make clear that the coins were already four to eight years old at the start of the one-year measurement window. A reader could include coins that reached that age during the year.  
  Proposed fix: Anteil des Bitcoin-Betrags, der innerhalb eines Jahres ausgegeben wurde, bei Bitcoin-Coins, die zu Beginn dieses Zeitraums bereits vier bis acht Jahre alt waren
- **F7** (critical, segment 303): „In die Vergleichswerte für 2013–16 gehen die Gewohnheiten jener Zeit bereits ein“ locates the effect in the historical values alone. The English limitation is about the comparison itself: choosing 2013–16 as the reference brings that period’s habits into the comparison.  
  Proposed fix: Und wenn 2013–16 als Vergleichszeitraum dient, gehen die Gewohnheiten jener Zeit in den Vergleich ein.

## Could not verify

- The excerpts do not show the first on-page uses of the glossary terms that require a gloss.
- The actual German heading „Validierungsgrenzen“ and the German title of the table cited in segment 182 were not supplied, so exact matches could not be checked.
- In segments 118 and 201, the English does not unambiguously identify whether „the larger“ means the larger coin-size class or the class with the larger residual. The German chooses the larger size class.

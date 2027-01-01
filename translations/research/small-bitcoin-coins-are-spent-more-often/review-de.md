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

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 9, 12, 13, 15, 23, 24, 25, 26, 30, 31, 38, 41, 46, 47, 49, 54, 65, 113, 124, 132, 145, 160, 182, 199, 201, 203, 206, 214, 231, 234, 239, 240, 241, 247, 269, 299, 300] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The main findings retain their qualifications, but several passages need clearer wording to preserve what was measured, what it was compared with, or which result is sensitive to the analysis choices.

- **F8** (major, segment 2): In the standalone description, „ältere Coins“ does not explicitly identify the pieces being compared as Bitcoin-Coins, and „als gleich alte 2013–16“ leaves the role of 2013–16 unclear: it is the period when the comparison coins were spent, not when they were created.  
  Proposed fix: Erklären ältere Bitcoin-Coins, warum weniger vom bereits vorhandenen Bitcoin ausgegeben wird? Das ist nicht geklärt: Kleine Bitcoin-Coins wurden 2023–25 häufiger ausgegeben als gleich alte Coins in den Jahren 2013–16.
- **F9** (major, segment 6): In „als früher gleich alte Coins“, „früher“ can attach to „gleich alte“, as if the coins had formerly been the same age. It should modify when the comparison coins were spent.  
  Proposed fix: Und kleine Coins wurden häufiger ausgegeben als gleich alte Coins früher ausgegeben wurden.
- **F10** (major, segment 25): „Wie viel öfter“ can be read as a relative increase, and „+0,18 im Jahr“ does not resolve that ambiguity. The chart shows an absolute difference in the number of times a coin was spent per year, relative to same-age coins in 2013–16.  
  Proposed fix: Liniendiagramm für 2014 bis 2026. Es zeigt nach Größe der Bitcoin-Coins die Differenz zur Vergleichsgruppe: die Zahl der Vorgänge pro Coin und Jahr, bei denen ein Coin ausgegeben wurde, abzüglich der entsprechenden Zahl für gleich alte Coins in den Jahren 2013–16. Bei Coins unter 0,01 Bitcoin liegt die Differenz ab 2018 über null und beträgt 2023–25 etwa +0,18 pro Coin und Jahr. Bei größeren Coins erreicht sie 2017 ihren Höchstwert und liegt ab 2022 nahe null oder darunter.
- **F11** (major, segment 30): „Wie viel öfter“ can be read as a relative increase, and „+0,18 im Jahr“ does not resolve that ambiguity. The chart shows an absolute difference in the number of times a coin was spent per year, relative to same-age coins in 2013–16.  
  Proposed fix: Liniendiagramm für 2014 bis 2026. Es zeigt nach Größe der Bitcoin-Coins die Differenz zur Vergleichsgruppe: die Zahl der Vorgänge pro Coin und Jahr, bei denen ein Coin ausgegeben wurde, abzüglich der entsprechenden Zahl für gleich alte Coins in den Jahren 2013–16. Bei Coins unter 0,01 Bitcoin liegt die Differenz ab 2018 über null und beträgt 2023–25 etwa +0,18 pro Coin und Jahr. Bei größeren Coins erreicht sie 2017 ihren Höchstwert und liegt ab 2022 nahe null oder darunter.
- **F12** (critical, segment 124): The switch from „es ist gegenüber dieser Wahl nicht robust“ to „Sie hängt auch von den Zufallsziehungen ab“ obscures the limitation. „Sie“ can point to the choice or the frozen rule, but it is the H3 result that also varies with the random draws.  
  Proposed fix: Die eingefrorene Regel (Zwei-Quartals-Blöcke) bestimmt das Urteil. H3 ist nach dieser Regel nur knapp gestützt; der Befund ist gegenüber der Wahl der Blocklänge nicht robust. Der Befund hängt auch von den Zufallsziehungen ab: Eine zweite Implementierung der eingefrorenen Regel mit anderen Zufallsziehungen ergab für die untere Grenze von Bedingung (a) einen Wert zwischen etwa 0,045 und 0,052.
- **F13** (critical, segment 145): „Die Rate von 2–4 Jahren“ reads as if 2–4 years were the rate or its unit. It is the age range of the group whose rate is used for both older groups.  
  Proposed fix: …, sodass für beide älteren Gruppen die Rate der Altersgruppe von 2–4 Jahren gilt.
- **F14** (critical, segment 201): „In der größeren der beiden anderen Größenklassen“ identifies the comparator for +0,22 as the class with the larger Coins. The English „the larger of the other two“ could instead mean the class with the higher measured rate. The supplied text does not establish which comparator was used.  
  Proposed fix: Check the comparator in the test. If it is the higher measured rate, use „bei kleinen Coins lag die Häufigkeit des Ausgebens um +0,22 pro Jahr höher als in derjenigen der beiden anderen Größenklassen, für die die höhere Rate gemessen wurde, Spanne +0,14 bis +0,33“. If it is the larger coin-size class, retain the current wording.
- **F15** (critical, segment 203): „Der Bitcoin, der pro Jahr … ausgegeben wurde, … war … so viel wert“ can suggest a single bitcoin or a comparison of market values. The ratios compare the total amount of bitcoin spent per year from existing Coins with the total amount contained in those Coins.  
  Proposed fix: In den Jahren 2016–17 entsprach der pro Jahr aus bereits vorhandenen Coins ausgegebene Bitcoin-Betrag ungefähr dem gesamten Bitcoin-Betrag in diesen Coins (das 0,99-Fache). In den Jahren 2023–25 waren es etwas mehr als drei Fünftel dieses Gesamtbetrags (das 0,63-Fache).
- **F16** (major, segment 269): „Danach, wie lange seine Coins nicht ausgegeben worden waren“ does not clearly say how the chart groups the data. In this sentence „danach“ can initially read as a time sequence, while „seine Coins“ obscures the link between the amount spent and the age groups.  
  Proposed fix: Für drei Zeiträume: der pro Jahr ausgegebene Anteil des Bitcoin-Betrags je Altersgruppe. Die Gruppen richten sich danach, wie lange die Coins zuvor nicht ausgegeben worden waren.
- **F17** (major, segment 300): „Dieselben Alter“ does not clearly identify the fixed age distribution, and „das Ausgeben in jedem Alter ändern darf“ obscures what varies: how often Coins of each age are spent. A reader using the caption on its own could miss the distinction between the two comparisons.  
  Proposed fix: Die gestrichelte graue Linie zeigt den ersten Vergleich, die Alterung allein: welche Rate sich allein aus der veränderten Altersverteilung ergeben hätte, wenn Coins jedes Alters so häufig ausgegeben worden wären wie in den Jahren 2013–16. Die hellgraue Linie zeigt den zweiten Vergleich: Die Altersverteilung der Coins bleibt auf dem Stand von 2013–16, während sich ändern darf, wie häufig Coins jedes Alters ausgegeben werden.

## Minimal-diff review, 2027-01-01

Segments [101, 105, 316, 317] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segments 101 and 105 confuse the share of value moved with either an absolute bitcoin amount or how often coins were spent. The German rendering of the linked title also omits the study period.

- **F18** (critical, segment 101): The German title in brackets omits “2014–25” and renders “were spent more” as “wurden häufiger ausgegeben,” which describes how often coins were spent rather than the share of value spent.  
  Proposed fix: Replace the bracketed title with: [2014–25 wurde bei großen Bitcoin-Coins ein größerer Anteil des Werts ausgegeben, zuletzt war der Unterschied aber geringer].
- **F19** (critical, segment 101): “wie viel Bitcoin in jeder Coin-Größenklasse bewegt wird” describes an absolute bitcoin amount. The movement measure described in the supplied context is relative to the value of the existing coins.  
  Proposed fix: Die verlinkte Studie misst für jede Coin-Größenklasse, welcher Anteil ihres Werts bewegt wird;
- **F20** (critical, segment 105): “Anstieg der bewegten Bitcoin-Menge” makes the question about an increase in absolute bitcoin volume rather than an increase in the share of value moved.  
  Proposed fix: Replace “der Anstieg der bewegten Bitcoin-Menge in den kleinsten Coin-Größenklassen nach 2022” with “der Anstieg des bewegten Wertanteils in den kleinsten Größenklassen von Bitcoin-Coins nach 2022”.
- **F21** (critical, segment 105): The German title in brackets again omits “2014–25” and substitutes spending frequency (“häufiger”) for the share of value spent.  
  Proposed fix: Replace the bracketed title with: [2014–25 wurde bei großen Bitcoin-Coins ein größerer Anteil des Werts ausgegeben, zuletzt war der Unterschied aber geringer].

# Translation review: /de/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ceb138ce69a48270f0058cdd37945e9408cdf47f6ad1ce0a37710ac0b2de2bd0`; 14577 tokens in, 7807 out; about $0.11.

Segments reviewed this round: [1, 2, 45, 48, 81, 83, 103, 105, 231, 319, 426] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The title can be read as reporting a decline in large-coin spending rather than a narrowing gap, and the description and methods need to make clear what their numerical comparisons refer to.

## Findings

- **F1** (critical, segment 1): “zuletzt weniger” can mean that large coins were spent less often lately. The English says that large coins were still spent more often than small ones, but by a smaller margin.  
  Proposed fix: 2014–25: Große Bitcoin-Coins wurden öfter ausgegeben als kleine, doch der Abstand wurde zuletzt kleiner
- **F2** (critical, segment 2): “das Verhältnis sank von etwa 54 auf 6,5 (2023–25)” does not name the two rates being compared, and the parentheses leave it unclear that 2023–25 is the period for the 6.5-fold ratio, not for the entire decline.  
  Proposed fix: Sagt die Größe eines Bitcoin-Coins vorher, wie oft er bewegt wird? Große Bitcoin-Coins wurden 2014–2025 viel häufiger bewegt als kleine. Ihre Umschlagshäufigkeit war zunächst etwa 54-mal so hoch wie die der kleinen Coins, im Zeitraum 2023–25 noch 6,5-mal so hoch.
- **F3** (major, segment 45): “bei gleichen Bitcoin-Mengen verglichen” does not clearly say that equal amounts of bitcoin are the basis of the comparison. Read on its own, the alt text also leaves “ausgegeben” open to being read as payment rather than movement.  
  Proposed fix: Das Diagramm zeigt, wie oft die größten Bitcoin-Coins (mit mindestens 100 Bitcoin) pro Jahr ausgegeben, das heißt bewegt, wurden. Der Vergleich beruht auf gleich großen Bitcoin-Beträgen. Aus den Daten für 2026 bis zum 8. Dezember ergibt sich eine Rate von 18,0 pro Jahr, nahe am Wert von 16,8 pro Jahr für 2023–25. Die Daten für 2026 haben wir bis zum Ende unserer Arbeit zurückgehalten.
- **F4** (major, segment 48): “bei gleichen Bitcoin-Mengen verglichen” does not clearly say that equal amounts of bitcoin are the basis of the comparison. Read on its own, the alt text also leaves “ausgegeben” open to being read as payment rather than movement.  
  Proposed fix: Das Diagramm zeigt, wie oft die größten Bitcoin-Coins (mit mindestens 100 Bitcoin) pro Jahr ausgegeben, das heißt bewegt, wurden. Der Vergleich beruht auf gleich großen Bitcoin-Beträgen. Aus den Daten für 2026 bis zum 8. Dezember ergibt sich eine Rate von 18,0 pro Jahr, nahe am Wert von 16,8 pro Jahr für 2023–25. Die Daten für 2026 haben wir bis zum Ende unserer Arbeit zurückgehalten.
- **F5** (major, segment 81): “Wir erfassen, wenn Coins durch Transaktionen verbraucht werden” leaves what is recorded unclear and can be read as saying that the study records when the events occur. The English names the event being measured: transactions using up coins.  
  Proposed fix: Wir erfassen den Verbrauch von Coins durch Transaktionen, nicht, wer die Coins ausgibt oder warum.
- **F6** (critical, segment 103): In “Über 2014–2025 steigt … von 1,14 auf 44,7 … und das mittlere Alter beim Ausgeben sinkt, von 96 auf 7–8 Tage,” the age figures in particular can be read as a decline over time. Both sets of figures compare size bands within the period.  
  Proposed fix: P09 (Dezember 2026): Für den Zeitraum 2014–2025 steigt die Umschlagshäufigkeit mit der Größe der Coins von 1,14 auf 44,7 pro Jahr (Spearman ρ +1,00); zugleich sinkt mit zunehmender Coin-Größe das mittlere Alter beim Ausgeben von 96 auf 7–8 Tage. Beides läuft der Banknoten-Vorhersage entgegen.
- **F7** (major, segment 105): “Größengefälle gestützt” can mean that differences in coin size were supported, rather than that the measured rates or ages varied systematically with coin size. “Zeitabhängigkeit” also loses the reference to the specific periods compared.  
  Proposed fix: Gefälle nach Coin-Größe gestützt; Abhängigkeit vom betrachteten Zeitraum gestützt;
- **F8** (critical, segment 231): “keine endliche Obergrenze der Umschlagshäufigkeit bedeutet, keine negative Umschlagshäufigkeit” leaves the scope of the negation unclear. The correction must state that there is no finite upper bound, not that the rate is negative.  
  Proposed fix: Die Ausgabe des eingefrorenen Laufs bleibt unverändert erhalten; data/p009c_correction.json hält die korrigierten maschinenlesbaren Werte fest und stellt klar: Bei einem nicht positiven Restbestand gibt es keine endliche Obergrenze für die Umschlagshäufigkeit. Daraus folgt keine negative Umschlagshäufigkeit.
- **F9** (major, segment 426): “am Nennwert eines Geldstücks” narrows the opening question to a minted coin with a face value. The English asks about the size of a discrete piece of money, including a Bitcoin coin whose amount is not a fixed denomination.  
  Proposed fix: Dahinter steht eine Frage, die sich bei jeder Form von Geld stellt: Lässt sich am Betrag, den ein einzelnes Stück Geld enthält, erkennen, ob es zum Sparen zurückgelegt oder ausgegeben wird?
- **F4@r1@r2** (major, segment 22): “Menschen mit großen Bitcoin-Beständen” restricts large holders to people. The English distinction also applies to organizations with large holdings.  
  Proposed fix: Dass große Coins bewegt werden, bedeutet nicht, dass Halter großer Bitcoin-Bestände Bitcoin ausgeben.

## Could not verify

- Segment 319: The supplied text does not define “one-coin sends,” so it is not possible to verify that “mit nur einem Coin als Input” identifies the intended transaction subset.

## Minimal-diff review, 2026-12-28

Segments [98] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. The revised segment is faithful enough to publish as a labelled translation.

None.

## Minimal-diff review, 2026-12-28

Segments [1, 2, 3, 4, 14, 15, 16, 43, 45, 48, 73, 81, 103, 105, 231, 244, 272, 319, 322, 332, 353, 383, 426] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The standalone title needs to name Bitcoin, and several passages need to distinguish more clearly between coin counts, Bitcoin amounts, and rates measured against the amount in the stock. The reasons for excluding data and the limits of the transaction-structure check also need to match the English.

- **F11** (major, segment 1): “Große Coins” leaves the standalone title without its subject: a reader cannot tell that these are separate pieces of Bitcoin. The glossary also requires Bitcoin to be named in titles that use “Coin”.  
  Proposed fix: 2014–25 wurden große Bitcoin-Coins öfter ausgegeben als kleine; zuletzt war der Abstand geringer
- **F12** (major, segment 2): “Der Abstand fiel laut Schätzung von 54-mal … auf 6,5-mal” drops the attribution to the authors and does not clearly say that the estimates are ratios of how often large and small coins were spent, not absolute differences.  
  Proposed fix: Doch nach unserer Schätzung wurden große Bitcoin-Coins 2014–19 54-mal so oft ausgegeben wie kleine, 2023–25 noch 6,5-mal so oft.
- **F13** (major, segment 14): The passage defines “Coin” but uses “ausgegeben” without explaining that it means moved on the blockchain, not necessarily used for a payment. If this is the first explanatory use on the page, a reader can mistake the finding for one about purchases.  
  Proposed fix: At the first explanatory use, add: “Ausgegeben” heißt hier: auf der Blockchain weiterbewegt, nicht unbedingt als Zahlung.
- **F14** (critical, segment 15): “Zwei Zählweisen nicht übereinstimmen” can mean that the counting methods differ. The reason for leaving out the middle years is that the two counts give different results.  
  Proposed fix: Die mittleren Jahre lassen wir aus, weil dort zwei Zählungen zu unterschiedlichen Ergebnissen kommen.
- **F15** (critical, segment 16): “Bitcoin für Bitcoin” is a literal rendering that does not explain what the annual rate of 18 is measured against. It is relative to the Bitcoin amount in the stock, not a rate for each individual coin.  
  Proposed fix: Bis zum 8. Dezember wurden sie, bezogen auf den Bitcoin-Betrag im Bestand, etwa 18-mal pro Jahr ausgegeben. Das lag nahe am Wert für 2023–25.
- **F16** (critical, segment 73): “Die Menge in Coins” can be read as a count of coins. The question is about the total Bitcoin amount contained in coins in the stated size range.  
  Proposed fix: Warum nahm der gesamte Bitcoin-Betrag, der auf Coins von jeweils 0,001 bis 1 BTC entfiel, zwischen 2016 und 2025 so stark zu?
- **F17** (major, segment 103): “Die Umschlagshäufigkeit zählt Coin-Bewegung” can read as a count of movement events. The value-turnover measure uses amounts; this sentence explains which movements are included.  
  Proposed fix: In die Umschlagshäufigkeit gehen Bewegungen von Coins ein, auch interne Übertragungen und Wechselgeld.
- **F18** (major, segment 105): “Zeitabhängigkeit gestützt” suggests a general dependence on time. “Era dependence” refers specifically to differences in the size gradient between the periods studied.  
  Proposed fix: Unterschiede im Größengefälle zwischen den Zeiträumen gestützt
- **F19** (major, segment 105): “Das Ergebnis von scan-2” can be read as an analytical result. The disclosure says P09 was frozen before the data produced by the scan were opened.  
  Proposed fix: P09 wurde eingefroren, bevor die Ausgabedaten von scan-2 geöffnet wurden.
- **F20** (critical, segment 319): “Einen Teil des Abstands … verursacht” does not clearly preserve the scope of “causes any of the gap”. The check does not show that transaction structure contributes at all to the difference in spending frequency.  
  Proposed fix: Das zeigt nicht, ob der Transaktionsaufbau überhaupt dazu beiträgt, dass Coins je nach Größe unterschiedlich oft ausgegeben werden.
- **F21** (major, segment 319): “Mit nur einem Coin als Input” adds an input-side restriction that the English phrase “one-coin sends” does not explicitly state.  
  Proposed fix: In den einfachsten Transaktionen mit nur einem Coin waren 2023–25 beim Ausgeben nicht mehr die kleinen Coins die älteren (eine einzelne Schätzung, 0,78).
- **F22** (major, segment 383): “Bis 2023–25 dann weit seltener” can read as saying the lower frequency applied throughout the time leading up to 2023–25. In the English, 2023–25 is the period in which the much lower frequency was observed.  
  Proposed fix: Große Bitcoin-Coins wurden 2020–22 öfter ausgegeben und 2023–25 dann deutlich seltener.
- **F23** (major, segment 426): “Eines einzelnen Geldstücks” normally suggests a physical, minted coin in German. That shifts the opening question away from the Bitcoin Coin being compared with banknotes.  
  Proposed fix: Dahinter steht eine Frage, die sich bei jeder Form von Geld stellt: Lässt sich am Betrag eines Coins erkennen, ob jemand ihn zum Sparen zurücklegt oder ausgibt?

## Minimal-diff review, 2027-01-01

Segments [435, 436] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segments 435 and 436 are faithful enough to publish as part of the labelled translation.

None.

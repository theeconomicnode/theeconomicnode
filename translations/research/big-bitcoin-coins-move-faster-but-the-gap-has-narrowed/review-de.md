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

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

Segments [2, 3, 14, 15, 16, 43, 73, 272, 319, 322, 332, 353, 383] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The main publication blockers are wording that obscures what the frequency ratios measure and wording that makes a possible transaction mechanism sound more certain than the English does.

- **F11** (critical, segment 2): “Der Abstand fiel laut Schätzung von 54-mal … auf 6,5-mal” does not clearly say that these are ratios of spending frequencies for large versus small coins. It also drops the attribution in “our estimate.”  
  Proposed fix: Doch nach unserer Schätzung ging das Verhältnis zurück: 2014–19 wurden große Bitcoin-Coins 54-mal so oft ausgegeben wie kleine, 2023–25 6,5-mal so oft.
- **F12** (major, segment 14): The opening explains “Coin” but does not gloss “ausgegeben.” A reader can take it to mean that a payment was made, whereas a coin also counts as spent when a transaction moves the bitcoin without paying anyone.  
  Proposed fix: After “Ein Coin ist ein separates Stück Bitcoin, das noch nicht ausgegeben wurde.” insert: “Ausgegeben heißt hier: Der Coin wird in einer Transaktion verbraucht, auch wenn damit niemand bezahlt wird.”
- **F13** (major, segment 15): “Zwei Zählweisen nicht übereinstimmen” can mean that the counting methods differ. The English gives a different reason for omitting those years: the two counts yielded different results.  
  Proposed fix: Die mittleren Jahre lassen wir aus, weil zwei Zählungen für diese Jahre unterschiedliche Ergebnisse liefern.
- **F14** (critical, segment 16): “18-mal pro Jahr ausgegeben, Bitcoin für Bitcoin” does not identify the denominator in German and can be read as saying that individual coins were spent about 18 times a year.  
  Proposed fix: Auch 2026 war die Umschlagshäufigkeit bei großen Coins geringer. Bis zum 8. Dezember entsprach die aus großen Coins ausgegebene Bitcoin-Menge aufs Jahr gerechnet etwa dem 18-Fachen der Bitcoin-Menge im Bestand dieser Größenklasse. Das lag nahe am Wert für 2023–25.
- **F15** (major, segment 73): “Die Menge in Coins” does not clearly name what grew. The question is about the bitcoin in the specified size range, not the number of coins in that range.  
  Proposed fix: Warum wuchs der Bitcoin-Bestand in Coins von 0,001 bis 1 BTC zwischen 2016 und 2025 so stark?
- **F16** (major, segment 272): “Geschätzt mit einer Linie durch alle acht Größen, wurde Bitcoin … ausgegeben” makes it sound as though the spending itself was estimated with the line. The line estimates the frequency ratio, with spending measured relative to the bitcoin in the respective size groups.  
  Proposed fix: Die Schätzung anhand einer einzigen Linie durch alle acht Größenbänder ergibt: Bezogen auf den jeweiligen Bitcoin-Bestand wurde Bitcoin aus den größten Coins 2014–19 etwa 54-mal so oft ausgegeben wie aus den kleinsten, 2020–22 38-mal und 2023–25 6,5-mal.
- **F17** (critical, segment 319): In “können große Coins entstehen, die dann schnell ausgegeben werden,” only the creation is explicitly conditional. The relative clause makes quick spending sound like what then happens, rather than something that can happen.  
  Proposed fix: … können große Coins entstehen und kurz darauf ausgegeben werden.
- **F18** (critical, segment 319): “Das zeigt nicht, dass der Aufbau einen Teil des Abstands … verursacht” does not clearly retain the scope of “any of the gap”: the check does not establish any causal contribution to the frequency gap.  
  Proposed fix: Das zeigt nicht, dass der Aufbau von Transaktionen überhaupt zu dem Unterschied beiträgt, wie oft Coins ausgegeben werden.
- **F19** (major, segment 319): “Mit nur einem Coin als Input” specifies an input-side restriction that “one-coin sends” does not explicitly state. That choice changes which transactions the reader understands to be in the subset.  
  Proposed fix: Use “bei den einfachsten Sendevorgängen mit nur einem Coin” unless the study defines “one-coin sends” elsewhere as transactions with exactly one input.
- **F20** (major, segment 383): “Bis 2023–25 dann weit seltener” can be read as saying the lower frequency lasted until that period. The English compares the frequency in 2020–22 with the much lower frequency reached by 2023–25.  
  Proposed fix: Große Bitcoin-Coins wurden 2023–25 weit seltener ausgegeben als 2020–22.

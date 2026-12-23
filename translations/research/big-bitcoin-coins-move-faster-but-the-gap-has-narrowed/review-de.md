# Translation review: /de/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2291ebf102b358af6ee3b896b6941aa2c23f5680d1ba6d74d2c9c810fa4687ba`; 18107 tokens in, 7234 out; about $0.11.

Segments reviewed this round: [1, 2, 4, 25, 26, 29, 35, 43, 45, 48, 57, 76, 81, 82, 83, 103, 105, 142, 146, 230, 231, 273, 300, 308, 316, 319, 322, 332, 358, 361, 366, 394, 404, 422, 426, 428, 429] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation drops material qualifications in the title and description, weakens the disclosure about the reserved 2026 data, and misstates what the 47% bound is compared with and which coins the code correction concerns.

## Findings

- **F1** (critical, segment 1): “Abstand kleiner” omits “lately.” The title no longer says that the gap was smaller in the later part of the period, and “Abstand” leaves the comparison implicit.  
  Proposed fix: 2014–25: Große Bitcoin-Coins wurden öfter ausgegeben als kleine; zuletzt war der Abstand geringer
- **F2** (critical, segment 2): “Große wurden … öfter bewegt” drops “far” from “turned over far faster.” The wording “der Abstand sank von etwa 54- auf 6,5-fach” also leaves it unclear that these figures are multiples of the rate for small coins.  
  Proposed fix: Lässt sich aus der Größe eines Bitcoin-Coins vorhersagen, wie oft er bewegt wird? Von 2014–2025 wurden große Bitcoin-Coins sehr viel häufiger bewegt als kleine. Das Verhältnis sank von etwa dem 54-Fachen auf das 6,5-Fache in 2023–25.
- **F3** (critical, segment 45): “Erst am Ende unserer Arbeit ausgewertet” says only when the data were analyzed. It does not disclose that the researchers deliberately held them back until then.  
  Proposed fix: Die Daten für 2026 hielten wir bis zum Ende unserer Arbeit zurück.
- **F4** (critical, segment 48): “Erst am Ende unserer Arbeit ausgewertet” says only when the data were analyzed. It does not disclose that the researchers deliberately held them back until then.  
  Proposed fix: Die Daten für 2026 hielten wir bis zum Ende unserer Arbeit zurück.
- **F5** (major, segment 81): “Der Bitcoin” can be read as one whole bitcoin. The English refers to the amount in the coin being spent, whatever its size.  
  Proposed fix: Ein Coin zählt als ausgegeben, sobald eine Transaktion ihn verbraucht, auch wenn der Bitcoin-Betrag an die eigene Wallet des Absenders geht oder als Wechselgeld zurückkommt.
- **F6** (major, segment 83): “Mehr als die Hälfte des Bitcoin …, der” can be read as a fraction of one bitcoin. The denominator is the total amount of bitcoin spent from coins in the stated size group.  
  Proposed fix: Mehr als die Hälfte der Bitcoin-Menge, die in 2020–22 aus Coins von 100 BTC oder mehr ausgegeben wurde, entfiel auf diese Coins.
- **F7** (critical, segment 83): In “die Umschlagshäufigkeit … bliebe damit unter dem … Rückgang um die Hälfte,” the turnover rate itself is compared with the threshold. The English compares the size of the reduction with the threshold.  
  Proposed fix: Ohne diese Coins wäre die Umschlagshäufigkeit dieser Gruppe um höchstens 47 % niedriger. Der Rückgang läge damit unter der von uns festgelegten Schwelle einer Halbierung.
- **F8** (major, segment 103): “Das angepasste Verhältnis von oben zu unten” does not clearly identify the numerator and denominator or distinguish a ratio estimated by fitting across all size bands from an adjusted observed ratio.  
  Proposed fix: H2: Das anhand aller Größenklassen geschätzte Verhältnis der Umschlagshäufigkeit der größten Coins zu derjenigen der kleinsten Coins (exp(7 × Steigung von ln Umschlagshäufigkeit über b1–b8)) betrug 53,9, 38,5 und 6,5
- **F9** (critical, segment 103): “Nicht eine Stichprobe aus einer Grundgesamtheit” says the intervals do not describe a sample. The limitation is that the intervals do not quantify uncertainty from sampling a population.  
  Proposed fix: Die Intervalle zeigen, wie empfindlich die Ergebnisse gegenüber der Auswahl der Monate sind; sie geben keine Unsicherheit aus der Stichprobenziehung aus einer Grundgesamtheit an.
- **F10** (major, segment 103): “Umschlag am selben Tag erhöht die Umschlagshäufigkeit” is circular and obscures the mechanism: repeated moves within a day count toward turnover without increasing the end-of-day stock.  
  Proposed fix: Die Bestände werden jeweils am Tagesende erfasst. Wiederholte Bewegungen innerhalb desselben Tages erhöhen daher die Umschlagshäufigkeit, während Coins, die lange nicht bewegt wurden, sie senken.
- **F11** (critical, segment 105): “Nach Bereinigung um den Transaktionsaufbau” adds the claim that the analysis removed the effect of transaction construction. The English summary says the gradient survived; the check standardized the mix of transaction types, not transaction construction as a whole.  
  Proposed fix: P009b (Transaktionsaufbau: Das Gefälle bleibt bestehen)
- **F12** (critical, segment 231): “Binnen eines Tages nach ihrer Erzeugung ausgegeben” replaces “re-spent within a day” with spending measured from creation and drops the qualification that the coins were spent again.  
  Proposed fix: Für Coins, die innerhalb eines Tages erneut ausgegeben wurden, übersteigt die obere Bestandsgrenze den gesamten Bestand der Coins von 100 BTC oder mehr
- **F13** (major, segment 319): “Coins … waren … das aktivste Band und nie schlechter als Dritte” shifts grammatically from one size band to plural coins. The ranking applies to the band, not individual coins.  
  Proposed fix: Die Größenklasse ab 100 BTC lag in 8 der 12 Jahre bei der Umschlagshäufigkeit auf dem ersten Platz und in keinem Jahr unter dem dritten Platz.
- **F14** (major, segment 426): “Bei jeder Währung” narrows the question to currencies, and “Größe eines Geldstücks” suggests physical dimensions in German. The question is about the monetary value of a piece of money.  
  Proposed fix: Dahinter steht eine Frage, die sich bei jeder Form von Geld stellt: Lässt sich am Nennwert eines Geldstücks erkennen, ob es zum Sparen zurückgelegt oder ausgegeben wird?
- **F15** (major, segment 426): “Das kann sein Eigentümer sein” makes the owner the referent of “das,” which points to the movement. The English gives a transfer between the owner's own wallets as one possible explanation for that movement.  
  Proposed fix: Wird ein Coin bewegt, kann es sein, dass sein Eigentümer ihn zwischen den eigenen Wallets verschiebt.
- **F4@r1** (major, segment 22): “Menschen mit großen Bitcoin-Beständen” restricts large holders to people. The English distinction also applies to organizations with large holdings.  
  Proposed fix: Dass große Coins bewegt werden, bedeutet nicht, dass Halter großer Bitcoin-Bestände Bitcoin ausgeben.

## Could not verify

- Whether the required first-use glosses for Coin, sats, Blockchain and ausgegeben appear at the appropriate points in the full page; the intervening segments were not supplied.
- Which segments marked only “text,” if any, are reused separately as chart titles, captions or other standalone texts.

# Translation review: /de/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `6296b026f553e8d00d9cc5bf7ae7cf0c779aa84f0dabe1720550589c3830108e`; 39060 tokens in, 8804 out; about $0.08.

## Verdict

Only after the fixes below. The search description weakens the main comparison and drops an approximation. Several other passages blur the distinction between turnover relative to the amount held and movement or spending counted without that denominator.

## Findings

- **F1** (major, segment 1): “Große Bitcoin-Coins werden öfter bewegt” can read as a claim that individual large coins are moved more times. The headline is about the rate for a size group, not repeated movement of individual coins.  
  Proposed fix: Bitcoin in großen Coins wurde gemessen am Bestand häufiger bewegt als Bitcoin in kleinen Coins – doch der Abstand ist geschrumpft
- **F2** (critical, segment 2): “Seine Bewegung” drops “how often”; “häufiger” drops “far”; and “von 54-” drops “about.” The final comparison also leaves it unclear what the multiples compare.  
  Proposed fix: Lässt sich aus der Größe eines Bitcoin-Coins vorhersagen, wie oft er bewegt wird? Von 2014 bis 2025 wurde Bitcoin in großen Coins gemessen am jeweils gehaltenen Betrag viel häufiger ausgegeben als Bitcoin in kleinen Coins. Das Verhältnis sank von etwa dem 54-Fachen auf das 6,5-Fache in den Jahren 2023–25.
- **F3** (major, segment 4): “Große Bitcoin-Coins werden häufiger bewegt” can read as a claim about how many times individual coins move, rather than how much bitcoin moves relative to holdings in each size group.  
  Proposed fix: Bitcoin in großen Coins wurde gemessen am Bestand häufiger bewegt als Bitcoin in kleinen Coins – doch der Abstand ist geschrumpft
- **F4** (major, segment 20): “Das war unsere Vorhersage” appears to refer to the immediately preceding “Nach diesem Maß sind sie es nicht.” The later test description makes clear that the prediction was the opposite: large coins would be quieter.  
  Proposed fix: Nach dem Vorbild von Bargeld wäre zu erwarten, dass große Coins seltener ausgegeben werden. Diese Vorhersage hielten wir schriftlich fest, bevor wir die Daten sichteten. Bei diesem Maß hat sie sich nicht bestätigt: Je größer die Coins, desto häufiger wurde Bitcoin in dieser Größenklasse gemessen am gehaltenen Betrag ausgegeben.
- **F5** (major, segment 23): “Die mittleren Größen verlangsamten sich” makes the sizes themselves sound as though they slowed down. In a chart title, this leaves the German reader without a clear indication of what slowed.  
  Proposed fix: Jahr für Jahr: Der Umschlag mittelgroßer Bitcoin-Coins ging zurück, der Abstand zwischen den Größen wurde kleiner
- **F6** (major, segment 74): “Jede Stufe auf der Skala bedeutet eine Vervielfachung: 1, 3, 10, 30, 100” can make the listed scale values sound like successive multiplication factors.  
  Proposed fix: Die Skala ist multiplikativ; ihre Markierungen liegen bei 1, 3, 10, 30 und 100.
- **F7** (major, segment 79): “Ein Schub schneller erneuter Ausgaben” sounds like a burst of repeat expenditures. It does not clearly convey, on its own, that the largest coins were spent soon after they were created.  
  Proposed fix: Die allergrößten Bitcoin-Coins: eine Phase, in der besonders viel Bitcoin kurz nach der Erzeugung der Coins ausgegeben wurde
- **F8** (major, segment 93): “Ausgaberate” can mean the rate at which coins are issued or the rate of spending without a holdings denominator. Both occurrences refer to the defined turnover measure, which is distinct from the spending share discussed in the same paragraph.  
  Proposed fix: Replace “Ausgaberate der Coins von 100 BTC oder mehr” with “Umschlagshäufigkeit der Coins von 100 BTC oder mehr” and “Ausgaberate dieses Zeitraums” with “Umschlagshäufigkeit in diesem Zeitraum”.
- **F9** (major, segment 120): “Die Veränderung jeder Größe” can mean that the coin sizes themselves changed. The decomposition concerns the change in turnover for each size group, split into changes in spending and holdings.  
  Proposed fix: Für jede Größenklasse haben wir die Veränderung der Umschlagshäufigkeit zwischen den beiden Einzeljahren 2016 und 2025 in zwei Teile zerlegt: die Veränderung des ausgegebenen und die des gehaltenen Bitcoin-Betrags.
- **F10** (major, segment 122): “Ausgaberate der Coins” can be read as a coin issuance rate. The pre-set check compares turnover relative to holdings, not issuance or raw spending.  
  Proposed fix: Lag die Umschlagshäufigkeit der Coins von 100 BTC oder mehr im Jahr 2026 bis zum 8. Dezember bei höchstens der Hälfte des Werts von 2020–22?
- **F11** (major, segment 133): “Bis zum 8. Dezember 2026 fortsetzt” uses a present-tense construction that can sound prospective. The English assesses whether the observations up to that past cutoff are consistent with continuation.  
  Proposed fix: Das ist damit vereinbar, dass sich das Muster von 2023–25 bis zum 8. Dezember 2026 fortgesetzt hat. Ein unvollständiges Jahr kann jedoch nicht belegen, dass das Muster Bestand hatte.
- **F12** (major, segment 153): “Die Größe eines Geldstücks” suggests the physical size of a metallic coin. The English asks about the amount represented by a piece of money, including banknotes.  
  Proposed fix: Wenn Sie Bitcoin nicht nutzen, stellt sich die allgemeinere Frage, ob der Wert eines einzelnen Stücks Geld erkennen lässt, ob es gespart oder ausgegeben wird.
- **F13** (major, segment 160): “Wir messen, dass Coins verbraucht werden” reads as establishing that consumption occurs, rather than measuring coin consumption. It obscures the contrast between what the study measures and what it does not measure.  
  Proposed fix: Wir messen, in welchem Umfang Coins verbraucht werden, nicht, in welchem Umfang Menschen kaufen oder verkaufen.
- **F14** (major, segment 299): “Jede Prüfung mit unseren Antworten” can be read as a promise to provide every analytical check. The English refers to the reviews the authors received and their responses.  
  Proposed fix: <span class="lt">Forschungsmaterialien, Code und Daten</span><span class="ld">Die Daten, der Code, mit Zeitstempeln versehene Protokolle und alle Prüfberichte mit unseren Antworten sowie die Zitierweise dieser Studie.</span>
- **F15** (major, segment 311): “Prüfungen früherer Forschung: Stufe A bei der Eröffnung” sounds like an evaluation of earlier studies at an opening event. The audit entry describes checks against prior research at successive stages.  
  Proposed fix: Abgleich mit früheren Forschungsarbeiten: Stufe A zu Beginn, Stufe B vor dem Zeitraumtest, abschließende Prüfung des eigenen Forschungsbeitrags
- **F16** (major, segment 324): “Prüfungen” and “jede Prüfung” can refer to the study's tests rather than the review reports. It is the reports that are published unedited alongside the authors' responses.  
  Proposed fix: <b>Prüfberichte:</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#reviews">alle Prüfberichte im unveränderten Wortlaut mit unseren Antworten</a>.

## Could not verify

- Segment 241: “outside review” could mean that the check came from an external review or that it was performed outside the review process. “Externe Prüfung” commits to the first reading; the supplied text does not settle which is intended.

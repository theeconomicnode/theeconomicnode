# Translation review: /de/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c1f274a82260a0231f94265383c977a5bb30cda098f93299fb808f300c24d982`; 46089 tokens in, 10622 out; about $0.20.

## Verdict

Only after the fixes below. The translation misidentifies the comparison behind the small-coin result, makes some inclusive test thresholds sound strict, and leaves several chart descriptions open to the wrong denominator.

## Findings

- **F1** (major, segment 2): The standalone description introduces bare “kleine Coins” without identifying them as pieces of bitcoin. A reader seeing only the description could take “Coins” to mean other cryptocurrencies.  
  Proposed fix: In jüngerer Zeit wurden kleine Bitcoin-Coins häufiger ausgegeben als gleich alte Coins in den Jahren 2013–16. Insgesamt wurde weniger Bitcoin ausgegeben; wie viel davon das Alter der Coins erklärt, ist nicht geklärt.
- **F2** (critical, segment 69): “Könnte eher darauf beruhen … als darauf” can rank the two explanations by likelihood. The English raises a possible alternative without saying it is more likely.  
  Proposed fix: Das Ergebnis für kleine Coins könnte darauf beruhen, welche Arten kleiner Coins erzeugt werden, und nicht darauf, dass vergleichbare Coins schneller ausgegeben werden.
- **F3** (major, segment 78): “Die Blockchain” is the first use of the term in the article body, but it is not identified as the public record introduced earlier. That connection matters here because the sentence states a limit of what the record can show.  
  Proposed fix: … und aus der Blockchain, dem öffentlichen Verzeichnis von Bitcoin, geht nicht hervor, wie lange jemand Bitcoin gehalten hat.
- **F4** (major, segment 88): “Vollständig verbraucht” can suggest that the bitcoin itself is consumed. The definition is about spending the entire transaction Output in one later transaction.  
  Proposed fix: Ein einzelnes Stück Bitcoin: ein Betrag, der in einer Transaktion erzeugt und in einer späteren als Ganzes ausgegeben wird (technisch ein nicht ausgegebener Transaktions-Output).
- **F5** (critical, segment 98): “Die Schwellen, die sie überschreiten mussten” implies that equality never suffices. The protocol explicitly accepts equality for the stated lower-bound thresholds.  
  Proposed fix: Die Tests, ihre Schwellenkriterien und die verglichenen Zeiträume wurden vor dem ersten Lauf festgelegt und haben sich nicht geändert.
- **F6** (critical, segment 101): The bracketed title translation replaces “2014–25” with “im untersuchten Zeitraum” and turns a narrowing difference between coin sizes into an apparent decline in the spending frequency of large coins themselves (“zuletzt aber weniger”).  
  Proposed fix: [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben als kleine, doch zuletzt war der Unterschied geringer]
- **F7** (critical, segment 105): The bracketed title translation drops “2014–25” and “zuletzt aber weniger” again suggests an absolute decline for large coins rather than a narrowing difference between coin sizes.  
  Proposed fix: [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben als kleine, doch zuletzt war der Unterschied geringer]
- **F8** (critical, segment 118): “Zum Residuum der größeren der beiden anderen Größenklassen” selects the class with the larger Outputs. H3(b) selects whichever of the other two classes has the higher residual.  
  Proposed fix: Abstand zum höheren der Residuen der beiden anderen Größenklassen +0,22 (+0,14 bis +0,33)
- **F9** (major, segment 118): “95-%-Quartalsblock-Bootstrap” attaches 95% to the bootstrap procedure instead of identifying the coverage level of the interval.  
  Proposed fix: Korrigiert: Anteil H1 0,54 (95-%-Intervall aus dem Quartalsblock-Bootstrap: 0,39–0,96; Kriterium: Untergrenze ≥ 0,5), ungeklärt
- **F10** (critical, segment 121): “Den das Intervall einer Schätzung überschreiten musste” defines passing as strictly above the threshold. The applicable lower bound can equal the threshold under the protocol.  
  Proposed fix: Eine „Schwelle“ ist der Wert, den die maßgebliche Intervallgrenze nach der jeweiligen Regel erreichen oder überschreiten musste.
- **F11** (critical, segment 131): “Zum Residuum der größeren der beiden anderen Größenklassen” assigns the +0,22 gap to the class with the larger Outputs. The comparison is to the higher residual of the two other classes.  
  Proposed fix: …; der Abstand zum höheren der Residuen der beiden anderen Größenklassen betrug +0,22 (+0,14 bis +0,33).
- **F12** (critical, segment 151): The relative clause “die … konstruktionsbedingt außerhalb des Maßes liegen” makes the Outputs themselves sound ineligible. The exclusion applies to spending from those Outputs in the quarter in which they were created after its start, not to the Outputs in all later quarters.  
  Proposed fix: <b>Was ausgelassen ist:</b> Outputs unter 1.000 sats (in einer Sensitivitätsprüfung enthalten). Die Kennzahl für ein Quartal erfasst außerdem bewusst nicht, wenn in diesem Quartal Outputs ausgegeben werden, die erst nach dessen Beginn erzeugt wurden.
- **F13** (major, segment 182): “Das Protokoll P016c ist eine Version” says that the protocol is a version, not that there is only one version of it. The latter is part of the correction disclosure.  
  Proposed fix: Vom Protokoll P016c gibt es nur eine Version: Sie wurde am 12. Dezember 2026 eingefroren und blieb unverändert. Die Korrektur änderte die Daten, nicht den Test.
- **F14** (major, segment 192): “Die Ausgabe-Umschlagsrate ist Coin-Bewegung” uses a compound that can suggest expenditures and equates the rate with the movement itself. The point is what the rate measures, and what it does not measure.  
  Proposed fix: Die Umschlagsrate erfasst Bewegungen von Coins, nicht wirtschaftliche Übertragungen.
- **F15** (major, segment 193): “Sich noch nicht festlegen lässt” can sound as if the authors have yet to choose a share. The English says the evidence does not pin down the share.  
  Proposed fix: Sie kommt zu dem Ergebnis, dass sich noch nicht genauer bestimmen lässt, welcher Anteil der Verlangsamung auf ältere Coins zurückgeht (etwa die Hälfte, mit einer großen Spanne).
- **F16** (major, segment 195): “Die „Velocity“ von Bitcoin” introduces a second term for the measure called “Umschlagsrate” in segment 89. A general reader could take them to be different measures.  
  Proposed fix: … etwa meldete, die „Umschlagsrate“ von Bitcoin, ein Maß dafür, wie oft Geld bewegt wird, habe ein 12-Jahres-Tief erreicht.
- **F17** (critical, segment 201): “Über dem Wert für die größere der beiden anderen Größenklassen” makes the comparator the class with the larger Coins rather than the higher of the two other classes’ residuals.  
  Proposed fix: (bei kleinen Coins lag die Abweichung pro Jahr um +0,22 über der höheren Abweichung der beiden anderen Größenklassen, Spanne +0,14 bis +0,33)
- **F18** (major, segment 206): “Der Anteil des gesamten Bitcoin in Coins, die …” can be parsed as a share of the bitcoin already in those older Coins. The denominator is the entire existing bitcoin stock.  
  Proposed fix: Diagramm aus übereinanderliegenden Bändern, 2012 bis 2026. Der Anteil am gesamten Bitcoin-Bestand, der auf seit mindestens vier Jahren nicht ausgegebene Coins entfiel, stieg von 21 % im Jahr 2016 auf 39 % im Jahr 2025. Dargestellt sind Coins, nicht Menschen.
- **F19** (major, segment 214): “Der Anteil des gesamten Bitcoin in Coins, die …” leaves the denominator open to the same misreading in this reused alt text: it is the entire existing stock, not just the bitcoin in older Coins.  
  Proposed fix: Diagramm aus übereinanderliegenden Bändern, 2012 bis 2026. Der Anteil am gesamten Bitcoin-Bestand, der auf seit mindestens vier Jahren nicht ausgegebene Coins entfiel, stieg von 21 % im Jahr 2016 auf 39 % im Jahr 2025. Dargestellt sind Coins, nicht Menschen.
- **F20** (major, segment 222): “Die oberen Schichten, die ältesten Coins, wachsen” can imply that the oldest Coins themselves grow. The chart shows that their share of the stock grows.  
  Proposed fix: Die oberen Schichten, die den Anteil der ältesten Coins zeigen, werden im Lauf der Zeit breiter.
- **F21** (critical, segment 269): “Anteil des in einem Jahr ausgegebenen Bitcoin” can mean a share of all bitcoin spent that year. The chart measures the share of the bitcoin in the specified Coins that was spent in a year.  
  Proposed fix: Welcher Anteil des Bitcoin-Betrags in Coins, die vier bis acht Jahre nicht ausgegeben worden waren, innerhalb eines Jahres ausgegeben wurde
- **F22** (critical, segment 270): “Anteil des in einem Jahr ausgegebenen Werts” makes spent value sound like the denominator. Each age group’s share is calculated relative to its own value.  
  Proposed fix: Liniendiagramm für drei Zeiträume. Es zeigt, welcher Anteil des Werts der Bitcoin-Coins innerhalb eines Jahres ausgegeben wurde, gruppiert danach, wie lange die Coins zuvor nicht ausgegeben worden waren. Von einer Gitterlinie zur nächsten verzehnfacht sich der Skalenwert. Bei Coins, die vier bis acht Jahre nicht ausgegeben worden waren, waren es etwa 2 % pro Jahr in den Jahren 2013–16 und 22 % in den Jahren 2022–25.
- **F23** (critical, segment 278): “Anteil des in einem Jahr ausgegebenen Werts” again suggests that the denominator is value already spent, rather than the value in each age group.  
  Proposed fix: Liniendiagramm für drei Zeiträume. Es zeigt, welcher Anteil des Werts der Bitcoin-Coins innerhalb eines Jahres ausgegeben wurde, gruppiert danach, wie lange die Coins zuvor nicht ausgegeben worden waren. Von einer Gitterlinie zur nächsten verzehnfacht sich der Skalenwert. Bei Coins, die vier bis acht Jahre nicht ausgegeben worden waren, waren es etwa 2 % pro Jahr in den Jahren 2013–16 und 22 % in den Jahren 2022–25.
- **F24** (critical, segment 296): “Pro Jahr ausgegebener Wert” is not scoped to the age group, while the denominator explicitly is. In English, both parts of the ratio are for Coins of the same age.  
  Proposed fix: Für jede Altersgruppe: der pro Jahr aus diesen Coins ausgegebene Wert, geteilt durch den gesamten in diesen Coins enthaltenen Wert.
- **F25** (critical, segment 303): “Könnte eher darauf beruhen … als darauf” can imply that the composition explanation is more likely. The English presents it as one possible alternative without ranking it.  
  Proposed fix: Das Ergebnis für kleine Coins könnte darauf beruhen, welche Arten kleiner Coins erzeugt werden (zum Beispiel auf Änderungen darin, wie Wallets Wechselgeld zurückgeben, oder auf Coins, die Daten tragen), und nicht darauf, dass vergleichbare Coins schneller ausgegeben werden.
- **F26** (major, segment 333): “Auf dem loaderkorrigierten Begleitlauf” makes a run sound like the input, and “gegen das veröffentlichte Ergebnis” can suggest that all three runs are checked against one common result. Each uses its own input data and is checked against its corresponding published output.  
  Proposed fix: Das Skript führt den eingefrorenen Test mit den veröffentlichten Summen, mit den Daten des loaderkorrigierten Begleitlaufs und mit den Daten des ersten Laufs aus. Für jeden Lauf prüft es, ob die Ausgabe mit der jeweils veröffentlichten Ausgabe übereinstimmt.

## Could not verify

- Segment 135 follows the English, but the direction of the dating change in that sentence conflicts with segments 162–163 and 187: those segments assign 0.74 to the proxy and 0.54 to exact quarter starts. I could not verify the intended wording of segment 135.
- I could not verify whether the table title quoted in segment 182 and the chart title quoted in segment 234 exactly match their displayed German titles.
- The rendered chart is not supplied. I could not verify whether “jumps by ten” in segments 270, 278 and 286 means a tenfold step, as the translation assumes.

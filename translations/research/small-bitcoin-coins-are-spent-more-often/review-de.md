# Translation review: /de/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d39c4e53b87876c1b0a4f08d8d2a129e31eaa892054cb93764c99f9eafc32a2b`; 45645 tokens in, 13731 out; about $0.11.

## Verdict

Only after the fixes below. The translation needs to distinguish annual counts from shares of the Bitcoin amount, preserve the strength of the statistical claims, and make the chart descriptions and technical disclosures clear about what was measured.

## Findings

- **F1** (major, segment 2): “als gleich alte 2013–16” leaves the comparison compressed to the point that the standalone description does not clearly name the earlier coins.  
  Proposed fix: In jüngerer Zeit wurden kleine Bitcoin-Coins häufiger ausgegeben als gleich alte Coins in den Jahren 2013–16. Insgesamt wurde weniger Bitcoin ausgegeben; wie viel davon das Alter erklärt, ist nicht geklärt.
- **F2** (major, segment 5): The first body use of “Ausgeben” and “Coin” does not explain that a coin is a separate piece of bitcoin and that spending means moving it. Saying it is not always a payment supplies only half of the second gloss.  
  Proposed fix: Bei Bitcoin lässt sich ein Teil der Behauptung prüfen: Jedes Ausgeben eines Coins – eines einzelnen Stücks Bitcoin – steht in einem öffentlichen Register, der Blockchain. Ausgeben heißt hier, dass der Coin bewegt wurde, nicht unbedingt, dass jemand damit bezahlt wurde.
- **F3** (critical, segment 13): “Der in einem Jahr ausgegebene Bitcoin … er” reads as a single bitcoin rather than an annual amount compared with the amount in existence.  
  Proposed fix: In den Jahren 2016–17 entsprach der pro Jahr ausgegebene Bitcoin-Betrag fast dem gesamten damals vorhandenen Bitcoin-Betrag; in jüngerer Zeit waren es etwa zwei Drittel.
- **F4** (critical, segment 15): “mit der wir Zufall ausschließen” says the check rules out chance, rather than describing what the check was designed to assess.  
  Proposed fix: Das Ergebnis für kleine Coins ist schwach gestützt: Es hat die Prüfung, mit der wir untersuchen wollten, ob es sich durch Zufall erklären lässt, nur knapp bestanden.
- **F5** (major, segment 16): “nicht unbedingt bezahlt” can mean that the coins themselves were not necessarily paid for. The distinction is between moving the coins and using them to make a payment.  
  Proposed fix: <b>Was es nicht zeigt:</b> wer die Coins bewegt hat oder warum. Ausgegeben heißt, dass die Coins bewegt wurden, <a href="/methods/notes/when-a-transaction-is-not-a-payment/">nicht unbedingt, dass damit jemand bezahlt wurde</a>. Es zählt auch, wenn jemand die eigenen Coins bewegt.
- **F6** (critical, segment 21): “nicht als größter Teil geklärt” obscures the limitation and substitutes the largest component for a majority.  
  Proposed fix: Beim bereits vorhandenen Bitcoin erklärt das einen Teil des Rückgangs. Ob es mehr als die Hälfte erklärt, ist aber nicht geklärt. Daraus lässt sich nichts darüber ableiten, was ein einzelner Halter tut.
- **F7** (major, segment 22): “würde es sich insgesamt verlangsamen” does not clearly convey that the money would move less overall, and “Ihr Bargeld” drops the contrast with the cash specifically in the reader’s wallet.  
  Proposed fix: Wenn ein größerer Teil Ihres Geldes zu Ersparnissen würde, die Sie schon lange nicht angerührt haben, würde Ihr Geld insgesamt seltener bewegt – selbst wenn Sie das Bargeld in Ihrem Portemonnaie genauso ausgäben wie zuvor.
- **F8** (major, segment 29): “Hohl” does not clearly identify an unfilled chart marker.  
  Proposed fix: Nicht ausgefüllte Markierungen: 2026.
- **F9** (major, segment 35): “Hohle Punkte” suggests three-dimensional objects rather than unfilled symbols on the chart.  
  Proposed fix: Nicht ausgefüllte Punkte: Daten für 2026 bis zum 11. Dezember, also für ein Teiljahr.
- **F10** (critical, segment 42): “Ausgegeben pro Coin und Jahr” does not say what is counted and can be read as a Bitcoin amount. “was gleich alte Coins … taten” also leaves the quantity being subtracted unstated.  
  Proposed fix: Wie oft Coins pro Coin und Jahr ausgegeben wurden: beobachtete Häufigkeit minus Vergleichswert für gleich alte Coins in den Jahren 2013–16.
- **F11** (critical, segment 45): “etwa 60 von 100 Coins … etwa 47” presents the annualized count as a share of a fixed set of coins tracked through a year. The English reports spending events per 100 coins per year.  
  Proposed fix: Auf je 100 Coins kamen in den Jahren 2016–17 etwa 60 Vorgänge pro Jahr, bei denen ein Coin ausgegeben wurde; in den Jahren 2023–25 waren es etwa 47.
- **F12** (critical, segment 47): “In früheren Jahren geschaffene Bitcoin wurden … seltener ausgegeben” reads as the frequency with which individual bitcoins were spent. The chart compares annual amounts spent relative to the amount already in existence.  
  Proposed fix: Vom bereits vorhandenen Bitcoin-Bestand wurde zuletzt pro Jahr ein geringerer Anteil ausgegeben als 2016–17
- **F13** (major, segment 53): “Hohle Punkte” does not clearly identify the unfilled markers, and “die Jahre, die der Test verglich” obscures what the shading denotes.  
  Proposed fix: Nicht ausgefüllte Punkte: Daten für 2026 bis zum 11. Dezember, also für ein Teiljahr. Schattiert: die im Test verglichenen Jahre.
- **F14** (major, segment 58): “Hohl” does not clearly identify which chart symbols mark the partial year.  
  Proposed fix: Nicht ausgefüllte Markierungen: 2026, ein Teiljahr. Schattiert: die verglichenen Jahre.
- **F15** (major, segment 64): “Alter festgehalten” can mean that ages were recorded. The comparison holds the age distribution constant.  
  Proposed fix: Altersverteilung konstant gehalten
- **F16** (major, segment 69): “könnte daher kommen, welche …, und nicht daher, dass …” is malformed and can make the second explanation sound ruled out rather than presenting a possible alternative.  
  Proposed fix: Möglicherweise liegt das Ergebnis für kleine Coins nicht daran, dass vergleichbare Coins schneller ausgegeben werden, sondern daran, welche Arten kleiner Coins erzeugt werden.
- **F17** (major, segment 70): “Transaktionen kleine Coins ausgeben” makes transactions sound like spenders in the everyday sense; the question concerns which kinds of transactions move the coins.  
  Proposed fix: Um diese Erklärungen auseinanderzuhalten, müsste man untersuchen, bei welchen Arten von Transaktionen kleine Coins ausgegeben werden, und dazu einen späteren Zeitraum heranziehen, der hier nicht verwendet wurde.
- **F18** (major, segment 83): “Welche Arten von Transaktionen geben kleine Coins … aus” makes transactions sound like spenders rather than identifying the transactions in which the coins were moved.  
  Proposed fix: Bei welchen Arten von Transaktionen werden kleine Coins häufiger ausgegeben als früher, und ändern sich die Gebührenbedingungen, wenn diese Coins bewegt werden?
- **F19** (major, segment 89): “wie schnell Bitcoin umgeschlagen wird” replaces the plain explanation of transfers between holders with another form of the technical label.  
  Proposed fix: Ist das dasselbe wie die Zahlen zur <dfn>Umschlagsrate</dfn> (wie schnell Bitcoin zwischen verschiedenen Besitzern übertragen wird), die ich anderswo sehe?
- **F20** (critical, segment 92): “in jeder Altersgruppe ein kleinerer Anteil des Bitcoin-Betrags” introduces a specific amount-based claim for every age group. The English describes less spending at comparable ages as an explanation whose contribution could not be settled.  
  Proposed fix: Das sagt nichts über Menschen aus. Bei den bereits vorhandenen Coins ließ sich nicht klären, wie viel des Rückgangs auf ältere Coins zurückgeht und wie viel darauf, dass gleich alte Coins seltener ausgegeben wurden.
- **F21** (critical, segment 94): “machte das Ergebnis ungeklärt” is malformed and obscures the change in the result’s status after the correction.  
  Proposed fix: Als wir genau ermittelten, welche Coins zu Beginn jedes Zeitraums bereits existierten, sank der geschätzte Anteil, der auf ältere Coins zurückgeht, von etwa drei Vierteln auf etwa die Hälfte. Das Ergebnis war damit nicht mehr eindeutig.
- **F22** (major, segment 96): “Besitzer” replaces the fixed term “Halter” and can be read as limiting the disclosure to owners rather than holders.  
  Proposed fix: Wir identifizieren weder Adressen noch Transaktionen noch Halter.
- **F23** (major, segment 101): “wie stark sich jede Coin-Größe bewegt” makes the size category itself the thing that moves. “im selben Alter häufiger” also leaves out the time comparison that distinguishes this study.  
  Proposed fix: Die verlinkte Studie misst, wie viel Bewegung es bei Coins jeder Größenklasse gibt. Die vorliegende Studie unterscheidet zwischen dem Alter der vorhandenen Coins und der Häufigkeit, mit der Coins eines bestimmten Alters ausgegeben werden. Sie kommt zu dem Ergebnis, dass kleine Coins häufiger ausgegeben werden als früher gleich alte Coins.
- **F24** (major, segment 105): “wie stark sich die kleinsten Coin-Größen … bewegen” makes a size category move rather than the coins in it, and “als ihr Alter vorhersagt” obscures the comparison with the rate expected for their age.  
  Proposed fix: Geht die stärkere Bewegung der Coins in den kleinsten Größenklassen nach 2022 auf dieselbe Veränderung zurück wie der Befund, dass kleine Coins häufiger ausgegeben werden, als aufgrund ihres Alters zu erwarten wäre?
- **F25** (major, segment 118): “Ausgabe-Umschlagsrate” and “Ausgaben” can be read as expenditure or issuance rather than the movement of existing outputs. “über der planmäßig erzeugten Bitcoin-Betrag” garbles the comparison with scheduled issuance. The first use of “sats” is also unglossed.  
  Proposed fix: Use “Umschlagsrate des bestehenden Bestands nach ausgegebenem Bitcoin-Betrag” for the rate and “Das Ausgeben von Outputs, die erst nach Quartalsbeginn erzeugt wurden, geht nicht in die Kennzahl ein” for the exclusion. For the loader disclosure, use “Der eingefrorene Loader hat die bereits 2009 ausgegebenen Bitcoin-Beträge nie vom Bestand abgezogen. Deshalb enthält jeder veröffentlichte Bestand ab 2010 bereits ausgegebene 352.633 BTC und liegt über der Bitcoin-Menge, die bis dahin laut Ausgabeplan erzeugt worden sein sollte.” At the first use of the unit, use “1.000 sats oder mehr (ein Sat ist ein Hundertmillionstel eines Bitcoins)”.
- **F26** (major, segment 120): “größere Outputs ließen sich nicht von null unterscheiden” leaves the outputs themselves, rather than their measured deviations, as the quantities compared with zero. “gegen Schwellen” obscures which values were the thresholds, and “Bestätigung an zurückgehaltenen Daten” departs from the glossary.  
  Proposed fix: Use “bei größeren Outputs ließ sich die gemessene Abweichung nicht von null unterscheiden” and “keine Bestätigung mit zurückgehaltenen Daten”. Replace the threshold sentence with “Die Schwellen von 0,5, 0,75 und +0,05 wurden festgelegt, nachdem wir explorative Schätzungen von etwa 0,7, 0,85 und +0,18 gesehen hatten; das Protokoll legt dies selbst offen.”
- **F27** (critical, segment 121): “überschreiten musste” defines a strict inequality, although the stated protocol rules allow equality at the threshold.  
  Proposed fix: Eine „Schwelle“ ist der Grenzwert, an dem das Intervall einer Schätzung nach der jeweiligen Testregel gemessen wurde.
- **F28** (major, segment 125): “Reihenfolge der Blockhöhe” leaves it unclear whether the timestamps or the headers are out of order. “mit der bis dahin erzeugten Bitcoin-Betrag” garbles the issuance comparison, and “Coinbase-Kennzeichen” introduces coinbase without the required gloss.  
  Proposed fix: Use “Kennzeichen für Outputs aus der ersten Transaktion eines Blocks (coinbase)”, “Die Quartalsgrenzen wurden anhand der Zeitstempel in den Block-Headern bestimmt; deren zeitliche Reihenfolge stimmt nicht immer mit der Reihenfolge der Blockhöhen überein” and “Die Bestandssummen wurden nicht zu jedem Quartalsbeginn mit der bis dahin erzeugten Bitcoin-Menge abgeglichen; erst bei diesem Abgleich nach der Veröffentlichung fiel der Loader-Fehler auf, durch den bereits 2009 ausgegebene Beträge im Bestand blieben.”
- **F29** (critical, segment 131): “+0,18 Ausgaben je Output” uses the forbidden noun “Ausgaben” for a count of times an output was spent; it can be read as expenditure rather than an annual frequency difference.  
  Proposed fix: Bei Outputs unter 0,01 BTC lag die jährliche Häufigkeit, mit der sie ausgegeben wurden, in den Jahren 2023–25 um +0,18 pro Output über dem Wert für gleich alte Outputs in den Jahren 2013–16 (+0,10 bis +0,28).
- **F30** (major, segment 132): “Ausgabe-Umschlagsrate” can be read as turnover of issuance, rather than turnover measured by the amount of the existing stock spent.  
  Proposed fix: Die Umschlagsrate des bestehenden Bestands, gemessen am ausgegebenen Bitcoin-Betrag, lag in den Jahren 2016–17 im Mittel bei etwa 0,99 pro Jahr und in den Jahren 2023–25 bei 0,63.
- **F31** (critical, segment 133): “die Schwelle … ist weder erreicht noch widerlegt” makes the threshold itself something the data could disprove. The threshold was not met, but the hypothesis was not ruled out.  
  Proposed fix: Die Schwelle (untere Grenze mindestens 0,5) ist nicht erreicht. Die Annahme, dass die Alterung allein mindestens die Hälfte des Rückgangs erklärt, ist damit aber nicht widerlegt. In 12 von 27 Spezifikationen lag die Schätzung bei mindestens der Hälfte.
- **F32** (major, segment 140): “Zahlungen auf zweiten Schichten … erscheinen nicht” neither explains Lightning on first use nor says where those payments are absent.  
  Proposed fix: <b>Was nicht erfasst wird:</b> Coins unter 1.000 sats bleiben unberücksichtigt. Zahlungen über zusätzliche Zahlungsebenen wie das Lightning Network sind auf der Bitcoin-Blockchain nicht zu sehen.
- **F33** (major, segment 143): “die Transaktion, die ihn ausgibt” assigns the expenditure to the transaction. The definition identifies the transaction in which the output is spent.  
  Proposed fix: <b>Output („Coin“):</b> ein Transaktions-Output von 1.000 sats oder mehr, von seiner Erzeugung bis zu der Transaktion, in der er ausgegeben wird.
- **F34** (major, segment 145): “Bestand und Ausgaben” makes the spending observations sound like expenditures, and “ein Band, das … hält” makes an age category sound like a holder.  
  Proposed fix: <b>Referenzparameter:</b> Für die Referenzraten und die Altersverteilung werden die Bestände und die Daten zum Ausgeben aus den Basisquartalen zusammengefasst. Auf eine Altersgruppe, auf die weniger als 0,5 % des Basisbestands entfallen, wird die Rate der nächstjüngeren Gruppe angewandt. In der primären Basis betrifft das die Gruppe ab 8 Jahren. Eine Altersgruppe ohne Bestand in einem Quartal erhält für dieses Quartal die Rate null.
- **F35** (critical, segment 146): “der Beobachtungszeitraum … endet” suggests observations stopped on December 6. Only the period used to annualize the rate stopped then; spending observations continued through December 11.  
  Proposed fix: <b>Letztes Quartal:</b> Für die Hochrechnung auf ein Jahr setzt der eingefrorene Test das Ende des Zeitraums beim letzten 1.000-Block-Bin an (6. Dezember 2026), obwohl bis zum 11. Dezember erfasst wurde, welche Outputs ausgegeben wurden. Die Diagramme und die Zeile für 2026 oben verwenden den 11. Dezember (Version 2.1). Die Zahlen für 2026 dienen nur der Beschreibung.
- **F36** (critical, segment 180): “Die Ausgaben des letzten Quartals” can mean expenditures, and “die Exposition … enden ließ” hides that the correction concerns the duration used to annualize the observed spending.  
  Proposed fix: Use “Für das letzte Quartal wurde bis Block 979.718 (11. Dezember) erfasst, welche Outputs ausgegeben wurden. Der für die Hochrechnung angesetzte Zeitraum endet nun am 11. Dezember um 01:44 UTC, dem Zeitstempel des letzten vorherigen Blocks, den wir verifizieren konnten.” Later, use “Das unverändert aufbewahrte Ergebnis setzte für die Hochrechnung den 6. Dezember als Enddatum an und ergab 0,66, 0,63, 0,92 und +0,04.”
- **F37** (major, segment 184): “Zugehörigkeit zum Quartalsbeginn” does not identify the review issue: which outputs belonged in the stock at quarter start. “das Ausgeben im Jahr 2009 abzog” describes subtracting an activity rather than spent amounts.  
  Proposed fix: Use “Anmerkung 11: Welche Outputs zum Anfangsbestand des Quartals zählen” and “Eine gekennzeichnete Variante, die zusätzlich die bereits 2009 ausgegebenen Bitcoin-Beträge vom Bestand abzog, änderte nichts Wesentliches (H1 0,54, H2 0,81).”
- **F38** (critical, segment 185): “Ausgaben aus dem Jahr 2009” and “über der planmäßig erzeugten Bitcoin-Betrag” obscure what was wrongly retained and what the stock exceeded. “Exposition (Beobachtungsdauer)” can be read as the end of observation, rather than the end date used to calculate the rate.  
  Proposed fix: Use “Der eingefrorene Loader hatte die bereits 2009 ausgegebenen Bitcoin-Beträge nie vom Bestand abgezogen. Deshalb enthält jeder veröffentlichte Bestand ab 2010 bereits ausgegebene 352.633 BTC (2.887 Outputs) und liegt über der Bitcoin-Menge, die bis dahin laut Ausgabeplan erzeugt worden sein sollte.” For the timing disclosure, use “Der angesetzte Hochrechnungszeitraum für das letzte Quartal endete drei Tage vor dem letzten Tag, bis zu dem erfasst wurde, welche Outputs ausgegeben wurden.”
- **F39** (major, segment 187): “ihre Ausgaben” sounds like expenditures made by the coins, rather than the coins themselves being spent soon after creation.  
  Proposed fix: Einige Coins, die kurz nach Beginn eines Dreimonatszeitraums erzeugt wurden, wurden so gezählt, als hätten sie schon zu dessen Beginn existiert. Auch dass diese Coins kurz nach ihrer Erzeugung ausgegeben wurden, ging in die Berechnung ein.
- **F40** (major, segment 190): “erstes Quartal getrennt” suggests a calendar quarter. This specification separates coins in their first three months of age.  
  Proposed fix: Altersbänder {Coins unter 3 Monaten als eigene Gruppe (primär: unter 3 Monaten, 3–12 Monate, 1–2, 2–4, 4–8, 8+ Jahre);
- **F41** (major, segment 194): The standalone heading uses bare “Coins” without identifying Bitcoin.  
  Proposed fix: Wird weniger ausgegeben, oder sind die Bitcoin-Coins älter?
- **F42** (major, segment 195): “Bitcoin … wechselt den Besitzer” assigns the change of ownership to Bitcoin itself, rather than describing the reported movement between owners.  
  Proposed fix: Vielleicht haben Sie gelesen, dass Bitcoin immer seltener zwischen verschiedenen Besitzern übertragen wird.
- **F43** (major, segment 196): “die zweite Frage [kann] die Dinge … bremsen” makes the question, rather than the increasing age of the stock, what slows movement.  
  Proposed fix: Ältere Coins werden seltener ausgegeben. Ein älterer Bestand kann die Bewegung deshalb auch dann verlangsamen, wenn die Antwort auf die erste Frage „keine Veränderung“ lautet.
- **F44** (critical, segment 197): “jeder Coin wird weiterhin nur einmal ausgegeben” reads as saying every coin is spent once, not that no coin can be spent more than once. “Bewegungen … zählen als ausgegeben” assigns the status to movements rather than coins.  
  Proposed fix: Die Rate misst, wie viel Bitcoin ausgegeben wird; jeder einzelne Coin kann dabei höchstens einmal ausgegeben werden. […] Auch wenn jemand Coins zwischen den eigenen Wallets bewegt, zählt das als Ausgeben.
- **F45** (major, segment 198): The heading uses bare “Coins” without naming Bitcoin.  
  Proposed fix: Kleine Bitcoin-Coins werden häufiger ausgegeben als früher
- **F46** (critical, segment 199): “etwa 60 von 100 Coins … etwa 47” presents annualized counts as shares of a fixed group of coins tracked over a year.  
  Proposed fix: Auf je 100 Coins kamen in den Jahren 2016–17 etwa 60 Vorgänge pro Jahr, bei denen ein Coin ausgegeben wurde; in den Jahren 2023–25 waren es etwa 47 (Raten nach Anzahl: 0,60 und 0,47, die Mittelwerte der jährlichen Reihe „count_all“ in outputs/yearly.csv).
- **F47** (critical, segment 201): “Läufen mit vier statt zwei Quartalen” can be read as shortening the test windows, rather than changing the bootstrap block length. “nicht gesichert” also drops the distinction between not established and not firmly established.  
  Proposed fix: Hätten wir die Spanne mit Blöcken von vier statt zwei Quartalen berechnet, hätte die untere Grenze bei 0,042 gelegen, und das Ergebnis wäre ungeklärt gewesen. Das Ergebnis zu den kleinen Coins hat den von uns festgelegten Test also bestanden, aber nur knapp, und ist nicht fest etabliert.
- **F48** (critical, segment 203): “Coins, die vier oder mehr Jahre alt waren, entfielen … 21 %” is grammatically broken and obscures what the percentages are shares of.  
  Proposed fix: In denselben Jahren wurden die Coins älter: Auf Coins, die mindestens vier Jahre alt waren, entfielen 2016 etwa 21 % des in den vorhandenen Coins enthaltenen Bitcoin-Betrags und 2025 39 %.
- **F49** (major, segment 232): “der in Coins … gehalten wird” suggests holdings by people. The table reports the share of the existing stock contained in each age group.  
  Proposed fix: Anteil am vorhandenen Bitcoin-Betrag, der auf Coins der jeweiligen Altersgruppe entfällt.
- **F50** (major, segment 234): “nur ihr Alter hätte sich geändert” can be read as changing the age of each individual coin, and “das gleiche Alter” as using a single age. The two comparisons vary or fix the distribution across ages.  
  Proposed fix: In the first comparison, use “und nur die Altersverteilung der Coins hätte sich geändert”. Label the second “<b>Zweitens eine unveränderte Altersverteilung</b>”.
- **F51** (major, segment 237): “Ausgabenrate” reads as a rate of expenditure, and “1 % bis 32 % niedriger” is left without a clean comparison in the interval.  
  Proposed fix: Zweitens: Wäre die Rate, mit der Bitcoin ausgegeben wurde, auch bei unveränderter Altersverteilung wie in den Jahren 2013–16 deutlich gesunken? Sie hätte etwa 18 % unter dem Wert von 2016–17 gelegen; die Spanne reicht von 1 % bis 32 % unter diesem Wert.
- **F52** (major, segment 241): “dem Anteil … den erklären könnte, dass” is malformed and obscures what the 37 % to 60 % range refers to in the standalone alt text.  
  Proposed fix: Punktdiagramm mit einem Punkt für jede der 27 Varianten zur Einteilung der Bitcoin-Coins nach Alter. Alle Punkte liegen zwischen 37 % und 60 %: Das ist der Anteil am Rückgang des ausgegebenen Bitcoin-Betrags, den das höhere Alter der Coins je nach Variante erklären könnte.
- **F53** (major, segment 246): “Startzeiträume” can be mistaken for earlier test windows. The dots vary the period used as the reference for spending rates.  
  Proposed fix: Punkte: drei Basiszeiträume. Schattiert: 95-%-Intervall für die Hauptgruppierung.
- **F54** (major, segment 247): “dem Anteil … den erklären könnte, dass” obscures what the percentage range refers to in the standalone alt text.  
  Proposed fix: Punktdiagramm mit einem Punkt für jede der 27 Varianten zur Einteilung der Bitcoin-Coins nach Alter. Alle Punkte liegen zwischen 37 % und 60 %: Das ist der Anteil am Rückgang des ausgegebenen Bitcoin-Betrags, den das höhere Alter der Coins je nach Variante erklären könnte.
- **F55** (major, segment 252): “Startzeiträume” can be mistaken for earlier test windows rather than the periods used as the reference for spending rates.  
  Proposed fix: Punkte: drei Basiszeiträume. Schattiert: 95-%-Intervall für die Hauptgruppierung.
- **F56** (major, segment 253): “Startzeiträume” obscures which periods varied across the runs: these are the base periods, not the early comparison window.  
  Proposed fix: Jede Zeile zeigt eine Art, Coins nach Alter zu gruppieren. Jeder Punkt steht für einen Lauf mit einem von drei Basiszeiträumen und einer von drei Mindestgrößen für Coins. Die Wahl der Mindestgröße ändert die Ergebnisse kaum.
- **F57** (major, segment 266): The heading leaves both the subject and the denominator unclear: “Coins” lacks Bitcoin, and “ein größerer Anteil” could refer to a share of the number of coins.  
  Proposed fix: Bei alten Bitcoin-Coins wird ein größerer Anteil des Bitcoin-Betrags ausgegeben als früher
- **F58** (critical, segment 268): “häufiger … seltener” turns a comparison of the share of the Bitcoin amount spent into a comparison of frequency.  
  Proposed fix: Von seit Jahren nicht ausgegebenem Bitcoin wurde ein größerer Anteil ausgegeben als früher, aber ein kleinerer als bei neuem Bitcoin
- **F59** (critical, segment 270): “Zehnerschritten” describes an additive scale, while adjacent gridlines differ by a factor of ten.  
  Proposed fix: auf einer Skala, auf der sich die Werte von einer Gitterlinie zur nächsten um den Faktor zehn ändern
- **F60** (critical, segment 278): “Zehnerschritten” implies increments of ten rather than a tenfold change between gridlines.  
  Proposed fix: auf einer Skala, auf der sich die Werte von einer Gitterlinie zur nächsten um den Faktor zehn ändern
- **F61** (critical, segment 286): “weiter unten bedeutet: seltener ausgegeben” describes count frequency. The vertical axis shows the share of the Bitcoin amount spent.  
  Proposed fix: Von links nach rechts nimmt das Alter der Coins zu. Je tiefer die Linie liegt, desto kleiner ist der Anteil des Bitcoin-Betrags, der pro Jahr ausgegeben wurde. Die Werte ändern sich von einer Gitterlinie zur nächsten um den Faktor zehn, damit sehr kleine und große Anteile in dasselbe Diagramm passen.
- **F62** (major, segment 296): “gehaltenen Wert” implies value held by people. The denominator is the value contained in the coins of the specified age.  
  Proposed fix: Pro Jahr ausgegebener Bitcoin-Betrag, geteilt durch den in den Coins der jeweiligen Altersgruppe enthaltenen Bitcoin-Betrag.
- **F63** (major, segment 299): “Hohle Punkte” does not clearly identify the chart markers for the partial year.  
  Proposed fix: Nicht ausgefüllte Punkte: Daten für 2026 bis zum 11. Dezember, also für ein Teiljahr.
- **F64** (critical, segment 300): “geschaffene Bitcoin wurden … seltener ausgegeben” again reads as frequency for individual bitcoins rather than the annual share of the existing amount. “Hohle Punkte” also obscures the partial-year markers.  
  Proposed fix: Use “<b>Vom bereits vorhandenen Bitcoin-Bestand wurde zuletzt pro Jahr ein geringerer Anteil ausgegeben als 2016–17.</b>” and “Nicht ausgefüllte Punkte: Daten für 2026 bis zum 11. Dezember, also für ein Teiljahr.”
- **F65** (critical, segment 302): “ein kleinerer Anteil des in jedem Alter ausgegebenen Bitcoin-Betrags” can mean a smaller share of the already-spent amount in every age group. The English compares spending at like ages and leaves the contributions of the two explanations unsettled.  
  Proposed fix: Beim bewegten Bitcoin-Betrag sind die Ergebnisse sowohl mit einem älteren Coin-Bestand als auch mit einer niedrigeren Rate des Ausgebens bei gleichem Coin-Alter vereinbar. Wie viel jede Erklärung beiträgt, lässt sich anhand der Daten nicht klären.
- **F66** (major, segment 303): “könnte daher kommen, welche … und nicht daher” is malformed and can sound as though the faster spending explanation has been ruled out.  
  Proposed fix: Möglicherweise liegt das Ergebnis für kleine Coins nicht daran, dass vergleichbare Coins schneller ausgegeben werden, sondern daran, welche Arten kleiner Coins erzeugt werden. Beispiele wären eine andere Art der Wechselgeldrückgabe in Wallets oder Coins, die Daten enthalten.
- **F67** (major, segment 304): “Transaktionen kleine Coins ausgeben” makes the transactions sound like spenders, and the coordination obscures what needs to be checked in a later period.  
  Proposed fix: Um diese Erklärungen auseinanderzuhalten, müsste man untersuchen, bei welchen Arten von Transaktionen kleine Coins ausgegeben werden und welche Gebührenbedingungen dabei gelten. Dazu wäre ein späterer Zeitraum nötig, der hier nicht verwendet wurde.
- **F68** (critical, segment 307): “ob es der größte Teil ist” asks whether aging is the largest component, not whether it accounts for most of the slowdown. “Besitzer” also replaces the glossary term for holder.  
  Proposed fix: Beim bereits vorhandenen Bitcoin erklärt das einen Teil des Rückgangs; ob es mehr als die Hälfte erklärt, ist aber nicht geklärt. Daraus lässt sich nichts darüber ableiten, was ein bestimmter Halter tut, und es ist keine Einschätzung von Bitcoin als Geldanlage.
- **F69** (major, segment 310): “Besitzer” substitutes owners for the glossary term for holders, although the study distinguishes observed coin movements from what holders do.  
  Proposed fix: Wir sind von der Frage ausgegangen, ob sich aus der geringeren Menge bewegten Bitcoin schließen lässt, dass Halter ihre Coins länger behalten.
- **F70** (major, segment 331): “Ausgaben von 2009 abgezogen” can be read as deducting expenses, rather than removing from the stock Bitcoin amounts already spent in 2009.  
  Proposed fix: die Begleitdaten aus dem korrigierten Loader (die bereits 2009 ausgegebenen Bitcoin-Beträge wurden vom Bestand abgezogen; Version 2.1) mit den zugehörigen Ergebnissen
- **F71** (major, segment 352): “Loader-Fehler bei den Ausgaben von 2009” sounds like an error involving expenditures rather than a failure to deduct already-spent amounts from stock.  
  Proposed fix: Erledigt (13. Dezember 2026): Beide Prüfungen fanden den Loader-Fehler, durch den bereits 2009 ausgegebene Bitcoin-Beträge im Bestand blieben; 9 und 6 Anmerkungen; Antworten veröffentlicht; in Version 2.1 korrigiert.
- **F72** (major, segment 355): “Herausgeber” attributes the publication decision to the publisher or issuing party. The English credits editorial approval.  
  Proposed fix: Redaktionelle Freigabe zur Veröffentlichung

## Could not verify

- Segment 135 reproduces the direction stated in its English segment, but that direction conflicts with the first-run and corrected values identified elsewhere in the supplied text. The intended direction cannot be verified without source clarification.
- The exact German headings on linked pages and the established German title of the table cited in segment 182 were not supplied.

# Translation review: /de/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `cbfde2afadb2d9ab408ea86c1164ccdf54b5be3b2ff0ed92358b27ff5f1ffc2f`; 37280 tokens in, 12432 out; about $0.10.

## Verdict

Only after the fixes below. The translation obscures the distinction between how often small coins were spent and how much bitcoin moved overall, and several methodological qualifications need clearer wording before publication.

## Findings

- **F1** (major, segment 1): The standalone title ends with „insgesamt weniger“, without saying what moved less. It can be read as saying that coins overall moved less often, rather than that less bitcoin moved overall.  
  Proposed fix: Kleine Bitcoin-Coins werden häufiger bewegt; insgesamt wird weniger Bitcoin bewegt
- **F2** (major, segment 2): „Der Anteil des Alters“ does not identify what share is unresolved: the share of the overall decline attributable solely to older coins.  
  Proposed fix: Bitcoin-Coins unter 0,01 BTC werden häufiger ausgegeben als gleich alte Coins in den Jahren 2013-16. Insgesamt wird weniger Bitcoin ausgegeben; wie viel von diesem Rückgang allein auf ältere Coins zurückgeht, ist ungeklärt.
- **F3** (major, segment 4): In „bewegen sich häufiger, Bitcoin insgesamt weniger“, readers can carry „häufiger“ over to the second clause and read both findings as changes in frequency.  
  Proposed fix: Kleine Bitcoin-Coins werden häufiger bewegt; insgesamt wird weniger Bitcoin bewegt
- **F4** (major, segment 24): In the standalone chart title, „kleine Coins“ can refer to small cryptocurrencies rather than pieces of bitcoin, and „als gleich alte Coins es früher wurden“ obscures the comparison.  
  Proposed fix: Kleine Bitcoin-Coins werden häufiger ausgegeben als früher gleich alte Bitcoin-Coins
- **F5** (major, segment 26): The standalone alt text introduces „im Referenzzeitraum“ without identifying the baseline. The chart subtitle identifies it as 2013–16.  
  Proposed fix: Das Liniendiagramm zeigt für 2014 bis 2026 nach Größe der Bitcoin-Coins, um wie viel häufiger oder seltener sie pro Coin und Jahr ausgegeben wurden als gleich alte Bitcoin-Coins in den Jahren 2013–16. Bei Coins unter 0,01 BTC lag die Differenz ab 2018 über null, in den Jahren 2023–25 bei etwa +0,18. Bei größeren Coins lag sie nahe null oder darunter.
- **F6** (major, segment 30): „Hohl: 2026“ does not clearly identify what is unfilled. The label refers to the chart markers, not to the values for 2026.  
  Proposed fix: Nicht ausgefüllte Punkte: 2026.
- **F7** (major, segment 31): The standalone alt text introduces „im Referenzzeitraum“ without identifying the baseline. The chart subtitle identifies it as 2013–16.  
  Proposed fix: Das Liniendiagramm zeigt für 2014 bis 2026 nach Größe der Bitcoin-Coins, um wie viel häufiger oder seltener sie pro Coin und Jahr ausgegeben wurden als gleich alte Bitcoin-Coins in den Jahren 2013–16. Bei Coins unter 0,01 BTC lag die Differenz ab 2018 über null, in den Jahren 2023–25 bei etwa +0,18. Bei größeren Coins lag sie nahe null oder darunter.
- **F8** (critical, segment 38): „Läufen mit vier statt zwei Quartalen“ makes it sound as if the analysis was run on only four or two quarters. The robustness check changes the length of the quarter blocks used to calculate the interval, not the length of the analysis period.  
  Proposed fix: Hätten wir die Spanne mit Blöcken von vier statt zwei Quartalen berechnet, hätte die Untergrenze bei 0,042 gelegen, und das Ergebnis wäre ungeklärt geblieben.
- **F9** (major, segment 67): „Feste Altersmischung“ is opaque as a chart label. The comparison holds the age distribution constant; it does not hold individual coins at a fixed age.  
  Proposed fix: Unveränderte Altersverteilung
- **F10** (major, segment 72): „Feste Altersmischung“ is opaque as a chart label. The comparison holds the age distribution constant; it does not hold individual coins at a fixed age.  
  Proposed fix: Unveränderte Altersverteilung
- **F11** (major, segment 73): „Hohl: 2026“ does not clearly identify the unfilled chart markers.  
  Proposed fix: Nicht ausgefüllte Punkte: 2026 (nur zur Beschreibung). Schattiert: Testzeiträume.
- **F12** (major, segment 101): „Bei alten Coins wird ein größerer Anteil ausgegeben“ leaves the denominator unnamed. Read alone, it can mean a larger share of the coins by count, or part of each coin, rather than a larger share of the bitcoin held in that age group.  
  Proposed fix: Bei alten Bitcoin-Coins wurde ein größerer Anteil des darin enthaltenen Bitcoin-Betrags ausgegeben als früher
- **F13** (major, segment 103): The chart title adds „ein größerer Anteil“ without saying what it is a share of. The chart measures the share of the bitcoin amount spent, not the share of coins spent.  
  Proposed fix: Bei alten Bitcoin-Coins wurde ein größerer Anteil des darin enthaltenen Bitcoin-Betrags ausgegeben als früher
- **F14** (major, segment 127): „Zahlungen auf zweiten Schichten … erscheinen nicht“ obscures a scope limitation: payments made through networks layered on top of Bitcoin are not captured by this measure.  
  Proposed fix: <b>Was nicht erfasst wird.</b> Coins unter 1.000 sats sowie Zahlungen über zusätzliche Netzwerkschichten wie das Lightning Network werden nicht erfasst.
- **F15** (major, segment 143): „Nicht als deren überwiegender Teil geklärt“ does not clearly distinguish an unestablished majority explanation from a finding that older coins did not explain most of the decline.  
  Proposed fix: Bei bereits vorhandenem Bitcoin erklärt das einen Teil des Rückgangs. Ob es den überwiegenden Teil erklärt, bleibt offen.
- **F16** (critical, segment 179): „Das Intervall umfasst die 25-%-Schwelle“ says only that the interval includes the threshold, possibly at an endpoint. The English says the interval extends to both sides of it.  
  Proposed fix: die Umschlagsrate bei unveränderter Altersverteilung ist etwa 18 % niedriger, und das Intervall reicht von unterhalb bis oberhalb der 25-%-Schwelle
- **F17** (critical, segment 182): „Nicht zu jedem Quartalsbeginn … abgeglichen“ can mean the check was performed at some quarter starts but not others. The quarter starts identify the dates of the balances and issuance being compared; the check itself was only performed after publication.  
  Proposed fix: Die Bestände zu den jeweiligen Quartalsbeginnen wurden erst nach der Veröffentlichung mit der jeweils bis dahin erzeugten Bitcoin-Menge abgeglichen. Dabei wurde der Loader-Fehler bei den Ausgaben von 2009 entdeckt.
- **F18** (critical, segment 220): In „des nächstjüngeren Bands (8+ Jahre in der primären Basis)“, the parenthesis reads as identifying the donor band. The 8+ group is the oldest group and is the one that borrows the rate.  
  Proposed fix: Eine Altersgruppe, auf die weniger als 0,5 % des Basisbestands entfallen (im primären Basiszeitraum die Gruppe ab 8 Jahren), übernimmt die Hazardrate der nächstjüngeren Altersgruppe.
- **F19** (critical, segment 221): „Mit dem letzten 1.000-Block-Bin … endet“ can mean the calculation uses the end of that bin. The English specifies that it uses the time assigned to the bin as the cutoff for annualisation.  
  Proposed fix: <b>Letztes Quartal:</b> Für die Hochrechnung auf ein Jahr setzt der eingefrorene Test den Zeitpunkt des letzten 1.000-Block-Bins (6. Dezember 2026) als Ende des Beobachtungszeitraums an, obwohl die erfassten Ausgaben bis zum 11. Dezember reichen; die Diagramme und die Zeile 2026 oben verwenden den 11. Dezember (Version 2.1). Die Angaben für 2026 sind rein beschreibend.
- **F20** (major, segment 239): „Stufe B am Ergebnis“ does not say what the second literature check was based on, and „Beitragsprüfung“ does not clearly identify the study's contribution to earlier research as the final check.  
  Proposed fix: Abgleich mit der bisherigen Forschung: Stufe A zu Beginn der Studie, Stufe B anhand des Studienergebnisses, abschließend Prüfung des eigenen Forschungsbeitrags
- **F21** (major, segment 259): „Mit jeder Studie aufgeführt, die sie verwendet, auf unserer … Seite“ makes it unclear whether the definitions appear alongside each study or whether the measures page lists the studies that use each definition.  
  Proposed fix: Auf unserer <a href="/methods/measures/">Seite zu den Maßen</a> stehen die gemeinsamen Definitionen und zu jeder Definition alle Studien, die sie verwenden.

## Could not verify

- Segment 100: The English phrase “more than all the bitcoin ever created” has an ambiguous antecedent. The translation applies it to each published total, consistent with the scheduled-issuance comparison in segments 177 and 227.
- Segment 188: “The larger of the two other size classes” can mean the class with larger coins. The German instead uses the higher of the two residuals, which agrees with the rule in segment 203 and the figures in segment 23. Whether segment 188 was intended to use a different comparator is not clear from its wording.
- The supplied segments do not identify which chart variants are shared and which are page-only.

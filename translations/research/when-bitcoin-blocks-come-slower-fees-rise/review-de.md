# Translation review: /de/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `1dfa7442f539ca308b7bc53f4aa5c5c01fd37eb984453923d40b412e894b3229`; 40710 tokens in, 9268 out; about $0.17.

## Verdict

Only after the fixes below. The German description drops part of an unresolved question, and several passages blur what was measured, what the tests could establish, or what the chart values refer to.

## Findings

- **F1** (critical, segment 2): “Bei langsameren Blöcken” drops the explanation that blocks are batches of transactions and leaves it unclear whether blocks took longer to arrive or to process. “Volle Blöcke, Miner: offen” drops “big” and does not say what remains unresolved: whether these factors matter to the fee response.  
  Proposed fix: Von 2016 bis 2024 stiegen bei Bitcoin die Gebühren je Einheit Blockplatz, wenn die Gruppen von Transaktionen (Blöcke) in größeren Abständen eintrafen. Bei kürzeren Abständen sanken sie. Am stärksten veränderten sich die Gebühren für den günstigsten Platz. Ob volle Blöcke oder große Miner dabei eine Rolle spielten, blieb ungeklärt.
- **F2** (major, segment 23): “Als Bitcoin 10 % langsamer lief” reads like one particular slowdown and does not tell a standalone reader what was 10% lower. The chart summarizes a comparison across periods based on blocks per day.  
  Proposed fix: Bei 10 % weniger Bitcoin-Blöcken pro Tag lag die typische Gebühr etwa 36 % höher
- **F3** (major, segment 25): “Günstiges Ende” and “teures Ende” are literal labels that do not tell a standalone reader that the chart is distinguishing parts of the fee market. “Jeweils mit seinem 95-%-Intervall” also leaves the owner of the interval unclear.  
  Proposed fix: Balkendiagramm zu Bitcoin: Es zeigt, um wie viel die Gebühr je Einheit Blockplatz in Zweiwochenzeiträumen mit 10 % weniger Blöcken pro Tag höher lag, 2016 bis 2024. Die Schätzwerte mit ihren jeweiligen 95-%-Intervallen: im günstigen Gebührenbereich +79 % (46 % bis 104 %), in der Mitte beim typischen Gebührensatz +36 % (21 % bis 46 %), im teuren Gebührenbereich +16 % (8 % bis 24 %).
- **F4** (major, segment 30): “Günstiges Ende” and “teures Ende” are literal labels that do not tell a standalone reader that the chart is distinguishing parts of the fee market. “Jeweils mit seinem 95-%-Intervall” also leaves the owner of the interval unclear.  
  Proposed fix: Balkendiagramm zu Bitcoin: Es zeigt, um wie viel die Gebühr je Einheit Blockplatz in Zweiwochenzeiträumen mit 10 % weniger Blöcken pro Tag höher lag, 2016 bis 2024. Die Schätzwerte mit ihren jeweiligen 95-%-Intervallen: im günstigen Gebührenbereich +79 % (46 % bis 104 %), in der Mitte beim typischen Gebührensatz +36 % (21 % bis 46 %), im teuren Gebührenbereich +16 % (8 % bis 24 %).
- **F5** (major, segment 53): “Desto stärker war die Zahl der Blöcke pro Tag ... gesunken” implies that the number fell at every plotted point. The English describes the direction of the horizontal axis, which also contains periods with increases.  
  Proposed fix: Je weiter rechts ein Punkt liegt, desto geringer war die Zahl der Blöcke pro Tag im Verhältnis zur vorherigen Periode.
- **F6** (major, segment 68): “Desto stärker war die Zahl der Blöcke pro Tag ... gesunken” implies that the number fell at every plotted point. The English describes the direction of the horizontal axis, which also contains periods with increases.  
  Proposed fix: Je weiter rechts ein Punkt liegt, desto geringer war die Zahl der Blöcke pro Tag im Verhältnis zur vorherigen Periode.
- **F7** (critical, segment 88): “Der mittlere Wert” can be read as the arithmetic mean. The English “the middle” refers to the median share of full blocks, as the definition in segment 159 specifies. The distinction changes which periods go in each group.  
  Proposed fix: War der Effekt stärker, wenn Blöcke voller waren (wenn der Anteil voller Blöcke über dem Median für die untersuchten Jahre lag)?
- **F8** (major, segment 110): “Verknappung” can mean space becoming scarcer for any reason, while “restriction” here means miners holding back space. The study distinguishes that hypothesis from ordinary scarcity.  
  Proposed fix: Unsere Prüfung der Vorhersage, dass die Gebühren bei konzentriertem Mining empfindlicher reagieren würden, wenn Miner Blockplatz zurückhalten, ergab kein eindeutiges Ergebnis. Nichts in dieser Studie misst die Absichten von Minern.
- **F9** (critical, segment 130): “2.000 Ziehungen” can be read as 2,000 individual draws of blocks of 8 pairs. The English counts 2,000 bootstrap resamples, not the individual draws used to build them.  
  Proposed fix: Die Intervalle stammen aus einem zirkulären Moving-Block-Bootstrap (Blöcke von 8 Paaren, 2.000 Bootstrap-Stichproben, Perzentilmethode).
- **F10** (critical, segment 139): “Aus bestätigten Blöcken herausfallen” suggests that transactions already in confirmed blocks were removed. The mechanism under discussion is selection: low-fee transactions not making it into the blocks in the first place.  
  Proposed fix: Wenn Transaktionen mit niedrigeren Gebührensätzen nicht in bestätigte Blöcke aufgenommen werden, kann der p10-Gebührensatz des Blocks steigen, selbst wenn niemand sein Gebot ändert; Gebote und Auswahl sind also beide mögliche Mechanismen.
- **F11** (major, segment 139): “sat/vB” is the first appearance of the unit, but “sat” is not yet explained. The glossary requires the first-use gloss; the definition in segment 217 comes later.  
  Proposed fix: … keine größere Änderung in sat/vB (sats pro virtuellem Byte; ein sat ist ein Hundertmillionstel eines Bitcoins) oder bei den Gesamtgebühren bedeuten.
- **F12** (major, segment 141): “Neubepreisung von Wallets” reads as changing the price of wallets, not adjusting the fees they set. “Gebührenerhöhung” also loses the specific meaning of fee-bumping: increasing the fee on a transaction already submitted.  
  Proposed fix: Voreingestellte und nachträglich angepasste Gebührensätze in Wallets, die Bündelung von Transaktionen durch Börsen und die Nachfrage nach Diensten, das nachträgliche Erhöhen der Gebühr bereits gesendeter Transaktionen und die Auswahl von Transaktionspaketen
- **F13** (critical, segment 142): “Die 2.000 Ziehungen” does not distinguish complete bootstrap resamples from individual draws. The audit replayed 2,000 resamples, and the undefined-draw rule concerns whether a resample yields a defined estimate.  
  Proposed fix: Eine Prüfung, die die 2.000 Bootstrap-Stichproben (sowie die Varianten für Blocklänge und Füllgrad) erneut auswertete, fand keine Stichproben mit undefinierten Schätzungen oder Rangdefizit. Die Protokollregel für 2,5 % undefinierte Bootstrap-Schätzungen kam daher nicht zur Anwendung; keine Einstufung änderte sich.
- **F14** (major, segment 164): “Der Nachbau läuft aus der Periodentabelle” is a calque that can be read as “läuft aus” (‘expires’). It obscures the reproducibility detail that the rebuild takes the period table, not per-block data, as input.  
  Proposed fix: Das Skript zur Reproduktion verwendet die Periodentabelle als Eingabe, nicht die Daten zu einzelnen Blöcken; Extraktion und Periodenbildung sind getrennte Schritte.
- **F15** (critical, segment 165): “Gebühren-Perzentil von null” can refer to a percentile of absolute fees. The exclusion is based on a zero fee-rate percentile, as specified in segment 158.  
  Proposed fix: Paare mit fehlender Preisrendite oder einem Gebührensatz-Perzentil von null.
- **F16** (critical, segment 173): “2.000 Ziehungen” can be read as a count of individual draws rather than of complete bootstrap resamples.  
  Proposed fix: Die Intervalle sind 95-%-Intervalle eines zirkulären Moving-Block-Bootstraps (Blöcke von 8 Paaren, 2.000 Bootstrap-Stichproben, Perzentilmethode).
- **F17** (major, segment 186): “Verknappungsvorhersage” and “von der Verknappung vorhergesagten Richtung” blur the distinction between space becoming scarce and miners deliberately withholding it. The negative direction is the prediction of the latter mechanism.  
  Proposed fix: Replace “negativ = die Verknappungsvorhersage” with “ein negativer Wert entspricht der Vorhersage bei absichtlich zurückgehaltenem Blockplatz”, and “in der von der Verknappung vorhergesagten Richtung” with “in der Richtung, die bei absichtlich zurückgehaltenem Blockplatz zu erwarten wäre”.
- **F18** (major, segment 193): “Entgegengesetzt zur Verknappungsvorhersage” can be read as contrary to a prediction about scarcity in general. The comparison is specifically with the direction predicted if miners withhold space.  
  Proposed fix: Beide Intervalle liegen über null, also in der entgegengesetzten Richtung zu der, die bei absichtlich zurückgehaltenem Blockplatz zu erwarten wäre.
- **F19** (critical, segment 197): “Unsere mediane Steigung von 2,9” can mean the median of several slopes. The number is the magnitude of the slope estimated for the median fee rate, not a median taken over slopes.  
  Proposed fix: Der Betrag der für den medianen Gebührensatz geschätzten Steigung liegt mit 2,9 über diesem Bereich (ihr Kehrwert, etwa 0,35, ergibt sich rechnerisch und ist keine identifizierte Nachfrageelastizität).
- **F20** (critical, segment 231): “Kein Beleg dafür” can rule out any evidential support for the causal explanation. “Not proof” says the association does not establish causation, not that it provides no evidence at all.  
  Proposed fix: Das ist ein Zusammenhang, kein Nachweis dafür, dass das langsamere Eintreffen der Blöcke den Gebührenanstieg verursacht hat.
- **F21** (major, segment 242): “Sodass kein Bereich es entscheidet” is not an idiomatic rendering of “no range settles it.” In standalone alt text, “es” does not clearly refer to either of the two questions.  
  Proposed fix: Replace “, sodass kein Bereich es entscheidet” with “. Die Intervalle erlauben keine eindeutige Antwort auf diese beiden Fragen.”
- **F22** (major, segment 248): “Sodass kein Bereich es entscheidet” is not an idiomatic rendering of “no range settles it.” In standalone alt text, “es” does not clearly refer to either of the two questions.  
  Proposed fix: Replace “, sodass kein Bereich es entscheidet” with “. Die Intervalle erlauben keine eindeutige Antwort auf diese beiden Fragen.”
- **F23** (major, segment 254): “Das hohe Maß ... liegt vollständig rechts” and “das niedrige Maß ... umfasst Werte” can be read as referring to the concentration measures themselves. It is the intervals for the estimated changes in fee response that lie on one side of zero or cross it.  
  Proposed fix: Das Intervall für das obere Zuordnungsszenario liegt vollständig rechts von null (eine schwächere Reaktion, also das Gegenteil dessen, was bei zurückgehaltenem Blockplatz zu erwarten wäre). Das Intervall für das untere Zuordnungsszenario reicht dagegen von Werten unter null bis zu Werten über null. Daher bleibt auch diese Frage offen.
- **F24** (critical, segment 276): “Wies in die andere Richtung als eine Beschränkung” compares the estimate with an actual restriction. The English compares its direction with the prediction of the restriction hypothesis; the check did not establish what miners did.  
  Proposed fix: Unser Test zur Konzentration blieb ungeklärt. Eine zusätzliche Prüfung mit einem Term für Angebot mal Jahr (der Zeiteffekte nicht herausrechnet) deutete in die entgegengesetzte Richtung zu der, die bei zurückgehaltenem Blockplatz zu erwarten wäre.
- **F25** (major, segment 319): “Freigabe des Herausgebers” attributes the approval to the publisher or issuing editor. The English identifies it as the editor’s approval, not a separate publisher approval.  
  Proposed fix: Redaktionelle Freigabe zur Veröffentlichung

## Could not verify

- The exact titles and German headings of linked TEN pages not reproduced in the segments, where the glossary requires an exact title or heading match.
- Whether the H3 rule in segment 186 allows one scenario in the opposite-direction class and the other in the no-material-interaction class to yield “not supported” overall. The English wording admits both readings, and protocol P020 was not supplied.

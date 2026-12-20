# Translation review: /de/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `6b09565ed00a1058b4130ad47df26ee28206d203bbc3b06598cbaaa3ca6e8e70`; 30684 tokens in, 8153 out; about $0.07.

## Verdict

Only after the fixes below. The translation generally preserves the findings and limitations, but some standalone text obscures what was measured, several chart labels misdescribe the concentration scenarios, and one methods passage adds a denominator without the absolute value used in the test.

## Findings

- **F1** (major, segment 1): In the standalone title, “Kamen Bitcoin-Blöcke langsamer” can be read as individual blocks taking longer to reach their destination. The finding concerns how often new blocks appeared.  
  Proposed fix: Wenn seltener neue Bitcoin-Blöcke hinzukamen, waren die Gebühren höher
- **F2** (major, segment 2): “Bei langsameren Blöcken” does not clearly identify a change in the rate of block production. “Am günstigen Ende” and “Füllgrad, Pool-Konzentration: offen” are too opaque for a standalone search description: readers cannot readily tell whose rates changed most or what remained unresolved.  
  Proposed fix: Von 2016 bis 2024 stiegen die Gebührensätze bei Bitcoin, wenn seltener neue Blöcke hinzukamen, und sanken, wenn sie häufiger hinzukamen. Am stärksten änderten sich die Gebührensätze bei den günstigsten Transaktionen. Ungeklärt blieb, ob es für diese Reaktion eine Rolle spielte, wie voll die Blöcke waren oder wie stark sich die Blockproduktion auf wenige Gruppen von Minern konzentrierte.
- **F3** (major, segment 4): “Kamen Bitcoin-Blöcke langsamer” can suggest that individual blocks took longer to reach their destination rather than that fewer new blocks appeared per day.  
  Proposed fix: Wenn seltener neue Bitcoin-Blöcke hinzukamen, waren die Gebühren höher
- **F4** (major, segment 8): In the standalone finding, “Blöcke 10 % langsamer kamen” does not clearly say what the 10% measures. It means 10% fewer blocks per day, not 10% longer for an individual block to arrive.  
  Proposed fix: <b>Von 2016 bis 2024 lag der typische Gebührensatz etwa 36 % höher, wenn pro Tag 10 % weniger Blöcke hinzukamen. Bei den günstigsten Transaktionen änderte sich der Gebührensatz am stärksten.</b>
- **F5** (major, segment 22): “Schwierigkeitsperiode” is unexplained jargon in the chart subtitle. A reader seeing the chart on its own cannot tell what defines each period.  
  Proposed fix: Blöcke pro Tag in jedem zweiwöchigen Zeitraum zwischen Anpassungen der Mining-Schwierigkeit, 2016–2024
- **F6** (major, segment 23): The standalone alt text uses “Schwierigkeitsperiode” without saying what defines the periods being plotted.  
  Proposed fix: Bitcoin-Blockangebot und Gebührensätze: Das Liniendiagramm zeigt für jeden zweiwöchigen Zeitraum zwischen Anpassungen der Mining-Schwierigkeit von 2016 bis 2024 die Zahl der Blöcke pro Tag im Vergleich zum Ziel von 144 Blöcken pro Tag. Je nach Zeitraum waren es etwa 104 bis 175 Blöcke pro Tag.
- **F7** (major, segment 25): The standalone alt text uses “Schwierigkeitsperiode” without saying what defines the periods being plotted.  
  Proposed fix: Bitcoin-Blockangebot und Gebührensätze: Das Liniendiagramm zeigt für jeden zweiwöchigen Zeitraum zwischen Anpassungen der Mining-Schwierigkeit von 2016 bis 2024 die Zahl der Blöcke pro Tag im Vergleich zum Ziel von 144 Blöcken pro Tag. Je nach Zeitraum waren es etwa 104 bis 175 Blöcke pro Tag.
- **F8** (major, segment 34): “Paare aufeinanderfolgender Schwierigkeitsperioden” leaves the reader of the standalone alt text guessing what was paired. “Nach rechts weniger (langsamer)” should name the daily block count rather than leave the comparison implicit.  
  Proposed fix: Bitcoin-Blockangebot und Gebührensätze: Streudiagramm für 241 Paare aufeinanderfolgender Zeiträume zwischen Anpassungen der Mining-Schwierigkeit, 2016 bis 2024. Waagerecht ist die Änderung der Zahl der Blöcke pro Tag abgetragen: weiter rechts bedeutet weniger Blöcke pro Tag. Senkrecht ist die Änderung des medianen Gebührensatzes abgetragen. Die Punkte verlaufen von links unten nach rechts oben: Bei selteneren Blöcken stieg der mediane Gebührensatz.
- **F9** (major, segment 40): “Paare aufeinanderfolgender Schwierigkeitsperioden” leaves the reader of the standalone alt text guessing what was paired. “Nach rechts weniger (langsamer)” should name the daily block count rather than leave the comparison implicit.  
  Proposed fix: Bitcoin-Blockangebot und Gebührensätze: Streudiagramm für 241 Paare aufeinanderfolgender Zeiträume zwischen Anpassungen der Mining-Schwierigkeit, 2016 bis 2024. Waagerecht ist die Änderung der Zahl der Blöcke pro Tag abgetragen: weiter rechts bedeutet weniger Blöcke pro Tag. Senkrecht ist die Änderung des medianen Gebührensatzes abgetragen. Die Punkte verlaufen von links unten nach rechts oben: Bei selteneren Blöcken stieg der mediane Gebührensatz.
- **F10** (critical, segment 67): “Müsste der Effekt stärker sein” frames a stronger effect as a necessary consequence. “Should be stronger” states the prediction the study tested.  
  Proposed fix: Wenn die Gebühren allein deshalb steigen, weil der Platz knapp wird, wäre bei bereits vollen Blöcken ein stärkerer Effekt zu erwarten.
- **F11** (critical, segment 68): “Der Effekt müsste also stärker sein” turns the predicted direction into a requirement. The English describes an expectation under the restriction hypothesis.  
  Proposed fix: Daher wäre bei stärker konzentriertem Mining ein stärkerer Effekt zu erwarten.
- **F12** (major, segment 71): “Untere und obere Grenze der Konzentration” reads as actual limits on concentration. The plotted estimates come from two assignment scenarios, which the study explicitly says are not bounds on true concentration. The alt text needs to retain that distinction on its own.  
  Proposed fix: Bitcoin-Blockangebot und Gebührensätze: Punktdiagramm mit 95-%-Intervallen für die Änderung der Gebührenreaktion als Anteil der üblichen Reaktion. Der Bereich von -25 % bis +25 % ist schattiert. Gezeigt werden vollere Blöcke und zwei Zuordnungsszenarien mit niedrigerem beziehungsweise höherem Wert für die Mining-Pool-Konzentration. Keines der Intervalle klärt die jeweilige Frage.
- **F13** (major, segment 74): “Untere Grenze” makes the low assignment scenario sound like a lower bound on true concentration. The original label says “low”, not “lower limit”.  
  Proposed fix: Konzentration (Szenario mit niedrigerem Wert)
- **F14** (major, segment 75): “Obere Grenze” makes the high assignment scenario sound like an upper bound on true concentration. The original label says “high”, not “upper limit”.  
  Proposed fix: Konzentration (Szenario mit höherem Wert)
- **F15** (major, segment 77): “Untere und obere Grenze der Konzentration” reads as actual limits on concentration. The plotted estimates come from two assignment scenarios, which the study explicitly says are not bounds on true concentration. The alt text needs to retain that distinction on its own.  
  Proposed fix: Bitcoin-Blockangebot und Gebührensätze: Punktdiagramm mit 95-%-Intervallen für die Änderung der Gebührenreaktion als Anteil der üblichen Reaktion. Der Bereich von -25 % bis +25 % ist schattiert. Gezeigt werden vollere Blöcke und zwei Zuordnungsszenarien mit niedrigerem beziehungsweise höherem Wert für die Mining-Pool-Konzentration. Keines der Intervalle klärt die jeweilige Frage.
- **F16** (major, segment 80): “Untere Grenze” makes the low assignment scenario sound like a lower bound on true concentration. The original label says “low”, not “lower limit”.  
  Proposed fix: Konzentration (Szenario mit niedrigerem Wert)
- **F17** (major, segment 81): “Obere Grenze” makes the high assignment scenario sound like an upper bound on true concentration. The original label says “high”, not “upper limit”.  
  Proposed fix: Konzentration (Szenario mit höherem Wert)
- **F18** (major, segment 83): “Hohe Messvariante” and “niedrige Messvariante” do not say what is high or low. These are two ways of assigning blocks without a known pool, not groups of periods with high and low observed concentration.  
  Proposed fix: Bei der Konzentration verlangte unsere Regel, dass beide Messvarianten übereinstimmen: Im Zuordnungsszenario mit dem höheren Konzentrationswert liegt das Intervall vollständig rechts von null (eine schwächere Reaktion, also das Gegenteil der Vorhersage bei Verknappung). Im Szenario mit dem niedrigeren Konzentrationswert schneidet das Intervall jedoch die Null. Deshalb bleibt auch diese Frage offen.
- **F19** (major, segment 134): “Median über die Blöcke der Periode des q-ten Perzentil-Gebührensatzes des Blocks” obscures the order of aggregation. First there is a percentile fee rate for each block; then the median is taken across blocks in the period.  
  Proposed fix: Gebührensatz q = Median der Gebührensätze am q-ten Perzentil der einzelnen Blöcke einer Periode (q = 10, 50, 90).
- **F20** (critical, segment 139): “Als Anteil der Median-Steigung” adds a signed denominator to “relative-fullness intervals”. The test definition uses the absolute value of the median slope. Dropping the absolute value would reverse the sign.  
  Proposed fix: Neu im Lauf waren die Bootstrap-Intervalle, die festgelegte Füllgrad-Aufteilung, die Intervalle für die Steigungsdifferenz zwischen günstigem und teurem Marktsegment und für den relativen Füllgradunterschied sowie die Sensitivitätsprüfungen.
- **F21** (major, segment 142): “Gar nicht erst … aufgenommen werden” loses the change in which transactions get included. The mechanism in the English is that lower-fee transactions stop making it into blocks, which can raise the observed percentile without anyone changing a bid.  
  Proposed fix: Wenn Transaktionen mit niedrigerer Gebühr nicht mehr in bestätigte Blöcke aufgenommen werden, kann p10 im Block steigen, auch wenn niemand sein Gebot ändert; sowohl Änderungen der Gebote als auch die Auswahl der Transaktionen kommen daher als Mechanismen infrage.
- **F22** (major, segment 149): “Je Log-Punkt Blöcke pro Tag” does not clearly say that the coefficient is per log-point change in the daily block count between consecutive periods, not per level of blocks per day.  
  Proposed fix: In den Jahren 2016–2024 änderte sich der mediane Block-Gebührensatz zwischen aufeinanderfolgenden Schwierigkeitsperioden um -2,89 Log-Punkte je Log-Punkt Änderung der Zahl der Blöcke pro Tag (-3,62 bis -1,82), unter Berücksichtigung der Preisrendite.

## Could not verify

- Segment 166: The English does not unambiguously say whether a mixed pair of classifications—one opposite to the prediction and one with no material interaction—counts as “not supported”. The German chooses that reading; the protocol is needed to verify it.
- The rendered charts and their sharing settings were not supplied, so I could not verify which chart texts travel independently or how the translated labels appear in the figures.

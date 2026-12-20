# Translation review: /de/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `54d195b5ec0bc69327de0f4e2128b44cedb29df3ea92d6fa0db3373e3e8c089e`; 30656 tokens in, 8236 out; about $0.07.

## Verdict

Only after the fixes below. The German should distinguish fee rates from total fees, make clear which quantities the charts and technical results report, and explain the chart terminology that a reader cannot place without the article.

## Findings

- **F1** (major, segment 2): In the standalone description, “bei langsameren Blöcken” does not clearly name the rate at which blocks arrived, and “Füllgrad, Pool-Konzentration: offen” leaves readers to infer what the two open questions were.  
  Proposed fix: Von 2016 bis 2024 stiegen die Bitcoin-Gebührensätze, wenn Blöcke in größeren Abständen eintrafen, und sanken, wenn sie in kürzeren Abständen eintrafen. Am stärksten änderten sich die Gebührensätze bei den günstigsten Transaktionen. Offen blieb, ob der Zusammenhang bei volleren Blöcken stärker war oder wenn wenige Mining-Pools einen größeren Anteil der Blöcke fanden.
- **F2** (major, segment 19): The apposition in “die höchste Gebühr zahlen, den Gebührensatz” makes the fee rate sound like another name for the fee paid, rather than the fee per unit of space.  
  Proposed fix: Jeder Block bietet nur begrenzt Platz, und Miner nehmen überwiegend die Transaktionen mit dem höchsten <b>Gebührensatz</b> auf, also mit der höchsten Gebühr je Einheit des genutzten Blockplatzes (gemessen in sats pro Einheit Blockplatz; ein sat ist ein Hundertmillionstel eines Bitcoins).
- **F3** (major, segment 22): The chart subtitle uses “Schwierigkeitsperiode” without saying what defines the period. Outside the article, a general reader cannot tell what the two-week intervals represent.  
  Proposed fix: Bitcoin-Blöcke pro Tag in jedem zweiwöchigen Abschnitt zwischen den Anpassungen der Mining-Schwierigkeit, 2016–2024
- **F4** (major, segment 23): The standalone alt text leaves “Schwierigkeitsperiode” unexplained and gives the target as a bare “144” rather than naming the comparison directly.  
  Proposed fix: Bitcoin-Blockangebot und Gebührensätze: Das Liniendiagramm zeigt für 2016 bis 2024 die Zahl der Blöcke pro Tag in jedem zweiwöchigen Abschnitt zwischen den Anpassungen der Mining-Schwierigkeit. Dem Ziel von 144 Blöcken pro Tag stehen Werte von etwa 104 bis 175 Blöcken pro Tag gegenüber.
- **F5** (major, segment 25): The standalone alt text leaves “Schwierigkeitsperiode” unexplained and gives the target as a bare “144” rather than naming the comparison directly.  
  Proposed fix: Bitcoin-Blockangebot und Gebührensätze: Das Liniendiagramm zeigt für 2016 bis 2024 die Zahl der Blöcke pro Tag in jedem zweiwöchigen Abschnitt zwischen den Anpassungen der Mining-Schwierigkeit. Dem Ziel von 144 Blöcken pro Tag stehen Werte von etwa 104 bis 175 Blöcken pro Tag gegenüber.
- **F6** (major, segment 34): “Paare aufeinanderfolgender Schwierigkeitsperioden” leaves the unit of comparison unexplained in standalone alt text.  
  Proposed fix: Replace “Streudiagramm von 241 Paaren aufeinanderfolgender Schwierigkeitsperioden” with “Streudiagramm für 241 Paare aufeinanderfolgender Abschnitte zwischen den Anpassungen der Mining-Schwierigkeit”.
- **F7** (major, segment 40): “Paare aufeinanderfolgender Schwierigkeitsperioden” leaves the unit of comparison unexplained in standalone alt text.  
  Proposed fix: Replace “Streudiagramm von 241 Paaren aufeinanderfolgender Schwierigkeitsperioden” with “Streudiagramm für 241 Paare aufeinanderfolgender Abschnitte zwischen den Anpassungen der Mining-Schwierigkeit”.
- **F8** (major, segment 52): “Das günstige Ende des Gebührenmarkts stieg” does not clearly say what rose. In a standalone title, readers should not have to infer that it was the fee rates.  
  Proposed fix: Bei Bitcoin stiegen die niedrigsten Gebührensätze am stärksten
- **F9** (major, segment 68): In “alle als einen einzigen zählten”, “einen einzigen” can refer to either a block or a miner. The second scenario assigns all unlabelled blocks to one miner; it does not count them as one block.  
  Proposed fix: Wir haben die Konzentration auf zwei Arten gemessen, weil manche Blöcke nicht angeben, welcher Pool sie gefunden hat: In der ersten Variante ordneten wir jeden Block ohne Pool-Kennzeichnung einem anderen Miner zu, in der zweiten alle diese Blöcke demselben Miner.
- **F10** (major, segment 71): “Punktdiagramm mit 95-%-Intervallen, als Anteil der üblichen Gebührenreaktion” does not clearly identify what is expressed as a share. “Untere und obere Grenze der Konzentration” can also make the plotted results sound like bounds on concentration itself.  
  Proposed fix: Bitcoin-Blockangebot und Gebührensätze: Das Punktdiagramm zeigt mit 95-%-Intervallen, um welchen Anteil sich die übliche Gebührenreaktion bei volleren Blöcken und bei zwei Varianten zur Messung der Mining-Pool-Konzentration änderte. Der Bereich von -25 % bis +25 % ist schattiert. Keines der Intervalle klärt die jeweilige Frage.
- **F11** (major, segment 74): “Untere Grenze” adds a claim that the low variant is a bound. The label identifies a measurement scenario, not a bound on true concentration.  
  Proposed fix: Mining-Pool-Konzentration (Variante mit niedrigerem Messwert)
- **F12** (major, segment 75): “Obere Grenze” adds a claim that the high variant is a bound. The label identifies a measurement scenario, not a bound on true concentration.  
  Proposed fix: Mining-Pool-Konzentration (Variante mit höherem Messwert)
- **F13** (major, segment 77): “Punktdiagramm mit 95-%-Intervallen, als Anteil der üblichen Gebührenreaktion” does not clearly identify what is expressed as a share. “Untere und obere Grenze der Konzentration” can also make the plotted results sound like bounds on concentration itself.  
  Proposed fix: Bitcoin-Blockangebot und Gebührensätze: Das Punktdiagramm zeigt mit 95-%-Intervallen, um welchen Anteil sich die übliche Gebührenreaktion bei volleren Blöcken und bei zwei Varianten zur Messung der Mining-Pool-Konzentration änderte. Der Bereich von -25 % bis +25 % ist schattiert. Keines der Intervalle klärt die jeweilige Frage.
- **F14** (major, segment 80): “Untere Grenze” adds a claim that the low variant is a bound. The label identifies a measurement scenario, not a bound on true concentration.  
  Proposed fix: Mining-Pool-Konzentration (Variante mit niedrigerem Messwert)
- **F15** (major, segment 81): “Obere Grenze” adds a claim that the high variant is a bound. The label identifies a measurement scenario, not a bound on true concentration.  
  Proposed fix: Mining-Pool-Konzentration (Variante mit höherem Messwert)
- **F16** (critical, segment 83): “Intervall für die obere Konzentrationsgrenze” and “Intervall für die untere Konzentrationsgrenze” make these sound like intervals for concentration. They are intervals for the change in the fee response estimated using each concentration measure.  
  Proposed fix: Bei der Konzentration verlangte unsere Regel, dass beide Messvarianten übereinstimmen: Das Intervall für die geschätzte Änderung der Gebührenreaktion liegt bei der Variante mit dem höheren Konzentrationswert vollständig rechts von null (eine schwächere Reaktion, das Gegenteil der Vorhersage bei Verknappung). Bei der Variante mit dem niedrigeren Konzentrationswert schließt das Intervall null ein, sodass auch diese Frage offen bleibt.
- **F17** (major, segment 108): “Einen engen Markt” can mean a thin or illiquid market in German. Here “tight market” refers to a market in which space was scarce.  
  Proposed fix: Das zeigt, wie knapp das Angebot in diesem einen Markt war, und ist keine Regel für andere Märkte.
- **F18** (critical, segment 134): “p10 − p90-Steigung” can be read as p10 minus the slope at p90. The reported number is the difference between two slopes.  
  Proposed fix: H1b: Steigung bei p10 minus Steigung bei p90: -4,10 (-5,11 bis -2,53): <b>gestützt</b>.
- **F19** (critical, segment 139): “Steigungsdifferenz nach relativem Füllgrad” makes the fullness measure sound relative. It is the estimated difference between the two slopes that is expressed relative to the magnitude of the median slope.  
  Proposed fix: Neu im Lauf waren die Bootstrap-Intervalle, die festgelegte Aufteilung nach Füllgrad, die Intervalle für die Steigungsdifferenz zwischen dem günstigen und dem teuren Marktsegment sowie für die Steigungsdifferenz zwischen Perioden mit höherem und niedrigerem Anteil voller Blöcke (als Anteil des Betrags der Median-Steigung) und die Sensitivitätsprüfungen.
- **F20** (major, segment 151): “Vollere Perioden” and “lockerere” do not clearly identify the two groups in this finding. The periods differ in the share of blocks that were full.  
  Proposed fix: Steigung für Perioden mit höherem Anteil voller Blöcke minus Steigung für Perioden mit niedrigerem Anteil voller Blöcke, als Anteil der Median-Steigung: -49 % (-144 % bis +14 %).

## Could not verify

- Segment 166: The English “both are opposite or no material interaction” does not unambiguously say whether a mixed pair—one result in the opposite direction and one with no material interaction—qualifies as “not supported”. The German explicitly allows that combination. The protocol itself was not supplied to verify the intended rule.

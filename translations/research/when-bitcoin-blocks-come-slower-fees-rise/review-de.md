# Translation review: /de/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `5686d97ea12068b7f9226525e85118f8ce41d64ba129c3f19660920723f29919`; 27068 tokens in, 7855 out; about $0.07.

## Verdict

Only after the fixes below. The German needs to distinguish fee rates from total fees in the model equation, state what the relative fullness interval measures, and clarify what the revision log records about changes to the conclusion.

## Findings

- **F1** (major, segment 2): In this standalone description, «bei langsameren Blöcken und … bei schnelleren» can be read as a difference in the speed of individual blocks. The English refers to how frequently blocks arrived.  
  Proposed fix: Von 2016 bis 2024 stiegen die Bitcoin-Gebührensätze, wenn Blöcke seltener eintrafen, und sanken, wenn sie häufiger eintrafen. Am stärksten änderten sie sich am günstigen Ende des Gebührenmarkts. Füllgrad und Pool-Konzentration: ungeklärt.
- **F2** (major, segment 100): «Der endgültige Test hat keines von beidem belegt» can point back to fullness and concentration themselves. What the test failed to establish was either of the tentative answers about them.  
  Proposed fix: Unsere frühe Exploration deutete auf Antworten zu den Fragen nach Füllgrad und Konzentration hin; der endgültige Test hat keine dieser beiden Antworten belegt.
- **F3** (major, segment 125): «Wie jeder Befund … wiederholt … wird» can mean that the finding itself is repeated or replicated. «Rerun» refers to running the analysis again.  
  Proposed fix: <b>Sehen Sie, wie die Forschung entsteht.</b> <a href="/methods/">Unsere Methoden: wie wir jeden Befund testen, die zugehörige Analyse erneut ausführen und den Befund prüfen.</a>
- **F4** (critical, segment 135): «Δlog Gebühr<sub>q</sub>» can denote a change in total fees. The dependent variable is the change in the log of the fee-rate measure defined immediately before the equation.  
  Proposed fix: Für aufeinanderfolgende Perioden: Δlog Gebührensatz<sub>q</sub> = a + b·Δlog(Blöcke/Tag) + c·(logarithmische BTC-Preisrendite) per OLS, 2016–2024 (241 Paare).
- **F5** (critical, segment 135): «H1b p10 − p90-Steigung» can be read as p10 minus the slope at p90. The estimate is the difference between two slopes.  
  Proposed fix: H1b Steigung bei p10 minus Steigung bei p90: -4,10 (-5,11 bis -2,53), <b>gestützt</b>.
- **F6** (critical, segment 140): «Steigungsdifferenz nach relativem Füllgrad (als Anteil der Median-Steigung)» makes fullness sound like the relative measure and leaves out the absolute value of the denominator. It is the slope difference between the fullness groups that is expressed relative to the absolute value of the median slope, as specified in segment 164.  
  Proposed fix: Neu bei diesem Lauf waren die Bootstrap-Intervalle, die festgelegte Aufteilung nach Füllgrad, die Intervalle für die Steigungsdifferenz zwischen günstigem und teurem Ende und für die Steigungsdifferenz zwischen den Füllgradgruppen als Anteil des Absolutbetrags der Median-Steigung sowie die Sensitivitätsprüfungen.
- **F7** (major, segment 145): The added gloss «nachträgliche Erhöhung der Gebühr bereits gesendeter Transaktionen» can be read as limiting fee-bumping to changes to the original transaction's own fee. The English does not restrict the untested alternative to a particular mechanism.  
  Proposed fix: Fee-Bumping und Paketauswahl
- **F8** (critical, segment 182): «Falsch gesetzte Tags» can mean tags placed or formatted incorrectly. The limitation is that a tag can identify the wrong pool.  
  Proposed fix: Keines der Szenarien berücksichtigt Tags, die einen falschen Pool angeben, oder Pools unter gemeinsamer Kontrolle.
- **F9** (major, segment 215): «Ob sie die Schlussfolgerung betrifft» can mean whether an edit concerns the conclusion. The revision log instead records whether the edit affects it.  
  Proposed fix: Jede Änderung an dieser Studie nach der Veröffentlichung, mit Begründung und der Angabe, ob sie sich auf die Schlussfolgerung auswirkt.
- **F10** (major, segment 220): «Betrifft die Schlussfolgerung?» asks whether the change concerns the conclusion, rather than whether it has an effect on it.  
  Proposed fix: Wirkt sich die Änderung auf die Schlussfolgerung aus?

## Could not verify

- Segment 167: The English summary does not unambiguously establish whether the overall label “not supported” applies when one concentration scenario is in the opposite direction and the other shows no material interaction. The German explicitly allows that combination; verifying it would require the full P020 decision rule.

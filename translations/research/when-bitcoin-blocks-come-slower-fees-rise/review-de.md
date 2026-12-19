# Translation review: /de/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `4d81ccc17b47fc0375501a0be28c6354007fd809564aa979b0f1c935f060f0e2`; 28089 tokens in, 5544 out; about $0.06.

## Verdict

Only after the fixes below. The German needs to distinguish the mechanism being tested from direct fee-setting by miners, clarify what the Füllgrad interval measures, and preserve the distinction between rerunning a test and replicating a finding.

## Findings

- **F1** (major, segment 95): “Miner oder Pools, die Platz zurückhalten, könnten ebenfalls die Gebühren erhöhen” can read as saying that miners or pools raise fees directly. The English describes higher fees as a possible consequence of withholding space.  
  Proposed fix: Auch das Zurückhalten von Blockplatz durch Miner oder Pools könnte die Gebühren in die Höhe treiben und zuerst die günstigsten Transaktionen treffen.
- **F2** (major, segment 96): “lieferte kein eindeutiges Ergebnis” replaces the protocol’s overall classification, “unresolved” (“ungeklärt” elsewhere), with a general statement about how clear the result was.  
  Proposed fix: Das Gesamtergebnis unseres Tests zur Konzentration blieb ungeklärt
- **F3** (major, segment 100): “keines von beidem belegt” can refer to Füllgrad and concentration themselves. The English says the final test did not establish either of the answers suggested by the early exploration.  
  Proposed fix: Unsere frühe Exploration deutete auf Antworten zum Füllgrad und zur Konzentration hin; der endgültige Test hat jedoch keine dieser Antworten belegt.
- **F4** (major, segment 125): “jeder Befund … wiederholt” makes the finding itself the thing that is repeated and can imply that it is replicated. The English refers to rerunning the test.  
  Proposed fix: <b>Sehen Sie, wie die Forschung entsteht.</b> <a href="/methods/">Unsere Methoden: wie jeder Befund getestet, der jeweilige Test erneut ausgeführt und der Befund überprüft wird.</a>
- **F5** (critical, segment 140): “Steigungsdifferenz nach relativem Füllgrad (als Anteil der Median-Steigung)” attaches “relative” to the grouping variable and describes the denominator as the signed median slope. H2 expresses the slope difference between the fullness groups relative to the absolute magnitude of the median slope, as specified in segment 164.  
  Proposed fix: Neu im Lauf waren die Bootstrap-Intervalle, die festgelegte Füllgrad-Aufteilung, die Intervalle für die Steigungsdifferenz zwischen dem günstigen und dem teuren Marktsegment und für die auf den Betrag der Median-Steigung bezogene Steigungsdifferenz zwischen den beiden Füllgradgruppen sowie die Sensitivitätsprüfungen.
- **F6** (major, segment 215): “ob sie die Schlussfolgerung betrifft” asks whether a revision concerns the conclusion. The English promises to disclose whether the revision affects it.  
  Proposed fix: Jede Änderung an dieser Studie nach der Veröffentlichung, mit Begründung und der Angabe, ob sie sich auf die Schlussfolgerung auswirkt.
- **F7** (major, segment 220): “Betrifft die Schlussfolgerung?” asks whether the revision concerns the conclusion, rather than whether it affects it.  
  Proposed fix: Wirkt sich die Änderung auf die Schlussfolgerung aus?

## Could not verify

- The actual scatterplot axes cannot be checked without the chart. The English in segment 38 labels the axes as changes; segment 44 labels them as levels, while segment 46 describes changes. The German follows the corresponding English in each segment.
- Without P020, it cannot be verified whether the rule in segment 167 allows one concentration scenario to have an opposite effect and the other to have no material interaction. The German explicitly allows that combination; the English wording leaves the scope of “both” ambiguous.

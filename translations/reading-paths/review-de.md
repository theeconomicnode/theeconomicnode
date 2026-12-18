# Translation review: /de/reading-paths/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6def0ce2bcb9546bbae0743b573d58c72290813b7b6e61c933f4790f2fafc3c0`; 8977 tokens in, 4483 out; about $0.03.

## Verdict

Only after the fixes below. The German blurs a spending-frequency finding, changes how the comparison of round amounts is defined, and leaves one of the mining study’s limitations incomplete.

## Findings

- **F1** (major, segment 2): “mit ihren Befunden und dem, was sie nicht zeigen” does not make clear that each study is presented with its own findings and limits. The second “sie” can also refer to the findings rather than the studies.  
  Proposed fix: Beginnen Sie mit einer Frage zu Bitcoin als Geld. Jeder Lesepfad enthält eine kurze Liste unserer Studien zu dieser Frage. Zu jeder Studie erfahren Sie, welche Befunde sie erbracht hat und was sie nicht zeigt.
- **F2** (major, segment 5): “die einschlägigen Studien zu erkunden, was sie gefunden haben und was sie nicht zeigen können” does not clearly connect the studies, their findings, and their limits: the clauses are tacked onto “die Studien zu erkunden” without a grammatical link.  
  Proposed fix: Wählen Sie unten eine Frage aus, um sich über die einschlägigen Studien, ihre Befunde und die Grenzen ihrer Aussagekraft zu informieren.
- **F3** (critical, segment 18): “in geringerem Umfang ausgegeben” reads as a decrease in the volume spent. The finding is about how often bitcoin is spent overall, as segment 19 makes clear.  
  Proposed fix: während Bitcoin insgesamt seltener ausgegeben wird
- **F4** (critical, segment 26): “entsprechen … den wichtigsten runden Betragsstufen in Bitcoin” reads as matching specific Bitcoin amount levels. The English compares whether amounts are round in dollars with whether they are round when expressed in Bitcoin’s main round units.  
  Proposed fix: Kleine Beträge, die im Bitcoin-Netzwerk erfasst werden, sind inzwischen häufiger in Dollar rund als in den wichtigsten runden Bitcoin-Einheiten. Das liegt vor allem daran, dass in Bitcoin runde Beträge viel seltener geworden sind.
- **F5** (major, segment 30): “ob und in welcher Währung die erfassten Beträge rund sind” narrows “how amounts are rounded” and can suggest that the blockchain identifies a particular currency for each amount. The English describes observable rounding patterns.  
  Proposed fix: Die Blockchain zeigt, welche Rundungsmuster die Beträge aufweisen.
- **F6** (critical, segment 32): “entsprechen … den wichtigsten runden Betragsstufen in Bitcoin” makes the Bitcoin side of the comparison sound like a match to specific amount levels, rather than a test of roundness in Bitcoin’s main round units.  
  Proposed fix: Kleine Beträge, die im Bitcoin-Netzwerk erfasst werden, sind inzwischen häufiger in Dollar rund als in den wichtigsten runden Bitcoin-Einheiten. Das liegt vor allem daran, dass in Bitcoin runde Beträge viel seltener geworden sind.
- **F7** (critical, segment 43): “in geringerem Umfang ausgegeben” reads as a decrease in the volume spent rather than in how often bitcoin is spent overall.  
  Proposed fix: während Bitcoin insgesamt seltener ausgegeben wird
- **F8** (major, segment 48): “ihren Spielraum auszunutzen” suggests using discretion the rules allow. “Bending them” asks whether miners bend the rules themselves.  
  Proposed fix: Wenn es sich nach diesen Regeln auszahlt, sie zurechtzubiegen, tun Miner das dann?
- **F9** (major, segment 49): “verlockt Miner zur Manipulation” explicitly names manipulation as the action in the translated title. The English title leaves the action implicit.  
  Proposed fix: [Die Anpassung der Mining-Schwierigkeit bei Bitcoin ist für Miner eine Versuchung. Es gibt keinen Hinweis darauf, dass sie ihr nachgeben]
- **F10** (critical, segment 52): “Ebenso wenig kann sie Effekte unterhalb der Schwellen, die wir vorab festgelegt haben” is missing “ausschließen,” leaving the second limitation incomplete. “Allein” also describes who acted without explicitly preserving the isolated nature of the manipulation.  
  Proposed fix: <b>Was sie nicht zeigt:</b> Sie kann weder vereinzelte Manipulationen durch einen einzelnen Miner oder Pool noch Effekte unterhalb der Schwellen ausschließen, die wir vorab festgelegt haben.

## Could not verify

Nothing listed.

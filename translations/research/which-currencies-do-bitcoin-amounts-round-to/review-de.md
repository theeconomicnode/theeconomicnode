# Translation review: /de/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9ad6e4e6ba8543f99bca374a550c6e43ee974982b0048c5a702e2bbb2c61f93b`; 21331 tokens in, 8786 out; about $0.13.

Segments reviewed this round: [2, 5, 6, 12, 15, 16, 53, 56, 61, 76, 79, 80, 97, 102, 106, 112, 118, 120, 127, 139, 145, 154, 155, 158, 211, 229, 265, 297, 299, 329, 366, 368, 370, 371, 373, 392, 419] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs corrections to a cited time period, several descriptions of the statistical method, and the wording of some qualifications before it is faithful enough to publish as a labelled translation.

## Findings

- **F1** (major, segment 2): The standalone description says „den Dollar“, omitting the English specification that it was the US dollar.  
  Proposed fix: Runde Beträge in rund einer Milliarde Bitcoin-Transaktionen (2020 bis 2026) deuten vor allem auf den US-Dollar hin; für Yen, Pfund und Yuan ließ sich kein Muster erkennen.
- **F2** (critical, segment 79): „innerhalb von 1 % von 100 $“ does not clearly express a band on either side of 100 $; it can be read as referring to 1 % of that amount rather than to the distance from it.  
  Proposed fix: Wir haben jeden Bitcoin-Betrag zum Schlusskurs des jeweiligen Tages in Dollar umgerechnet und gezählt, wie viele Beträge in einem Bereich von 1 % zu beiden Seiten von 100 $ lagen.
- **F3** (critical, segment 106): The German title gloss replaces the explicit period „2014–25“ with „Über den früheren Untersuchungszeitraum“, making the period vague and relative even though it is specified in the cited title.  
  Proposed fix: <span class="muted">Zusammen mit <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, doch zuletzt war der Unterschied kleiner].</span>
- **F4** (critical, segment 120): „1-zu-100-Entdeckungsstichprobe“ reads as a ratio without specifying that the sample contains one out of every 100 transactions.  
  Proposed fix: Daten: jede Transaktion von Block 610.000 bis 979.414 außerhalb unserer Explorationsstichprobe von 1 aus 100 Transaktionen
- **F5** (critical, segment 127): „dieses Ergebnis steht fest“ can be read as saying that the finding is settled. Here „that result is fixed“ means that the original result is not changed by the later rerun.  
  Proposed fix: <b>Aktualität:</b> Die Tests decken Daten bis zum 30. November 2026 ab; dieses Ergebnis bleibt unverändert.
- **F6** (critical, segment 139): In „wie viele Beträge dort allein durch Zufall zu erwarten wären“, „dort“ can point to the neighboring amounts used as a reference rather than to the area near the round number being estimated. „Ungenau“ can also suggest a loss of precision rather than a count that would be off.  
  Proposed fix: Das Verfahren nutzt die Beträge unmittelbar neben jeder runden Zahl, um zu schätzen, wie viele Beträge allein durch Zufall nahe an dieser runden Zahl liegen würden. Das setzt voraus, dass die Häufigkeitsverteilung der Beträge auf dieser Skala glatt verläuft. Andernfalls würde die von uns ermittelte Zahl der zusätzlichen runden Beträge nicht stimmen.
- **F7** (critical, segment 145): „die beiden sind also nah beieinander, aber nicht identisch“ most naturally refers to the numerator and denominator themselves. The English is comparing how amounts and outputs are assigned to size bins, not the numerical sizes of the numerator and denominator.  
  Proposed fix: <b>Größenklassen:</b> Für den Zähler wird jeder runde Betrag nach seinem Dollarwert einer Größenklasse zugeordnet, für den Nenner jeder Output nach seinem eigenen Dollarwert. Da ein Band über eine Klassengrenze hinweg reichen kann, sind die beiden Zuordnungen ähnlich, aber nicht identisch.
- **F8** (major, segment 145): „tragen aber keine Bedeutung runder Zahlen“ is an opaque calque in the definition of the comparison rates. The point is that round values on the artificial scales have no special meaning even though the rates track the actual currency.  
  Proposed fix: Sie folgen genau demselben Verlauf wie der tatsächliche Wechselkurs, aber runde Zahlen auf diesen künstlichen Skalen haben keine besondere Bedeutung.
- **F9** (critical, segment 155): „innerhalb von 1 % einer runden Zahl“ obscures what the 1 % measures, and „dorthin“ after the 3–5 % range can make that wider range sound like the target of the chance estimate. The wider range supplies the reference for estimating the count in the narrower range.  
  Proposed fix: Dann haben wir gezählt, wie viele Beträge in einem Bereich von 1 % zu beiden Seiten einer runden Zahl wie 20, 50, 100 oder 250 lagen. Die Zahl der Beträge, die 3 % bis 5 % von der runden Zahl entfernt lagen, zeigt, wie viele Beträge allein durch Zufall im engeren Bereich zu erwarten wären.
- **F10** (critical, segment 155): „So sollten Beträge nicht allein deshalb als rund … zählen“ recasts the exclusion as an aim about how individual amounts should be counted. The English says the exclusion prevents another currency from inheriting the dollar’s rounding pattern.  
  Proposed fix: Bei den anderen Währungen haben wir zuerst Beträge ausgeklammert, die in Dollar oder in Bitcoin rund sind. So kann sich das Muster runder Dollarbeträge nicht einfach auf die anderen Währungen übertragen.
- **F11** (critical, segment 299): „hielten wir es für möglich“ preserves the possibility that the rule would not hold, but drops the authors’ prior expectation that it might not hold. The English states both.  
  Proposed fix: Deshalb hatten wir damit gerechnet, dass das Euro-Muster die Signaturregel möglicherweise nicht erfüllen würde.
- **F12** (major, segment 370): „Solche Dienste haben wir nicht herausgetrennt“ can be read merely as saying that these services were not excluded. The limitation is that amounts from these services were not separated from the rest in the analysis.  
  Proposed fix: In der Auswertung haben wir die Beträge solcher Dienste nicht von den übrigen Beträgen getrennt.
- **F13** (critical, segment 373): „1-zu-100-Stichprobe“ gives an ambiguous ratio rather than saying one transaction out of every 100. „Euro-Muster“ also names a pattern where the English describes how large the euro result initially looked in exploration.  
  Proposed fix: Bei der Exploration anhand einer Stichprobe von 1 aus 100 Transaktionen erschien der Überschuss beim Euro zunächst groß.
- **F14** (major, segment 373): „An den 99 % der Daten … mit einer Regel, die vor dem Hinsehen feststand … nach der vor der Datensichtung festgelegten Regel“ states the timing twice in a construction that obscures which rule was applied to which data.  
  Proposed fix: Bei den 99 % der Daten außerhalb der Explorationsstichprobe wurde die Regel angewandt, die vor der Sichtung dieser Daten festgelegt worden war. Danach hob sich das Euro-Ergebnis für 2023 bis 2026 tatsächlich von den Ergebnissen für die künstlichen Vergleichskurse ab, allerdings nur geringfügig.

## Could not verify

- Whether „Methoden und vollständige Ergebnisse“ in segment 80 exactly matches the German heading at the linked anchor.
- Whether required first-use glosses occur at the first occurrence of each term in the complete page, since the intervening segments were not supplied for this follow-up.

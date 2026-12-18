# Translation review: /de/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `bef8f1bd489bf8afe6d52a92aa2fc092494c4664b7f2be1113f63b00a8a61935`; 8894 tokens in, 5976 out; about $0.04.

## Verdict

Only after the fixes below. The German needs to preserve the limits on what the blockchain can show and make clear that the fee finding compares different block arrival rates within the study period, rather than describing the entire period as slower.

## Findings

- **F1** (major, segment 8): “Was die Chain zeigt” uses unexplained English shorthand for the blockchain, which the German calls “Blockchain” elsewhere.  
  Proposed fix: Replace “Was die Chain zeigt” with “Was die Blockchain zeigt”.
- **F2** (critical, segment 16): “Wir sehen keine Menschen” says that no people were seen. “We can't see people” states a limit on what can be observed.  
  Proposed fix: Wir können nur die Coins beobachten, nicht die Menschen.
- **F3** (major, segment 25): “Preist jemand in Bitcoin?” does not idiomatically ask whether anyone sets prices in bitcoin; “preisen” normally means to praise.  
  Proposed fix: [Legt jemand Preise in Bitcoin fest?]
- **F4** (major, segment 26): “In den runden Haupteinheiten von Bitcoin” makes the comparison sound as though it concerns the units of measurement themselves, rather than the round bitcoin values against which the amounts are classified.  
  Proposed fix: Kleine Beträge, die im Bitcoin-Netzwerk erfasst werden, entsprechen inzwischen häufiger runden Dollarbeträgen als den wichtigsten runden Betragsstufen in Bitcoin. Das liegt vor allem daran, dass runde Bitcoin-Beträge deutlich seltener geworden sind.
- **F5** (major, segment 28): “Ausgepreist werden” does not clearly convey the limitation about the currency in which prices are set. The point is not whether prices are marked or displayed.  
  Proposed fix: <b>Was sie nicht zeigt:</b> Keines der Ergebnisse zeigt, dass die Preise für Waren oder Dienstleistungen in Dollar oder in Bitcoin festgelegt werden.
- **F6** (critical, segment 30): “Die Blockchain zeigt, wie Beträge gerundet werden” can be read as saying the blockchain reveals the rounding process. The study observes which recorded amounts are round, not how people arrived at them.  
  Proposed fix: Die Blockchain zeigt, ob und in welcher Währung die erfassten Beträge rund sind.
- **F7** (major, segment 31): “Preist jemand in Bitcoin?” does not idiomatically ask whether anyone sets prices in bitcoin; “preisen” normally means to praise.  
  Proposed fix: [Legt jemand Preise in Bitcoin fest?]
- **F8** (major, segment 32): “In den runden Haupteinheiten von Bitcoin” makes the comparison sound as though it concerns the units of measurement themselves, rather than the round bitcoin values against which the amounts are classified.  
  Proposed fix: Kleine Beträge, die im Bitcoin-Netzwerk erfasst werden, entsprechen inzwischen häufiger runden Dollarbeträgen als den wichtigsten runden Betragsstufen in Bitcoin. Das liegt vor allem daran, dass runde Bitcoin-Beträge deutlich seltener geworden sind.
- **F9** (major, segment 34): “Ausgepreist werden” does not clearly convey the limitation about the currency in which prices are set. The point is not whether prices are marked or displayed.  
  Proposed fix: <b>Was sie nicht zeigt:</b> Keines der Ergebnisse zeigt, dass die Preise für Waren oder Dienstleistungen in Dollar oder in Bitcoin festgelegt werden.
- **F10** (critical, segment 39): “Von 2016 bis 2024, als Blöcke 10 % langsamer kamen” reads as though blocks came 10 % slower throughout the period, rather than stating a condition for the comparison within it. “Die günstigsten Transaktionen veränderten sich” also assigns the change to the transactions instead of their fee rates.  
  Proposed fix: Im Zeitraum von 2016 bis 2024 lag der typische Gebührensatz etwa 36 % höher, wenn die Blöcke 10 % langsamer eintrafen. Bei den günstigsten Transaktionen änderten sich die Gebührensätze am stärksten.
- **F11** (major, segment 49): “Mining-Neuanpassung” leaves unclear what is adjusted, and “darauf eingehen” does not clearly mean acting on the incentive. Segment 51 identifies the reset as the difficulty adjustment.  
  Proposed fix: [Die Anpassung der Mining-Schwierigkeit bei Bitcoin bietet Minern einen Anreiz zur Manipulation. Es gibt keinen Hinweis darauf, dass sie diesem Anreiz folgen]
- **F12** (major, segment 50): “Blöcke wurden vor den Neuanpassungen nicht nennenswert langsamer” makes the slowdown sound like a property of the blocks themselves. The finding concerns the time between blocks.  
  Proposed fix: In 235 Zweiwochenzeiträumen seit 2009 fanden wir keinen Hinweis darauf, dass Miner dies gemeinsam taten: Vor den Anpassungen verlängerten sich die Abstände zwischen den Blöcken nicht nennenswert, und die aufgezeichneten Zeitangaben wurden kaum verschoben.
- **F13** (major, segment 51): “Die zweiwöchentliche Neuanpassung der Schwierigkeit zu beugen” is a literal calque that obscures what the study tests: whether miners acted together to manipulate the difficulty adjustment.  
  Proposed fix: <b>Warum sie in diesem Pfad steht:</b> Sie prüft, ob Miner zusammenarbeiteten, um die alle zwei Wochen erfolgende Anpassung der Mining-Schwierigkeit zu manipulieren.
- **F14** (critical, segment 54): “Von 2016 bis 2024, als Blöcke 10 % langsamer kamen” reads as though blocks came 10 % slower throughout the period, rather than stating a condition for the comparison within it. “Die günstigsten Transaktionen veränderten sich” also assigns the change to the transactions instead of their fee rates.  
  Proposed fix: Im Zeitraum von 2016 bis 2024 lag der typische Gebührensatz etwa 36 % höher, wenn die Blöcke 10 % langsamer eintrafen. Bei den günstigsten Transaktionen änderten sich die Gebührensätze am stärksten.
- **F15** (major, segment 59): “Statt eine Studie passend zu machen” suggests changing the study itself. The English means not stretching what a study can support to make it answer a question.  
  Proposed fix: Wenn für die Beantwortung einer Frage weitere Belege nötig sind, sagen wir das, statt aus einer Studie mehr abzuleiten, als sie hergibt.

## Could not verify

- Segments 26 and 32 do not identify the specific values included in “bitcoin’s main round units.” The proposed wording preserves the comparison without specifying those values.

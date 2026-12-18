# Translation review: /de/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c5b00e3a61e9e271156ada11c6443bb361e609dc581fbfa97767d7fd7aa509fb`; 8096 tokens in, 5960 out; about $0.04.

## Verdict

Only after the fixes below. The translation obscures what the reported ratios compare, changes the meaning of the reporting label for an underpowered test, and omits the requirement to set both quantities before seeing the data.

## Findings

- **F1** (critical, segment 2): „Vorab“ does not say what the decisions precede. The English explicitly says both quantities are fixed before the data are seen.  
  Proposed fix: Warum ein statistisch reales Ergebnis nicht genügt: Wie wir in unseren Studien festlegen, wie groß ein Effekt mindestens sein muss, um bedeutsam zu sein, und was der Test nachweisen kann – bevor wir die Daten einsehen.
- **F2** (critical, segment 5): „Kaum … vereinbaren“ makes the data sound nearly impossible to reconcile with no difference. The English says they are hard to reconcile.  
  Proposed fix: Das besagt, dass sich die Daten nur schwer mit der Annahme vereinbaren lassen, es gebe gar keinen Unterschied.
- **F3** (critical, segment 9): In „aus der sie gezogen wurde“, the singular „sie“ points to the study or the coin, not the data. The point is that the data were not drawn from a wider population.  
  Proposed fix: Wenn eine Studie jeden Coin auf der Blockchain zählt, gibt es keine größere Grundgesamtheit, aus der die Daten gezogen wurden: Der Unterschied zwischen 2015 und 2025 ist schlicht der Unterschied.
- **F4** (major, segment 10): „Wesentlich feststellen, was wir nicht wissen“ is unclear and loses the contrast between improving understanding and establishing where that understanding stops.  
  Proposed fix: Es muss unser Verständnis wesentlich verbessern oder in wesentlicher Hinsicht klären, wo die Grenzen unseres Verständnisses liegen (<a href="/methods/">wie unsere Methoden funktionieren</a>).
- **F5** (critical, segment 14): „Für jedes getestete Ergebnis“ and „hängt … vom Ergebnis ab“ make detection capability sound dependent on the result obtained. It depends on the outcome measure being tested.  
  Proposed fix: <b>Die Nachweisfähigkeit des Tests.</b> Was sich mit diesem Untersuchungsdesign für jede untersuchte Zielgröße nachweisen lässt. Die Nachweisfähigkeit hängt vom Untersuchungsdesign und von der Zielgröße ab; sie wird deshalb für jeden Test einzeln in der jeweils passenden Form angegeben (als Intervall, als Schranke oder anhand der Größe bereits beobachteter Effekte), nicht als eine einzige, studienübergreifend vergleichbare Schwelle.
- **F6** (major, segment 15): The citation gives only „Does anyone price in bitcoin?“, omitting the required bracketed German title for a cited Economic Node page.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Legt jemand Preise in Bitcoin fest?]
- **F7** (major, segment 17): The citation gives only „Big bitcoin coins move faster, but the gap has narrowed“, omitting the required bracketed German title.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [Große Bitcoin-Coins bewegen sich schneller, doch der Abstand hat sich verringert]
- **F8** (critical, segment 17): „Für den Größenabstand“ makes the factor of 2 sound like a threshold for the difference in coin sizes themselves, rather than for the difference in turnover between size classes.  
  Proposed fix: Der Test zum Vergleich der Zeiträume setzte die Schwelle für einen ökonomisch bedeutsamen Effekt auf <b>den Faktor 2</b> fest, sowohl für den Unterschied im Umschlag zwischen den Coin-Größenklassen als auch für dessen Veränderung zwischen den Zeiträumen.
- **F9** (critical, segment 19): „Das angepasste Verhältnis zwischen der größten und der kleinsten Coin-Größe“ reads as an adjusted ratio of coin sizes. The reported values are fitted ratios comparing turnover across the two size classes.  
  Proposed fix: Das mit dem Modell geschätzte Verhältnis des Umschlags in der größten zur kleinsten Coin-Größenklasse lag bei etwa 54 für 2014–19, 38 für 2020–22 und 6,5 für 2023–25.
- **F10** (critical, segment 19): „Der höchste und der niedrigste Zeitraum“ does not identify what ranks the periods, and „der Unterschied betrug 8,3“ can be read as an additive difference. The comparison is between the periods with the highest and lowest fitted ratios, and 8,3 is a factor.  
  Proposed fix: Der Test prüfte anhand der Untergrenze des Intervalls, ob sich die Zeiträume mit dem höchsten und dem niedrigsten Verhältnis um mindestens den Faktor 2 unterscheiden. Der Faktor betrug 8,3, bei einem Intervall von 5,9 bis 11,3.
- **F11** (critical, segment 20): „Der Test wird daher als nicht gestützt gemeldet“ makes the lack of support sound like a judgment about the test itself rather than the result for the claim it tested.  
  Proposed fix: Das ist ein großer Effekt und liegt nahe an der Schwelle, aber die Schwelle lag bei 50 %. Daher wird für diesen Test berichtet, dass das Ergebnis die geprüfte Annahme nicht stützt.
- **F12** (critical, segment 21): „Nicht erkennbar“ means not detectable. „Could not tell“ means the test did not allow a conclusion about whether the effect was present.  
  Proposed fix: Nachweisfähigkeit: Wenn „nichts gefunden“ heißt: „Keine Aussage möglich“
- **F13** (critical, segment 22): „Als ‚nicht erkennbar‘ gemeldet“ changes the reporting label from an inconclusive assessment to a statement about detectability. The English distinguishes the test's inability to detect a meaningful effect from the conclusion that can be drawn from the null result.  
  Proposed fix: Unsere Regel lautet: Kann der Test einen ökonomisch bedeutsamen Effekt nicht nachweisen, wird ein Nullergebnis als „keine Aussage möglich“ ausgewiesen, niemals als „kein Effekt“.
- **F14** (major, segment 24): „Neuziehen von Monaten“ can be read as selecting new months rather than resampling the months already observed. That distinction matters to what the intervals represent.  
  Proposed fix: Die Intervalle entstehen durch wiederholtes Ziehen aus den bereits beobachteten Monaten (Resampling). Sie zeigen, wie stark eine Kennzahl von bestimmten Monaten abhängt, und geben keine Unsicherheit aus der Stichprobenziehung an.
- **F15** (critical, segment 24): „Größenverhältnisse“ makes the range from about 8 to over 100 sound like ratios of coin sizes rather than ratios of turnover across size classes. „Ein Misserfolg“ can also suggest that the test malfunctioned rather than that it failed to find the expected effect.  
  Proposed fix: Das Protokoll hält fest, dass die bei der explorativen Auswertung beobachteten Effekte (Verhältnisse des Umschlags zwischen den Coin-Größenklassen von etwa 8 bis über 100) den Faktor 2 weit übersteigen. Deshalb wäre auch ein Ausbleiben des erwarteten Effekts aussagekräftig gewesen.
- **F16** (critical, segment 25): „Unentschieden“ can suggest a tie. The protocol's outcome is that the available bounds do not permit a decision.  
  Proposed fix: Die Entscheidung im Test richtete sich daher nach diesen Schranken. Das Protokoll sah „anhand der Schranken nicht entscheidbar“ ausdrücklich als mögliches Ergebnis vor. Liegt ein Ergebnis zwischen den Schranken, wird es als nicht entscheidbar ausgewiesen, statt eine Entscheidung zu erzwingen.
- **F17** (major, segment 27): „Das Bestehen einer Prüfung“ introduces the idea of passing formal tests. The English refers to meeting one of three criteria that the human editor judges separately.  
  Proposed fix: Dass eines der Kriterien erfüllt ist, bedeutet nicht, dass auch die anderen erfüllt sind.
- **F18** (major, segment 29): „Sie lässt sich … nachlesen“ points to „Begründung“. The English refers to reading the protocol alongside the study materials.  
  Proposed fix: Sie erklärt nicht, wie die einzelnen Studien ihre jeweilige Schwelle wählen. Jedes Protokoll begründet die Wahl in den dafür passenden Begriffen und kann zusammen mit den Materialien der Studie gelesen werden.
- **F19** (major, segment 40): „Mit jeder Veröffentlichung … aufgeführt“ can mean that the note is listed again whenever something is published. The English says it is listed alongside all the other publications.  
  Proposed fix: Zusammen mit allen anderen Veröffentlichungen im <a href="/research/#methods-notes">Forschungsregister</a> aufgeführt

## Could not verify

- The supplied English identifies turnover as the subject of the coin-size comparisons but does not specify the exact modeled turnover measure behind the ratios in segments 19 and 24.

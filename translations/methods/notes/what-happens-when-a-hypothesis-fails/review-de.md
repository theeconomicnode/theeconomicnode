# Translation review: /de/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `da34a521eecb5d268a20d67d758d6cf1ed13cde2192332a34c3459d46733e28b`; 7823 tokens in, 5139 out; about $0.03.

## Verdict

Only after the fixes below. The description omits part of the page’s scope, and several passages blur distinctions between a prediction and its observed outcome, between comparisons across size classes and within them, or between a finding and the test that produced it. Citations to the project’s own pages also need the glossary-required German titles in brackets.

## Findings

- **F1** (major, segment 1): „wenn eine Vorhersage falsch war“ describes a prediction that was wrong, rather than the point at which it turns out to be wrong. That discovery is what triggers the procedure described on the page.  
  Proposed fix: Was wir tun, wenn sich eine Vorhersage als falsch erweist
- **F2** (major, segment 2): „Wie unsere Studien … veröffentlichte Nullergebnisse, engere Aussagen“ omits both that the studies are about Bitcoin and that the note explains why the listed practices matter.  
  Proposed fix: Wie unsere Bitcoin-Studien mit Vorhersagen umgehen, die sich nicht oder nur in engerer Form bestätigen: feste Entscheidungsregeln, veröffentlichte Nullergebnisse und engere Aussagen – und warum sie wichtig sind.
- **F3** (major, segment 4): As in segment 1, „wenn eine Vorhersage falsch war“ loses the distinction between a prediction being wrong and the test revealing that it was wrong.  
  Proposed fix: Was wir tun, wenn sich eine Vorhersage als falsch erweist
- **F4** (major, segment 11): „als die Frage es verlangte“ makes the question sound as if it imposed a requirement the result did not meet. The English contrasts the narrower form that held with the broader scope of the question.  
  Proposed fix: <b>Bestätigt, enger:</b> Die Vorhersage hat sich bestätigt, allerdings nur in einer engeren Form, als es dem Umfang der ursprünglichen Fragestellung entsprach.
- **F5** (major, segment 15): „die sich ins Gegenteil verkehrte“ says that the prediction itself reversed. The observed result, not the prediction, went in the opposite direction.  
  Proposed fix: Eine Vorhersage, bei der der Test das Gegenteil ergab
- **F6** (major, segment 16): The citation „Big bitcoin coins move faster, but the gap has narrowed“ lacks the bracketed German title required for citations to the project’s own pages.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [Große Bitcoin-Coins zirkulieren schneller, aber der Abstand ist kleiner geworden]
- **F7** (critical, segment 17): „Der Umschlag stieg in allen acht Größenklassen mit der Coin-Größe“ can be read as a separate increase within each class. The comparison runs across the eight classes, from the smallest to the largest.  
  Proposed fix: Der Umschlag stieg von einer Größenklasse zur nächsten: von etwa 1,1-mal pro Jahr in der kleinsten der acht Klassen bis zu etwa 45-mal pro Jahr in der größten.
- **F8** (major, segment 17): In „als nicht gestützt berichtet, in die entgegengesetzte Richtung“, the final phrase has no clear grammatical referent. It is the results for both hypotheses that went in the direction opposite to what was predicted.  
  Proposed fix: Beide Hypothesen wurden als „nicht gestützt“ ausgewiesen: Die Ergebnisse gingen jeweils in die entgegengesetzte Richtung.
- **F9** (critical, segment 18): „Bleibt der Größenunterschied bestehen“ asks whether the coins still differ in size. The follow-up tests whether the observed difference between size classes persists after holding the mix of transaction types constant.  
  Proposed fix: Bleibt der beobachtete Unterschied zwischen den Coin-Größenklassen bestehen, wenn die Zusammensetzung nach Transaktionsarten konstant gehalten wird (ja, der Unterschied fällt dann aber geringer aus)
- **F10** (major, segment 19): „die sich bestätigte, aber enger“ leaves „enger“ unattached. The heading needs to say that the prediction held only in a narrower form, not that it was confirmed with less certainty.  
  Proposed fix: Eine Vorhersage, die sich nur in engerer Form bestätigt hat
- **F11** (major, segment 20): The citation „Does anyone price in bitcoin?“ lacks the bracketed German title required for citations to the project’s own pages.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Legt jemand Preise in Bitcoin fest?]
- **F12** (major, segment 23): In „Der Test wird als nicht gestützt berichtet, nicht aufgerundet“, „nicht aufgerundet“ grammatically attaches to the test. It is the measured decrease that is not rounded up to meet the threshold.  
  Proposed fix: Für den Test wird das Urteil „nicht gestützt“ ausgewiesen; der gemessene Rückgang wird nicht aufgerundet.
- **F13** (major, segment 25): „bis einer besteht“ has no clear antecedent. The prohibited practice is searching across data selections until the test passes in one of them.  
  Proposed fix: Nach einem gescheiterten Test suchen wir nicht in anderen Jahren, Größen oder Teilmengen weiter, bis das Ergebnis in einer dieser Varianten die Entscheidungsregel erfüllt.
- **F14** (major, segment 28): „ein[en Befund] … der der einzige gezeigte Versuch war“ makes the finding itself a test attempt. The contrast is with a finding for which only one attempt was shown, not necessarily only one attempt made.  
  Proposed fix: Leser können einen Befund, der sich in vielen Versuchen behauptet hat, nicht von einem Befund unterscheiden, zu dem nur ein einziger Versuch gezeigt wurde.
- **F15** (major, segment 28): In „die Vorhersagen, die sie geprüft haben“, „sie“ can refer to the readers or to the results. The predictions were tested by the underlying tests, not by readers or results.  
  Proposed fix: Wer gescheiterte und engere Ergebnisse zusammen mit den Vorhersagen veröffentlicht, die in den jeweiligen Tests geprüft wurden, lässt Leser sehen, wie belastbar jeder Befund wirklich ist
- **F16** (major, segment 42): „Mit jeder Publikation … aufgeführt“ can mean that the note is listed separately with each publication. The English says that this note is listed in the same register as all the other publications.  
  Proposed fix: Zusammen mit allen anderen Publikationen im <a href="/research/#methods-notes">Forschungsregister</a> aufgeführt
- **F17** (major, segment 44): The self-citation omits the required bracketed German title after „What we do when a prediction turns out wrong“. The publication-type label „Methods note“ also remains in English rather than using the fixed term „Methodennotiz“.  
  Proposed fix: The Economic Node (2026). What we do when a prediction turns out wrong [Was wir tun, wenn sich eine Vorhersage als falsch erweist]. Methodennotiz. https://theeconomicnode.com/methods/notes/what-happens-when-a-hypothesis-fails/

## Could not verify

Nothing listed.

# Translation review: /de/questions/amounts-round-currency/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a39c29111a6e3e78464bacc249e687847ec03818770adc7ccea84ea864b23b72`; 11812 tokens in, 3373 out; about $0.03.

## Verdict

Only after the fixes below and verification of the truncated English description. The German needs to make clear that 2.7 per 100 is the excess over the comparison, and the standalone description must identify Bitcoin and retain the currency comparison.

## Findings

- **F1** (critical, segment 2): In „etwa 2,7 von je 100 mehr runde Dollarbeträge“, it is unclear that 2.7 per 100 is the excess over the comparison, not the total count. „Nahe gelegene Beträge“ also sounds like physical proximity rather than nearby numerical values.  
  Proposed fix: Von 2020 bis November 2026 kamen auf je 100 Bitcoin-Beträge unter 10.000 $ etwa 2,7 runde Dollarbeträge mehr, als anhand der Beträge knapp über und unter den runden Dollarwerten zu erwarten gewesen wäre.
- **F2** (critical, segment 2): The translation omits the currency comparison that begins „Far less for eu“. Segment 8 supports the comparison with the euro, but the rest of the English description is cut off.  
  Proposed fix: Beim Euro war der Unterschied viel geringer.
- **F3** (major, segment 2): The standalone description says only „Beträge unter 10.000 $“, so a reader who sees it without the title cannot tell that the study measured Bitcoin amounts.  
  Proposed fix: Bitcoin-Beträge unter 10.000 $
- **F4** (major, segment 6): The first use of „ausgegeben“ lacks the required explanation that it means moved, not necessarily paid to someone. Without that gloss, a reader could take the definition to refer to purchases.  
  Proposed fix: Ein Coin ist ein einzelnes Stück Bitcoin, das noch nicht ausgegeben wurde (hier bedeutet „ausgegeben“: weiterbewegt, nicht unbedingt als Zahlung).
- **F5** (critical, segment 8): „Etwa 2,7 von je 100 mehr runde Dollarbeträge“ does not clearly attach „je 100“ to the excess. The finding is about 2.7 additional round amounts per 100 Bitcoin amounts relative to the benchmark, not 2.7 round amounts in total.  
  Proposed fix: Von 2020 bis November 2026 kamen auf je 100 Bitcoin-Beträge unter 10.000 $ etwa 2,7 runde Dollarbeträge (zum Beispiel 50 $) mehr, als anhand der Beträge knapp über und unter diesen runden Werten zu erwarten gewesen wäre. Bei Euro, Yen, Pfund und Yuan war der Unterschied viel geringer.
- **F6** (major, segment 10): „Eine App kann den Dollar gewählt haben statt eines Menschen“ can be read as saying that the app chose the dollar instead of choosing a person. The English contrasts the possible decision-makers: an app or a person.  
  Proposed fix: Wir können nicht sagen, wer die Beträge gewählt hat. Es könnte sein, dass eine App und nicht ein Mensch den Dollar gewählt hat.
- **F7** (major, segment 13): The bracketed German study title omits the example „like $50?“, leaving German readers with an incomplete rendering of the cited title.  
  Proposed fix: [Stimmen Bitcoin-Beträge mit runden Dollarbeträgen überein, etwa mit 50 $?]

## Could not verify

- The exact ending of the English description in segment 2 after „Far less for eu“. Segment 8 supports the euro comparison but does not establish whether the description names any other currencies.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description needs to make clear that 2.7 per 100 is the excess over the expected count, not the total frequency. The body text and the offer also need corrections to avoid misleading readers.

- **F8** (critical, segment 2): “etwa 2,7 von je 100 mehr runde Dollarbeträge” can read as a total of 2.7 round dollar amounts per 100 rather than an excess of 2.7 per 100. “Nahe gelegene Beträge” suggests physical proximity instead of amounts close in value.  
  Proposed fix: Von 2020 bis November 2026 lag bei Beträgen unter 10.000 $ die Zahl der runden Dollarbeträge um etwa 2,7 je 100 Beträge höher, als nach der Häufigkeit von Beträgen mit fast demselben Wert zu erwarten gewesen wäre.
- **F9** (major, segment 8): In “etwa 2,7 runde Dollarbeträge, wie 50 $, mehr,” the example separates the count from “mehr.” A reader can take 2.7 per 100 as the observed frequency rather than the excess over what the amounts just above and below the round figures would give.  
  Proposed fix: Von 2020 bis November 2026 lag bei Bitcoin-Beträgen unter 10.000 $ die Zahl der runden Dollarbeträge (zum Beispiel 50 $) um etwa 2,7 je 100 Beträge höher, als nach der Häufigkeit der Beträge knapp über und unter den runden Werten zu erwarten gewesen wäre.
- **F10** (major, segment 13): “Mit einem anderen Datenschnitt” can mean using a different data cutoff. The English offers to test a different slice of the data as an alternative to changing the period.  
  Proposed fix: Möchten Sie das für einen anderen Zeitraum oder anhand eines anderen Ausschnitts der Daten prüfen lassen?
- **F11** (major, segment 14): “Auf der öffentlichen Bitcoin-Blockchain durchführen” suggests that the analyses are executed on the blockchain, rather than that they use data from it.  
  Proposed fix: Wir führen anhand von Daten aus der öffentlichen Bitcoin-Blockchain Analysen zu jeweils einer Frage durch.
- **F12** (critical, segment 15): “2 bis 3 Werktage” can count Saturdays in German, changing the unit of the quoted turnaround from business days.  
  Proposed fix: Eine fokussierte Analyse kostet ab 1.000 US-Dollar und dauert in der Regel 2 bis 3 Geschäftstage.
- **F13** (major, segment 15): In “Umfang und endgültige Gebühr,” only the fee is explicitly final. The English says that the written agreement covers both the final scope and the final fee.  
  Proposed fix: Der endgültige Umfang und die endgültige Gebühr werden schriftlich vereinbart.
- **F14** (major, segment 15): “Größen” does not tell readers that the link shows the available sizes of commissioned analyses.  
  Proposed fix: <a href="/work-with-us/">Auftragsgrößen und Beispielfragen ansehen</a>

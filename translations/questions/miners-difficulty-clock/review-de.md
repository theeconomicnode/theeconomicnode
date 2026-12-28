# Translation review: /de/questions/miners-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `436ae3d00b5b39fb34ecda7ede32445cd96139cf627c705f4c5b4b97b6b3ce26`; 11825 tokens in, 4119 out; about $0.03.

## Verdict

Only after the fixes below. The description drops an explicit limitation whose full wording must be recovered from the English source. The German also needs to distinguish an on-chain transfer from a payment and clarify who and what the study’s conclusions cover.

## Findings

- **F1** (major, segment 1): The standalone title leaves “Miner” unexplained. In German it can also refer to mining hardware, whereas the question is about the actors who produce Bitcoin blocks.  
  Proposed fix: Nutzen die Erzeuger von Bitcoin-Blöcken die Anpassung der Schwierigkeit beim Finden neuer Blöcke aus?
- **F2** (critical, segment 2): The description ends at “die ins Gewicht fiele” and omits the qualification beginning “This cannot rule out is”. The supplied English cuts off before the qualification can be recovered.  
  Proposed fix: Obtain the complete English sentence and add its qualification after the finding: „Das schließt … nicht aus.“ Replace the ellipsis with exactly what the restored source says cannot be ruled out.
- **F3** (major, segment 5): The heading repeats the unexplained “Miner”, which can denote hardware rather than the actors the study asks about.  
  Proposed fix: Nutzen die Erzeuger von Bitcoin-Blöcken die Anpassung der Schwierigkeit beim Finden neuer Blöcke aus?
- **F4** (major, segment 6): “Ausgegeben zu werden” lacks the required first-use gloss. A reader could take it to mean that the coin is used to pay for something, rather than transferred on the blockchain.  
  Proposed fix: Ein Coin ist ein einzelnes Stück Bitcoin, das noch nicht ausgegeben wurde. „Ausgegeben“ bedeutet hier: auf der Blockchain, dem öffentlichen Transaktionsregister von Bitcoin, weiterübertragen, nicht unbedingt als Zahlung.
- **F5** (major, segment 10): In “dass ein einzelner Miner oder eine Gruppe allein handelte, oder Effekte”, the switch from a subordinate clause to a noun phrase obscures that smaller effects are a second possibility the study cannot rule out.  
  Proposed fix: Die Studie kann weder ausschließen, dass ein einzelner Miner oder eine einzelne Gruppe allein handelte, noch dass es Effekte unterhalb der vorab festgelegten Schwelle gab.
- **F6** (major, segment 12): After introducing “eine Gruppe”, the wording “was eine Gruppe getan hat” can be read as referring only to that hypothetical group. “What any group did” applies to groups individually, in contrast to the analysis of all miners together.  
  Proposed fix: Die Studie betrachtet alle Miner zusammen. Ein einzelner Miner oder eine einzelne Gruppe könnte dennoch etwas verändert haben. Was einzelne Gruppen getan haben, lässt sich aus diesen Daten nicht ablesen.

## Could not verify

- The exact scope and wording of the omitted limitation in segment 2, because the English ends at “This cannot rule out is”.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description must unambiguously identify the 235 periods studied, and the service copy must preserve what is analyzed, how turnaround is counted, and what is agreed in writing.

- **F7** (critical, segment 2): “Über 235 Perioden” can be read as “more than 235 periods.” The English reports an average across exactly 235 two-week periods.  
  Proposed fix: Bitcoin passt alle zwei Wochen an, wie schwer es ist, Blöcke zu finden. Im Durchschnitt über die 235 untersuchten Zweiwochenzeiträume fanden wir keine Verlangsamung, die ins Gewicht fiele.
- **F8** (major, segment 13): “Mit einem anderen Datenschnitt” can suggest a snapshot taken at a different cutoff date rather than a different selection from the data.  
  Proposed fix: Möchten Sie das für einen anderen Zeitraum oder anhand einer anderen Auswahl aus den Daten prüfen lassen?
- **F9** (major, segment 14): “Auf der öffentlichen Bitcoin-Blockchain durchführen” makes the blockchain sound like where the analyses run, rather than where the data come from.  
  Proposed fix: Wir führen anhand von Daten aus der öffentlichen Bitcoin-Blockchain Analysen zu jeweils einer Frage durch.
- **F10** (critical, segment 15): “2 bis 3 Werktage” can count Saturdays in German, whereas “2 to 3 business days” gives the turnaround in business days.  
  Proposed fix: Eine fokussierte Analyse beginnt bei 1.000 US-Dollar und dauert in der Regel 2 bis 3 Arbeitstage.
- **F11** (major, segment 15): In “Umfang und endgültige Gebühr,” only the fee is explicitly final. The English says the scope agreed in writing is final too.  
  Proposed fix: Der endgültige Leistungsumfang und die endgültige Gebühr werden schriftlich vereinbart.
- **F12** (major, segment 15): “Größen” does not tell readers that the link shows the available scopes of commissioned analyses.  
  Proposed fix: <a href="/work-with-us/">Angebotene Leistungsumfänge und Beispielfragen ansehen</a>

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The German leaves the period count and the clock-error limitation open to misreading, narrows the kind of data selection offered, and changes details of the turnaround and written agreement.

- **F13** (critical, segment 8): “Über 235 Perioden” can be read as “more than 235 periods.” The English says the network-wide average covered exactly 235 periods.  
  Proposed fix: Im netzweiten Durchschnitt der 235 Perioden zeigte sich keine Verlangsamung, die ins Gewicht fiele.
- **F14** (major, segment 8): “Das misst keinen Uhrenfehler” can sound like a statement that no clock malfunction was detected. The English states a limitation: the analysis does not measure how accurate the clocks were.  
  Proposed fix: Damit wird nicht gemessen, wie genau die Uhren gingen.
- **F15** (major, segment 13): “mit einer anderen Aufteilung der Daten” suggests dividing the data into groups differently. “A different cut of the data” also allows testing a different selection without repartitioning the data.  
  Proposed fix: Möchten Sie das für einen anderen Zeitraum oder anhand eines anderen Datenausschnitts prüfen lassen?
- **F16** (critical, segment 15): “2 bis 3 Werktage” can count Saturdays in German, changing the unit of the quoted turnaround from business days.  
  Proposed fix: 2 bis 3 Geschäftstage
- **F17** (major, segment 15): “Umfang und endgültige Gebühr” applies “endgültige” only to the fee and loses the explicit qualification that the scope agreed in writing is final.  
  Proposed fix: Der endgültige Umfang und die Gebühr werden schriftlich vereinbart.
- **F18** (major, segment 15): “Umfang der Angebote” refers generally to what the offers cover. “See the sizes” directs readers to the different sizes of commissioned analysis they can choose from.  
  Proposed fix: <a href="/work-with-us/">Angebotsstufen und Beispielfragen ansehen</a>

# Translation review: /de/questions/six-confirmations/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `586d376b9165c70c09dad1dab24ad0001ddafdd30e8f7ca957787c44eb1f9098`; 11800 tokens in, 2672 out; about $0.03.

## Verdict

Only after the fixes below. The German description weakens a limitation of the blockchain data and omits what the one-hour interval was measured from. Its final comparison should also be checked against the complete English description before publication.

## Findings

- **F1** (critical, segment 2): „Die Blockchain zeigt nicht“ says that the blockchain does not show whether anyone waited. The English says it cannot show this: it is a limitation of the data.  
  Proposed fix: Aus der Blockchain lässt sich nicht ablesen, ob jemand gewartet hat.
- **F2** (critical, segment 2): „nach etwa einer Stunde“ omits „after arriving“, so the reader cannot tell what starts the one-hour interval. „als kurz davor“ also gives only the earlier side of the comparison; segment 8 gives both sides, although the English description is cut off.  
  Proposed fix: Use „etwa eine Stunde (sechs bis sieben Blöcke) nachdem die Coins auf der Blockchain erschienen waren“. If the complete English description matches segment 8, end the comparison with „als kurz vor oder kurz nach diesem Zeitpunkt“.
- **F3** (major, segment 2): In the standalone description, „Bitcoin-Coins ausgegeben“ leaves readers to guess whether the count is of whole bitcoins or separate pieces, and whether spending necessarily means paying someone.  
  Proposed fix: Use „Bitcoin-Coins (einzelne Stücke Bitcoin)“ at first mention and „ausgegeben (auf der Blockchain weiterbewegt, nicht unbedingt als Zahlung)“ at first use.
- **F4** (major, segment 6): „das darauf wartet“ makes the coin sound like the party doing the waiting, a misleading distinction on this page. The first use of „ausgegeben“ in the body also lacks the required explanation that this means movement on the blockchain, not necessarily payment.  
  Proposed fix: Ein Coin ist ein einzelnes Stück Bitcoin, das noch nicht ausgegeben wurde. „Ausgegeben“ bedeutet hier: auf der Blockchain weiterbewegt, nicht unbedingt als Zahlung.
- **F5** (major, segment 8): „diese Spitze“ suggests a sharp peak. „That bump“ refers to the higher count around one hour compared with the counts just before and after, without specifying a sharp peak.  
  Proposed fix: 2022 bis 2025 war diese Häufung um die Ein-Stunden-Marke größtenteils verschwunden.

## Could not verify

- The exact ending of the English description in segment 2: it stops at „than just before o“. Segment 8 supports „or just after“, but the complete description was not supplied.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Publish as a labelled translation only after the fixes below. The description loses both the starting point and the approximation for the one-hour interval, and the service copy changes what is agreed in writing and how the turnaround is counted.

- **F6** (critical, segment 2): “nach einer Stunde” omits both “about” and “after arriving,” making the interval sound exact and leaving its starting point unstated.  
  Proposed fix: 2015 bis 2018 wurden etwa eine Stunde (sechs bis sieben Blöcke) nach ihrem Eintreffen mehr Bitcoin-Coins ausgegeben als kurz davor oder kurz danach
- **F7** (major, segment 2): “das verblasste größtenteils” does not clearly tell a standalone reader what faded: the concentration of coins spent around the one-hour mark.  
  Proposed fix: Diese Häufung ging später größtenteils zurück.
- **F8** (major, segment 13): “mit einem anderen Datenschnitt” can be read as using a snapshot from a different date, rather than examining a different slice of the data. The English distinguishes this option from changing the period.  
  Proposed fix: Möchten Sie das für einen anderen Zeitraum oder anhand eines anderen Ausschnitts der Daten prüfen lassen?
- **F9** (major, segment 14): “auf der öffentlichen Bitcoin-Blockchain durch” can imply that the analyses are executed on the blockchain, rather than using its public records as data.  
  Proposed fix: Wir untersuchen jeweils eine Frage anhand von Daten aus der öffentlichen Bitcoin-Blockchain.
- **F10** (critical, segment 15): “2 bis 3 Werktage” can include Saturdays in German, whereas “2 to 3 business days” ordinarily excludes them. This changes how readers may count the stated turnaround.  
  Proposed fix: 2 bis 3 Arbeitstage
- **F11** (major, segment 15): “Umfang und endgültige Gebühr” applies “endgültig” only to the fee, omitting that the scope agreed in writing is also final.  
  Proposed fix: Der endgültige Leistungsumfang und die endgültige Gebühr werden schriftlich vereinbart.
- **F12** (major, segment 15): “Größen” on its own does not tell German readers what varies in size: the scope of the analysis offered.  
  Proposed fix: <a href="/work-with-us/">Leistungsumfänge und Beispielfragen ansehen</a>

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description needs to restore the approximate timing and its starting point, and make clear that it was the excess count—not the coins—that mostly disappeared. The offer text also needs to preserve what can be tested, how the turnaround is measured, and what is agreed in writing.

- **F13** (critical, segment 2): “nach einer Stunde (sechs bis sieben Blöcke)” drops both “about” and “after arriving.” It gives an exact hour without saying when the clock starts.  
  Proposed fix: Replace “nach einer Stunde (sechs bis sieben Blöcke)” with “etwa eine Stunde (sechs bis sieben Blöcke) nach ihrem Eingang auf der Bitcoin-Blockchain”.
- **F14** (critical, segment 2): “Jahre später war das meiste weg” can mean that most of the coins were gone. The English says that most of the excess over the counts just before and after the one-hour mark was gone.  
  Proposed fix: Jahre später war der größte Teil dieses Unterschieds verschwunden.
- **F15** (major, segment 2): In the standalone description, “Bitcoin-Coins ausgegeben” lacks the required glosses. A reader could take the count to mean whole bitcoins and “ausgegeben” to mean purchases.  
  Proposed fix: Replace “Bitcoin-Coins ausgegeben” with “Bitcoin-Coins (einzelne Stücke Bitcoin) ausgegeben (weiterbewegt, nicht unbedingt als Zahlung)”.
- **F16** (major, segment 8): “das meiste dieses Mehr” obscures what had largely disappeared: the difference between the coin count around one hour and the counts just before and after.  
  Proposed fix: Im Zeitraum 2022 bis 2025 war der größte Teil dieses Unterschieds bereits verschwunden.
- **F17** (major, segment 13): “mit einer anderen Aufteilung der Daten” suggests dividing the same data into different groups. “A different cut of the data” also allows testing a different selection of the data.  
  Proposed fix: Möchten Sie das für einen anderen Zeitraum oder anhand eines anders abgegrenzten Datenausschnitts prüfen lassen?
- **F18** (critical, segment 15): “2 bis 3 Werktage” can include Saturdays in German and thus changes how readers may count the stated business-day turnaround.  
  Proposed fix: Replace “2 bis 3 Werktage” with “2 bis 3 Geschäftstage”.
- **F19** (major, segment 15): “Umfang und endgültige Gebühr” marks only the fee as final. The English says the final scope as well as the final fee is agreed in writing.  
  Proposed fix: Der endgültige Umfang und die endgültige Gebühr werden schriftlich vereinbart.
- **F20** (major, segment 15): “Umfang der Angebote” suggests what the offer covers in general, rather than the different sizes of commissioned work available.  
  Proposed fix: <a href="/work-with-us/">Angebotsstufen und Beispielfragen ansehen</a>

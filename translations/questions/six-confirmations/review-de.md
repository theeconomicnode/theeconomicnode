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

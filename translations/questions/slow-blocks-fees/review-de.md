# Translation review: /de/questions/slow-blocks-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c5ae6ba73393b0a21490c9921e5800a5337865f9fcbf0ecbfd494eb61d519f11`; 11890 tokens in, 4155 out; about $0.03.

## Verdict

Only after the fixes below. The German needs to distinguish how often new blocks were added from how fast an individual block arrived, and the fee for a given amount of block space from the total fee a user paid. The description must also keep the limitation specific to what the study could not determine.

## Findings

- **F1** (major, segment 1): In the standalone title, „wenn Blöcke langsam kommen“ can sound like individual blocks are slow to arrive rather than new blocks being added less often.  
  Proposed fix: Steigen die Gebühren bei Bitcoin, wenn seltener neue Blöcke hinzukommen?
- **F2** (major, segment 2): In the standalone description, „je Platzeinheit“ does not make clear what kind of space the fee is measured against.  
  Proposed fix: Von 2016 bis 2024 war die typische Gebühr für dieselbe Menge Platz in einem Block höher, wenn Bitcoin weniger Blöcke (Bündel von Transaktionen) erzeugte.
- **F3** (critical, segment 2): „Warum, ist nicht geklärt“ makes a general claim that the reason remains unresolved. The English says only that the authors could not determine why.  
  Proposed fix: Warum das so war, konnten wir nicht klären.
- **F4** (major, segment 5): „Wenn Blöcke langsam kommen“ can suggest that individual blocks are slow to arrive. The question is about how often new blocks were added.  
  Proposed fix: Steigen die Gebühren bei Bitcoin, wenn seltener neue Blöcke hinzukommen?
- **F5** (major, segment 6): At first use, „ausgegeben“ lacks the required gloss. A reader can take it to mean that the coin was used to pay someone rather than moved in a Bitcoin transaction.  
  Proposed fix: Ein Coin ist ein einzelnes Stück Bitcoin, das noch nicht ausgegeben wurde. „Ausgegeben“ heißt hier: bei einer Bitcoin-Transaktion weiterbewegt, nicht unbedingt als Zahlung.
- **F6** (major, segment 8): „Je Platzeinheit“ obscures the basis of the fee comparison, and the detached „Nicht, was ein Nutzer zahlte“ leaves unclear how that measure differs from the total fee a user paid.  
  Proposed fix: In zweiwöchigen Zeiträumen gingen 10 % weniger Blöcke pro Tag mit einer um etwa ein Drittel höheren typischen Gebühr für dieselbe Menge Platz in einem Block einher. In Prozent stiegen die günstigsten Gebühren am stärksten. Gemeint ist die Gebühr bezogen auf den Platz im Block, nicht der gesamte Betrag, den ein Nutzer an Gebühren zahlte.
- **F7** (major, segment 12): „In einer gesonderten Prüfung von 2025 und 2026“ can be read as dating the check itself. The years identify the data examined.  
  Proposed fix: Bei einer gesonderten Prüfung der Daten für 2025 und 2026

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation should clarify how the blockchain data are used and preserve the terms of the offer, including what the quoted turnaround counts.

- **F8** (major, segment 13): “Datenschnitt” is opaque and can suggest a snapshot taken at a particular time rather than a different selection or grouping of the data.  
  Proposed fix: Möchten Sie das für einen anderen Zeitraum oder anhand einer anderen Auswahl oder Gruppierung der Daten prüfen lassen?
- **F9** (major, segment 14): “auf der öffentlichen Bitcoin-Blockchain durchführen” can suggest that the analyses are executed on the blockchain rather than performed using its public data.  
  Proposed fix: Wir führen Analysen zu jeweils einer Frage anhand von Daten aus der öffentlichen Bitcoin-Blockchain durch.
- **F10** (critical, segment 15): “Werktage” ordinarily includes Saturdays in German, whereas “business days” ordinarily excludes them. This changes which days count toward the quoted turnaround.  
  Proposed fix: Eine fokussierte Analyse beginnt bei 1.000 US-Dollar und dauert in der Regel 2 bis 3 Geschäftstage.
- **F11** (major, segment 15): In “Umfang und endgültige Gebühr”, only the fee is explicitly final. The English says that the final scope is agreed in writing too.  
  Proposed fix: Der endgültige Umfang und die endgültige Gebühr werden schriftlich vereinbart.
- **F12** (major, segment 15): “Größen” does not tell readers that the link shows the different scopes of analysis on offer.  
  Proposed fix: <a href="/work-with-us/">Analyseumfänge und Beispielfragen ansehen</a>

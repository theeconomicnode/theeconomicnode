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

# Translation review: /de/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `151c0e6298c103bddc391013f5ce33fbd9400768c0ffd728afaef9401e2219bf`; 7879 tokens in, 2330 out; about $0.02.

## Verdict

Only after the fixes below. The title should retain the invitation to reuse the charts, and the description of the main finding should not imply that the amounts themselves became smaller.

## Findings

- **F1** (major, segment 1): “Unsere Diagramme auf Ihrer Website oder in Folien” names two locations but drops the instruction to put the charts there. Read on its own, the title can sound like a description of where the charts appear rather than an invitation to reuse them.  
  Proposed fix: Unsere Diagramme auf Ihrer Website oder in Ihren Folien verwenden
- **F2** (critical, segment 32): “Beträge, die in Bitcoin ausgedrückt rund sind, abnehmen” reads as saying that the amounts became smaller. The finding concerns a decline in outputs with bitcoin-round amounts, not a decline in the size of those amounts.  
  Proposed fix: Ihr Hauptdiagramm zeigt einen Rückgang bei den Outputs mit Beträgen, die in Bitcoin ausgedrückt rund sind

## Could not verify

- Segment 32: The English shorthand “bitcoin-round amounts falling” does not specify whether the chart measures a count, a share or another frequency measure. The proposed wording does not choose among them.

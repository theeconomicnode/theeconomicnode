# Translation review: /de/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0dda4c5354abc3214bf513fe0a1ad02629506f0e049f75fde0621e911cad4749`; 8517 tokens in, 3248 out; about $0.02.

## Verdict

Only after the fixes below. The description should specify that it covers how the studies handle these patterns, and the note should preserve the stated cost in precision without recasting it as difficulty interpreting the measure.

## Findings

- **F1** (major, segment 2): „unser Umgang damit“ leaves out „our studies“ and can read as referring to the project's handling of these patterns in general rather than their treatment in the studies.  
  Proposed fix: Replace „wie sie Bitcoin-Messgrößen verzerren und unser Umgang damit“ with „wie sie Bitcoin-Messgrößen verzerren und wie unsere Studien damit umgehen“.
- **F2** (critical, segment 30): „schränkt die Präzision ein, mit der sich die Messgröße deuten lässt“ recasts the loss of precision as a problem interpreting the measure. The English states the trade-off without that qualification, then explains that the share describes outputs rather than intended payment amounts.  
  Proposed fix: Diese Entscheidung geht zulasten der Präzision.

## Could not verify

- The annual table rows and the Python script body were not supplied, so their correspondence between the English and German pages could not be checked.

# Translation review: /de/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `1470458ab3a7a27d5c2c7bd18c8400850d288a2a19a0cdface50216401d37b83`; 9121 tokens in, 2946 out; about $0.02.

## Verdict

Only after the fixes below. The description should make clear that readers use the data to investigate their own questions, and the example on batched transactions should not suggest a comparison within that group.

## Findings

- **F1** (major, segment 2): “eigene Fragen testen” suggests testing the questions themselves. “Try questions of your own” invites readers to use the data to investigate questions they choose.  
  Proposed fix: Replace “, eigene Fragen testen” with “ und eigenen Fragen nachgehen”.
- **F2** (major, segment 39): “wie sich gebündelte Transaktionen unterscheiden” can read as a comparison of batched transactions with one another. The example asks readers to see what changes when they switch to the batched category.  
  Proposed fix: Setzen Sie <code>shape</code> auf <code>batch</code>, um zu sehen, was bei gebündelten Transaktionen anders ist (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [wenn eine Transaktion keine Zahlung ist] erklärt, warum das wichtig ist).

## Could not verify

- The standalone code examples were not included, so I could not check whether those code blocks were preserved.

# Translation review: /de/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `35d671331fcf2f31ad6f3ba3351837599a0bf6cb59d1e3d23e1fa63dbc7a6ce4`; 8490 tokens in, 2998 out; about $0.02.

## Verdict

Only after the fixes below. The translation obscures what distorts the Bitcoin metrics, changes one interpretation of the observed rise, and risks misreading the methodological limitations.

## Findings

- **F1** (major, segment 2): „Verzerrung von Messgrößen und der Umgang unserer Studien“ drops the reference to Bitcoin and leaves unclear that the four patterns distort the metrics and that the studies explain how they handle those patterns.  
  Proposed fix: Warum On-Chain-Outputs keine Zahlungen sind: Wechselgeld, Batching, Konsolidierung und Eigentransfers – wie diese Muster Messgrößen für Bitcoin verzerren und wie wir in unseren Studien damit umgehen.
- **F2** (critical, segment 24): „mehr Bitcoin-Auszahlungen mit solchen Dollar-Gegenwerten gebündelt wurden“ substitutes Bitcoin payouts with corresponding dollar equivalents for withdrawals of amounts specified in dollars. It also shifts the emphasis from there being more such batched withdrawals to more withdrawals being put into batches.  
  Proposed fix: Ein Anstieg bei „Outputs mit rundem Dollar-Gegenwert“ könnte bedeuten, dass mehr Menschen Beträge in Dollar wählen, oder schlicht, dass es mehr gebündelte Auszahlungen mit in Dollar bemessenen Beträgen gab.
- **F3** (major, segment 29): After „Moderne Wallets“, the phrase „ihre Fehlerraten“ reads as referring to the wallets. It is the rules for identifying change whose error rates vary as wallet software changes.  
  Proposed fix: Moderne Wallets wirken solchen Faustregeln entgegen. Die Fehlerraten dieser Regeln ändern sich im Lauf der Zeit, wenn sich die Wallet-Software ändert. Das würde einen eigenen Trend erzeugen.
- **F4** (critical, segment 29): „den Dollaranteil oder den Bitcoin-Anteil“ can be read as a split between currencies. The measured shares are proportions of outputs whose amounts are round in dollars or in Bitcoin.  
  Proposed fix: dass Wechselgeld den Anteil der Outputs mit in Dollar runden Beträgen oder den Anteil der Outputs mit in Bitcoin runden Beträgen verschieben kann und sich anhand der Daten nicht von anderen Outputs unterscheiden lässt.
- **F5** (critical, segment 30): „geht auf Kosten der Genauigkeit“ can suggest that the measured share is numerically less accurate. The stated trade-off is a loss of precision about the amounts people intended to pay, not less accurate counting of outputs.  
  Proposed fix: Diese Entscheidung schränkt ein, wie präzise sich die Messgröße deuten lässt.

## Could not verify

- The table rows and the Python script referred to in the text were not included in the supplied segments.

# Translation review: /de/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `78a542eb7aeabe519f2c6810a31d8a619fcc4ae6888b2eb0260c9bea74732d7f`; 15734 tokens in, 6037 out; about $0.09.

## Verdict

Only after the fixes below. The description loses context needed when read on its own, and the methods text misdescribes two criteria for excluding outputs. Several technical terms also need their required German wording or first-use explanations.

## Findings

- **F1** (major, segment 2): “Im Hauptbuch von Bitcoin” drops the fact that the record is public, “Geld zurückschicken” omits that the money goes back to the sender, and “eigene Coins” leaves the term unexplained in a standalone description.  
  Proposed fix: Warum Beträge in Bitcoins öffentlichem Register keine Zahlungen sind: Eine Transaktion kann Zahlungen an viele Menschen bündeln, Geld an ihren Absender zurücksenden oder nur die eigenen Coins (einzelne Stücke Bitcoin) verschieben.
- **F2** (major, segment 5): “Eine Verschiebung zwischen den eigenen Wallets bezahlt niemanden” is a literal calque that obscures the point: moving bitcoin between one's own wallets does not constitute a payment to anyone.  
  Proposed fix: Eine Transaktion kann Zahlungen an viele Menschen umfassen. Wer Bitcoin zwischen eigenen Wallets verschiebt, leistet damit an niemanden eine Zahlung.
- **F3** (major, segment 9): The double relative clause in “die einzelnen Beträge auf, die sie erzeugen, die wir Outputs oder Coins nennen” obscures what is created and what is named. This is also an opportunity to identify the Blockchain as Bitcoin's record before the term first appears in a heading.  
  Proposed fix: Das Hauptbuch von Bitcoin (die Blockchain) listet die Transaktionen und die einzelnen Bitcoin-Beträge auf, die aus ihnen entstehen. Diese Beträge nennen wir Outputs oder Coins.
- **F4** (major, segment 11): “Gibt frühere Outputs aus” introduces the technical sense of “ausgeben” without the required explanation. In this note, readers must not take it to mean making a payment.  
  Proposed fix: Eine Bitcoin-Transaktion gibt frühere Outputs (ihre Inputs) aus und erzeugt neue. „Ausgeben“ bedeutet hier, Bitcoin auf der Blockchain weiterzubewegen, nicht unbedingt, jemanden zu bezahlen.
- **F5** (major, segment 13): The first use of “sats” leaves the unit undefined in the worked example. “Aus einer Coin” also violates the glossary's masculine form.  
  Proposed fix: Um 30.000 sats aus einem Coin mit 100.000 sats zu zahlen, erzeugt eine Wallet zwei Outputs: 30.000 an den Empfänger und den Rest, abzüglich der Gebühr, zurück an sich selbst. Ein sat ist ein Hundertmillionstel eines Bitcoins.
- **F6** (major, segment 16): “In die Cold Storage” leaves the destination of the transfer in unexplained English jargon.  
  Proposed fix: Wer Coins zwischen eigenen Wallets verschiebt, offline verwahrt oder zwischen Konten bei einem Dienst verschiebt, hinterlässt auf der Blockchain dieselbe Art von Eintrag wie bei einer Zahlung an eine fremde Person.
- **F7** (major, segment 17): “Über Lightning” leaves the payment network unexplained at first use, making an example of what the blockchain cannot observe harder to understand.  
  Proposed fix: Zahlungen über Lightning (ein separates Netzwerk für Bitcoin-Zahlungen) oder innerhalb von Konten bei Verwahrdiensten sind nur über die Transaktionen sichtbar, mit denen die Mittel dafür bereitgestellt oder die Zahlungen abgerechnet werden.
- **F8** (critical, segment 19): “Kein Datenträger-Output” suggests a storage medium rather than an output used to embed data. “Eine Transaktion, die neue Bitcoin erzeugt” also defines the Coinbase exclusion by new issuance alone, rather than identifying the block's mining-reward transaction. These are criteria for which outputs enter the table.  
  Proposed fix: (mindestens 1.000 sats, kein Output zum Einbetten von Daten und nicht Teil einer Coinbase-Transaktion, also der ersten Transaktion eines Blocks, über die die Vergütung für das Mining gutgeschrieben wird)
- **F9** (major, segment 26): “Gebündelte Auszahlungen von Dollarbeträgen” can read as withdrawals paid out in US dollars. The alternative explanation concerns withdrawals of bitcoin in amounts chosen with reference to dollars, not the currency actually transferred.  
  Proposed fix: Ein Anstieg bei „Outputs mit rundem Dollar-Gegenwert“ könnte bedeuten, dass mehr Menschen Beträge in Dollar wählten oder dass es schlicht mehr gebündelte Auszahlungen von in Dollar bemessenen Bitcoin-Beträgen gab.
- **F10** (major, segment 32): “Die Präzision, mit der sich die Messgröße deuten lässt” narrows the stated cost to interpretation. “Die Annahmen niemandes sind in ihr verborgen” is a broken calque that obscures the trade-off: the measure loses precision but contains no hidden assumptions.  
  Proposed fix: Diese Entscheidung geht auf Kosten der Präzision. Ein gemessener Anteil beschreibt Outputs – eine Mischung aus Zahlungen, Wechselgeld und Transfers –, nicht die Beträge, die Menschen zahlen wollten. Dafür ist die Messgröße 2013 und 2025 dieselbe, und sie enthält keine versteckten Annahmen.
- **F11** (major, segment 36): “Off-Chain-Zahlungen” substitutes English jargon for the glossary wording in a statement of what the record cannot show.  
  Proposed fix: einschließlich Wechselgeld und Zahlungen außerhalb der Blockchain, soweit sie für die jeweilige Studie relevant sind
- **F12** (major, segment 42): “On-Chain-Messgröße” substitutes English jargon for the glossary wording in the note's main limitation.  
  Proposed fix: Die Notiz erklärt, wie die Struktur von Transaktionen begrenzt, was sich aus einer Messgröße auf Basis von Daten der Blockchain ableiten lässt.
- **F13** (major, segment 43): After the linked question, “Ihre Zahlen” can read as a formal address to the reader, and “sie zählt” has no explicit antecedent. Both refer to the linked study.  
  Proposed fix: <b>Als Nächstes lesen:</b> <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Wird irgendetwas in Bitcoin bepreist, oder alles in Dollar?] Die Tabelle auf dieser Seite verwendet die Zahlen aus dieser Studie. Die Studie zählt Beträge, nicht Zahlungen.

## Could not verify

- Whether “Was sie nicht zeigt” in segment 36 exactly matches the heading used in the German studies; those headings were not supplied.

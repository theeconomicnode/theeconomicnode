# Translation review: /de/questions/small-coins-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `dba895838c5b8a74cd4601cd21a8e599885350c1c7b63fd77a81fd703f0fe085`; 11906 tokens in, 4646 out; about $0.04.

## Verdict

Only after the fixes below. The German needs to distinguish fees assigned to coins from fees paid by their holders, and the full English description is needed before the standalone German description can be approved.

## Findings

- **F1** (major, segment 1): In the standalone title, “stammt von den kleinsten Coins” can suggest that the coins generate or pay the fees. It also leaves “Coins” open to being read as different cryptocurrencies rather than separate pieces of bitcoin.  
  Proposed fix: Welcher Anteil der Bitcoin-Gebühren wird den kleinsten Stücken Bitcoin (Coins) zugerechnet?
- **F2** (critical, segment 2): “Entfielen auf” does not tell a standalone reader that the 57 % was assigned by the study, not observed as fees paid by the owners of those coins. The description also does not explain what “Coins” are.  
  Proposed fix: 2025 ordnete die Studie etwa 57 % der Bitcoin-Gebühren den Coins zu, die jeweils weniger als 0,01 Bitcoin enthielten. Auf diese einzelnen Stücke Bitcoin entfiel in diesem Jahr jedoch weniger als ein halbes Prozent des gesamten Bitcoin-Bestands.
- **F3** (major, segment 2): The translation ends after the first sentence and omits the visible start of the next one, “That shows where”. The supplied English ends mid-sentence.  
  Proposed fix: Restore the full English sentence and translate it. The visible opening is “Das zeigt, wo …”; do not publish the fragment as a complete sentence.
- **F4** (major, segment 5): “Stammt von den kleinsten Coins” can make the heading sound as if the coins generate or pay fees, and “Coins” does not clearly name separate pieces of bitcoin.  
  Proposed fix: Welcher Anteil der Bitcoin-Gebühren wird den kleinsten Stücken Bitcoin (Coins) zugerechnet?
- **F5** (major, segment 6): At the first use of “ausgegeben”, the translation lacks the required explanation that spending here means movement in a Bitcoin transaction, not necessarily a payment.  
  Proposed fix: Ein Coin ist ein einzelnes Stück Bitcoin, das noch nicht ausgegeben wurde. „Ausgegeben“ bedeutet hier: in einer Bitcoin-Transaktion bewegt, nicht unbedingt als Zahlung.
- **F6** (major, segment 8): “Fünf vorab festgelegte Jahre” says the years were selected in advance. “Five years tested in advance” attaches the timing to testing on a literal reading; the German silently chooses a different reading.  
  Proposed fix: If the testing was done in advance, use “Für jedes der fünf vorab geprüften Jahre”. If the years were selected in advance and tested later, use “Für jedes der fünf vorab festgelegten und anschließend untersuchten Jahre” after confirming that reading with the authors.
- **F7** (major, segment 10): “Große Besitzer” does not say what is large. “Large holders” refers to the size of their bitcoin holdings, and the glossary term is “Halter”.  
  Proposed fix: Börsen, Zahlungsdienste und Halter mit großen Bitcoin-Beständen geben ebenfalls Coins unter 0,01 Bitcoin aus.
- **F8** (major, segment 12): “Kleine Besitzer” describes the owners as small rather than specifying that their bitcoin holdings are small. That distinction matters because the finding is about coin size, not holder size.  
  Proposed fix: Lesen Sie das als Verteilung der Gebühren nach Coin-Größe, nicht als Aussage, dass Halter mit kleinen Bitcoin-Beständen mehr Gebühren zahlen.
- **F9** (major, segment 13): “Tragen kleine Coins weit mehr Gebühren als Wert” makes the coins sound as though they bear the fees and obscures the comparison between two shares: the share of fees and the share of bitcoin.  
  Proposed fix: Geschrieben auf Grundlage der Studie <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [Auf kleine Bitcoin-Coins entfällt ein weit größerer Anteil an den Gebühren als am gesamten Bitcoin-Bestand], 24. Dezember 2026.

## Could not verify

- Segment 2: The English description ends at “That shows where”; the rest of that sentence is unavailable.
- Segment 8: The material does not establish whether “in advance” refers to testing the years or selecting them.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description needs to identify what the Coins are and make clear that their share of all bitcoin refers to 2025. The offer text needs clearer wording for the analysis options, the use of blockchain data, and the turnaround time.

- **F10** (critical, segment 2): “Des gesamten Bitcoin” can be read as referring to one whole bitcoin rather than the total bitcoin supply. The clause also leaves implicit that the supply share is for 2025, which the English states explicitly.  
  Proposed fix: obwohl diese Coins in diesem Jahr weniger als ein halbes Prozent des gesamten Bitcoin-Bestands enthielten.
- **F11** (major, segment 2): In the standalone description, “Coins unter 0,01 Bitcoin” leaves a general reader to infer that Coins are separate pieces of bitcoin, not different cryptocurrencies.  
  Proposed fix: 2025 wurden einzelnen Stücken Bitcoin (Coins) von jeweils weniger als 0,01 Bitcoin etwa 57 % der Bitcoin-Gebühren zugeordnet
- **F12** (major, segment 13): “Mit einem anderen Datenschnitt” can be read as using a different data snapshot or cutoff rather than testing a differently defined slice of the data.  
  Proposed fix: Möchten Sie das für einen anderen Zeitraum oder mit einer anderen Abgrenzung der Daten prüfen lassen?
- **F13** (major, segment 14): “Auf der öffentlichen Bitcoin-Blockchain durchführen” can imply that the analysis itself is executed on-chain, rather than that it uses data from the public blockchain.  
  Proposed fix: Wir führen anhand von Daten aus der öffentlichen Bitcoin-Blockchain Analysen zu jeweils einer Frage durch.
- **F14** (critical, segment 15): “2 bis 3 Werktage” can count Saturdays in German and thus changes how readers may calculate the stated turnaround of “2 to 3 business days.”  
  Proposed fix: Eine fokussierte Analyse beginnt bei 1.000 US-Dollar und dauert in der Regel 2 bis 3 Arbeitstage.
- **F15** (major, segment 15): “Größen” reads like a reference to physical sizes and does not tell readers that the link lists different scopes of commissioned work.  
  Proposed fix: <a href="/work-with-us/">Leistungsumfänge und Beispielfragen ansehen</a>

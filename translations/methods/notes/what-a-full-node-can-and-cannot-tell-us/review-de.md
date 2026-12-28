# Translation review: /de/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `9dbaec8eaa56ea4bd0d533da5697045fee94381e70f58760e6808a7b44879b1e`; 8093 tokens in, 2668 out; about $0.02.

## Verdict

Only after the fixes below. The German needs to distinguish more clearly between creating and spending Outputs, and to describe data carriers by their function rather than by what fields they appear to contain.

## Findings

- **F1** (major, segment 10): In „welche früheren Outputs sie ausgibt“, „ausgibt“ can read as issuing or passing on those Outputs. The English says the transaction spends them as inputs and creates separate new Outputs.  
  Proposed fix: welche früheren Outputs sie als Inputs verbraucht und welche neuen Outputs sie erzeugt, jeweils mit ihren genauen Beträgen in satoshi;
- **F2** (major, segment 11): „Daten statt eines Bitcoin-Betrags enthalten“ can be read as saying that data take the place of the amount field. The English classifies these Outputs by their function as data carriers.  
  Proposed fix: Replace „welche Outputs Daten statt eines Bitcoin-Betrags enthalten“ with „welche Outputs als Datenträger dienen, statt einen Bitcoin-Betrag zu repräsentieren“.
- **F3** (major, segment 14): „alle bis dahin ausgegebenen“ uses the same word for spent Outputs that „vom Protokoll ausgegebenen Bitcoin“ uses for issued bitcoin. This obscures which Outputs are subtracted when reconstructing the stock.  
  Proposed fix: Replace „alle bis dahin ausgegebenen“ with „alle bis dahin als Inputs verbrauchten Outputs“.

## Could not verify

- Segment 35: In „the machine it runs on“, the English does not make clear whether „it“ refers to the data extraction or to the Full Node. The German takes it to mean the data extraction.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 16, 24, 27, 35, 38, 44, 45, 53] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to distinguish bitcoin issued by the protocol from spent outputs, state clearly what the closing-price method misses, and resolve the other ambiguities before publication as a labelled translation.

- **F4** (major, segment 5): The first use of “Coins” leaves the term undefined. A general reader may take it to mean whole bitcoins or different currencies rather than separate pieces of bitcoin of any size.  
  Proposed fix: Deshalb schreiben wir über Coins (einzelne Stücke Bitcoin beliebiger Größe) und Transaktionen, nicht über Menschen.
- **F5** (critical, segment 16): “99,9996 % der ausgegebenen Bitcoin” can be read as a share of bitcoin spent, because “ausgegeben” means “spent” earlier in the same paragraph. The denominator is bitcoin issued by the protocol.  
  Proposed fix: Noch bevor einer ihrer Tests durchgeführt wurde, prüfte die Studie, ob der rekonstruierte Bestand mit den vom Protokoll neu geschaffenen Bitcoin übereinstimmte; bei Block 979.414 entsprach er 99,9996 % der bis dahin vom Protokoll neu geschaffenen Bitcoin.
- **F6** (major, segment 24): “Ein Coin kann zwischen den eigenen Wallets verschoben werden und dabei sein Alter zurücksetzen” makes the coin the agent of the reset and leaves it unclear whose wallets they are. A person moves the coin between their own wallets, and the coin's age is reset as a result.  
  Proposed fix: Wenn jemand einen Coin zwischen seinen eigenen Wallets verschiebt, wird dessen Alter zurückgesetzt, ohne dass dabei jemand Bitcoin verkauft.
- **F7** (critical, segment 27): “Ein Tagesschlusskurs verfehlt … manche in Dollar runden Beträge” can sound as if the closing price itself falls short of those amounts. The limitation is that using the closing price fails to identify some amounts that were round in dollars.  
  Proposed fix: An Tagen mit starken Kursbewegungen bleiben bei Verwendung des Tagesschlusskurses manche Beträge unerkannt, die in Dollar rund waren.
- **F8** (major, segment 35): In “nicht nur Daten”, readers are likely to understand “Daten” as data, the subject of the paragraph. The English contrasts block ranges with calendar dates.  
  Proposed fix: weshalb wir Blockbereiche angeben, nicht nur Datumsangaben.

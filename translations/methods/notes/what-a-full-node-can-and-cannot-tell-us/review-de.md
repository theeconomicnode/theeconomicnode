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

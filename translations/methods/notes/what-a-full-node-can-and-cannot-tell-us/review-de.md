# Translation review: /de/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a923f11da9675f2979998505c5f3d6c8c7a989ebd9803b022d6f4d379c17ab03`; 8079 tokens in, 4266 out; about $0.03.

## Verdict

Only after the fixes below. The German needs to preserve the limits of what the node observes and make clear what the ownership heuristic and the daily closing price can and cannot establish.

## Findings

- **F1** (major, segment 5): “Sie ist zugleich eine ungewöhnlich enge” does not clearly convey that the record is unusually narrow in scope despite being unusually complete.  
  Proposed fix: Zugleich ist der Umfang dessen, was sie erfasst, ungewöhnlich begrenzt.
- **F2** (major, segment 11): “Datenträger” ordinarily denotes a storage medium in German. The distinction here is between outputs that carry data and outputs that carry an amount of bitcoin.  
  Proposed fix: und damit, welche Outputs Daten statt eines Bitcoin-Betrags enthalten;
- **F3** (major, segment 14): “Vor allen ihren Tests, wurde geprüft” makes the timing less clear and drops the explicit attribution to the study. The English says the study performed the check before any of its tests ran.  
  Proposed fix: Noch bevor einer ihrer Tests durchgeführt wurde, prüfte die Studie, ob der rekonstruierte Bestand mit den vom Protokoll ausgegebenen Bitcoin übereinstimmte
- **F4** (critical, segment 17): “nur in seinem Mempool” adds an exclusivity claim about where the node sees unconfirmed transactions. The English uses the parenthetical to identify the queue and limits how long the transactions are visible.  
  Proposed fix: <b>Unbestätigte Transaktionen.</b> Ein Node sieht die in seinem Mempool auf Bestätigung wartenden Transaktionen nur, solange sie warten, und speichert keinen Verlauf dazu. Frühere Warteschlangen sowie ersetzte oder nie bestätigte Gebührengebote stehen nicht in der Blockchain.
- **F5** (major, segment 21): “wahrscheinlich gemeinsam kontrolliert” can suggest that several people jointly control the coins. The heuristic groups coins that are likely under the same control, without identifying who controls them.  
  Proposed fix: Faustregeln können Coins gruppieren, die wahrscheinlich unter derselben Kontrolle stehen
- **F6** (major, segment 25): “Ein Tagesschlusskurs verfehlt … manche Beträge” can read as saying the price misses a numerical target. The limitation is that using the closing price fails to identify some amounts as round in dollars.  
  Proposed fix: Mit einem Tagesschlusskurs lassen sich an Tagen mit starken Kursbewegungen manche in Dollar runden Beträge nicht als solche erkennen.

## Could not verify

- Segment 35: The English does not specify whether “the machine it runs on” means the machine running the full node or the machine running the data extraction. The German “sie” points to the data extraction and cannot refer to the Full Node.

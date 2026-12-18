# Translation review: /de/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `4ad0bd98e0a6155a0ed30dbc78714a4bef622ef74a3b1537c74e301819b40143`; 8045 tokens in, 5334 out; about $0.03.

## Verdict

Only after the fixes below. The translation blurs several distinctions central to the methods note: what the node records exactly, what it cannot establish, and how the study articles distinguish direct observations from proxies and external results.

## Findings

- **F1** (critical, segment 1): “sagen und was nicht” says what the records do and do not say, rather than what they can and cannot tell us. The title loses the distinction between an omission and a limit of the evidence.  
  Proposed fix: Was uns Bitcoins eigene Aufzeichnungen sagen können und was nicht
- **F2** (major, segment 2): “was ein Bitcoin Full Node genau aufzeichnet” can be read as “what exactly a Bitcoin full node records.” Here “exactly” describes the precision of the record, in contrast to what can only be inferred.  
  Proposed fix: Was ein Bitcoin Full Node mit voller Genauigkeit aufzeichnet, was sich nur erschließen lässt, was er nie beobachten kann und wie unsere Studien jede Evidenzart kennzeichnen.
- **F3** (critical, segment 4): “sagen und was nicht” drops the English title’s distinction between what the records do not say and what they cannot tell us.  
  Proposed fix: Was uns Bitcoins eigene Aufzeichnungen sagen können und was nicht
- **F4** (critical, segment 5): “Es ist zugleich eine ungewöhnlich enge” leaves it unclear whether the record or the economy is narrow. The English limits the scope of the record, not the economy.  
  Proposed fix: Zugleich deckt diese Aufzeichnung nur einen ungewöhnlich eng begrenzten Ausschnitt ab.
- **F5** (major, segment 5): “was der Node genau aufzeichnet” can mean “what exactly the node records,” rather than what it records with precision.  
  Proposed fix: Diese Notiz legt dar, was der Node mit voller Genauigkeit aufzeichnet, was sich nur daraus erschließen lässt und was er nie sehen kann.
- **F6** (major, segment 8): “Was der Node genau aufzeichnet” can be read as a heading about what specifically gets recorded. The English contrasts exact records with the approximate records in the next section.  
  Proposed fix: Was der Node mit voller Genauigkeit aufzeichnet
- **F7** (major, segment 10): “mit ihren genauen Beträgen” can attach only to the immediately preceding new Outputs, leaving it unclear that the exact amounts are known for the earlier Outputs too. “Satoshi” also changes the fixed unit spelling.  
  Proposed fix: welche früheren Outputs sie ausgibt (ihre Inputs) und welche neuen Outputs sie erzeugt, jeweils mit den exakten Beträgen in satoshi;
- **F8** (critical, segment 14): “Jeder jemals erzeugte Output … ergibt” makes each individual Output the subject of the reconstruction. The English describes a set operation: at a given block, take all Outputs created by that point and remove those already spent.  
  Proposed fix: Für jeden beliebigen Block erhält man die vollständige Menge der zu diesem Zeitpunkt nicht ausgegebenen Coins, indem man von allen bis dahin erzeugten Outputs die bis dahin ausgegebenen abzieht. Für jeden dieser Coins erhält man so sein Alter und seinen Betrag.
- **F9** (critical, segment 14): “Bevor einer ihrer Tests lief” can mean that the check preceded one particular test. The English says the check preceded all tests.  
  Proposed fix: Noch vor dem ersten Test glich die Studie den rekonstruierten Bestand mit der vom Protokoll ausgegebenen Bitcoin-Menge ab; bei Block 979.414 entsprach der Bestand 99,9996 % dieser Menge.
- **F10** (critical, segment 16): “Median der vorherigen elf Blöcke” does not identify the values used in the comparison: the median is of the blocks’ timestamps. “aber nicht exakt” also leaves the consequence of those bounds unclear: they do not make the timestamp exact.  
  Proposed fix: Nach den Regeln von Bitcoin muss der Zeitstempel nach dem Median der Zeitstempel der vorherigen elf Blöcke liegen und darf die Netzwerkzeit um höchstens zwei Stunden überschreiten. Diese Grenzen machen ihn aber nicht exakt.
- **F11** (major, segment 17): “Transaktionen, die auf ihre Bestätigung warten (seinen Mempool)” leaves the parenthetical without a clear referent. The mempool is the node’s collection of waiting transactions.  
  Proposed fix: Ein Node sieht Transaktionen in seinem Mempool nur, solange sie auf ihre Bestätigung warten, und speichert keinen Verlauf dazu.
- **F12** (major, segment 17): “Gebotsgebühren” can be read as fees charged for placing bids, not as bids specifying a transaction fee.  
  Proposed fix: Frühere Warteschlangen sowie ersetzte oder nie bestätigte Gebührengebote stehen nicht in der Blockchain.
- **F13** (major, segment 20): “wenn eine Transaktion keine Zahlung ist” replaces the English title in the citation to the project’s own methods note, rather than retaining it and adding the German title in brackets.  
  Proposed fix: (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [Wenn eine Transaktion keine Zahlung ist]).
- **F14** (critical, segment 22): “zum Zeitpunkt seiner Ausgabe” can mean when a coin was issued. The measurement is the coin’s age when spent, which is precisely what the English distinguishes from a person’s holding period.  
  Proposed fix: Das Alter eines Coins lässt sich beim Ausgeben exakt bestimmen.
- **F15** (major, segment 25): “Preist irgendjemand in Bitcoin?” does not clearly ask about setting prices. In German, “preisen” can be read as “to praise.”  
  Proposed fix: [Setzt jemand Preise in Bitcoin fest?]
- **F16** (critical, segment 26): “Diese Notiz” confines the safeguard to this methods note. In context, “The article” refers to the article reporting a study: those articles do not present proxies or external results as direct observations.  
  Proposed fix: Der jeweilige Studienartikel stellt weder einen Proxy noch ein externes Ergebnis als direkt beobachtet dar.
- **F17** (major, segment 31): “keine Lücken im Aufwand” and “um sie herum zu schätzen” obscure the methodological disclosure: the limits are inherent in the data, not due to insufficient effort, and the authors state them rather than trying to bypass them with estimates.  
  Proposed fix: Das sind Grenzen der Daten und keine Folge mangelnder Bemühungen. Deshalb legen wir sie offen, statt sie durch Schätzungen zu umgehen.
- **F18** (major, segment 33): “Preist irgendjemand in Bitcoin?” again fails to make clear that the cited study’s title asks about setting prices in Bitcoin.  
  Proposed fix: [Setzt jemand Preise in Bitcoin fest?]
- **F19** (critical, segment 33): “nicht nur Daten” can be read as “not just data.” The English contrasts block ranges with calendar dates.  
  Proposed fix: Wer einen eigenen Full Node hat, kann dieselben Aggregate aus denselben Blöcken rekonstruieren. Deshalb geben wir Bereiche von Blockhöhen an, nicht bloß Kalenderdaten.
- **F20** (major, segment 46): “mit jeder Veröffentlichung” can mean that the note is listed anew with each publication. The English says that the register lists it alongside all the other publications.  
  Proposed fix: Zusammen mit allen anderen Veröffentlichungen im <a href="/research/#methods-notes">Forschungsregister</a> aufgeführt
- **F21** (critical, segment 48): The bracketed title “Was Bitcoins eigene Aufzeichnungen sagen und was nicht” repeats the loss of the distinction between what the records do not say and what they cannot tell us.  
  Proposed fix: [Was uns Bitcoins eigene Aufzeichnungen sagen können und was nicht]

## Could not verify

Nothing listed.

# Translation review: /de/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `cf103a79323f6a3ccc3a26bb75906836c71d31263616e872bcf50df92523ef6c`; 8410 tokens in, 6073 out; about $0.04.

## Verdict

Only after the fixes below. The translation changes several statements about what the blockchain can reveal, weakens the description of which outputs the study counts, and does not consistently follow the glossary and citation rules.

## Findings

- **F1** (major, segment 2): “Warum Outputs keine Zahlungen sind” drops “on-chain,” and “unser Umgang damit” no longer says that the description concerns how the project’s studies handle these patterns.  
  Proposed fix: Warum On-Chain-Outputs keine Zahlungen sind, wie Wechselgeld, Batching, Konsolidierung und Eigentransfers Bitcoin-Messgrößen verzerren und wie unsere Studien damit umgehen.
- **F2** (major, segment 5): “Bitcoin-Chain” introduces the public blockchain under a term other than the glossary’s “Blockchain.” Later uses of “Chain” continue that terminology without introducing the glossary term.  
  Proposed fix: Die Bitcoin-Blockchain zeichnet Transaktionen und Outputs auf, keine Zahlungen. Use “Blockchain” for standalone “Chain” in segments 8, 9, 11, 14, 15, 32, 34 and 40, and “Blockchain-Analyse” for “Chain-Analyse” in segment 28. Leave compounds such as “On-Chain-Daten” unchanged.
- **F3** (major, segment 5): “Preist jemand in Bitcoin?” replaces the cited study’s English title. For the project’s own pages, the glossary requires keeping the English title and adding the German translation in square brackets.  
  Proposed fix: Diese Notiz erklärt anhand der veröffentlichten Daten unserer Studie <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Legt jemand Preise in Bitcoin fest?], warum das so ist.
- **F4** (major, segment 9): “wer jeden Output erhalten hat” can mean who received all the outputs, rather than who received each respective output. “ob Waren oder Dienstleistungen den Besitzer gewechselt haben” treats services as property that changes owners instead of services that are provided.  
  Proposed fix: Sie zeichnet nicht auf, wer die Transaktion gesendet hat, wer den jeweiligen Output erhalten hat, warum die Transaktion gesendet wurde oder ob dabei Waren den Besitzer gewechselt haben oder Dienstleistungen erbracht wurden.
- **F5** (major, segment 10): “trennen einen Output von einer Zahlung” sounds as though the patterns separate a particular output from an associated payment. The point is that outputs do not reliably correspond one-to-one to payments.  
  Proposed fix: Bei vier gängigen Mustern lassen sich Outputs und Zahlungen nicht eins zu eins einander zuordnen:
- **F6** (major, segment 15): “die sie finanzieren oder abwickeln” blurs the distinction between providing funds for off-chain payments and settling them. “Abwickeln” on its own can suggest that the on-chain transactions process the off-chain payments themselves.  
  Proposed fix: Manche Zahlungen finden gar nicht auf der Blockchain statt: Zahlungen über Lightning oder innerhalb von Verwahrkonten sind nur über die Transaktionen sichtbar, mit denen die Mittel dafür bereitgestellt oder die Zahlungen endgültig abgewickelt werden.
- **F7** (critical, segment 17): “jeden berücksichtigten Output” says that every included output is classified, not that every output meeting the criteria is classified. “Datenträger-Output” also obscures the exclusion: it refers to an output intended to carry data, not to a physical storage medium.  
  Proposed fix: Die Tagestabelle der Studie ordnet jeden Output, der die Auswahlkriterien erfüllt (mindestens 1.000 sats, kein zur Aufnahme von Daten bestimmter Output, nicht Teil einer Coinbase-Transaktion), anhand der Struktur seiner Transaktion einer Kategorie zu:
- **F8** (critical, segment 24): “bis 2025 auf 30 %” makes 2025 an endpoint by which the share reached 30%, rather than the year for which the 30% share is reported.  
  Proposed fix: Der Anteil der Outputs in Transaktionen mit Batch-Form stieg von 16 % im Jahr 2013 auf 42 % im Jahr 2021 und fiel dann auf 30 % im Jahr 2025.
- **F9** (major, segment 24): “Outputs mit runden Dollarbeträgen” and especially “Auszahlungen von Dollarbeträgen” can suggest that the outputs or withdrawals transfer dollars. The observation is about the dollar value of Bitcoin outputs; choosing amounts in dollars is one possible interpretation, not something the data show.  
  Proposed fix: Ein Anstieg bei „Outputs mit rundem Dollar-Gegenwert“ könnte bedeuten, dass mehr Menschen Beträge in Dollar wählen, oder schlicht, dass mehr Bitcoin-Auszahlungen mit solchen Dollar-Gegenwerten gebündelt wurden.
- **F10** (major, segment 25): “berichtet Batches und andere Formen getrennt” reads as though the study reports the batches and transaction forms themselves, rather than reporting the corresponding figures separately.  
  Proposed fix: Deshalb nennt die Studie ihre wichtigsten Kennzahlen nur für einfache Transaktionen und weist die Zahlen für Batches und andere Transaktionsformen getrennt aus.
- **F11** (critical, segment 26): “kein Etikett dafür, was sie war” obscures the distinction between a structural class and the activity behind the transaction. “Sie bestimmt nicht den Zweck” can mean that the shape does not dictate the purpose; the English says that the shape does not reveal it.  
  Proposed fix: Die Form einer Transaktion bezeichnet eine strukturelle Klasse, nicht die Art des zugrunde liegenden Vorgangs. Eine einfache Transaktion kann eine Zahlung, eine Auszahlung oder einen Eigentransfer enthalten. Ein Batch kann von jeder Börse, jedem Zahlungsdienstleister oder jedem Verwahrdienst stammen. Die Form grenzt die mögliche Zusammensetzung der Gruppe ein. Den Zweck der einzelnen Transaktion lässt sie aber nicht erkennen.
- **F12** (critical, segment 29): “sowohl den Dollaranteil als auch den Bitcoin-Anteil” turns “either … or” into a joint claim. “dass die Daten dies nicht trennen können” also leaves unclear what cannot be separated: the limitation is that the data cannot isolate change.  
  Proposed fix: Deshalb zählt die Studie jeden Output, auch Wechselgeld, und sagt ausdrücklich, dass Wechselgeld den Dollaranteil oder den Bitcoin-Anteil verschieben kann und sich anhand der Daten nicht von anderen Outputs unterscheiden lässt.
- **F13** (major, segment 30): “kostet Genauigkeit” can imply that the reported share is less accurate. The English says the choice costs precision: the share describes a mixture of outputs rather than isolating intended payment amounts.  
  Proposed fix: Diese Entscheidung macht die Aussage weniger präzise.
- **F14** (major, segment 32): “die Evidenz geht weiter als die Chain” obscures the exception to the wording rule. The exception applies when the available evidence goes beyond what the blockchain records.  
  Proposed fix: Wir schreiben <b>Outputs</b> und <b>Transaktionen</b>, nie „Zahlungen“ oder „Personen“, es sei denn, die Belege gehen über das hinaus, was die Blockchain erfasst.
- **F15** (major, segment 51): “Mit jeder Publikation” can be read as “each time something is published” rather than saying that this note is listed alongside all the project’s publications.  
  Proposed fix: Zusammen mit allen Publikationen im <a href="/research/#methods-notes">Forschungsregister</a> aufgeführt

## Could not verify

- The annual table rows, the Python script, and the contents of the linked CSV and README were not supplied. I could not check the surrounding descriptions against those materials.

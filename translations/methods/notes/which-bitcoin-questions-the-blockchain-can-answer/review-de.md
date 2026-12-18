# Translation review: /de/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `86c06d9af0cd607a6232b5ffb04c8ec237e4c627c5cbe96b037f5381a104936e`; 9889 tokens in, 5673 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to restore the scope of the public record, state the non-linking policy unambiguously, and clarify several descriptions of the methods.

## Findings

- **F1** (major, segment 2): “Bitcoins Register” omits “public,” which defines the scope of the note. “Auf On-Chain-Aussagen” also leaves the English “any” implicit.  
  Proposed fix: Eine Übersicht in vier Kategorien: welche Fragen sich anhand des öffentlichen Registers von Bitcoin beantworten lassen und welche nicht, wie wir diese Einteilung vor der Planung einer Studie nutzen und wie Sie sie auf jede Aussage anwenden können, die sich auf On-Chain-Daten beruft.
- **F2** (major, segment 9): In “die spätere Transaktionen ausgeben können,” the relative pronoun can be read as the subject, reversing what spends what. The English says that later transactions can spend the outputs.  
  Proposed fix: Jede Transaktion erzeugt <b>Outputs</b>: Bitcoin-Beträge, die jeweils an eine Ausgabebedingung gebunden sind und von späteren Transaktionen ausgegeben werden können (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">ein Output ist nicht dasselbe wie eine Zahlung</a>).
- **F3** (critical, segment 29): “Wir nehmen sie … nie vor” does not clearly identify the linking as the action the authors never perform; “sie” can refer to “unabhängige Stützung.” Also, “börsennotiert” and “nicht börsennotiert” make stock-exchange listing the dividing line, although publicly traded shares need not be exchange-listed.  
  Proposed fix: Externe Belege können die Informationen aus der Blockchain manchmal ergänzen. So können uns die Angaben, die ein Unternehmen mit öffentlich handelbaren Anteilen selbst offenlegt, zeigen, was es hält. Solche Belege bestimmten Aktivitäten auf der Blockchain zuzuordnen, erfordert jedoch unabhängige Anhaltspunkte für die Zuordnung und ist möglicherweise nicht möglich. Bei Privatpersonen oder Unternehmen ohne öffentlich handelbare Anteile nehmen wir eine solche Zuordnung nie vor.
- **F4** (major, segment 33): “Baute dann die gesamte Chain neu auf” can suggest that the study built the blockchain anew. In context, it reconstructed the chain from the existing record to measure historical coin stocks.  
  Proposed fix: Diese Studie nutzte für die explorative Analyse eine 1-%-Stichprobe und rekonstruierte anschließend die gesamte Blockchain, um für jeden Quartalsbeginn jeden zu diesem Zeitpunkt vorhandenen Coin ab 1.000 sats zu erfassen.
- **F5** (major, segment 36): “Ihre Prüfung an ruhigen Tagen” can mean that the check was performed on calm days, rather than that it examines calm days. “Tageshoch und Tagestief” also leaves implicit that the check uses the high and low for each day.  
  Proposed fix: Für die Prüfung der ruhigen Tage verwendet sie für jeden Tag den Höchst- und den Tiefstkurs einer Börse.
- **F6** (major, segment 38): “Mit der Kennzeichnung … neben den Kennzeichnungen” can be read as saying that all three labels are applied to the same claim. The English identifies the label for claims based on outside data and names the other labels alongside it.  
  Proposed fix: Was wir tun: Wir nutzen externe Daten nur, wenn sie wesentlich zur Beantwortung einer Frage zu Bitcoin beitragen, und dokumentieren ihre Quelle und Lizenz. Jede Aussage, die auf diesen Daten beruht, erhält die Kennzeichnung <b>externer Datensatz</b>. Zu den Kennzeichnungen gehören außerdem <b>Node-Daten</b> und <b>Proxy</b> (ein indirektes Maß, mit dem sich auf Verhalten schließen lässt).

## Could not verify

Nothing listed.

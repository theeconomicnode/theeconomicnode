# Translation review: /de/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d24741cc7a127eb598476e24286853f291aed037ce5e0572d8b79b92b186e1bd`; 9804 tokens in, 6666 out; about $0.04.

## Verdict

Only after the fixes below. The translation omits a step in the study-design process, obscures the treatment of chance and missed detections in a reported result, and changes the meaning of several methodological limits and disclosures.

## Findings

- **F1** (major, segment 2): “wie wir sie nutzen” omits that the framework is used before designing a study. “Vierer-Karte” also fails to make clear that this is a framework with four categories.  
  Proposed fix: Eine Übersicht mit vier Kategorien dazu, was sich anhand von Bitcoins öffentlichem Register beantworten lässt und was nicht, wie wir diese Einteilung vor der Planung einer Studie nutzen und wie Sie sie auf jede On-Chain-Aussage anwenden können.
- **F2** (major, segment 15): In “sie mit bestimmter On-Chain-Aktivität zu verknüpfen,” “sie” can refer to the sources rather than to the evidence they provide. It is the evidence that must be independently tied to specific activity.  
  Proposed fix: Nicht anhand der Blockchain. Externe Quellen können zusätzliche Belege liefern. Um diese Belege konkreten On-Chain-Aktivitäten zuzuordnen, braucht es unabhängige Belege für die Zuordnung. Eine solche Zuordnung ist möglicherweise nicht möglich.
- **F3** (major, segment 28): In “eine Chain-Messgröße sie zu beantworten scheint,” the pronoun points to “Grenzen,” making it sound as though a measure answers a limit. The apparent answers are to the questions subject to those limits.  
  Proposed fix: Manche dieser Grenzen sind leicht zu übersehen, weil eine Messgröße aus Blockchain-Daten die betreffende Frage scheinbar beantwortet.
- **F4** (critical, segment 29): “geschieht nie für Privatpersonen oder private Unternehmen” can mean the work is never done on their behalf. The disclosure is that the authors never make such a link in cases involving those parties. In contrast to “börsennotiertes Unternehmen,” “private Unternehmen” can also be misread as private-sector companies, including listed ones.  
  Proposed fix: Doch um solche Belege konkreten Aktivitäten auf der Blockchain zuzuordnen, braucht es unabhängige Belege für die Zuordnung. Eine solche Zuordnung ist möglicherweise nicht möglich. Bei Privatpersonen oder nicht börsennotierten Unternehmen nehmen wir sie nie vor.
- **F5** (major, segment 30): “schätzen nie an ihr vorbei” obscures the methodological rule: the authors never use estimates to get around this limit.  
  Proposed fix: Wir benennen diese Grenze im Abschnitt „Was sie nicht zeigt“ der Studie und versuchen nie, sie durch Schätzungen zu umgehen.
- **F6** (critical, segment 33): “um zu Beginn jedes Quartals jeden vorhandenen Coin … zu messen” reads as a schedule for when the researchers took measurements. The start of each quarter is the reference date for which coins were in the stock. “baute … die gesamte Chain neu auf” also makes a reconstruction sound like rebuilding the blockchain itself.  
  Proposed fix: Diese Studie nutzte zur Exploration eine Stichprobe von 1 % und rekonstruierte anschließend die gesamte Blockchain, um für jeden Quartalsbeginn alle zu diesem Zeitpunkt vorhandenen Coins mit mindestens 1.000 sats zu erfassen.
- **F7** (major, segment 33): “[Preist jemand in Bitcoin?]” does not clearly convey that the study asks whether anyone sets prices in bitcoin. In German, “preisen” ordinarily means “to praise.”  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Legt jemand Preise in Bitcoin fest?]
- **F8** (major, segment 38): “kennzeichnen jede Aussage … als externen Datensatz” reads as classifying a claim as a dataset. The bold term is a label for claims that rely on an external dataset.  
  Proposed fix: Was wir tun: Wir nutzen externe Daten nur, wenn sie bei der Beantwortung einer Frage zu Bitcoin wesentlich weiterhelfen. Wir dokumentieren ihre Quelle und Lizenz und versehen jede Aussage, die darauf beruht, mit der Kennzeichnung <b>Externer Datensatz</b>. Daneben verwenden wir die Kennzeichnungen <b>Node-Daten</b> und <b>Proxy</b> (ein indirektes Maß, mit dem auf Verhalten geschlossen wird).
- **F9** (major, segment 40): “[Preist jemand in Bitcoin?]” again obscures the cited study's question about setting prices in bitcoin.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Legt jemand Preise in Bitcoin fest?]
- **F10** (critical, segment 40): “abzüglich des Zufalls” does not say what was subtracted. The reported share is net of the share expected by chance.  
  Proposed fix: An den ruhigsten Tagen 2025 waren 5,5 % der kleinen Outputs in Dollar rund (nach Abzug des zufallsbedingt erwarteten Anteils); an den volatilsten Tagen waren es 1,2 %.
- **F11** (critical, segment 40): “übersehene Erkennung” is not a failure to detect a round amount. The English attributes part of the gap to round amounts going undetected and part to a difference in activity.  
  Proposed fix: Ein Teil dieses Unterschieds geht darauf zurück, dass runde Dollarbeträge nicht erkannt wurden, und ein Teil auf Unterschiede in der Aktivität. Denn an volatilen Tagen stieg auch der Anteil der kleinen Outputs mit in Bitcoin runden Beträgen.
- **F12** (major, segment 41): “was eine bessere Messung klären würde” says what an improved measurement would clarify. The English says the authors identify which improved measurement would settle the question.  
  Proposed fix: Wir geben das Ergebnis zusammen mit der zugehörigen Unsicherheit an, benennen, welche bessere Messung die Frage klären würde, und lassen sie offen, statt eine Antwort zu geben, die die Daten nicht stützen.
- **F13** (critical, segment 43): “behauptet” reduces a reasoned case for a limit to a bare assertion. The English distinguishes a limit that can be supported by reasoning from one that can be demonstrated.  
  Proposed fix: Eine Grenze lässt sich argumentativ begründen oder nachweisen.
- **F14** (major, segment 43): “die Messgröße an synthetischen Daten laufen lässt, deren wahre Antwort bekannt ist” obscures the validation step. The measure is applied to synthetic data for which the correct answer to the question is known.  
  Proposed fix: Manche Grenzen lassen sich anhand von Daten nachweisen, etwa indem man das Messverfahren auf synthetische Daten anwendet, bei denen die richtige Antwort bekannt ist, oder indem man eine Stichprobe mit der vollständigen Blockchain vergleicht.
- **F15** (major, segment 44): “Am Beispiel einer Aussage” announces a single example rather than inviting readers to apply the method to a claim.  
  Proposed fix: Probieren Sie es an einer Aussage aus
- **F16** (major, segment 48): “Das vorangegangene Bieten braucht archivierte Mempool-Daten” makes the bidding itself sound dependent on the archive, rather than its retrospective analysis. “die Panik ist eine Absicht” then treats panic as a deliberate intention rather than classifying the claim about panic as a claim about users' motives.  
  Proposed fix: Um die vorangegangenen Gebote zu untersuchen, braucht man archivierte Mempool-Daten (die dritte Art). Ob die Nutzer aus Panik handelten, ist eine Frage nach ihren Beweggründen (die erste Art).
- **F17** (major, segment 63): “Mit jeder Publikation … aufgeführt” can be read as saying the note is listed again with each publication. The English says the note is listed alongside all the other publications.  
  Proposed fix: Zusammen mit allen anderen Publikationen im <a href="/research/#methods-notes">Forschungsregister</a> aufgeführt

## Could not verify

Nothing listed.

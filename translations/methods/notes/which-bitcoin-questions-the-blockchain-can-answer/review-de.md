# Translation review: /de/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6076dcce9cc30fb4a6edb35613c8cd334d0eeefb7f56c26995238bcfa70891b5`; 9897 tokens in, 6242 out; about $0.04.

## Verdict

Only after the fixes below. The description blurs when the authors use the framework and leaves out its use by readers. The translation also broadens a stated exclusion and makes two evidentiary requirements less clear.

## Findings

- **F1** (major, segment 2): "wie wir sie vor Studien nutzen und auf jede On-Chain-Aussage anwenden" replaces "before designing a study" with the less precise "before studies" and makes applying the framework sound like something the authors do, rather than something the reader is shown how to do.  
  Proposed fix: Eine Übersicht mit vier Kategorien dazu, was sich anhand von Bitcoins öffentlichem Register beantworten lässt und was nicht, wie wir diese Einteilung nutzen, bevor wir eine Studie entwerfen, und wie Sie sie auf jede On-Chain-Aussage anwenden können.
- **F2** (critical, segment 29): "börsennotierten" and "nicht börsennotierten" make stock-exchange listing the dividing line. That is narrower than "public company" and broadens the stated exclusion for "private companies" to cover companies whose shares are publicly traded without an exchange listing.  
  Proposed fix: Replace "eines börsennotierten Unternehmens" with "eines Unternehmens mit öffentlich gehandelten Anteilen" and "nicht börsennotierten Unternehmen" with "Unternehmen, deren Anteile nicht öffentlich gehandelt werden".
- **F3** (major, segment 29): "braucht unabhängige Stützung" does not clearly convey that the link between the outside evidence and the specific on-chain activity must itself have independent evidentiary support.  
  Proposed fix: Doch um solche Belege einer bestimmten Aktivität auf der Blockchain zuzuordnen, braucht es unabhängige Belege für diese Zuordnung. Eine solche Zuordnung ist möglicherweise nicht möglich.
- **F4** (major, segment 41): "mit der anhängenden Unsicherheit" is an unclear literal rendering. The English says that the uncertainty is reported alongside the result.  
  Proposed fix: Wir geben das Ergebnis zusammen mit der damit verbundenen Unsicherheit an
- **F5** (major, segment 47): "braucht unabhängige Stützung" obscures the distinction between outside sources adding evidence and independent evidence being needed to link those sources to specific blockchain records.  
  Proposed fix: Externe Quellen wie Umfragen oder Handelsvolumen können zusätzliche Belege liefern. Um solche Quellen mit bestimmten Einträgen in der Blockchain zu verknüpfen, braucht es jedoch unabhängige Belege für diese Verknüpfung, und sie ist oft nicht möglich.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 30, 35, 38, 42, 55, 61, 62, 70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The title and its repeated forms should preserve the question about what the record can answer. The text also needs the first-use explanations for Coins and ausgegeben, and several methodological passages need more precise wording.

- **F6** (major, segment 1): „Welche Bitcoin-Fragen beantwortet das öffentliche Register?“ asks what the register answers, rather than what can be answered from it. As a standalone title, „das öffentliche Register“ also leaves its connection to Bitcoin implicit.  
  Proposed fix: Welche Fragen zu Bitcoin lassen sich anhand seines öffentlichen Registers beantworten?
- **F7** (major, segment 4): „beantwortet“ drops the distinction between what the public record answers and what it can answer. Use the same wording as in the title.  
  Proposed fix: Welche Fragen zu Bitcoin lassen sich anhand seines öffentlichen Registers beantworten?
- **F8** (major, segment 5): „Coins“ is not explained at first use. A general reader could take it to mean whole bitcoins or separate currencies rather than separate pieces of bitcoin of any size.  
  Proposed fix: Geht es in der Aussage um Coins (einzelne Stücke Bitcoin beliebiger Größe) und Transaktionen oder um Menschen?
- **F9** (major, segment 6): At its first use, „ausgegeben“ can be read as meaning paid to someone. The record answers the question about movements, not necessarily payments.  
  Proposed fix: <b>Zum Beispiel:</b> „Wie oft wird Bitcoin ausgegeben?“ lässt sich aus dem Register beantworten. „Ausgegeben“ bedeutet hier: bewegt, nicht unbedingt als Zahlung. „Wie viele Menschen nutzen Bitcoin?“ lässt sich nicht beantworten, weil das Register Transaktionen und Beträge verzeichnet, nicht Menschen.
- **F10** (major, segment 30): „als beantworte sie die Frage“ points to a single unspecified question, although the passage concerns several limits and the different questions that a blockchain measure may appear to answer.  
  Proposed fix: Manche dieser Grenzen sind leicht zu übersehen, weil eine Messgröße aus der Blockchain den Eindruck erwecken kann, die jeweilige Frage zu beantworten.
- **F11** (critical, segment 35): „der Auszug der Studie“ can mean an excerpt from the publication. The limitation is that the data extract used for the study lacks the data needed for the test, not that a portion of the write-up omits them.  
  Proposed fix: braucht Daten, die der für die Studie verwendete Datenauszug nicht enthält, sodass dieser Teil der Frage bis zu einem späteren Scan ungetestet bleibt.
- **F12** (major, segment 38): „ihre Prüfung an ruhigen Tagen“ reads as a claim about when the researchers ran the check. The English identifies what the check examines: days with little price movement.  
  Proposed fix: Für die Prüfung der Tage mit geringen Kursschwankungen verwendet die Studie für jeden Tag den Höchst- und Tiefstkurs einer Börse.
- **F13** (major, segment 42): „als runder Dollarbetrag festgelegt“ replaces the act of entering a round dollar amount with setting the amount. The example is about how a payment entered that way can be missed when it is matched to the closing price.  
  Proposed fix: sodass eine Zahlung, die als runder Dollarbetrag eingegeben wurde, übersehen werden kann, wenn sich der Preis innerhalb des Tages stark bewegt.
- **F14** (major, segment 70): The translated citation title repeats „beantwortet“, which drops the source title’s distinction between what the record answers and what can be answered from it. The bracketed title should match the corrected page title.  
  Proposed fix: The Economic Node (2026). Which Bitcoin questions can the public record answer? [Welche Fragen zu Bitcoin lassen sich anhand seines öffentlichen Registers beantworten?]. Methodennotiz. https://theeconomicnode.com/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

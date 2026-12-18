# Translation review: /de/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `5fa29f8f3a223cb3af45ef5abad27048cf60d43849368872d5b49bf24890f291`; 9193 tokens in, 4164 out; about $0.03.

## Verdict

Only after the fixes below. The German drops the requirement that answers stay faithful to the study, obscures the privacy disclosure in two places, and leaves a key condition for the confirmatory label ambiguous.

## Findings

- **F1** (major, segment 1): “Über unsere Studien” omits “any,” which tells readers they can choose whichever study they want.  
  Proposed fix: Mit einer KI über eine beliebige unserer Studien sprechen
- **F2** (critical, segment 2): The description ends at “eigene Entdeckungen” and omits the requirement to keep the AI's answers true to the study.  
  Proposed fix: Nutzen Sie eine KI, um sich eine Bitcoin-Studie so erklären zu lassen, wie es für Sie passt, Fragen zu stellen, die Daten der Studie zu erkunden und nach eigenen Entdeckungen zu suchen. Die Antworten sollen dabei dem Inhalt der Studie treu bleiben.
- **F3** (major, segment 4): The repeated heading “über unsere Studien” again omits the reader's choice of any individual study.  
  Proposed fix: Mit einer KI über eine beliebige unserer Studien sprechen
- **F4** (major, segment 5): “In Ihren eigenen Worten” suggests using the reader's own wording, rather than tailoring the explanation to the reader. “Die die Seite nicht beantwortet hat” drops “for you,” and “nach eigenen Mustern” can suggest looking for the reader's own patterns rather than looking for patterns independently.  
  Proposed fix: Lassen Sie sich die Studie so erklären, wie es für Sie passt, stellen Sie die Fragen, die die Seite für Sie offenlässt, gehen Sie den Daten auf den Grund und suchen Sie selbst nach Mustern.
- **F5** (critical, segment 14): “Über uns gesendet” can mean that information about the publisher is sent. The disclosure says nothing is sent through the publisher as an intermediary.  
  Proposed fix: Es wird nichts an uns gesendet, und nichts wird über uns weitergeleitet.
- **F6** (major, segment 17): “Does anyone price in bitcoin?” is left without the required bracketed German translation for a cited page from The Economic Node.  
  Proposed fix: Für <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Setzt jemand Preise in Bitcoin fest?] ist es <a href="/research/does-anyone-price-in-bitcoin/ai-context.md">does-anyone-price-in-bitcoin/ai-context.md</a>.
- **F7** (major, segment 20): “Einen Link dorthin auf der Seite” can place the link on the study page. The context file contains the link, and the link points to the finding on that page.  
  Proposed fix: und einen Link zur entsprechenden Stelle auf der Studienseite.
- **F8** (critical, segment 22): In “eine Vorhersage und Entscheidungsregeln, die festgelegt wurden,” the relative clause can apply to the decision rules alone. The English requires both the prediction and the decision rules to be specified before the confirming test is run.  
  Proposed fix: <b>Konfirmatorisch</b> bedeutet: Der Befund wurde anhand einer Vorhersage und nach Entscheidungsregeln geprüft. Sowohl die Vorhersage als auch die Entscheidungsregeln wurden vor der Durchführung des Bestätigungstests festgelegt.
- **F9** (major, segment 31): “Beide Schaltflächen kopieren den Prompt auch, wenn das Feld also leer öffnet” can be read as making the copying conditional on the field opening empty. Both buttons copy the prompt regardless; only the instruction to paste it is conditional.  
  Proposed fix: Beide Schaltflächen kopieren den Prompt zusätzlich. Falls das Eingabefeld beim Öffnen leer ist, fügen Sie den Prompt ein.
- **F10** (critical, segment 31): “Über uns gesendet” again fails to say clearly that nothing passes through the publisher.  
  Proposed fix: Es wird nichts an uns gesendet, und nichts wird über uns weitergeleitet: Die Schaltflächen sind gewöhnliche Links, und das Gespräch findet vollständig in Ihrem Assistenten statt.
- **F11** (major, segment 48): “Sich daran zu halten” may mean following instructions in the files. “Stay within them” tells the assistant to limit its answers to their contents.  
  Proposed fix: Beide funktionieren wie die Kontextdatei: Hängen Sie die Dateien an oder verlinken Sie sie und bitten Sie den Assistenten, seine Antworten auf deren Inhalt zu beschränken.
- **F12** (major, segment 50): “Widersprechen Sie ihr” reads as a general invitation to disagree rather than an invitation to raise a challenge through the linked channel. The glossary calls this an “Einspruch.”  
  Proposed fix: Wenn Sie meinen, die Studie selbst sei falsch, <a href="/challenge/">erheben Sie Einspruch gegen die Studie</a>.
- **F13** (major, segment 61): “Mit jeder Publikation” can suggest that the note is listed for each publication. The note is listed alongside all the other publications in the register.  
  Proposed fix: Zusammen mit allen anderen Publikationen im <a href="/research/#methods-notes">Forschungsregister</a> aufgeführt
- **F14** (major, segment 63): The citation lacks the required bracketed German translation of its English title and leaves the publication type as “Methods note” instead of the glossary term “Methodennotiz.”  
  Proposed fix: The Economic Node (2026). Chat with an AI about any of our studies [Mit einer KI über eine beliebige unserer Studien sprechen]. Methodennotiz. https://theeconomicnode.com/methods/notes/asking-an-ai-about-a-study/

## Could not verify

- The script and the example answer referred to in segments 43–46 were not supplied, so their text and the example's sentence-by-sentence attribution could not be checked.

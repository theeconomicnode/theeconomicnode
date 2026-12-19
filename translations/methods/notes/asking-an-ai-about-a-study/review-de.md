# Translation review: /de/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8c701fb2f204332140a6ca8ae4d5b57270a1cf3cd60de71fbdefeb8cb3368a4e`; 9623 tokens in, 4682 out; about $0.03.

## Verdict

Only after the fixes below. The description omits the option to tailor the explanation, and several instructions leave the reader unclear about what to try, what to investigate, where a link leads, or what the number check flags.

## Findings

- **F1** (major, segment 2): “Bitcoin-Studie mit einer KI erklären lassen” omits “your way,” the option to have the explanation tailored to the reader. “Daten erkunden” also leaves implicit that the data are from that study.  
  Proposed fix: Lassen Sie sich eine Bitcoin-Studie von einer KI so erklären, wie es für Sie passt. Stellen Sie Fragen, erkunden Sie die Daten der Studie und suchen Sie nach eigenen Entdeckungen. Achten Sie dabei darauf, dass die Antworten mit der Studie übereinstimmen.
- **F2** (major, segment 8): “Gehen Sie weiter” can read as an instruction to proceed to the next step rather than to explore the study in more depth. After “Senden Sie die angezeigte Nachricht,” “eine davon” also lacks a clear referent: it means one of the prompts that follow.  
  Proposed fix: Replace “und gehen Sie weiter, wann immer Sie möchten” with “und steigen Sie tiefer ein, wann immer Sie möchten.” Replace “Senden Sie die angezeigte Nachricht und probieren Sie dann eine davon:” with “Senden Sie die angezeigte Nachricht und probieren Sie dann eine der folgenden Eingaben aus:”
- **F3** (major, segment 17): “Etwas zu suchen, das die Studie nicht getestet hat, etwa ein anderes Jahr” reads as looking for another year or another way of counting, rather than using those alternatives to explore something the study did not test.  
  Proposed fix: Bitten Sie den Assistenten, etwas zu untersuchen, das die Studie nicht geprüft hat, etwa Daten aus einem anderen Jahr, Outputs einer anderen Größe oder eine andere Zählweise.
- **F4** (major, segment 25): “Ein Link darauf auf der Seite” can place the link itself on the study page. The context file contains the link, and its destination is the finding on the study page.  
  Proposed fix: Replace “und ein Link darauf auf der Seite” with “sowie ein Link zur entsprechenden Stelle auf der Studienseite”.
- **F5** (major, segment 48): In “jede Zahl einer Antwort auf, die nirgends in der Kontextdatei der Studie vorkommt,” the relative clause can modify “Antwort” rather than “Zahl.” The script checks whether each number appears in the file, not whether the answer does.  
  Proposed fix: Replace “listet jede Zahl einer Antwort auf, die nirgends in der Kontextdatei der Studie vorkommt” with “listet aus einer Antwort alle Zahlen auf, die nirgends in der Kontextdatei der Studie vorkommen”.

## Could not verify

- The Python script and the example answer referred to in segments 48–50 are not included, so their preservation could not be checked.

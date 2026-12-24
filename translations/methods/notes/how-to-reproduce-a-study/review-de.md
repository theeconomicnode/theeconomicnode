# Translation review: /de/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `92ad2f1b7f6b5b754e562fe511a54ef2f607e358ad9d516fda5d7c4d93b915c7`; 15540 tokens in, 2445 out; about $0.06.

## Verdict

Only after the fixes below. The translation needs to clarify what readers compare, keep the description’s claim specifically about trust in the published numbers, and distinguish how a study’s results were produced from how the study is structured.

## Findings

- **F1** (major, segment 2): “Glauben müssen Sie uns nichts” broadens the English from not having to take the numbers on trust to not having to believe anything the authors say. The standalone description also ends with “und vergleichen” without making clear what readers compare.  
  Proposed fix: Sie müssen unseren Zahlen nicht einfach vertrauen: So erstellen Sie aus den veröffentlichten Daten und dem veröffentlichten Code einer Bitcoin-Studie jede Tabelle und jedes Diagramm neu und vergleichen Ihre Ergebnisse mit den veröffentlichten Fassungen.
- **F2** (major, segment 5): “ob Tabellen und Diagramme übereinstimmen” can be read as checking whether the tables and charts agree with each other. The English means checking whether the regenerated tables and charts match the published ones.  
  Proposed fix: Vertrauen Sie unseren Zahlen nicht einfach: Rechnen Sie sie selbst nach. Jede Studie stellt ihre Daten und ihren Code bereit. Wer den Code ausführt, kann prüfen, ob die so erzeugten Tabellen und Diagramme mit den veröffentlichten Fassungen übereinstimmen. Zum Lesen einer Studie müssen Sie das nicht tun.
- **F3** (major, segment 10): “die ein paar Computerbefehle ausführen können” describes ability alone. The English says the guide is for readers who feel comfortable running those commands.  
  Proposed fix: <b>Dieser Leitfaden richtet sich an Leserinnen und Leser, die sich zutrauen, ein paar Computerbefehle auszuführen.</b>
- **F4** (major, segment 10): “wie eine Studie aufgebaut wurde” suggests the study’s structure or design. In context, “how a study was built” refers to how its published results were produced.  
  Proposed fix: Sie müssen nichts ausführen, um nachzuvollziehen, wie die Ergebnisse einer Studie erzeugt wurden:

## Could not verify

- Whether the bracketed German titles match the titles used on the linked pages; those pages were not supplied.

# Translation review: /de/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c4e1577aad5ce1b7972d6581e6ce3cf04b47313302832135ddfc65e0de5a3e8d`; 15538 tokens in, 3380 out; about $0.06.

## Verdict

Only after the fixes below. The description broadens the claim about trusting the numbers, and the body needs to clarify what readers compare, whom the guide is for, and what access is needed to rerun the price-data check.

## Findings

- **F1** (major, segment 2): “Glauben müssen Sie uns nichts” broadens a specific point about not having to take the published numbers on trust into a statement about everything the publisher says. The standalone description also leaves “und vergleichen” without a clear comparison target.  
  Proposed fix: Sie müssen unseren Zahlen nicht einfach vertrauen: So können Sie aus den veröffentlichten Daten und dem veröffentlichten Code einer Bitcoin-Studie jede Tabelle und jede Grafik neu erstellen und mit der veröffentlichten Fassung vergleichen.
- **F2** (major, segment 5): “Bauen Sie sie nach” is an unclear instruction when “sie” refers to numbers. The wording “ob Tabellen und Diagramme übereinstimmen” can then be read as asking whether the tables agree with the charts, rather than whether the rebuilt files match the published ones.  
  Proposed fix: Vertrauen Sie unseren Zahlen nicht einfach: Berechnen Sie sie selbst nach. Jede Studie stellt ihre Daten und ihren Code bereit. Alle können den Code ausführen und prüfen, ob die neu erstellten Tabellen und Diagramme mit den veröffentlichten Fassungen übereinstimmen.
- **F3** (major, segment 10): “die ein paar Computerbefehle ausführen können” describes readers who are able to run commands. The English describes readers who already feel comfortable doing so.  
  Proposed fix: <b>Dieser Leitfaden richtet sich an Leserinnen und Leser, die mit der Eingabe einiger Computerbefehle vertraut sind.</b>
- **F4** (major, segment 27): “jeder, der diese Reihe besitzt” can imply that readers must own the price series or have a copy of it. The English requires access to the series, not ownership.  
  Proposed fix: sodass alle, die Zugriff auf diese Reihe haben, die Prüfung erneut ausführen können.

## Could not verify

- The official titles and approved German title translations of the linked AI and timestamping notes are not included, so their bracketed titles could not be checked against those pages.
- The script and sample output introduced in segments 20 and 21 are not included in the supplied segments.

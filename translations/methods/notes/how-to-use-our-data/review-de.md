# Translation review: /de/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f871de46dfc5df7d31b65c869d00109e151f06307b9a285f940d8c8b7576c6a4`; 16341 tokens in, 4399 out; about $0.08.

## Verdict

Only after the fixes below. The German description leaves out that the finding was published, the spreadsheet directions can be read as calling for one total instead of three, and the note needs the first-use definitions required by the glossary.

## Findings

- **F1** (major, segment 2): “Daten laden” does not clearly say to download the study’s data, and “einen Befund” omits that the finding was published.  
  Proposed fix: Sehen Sie sich die Zahlen hinter einer Bitcoin-Studie selbst an: Laden Sie die Daten der Studie herunter, rechnen Sie einen veröffentlichten Befund in wenigen Zeilen nach und gehen Sie eigenen Fragen nach.
- **F2** (major, segment 5): “Zur freien Nutzung für jeden Zweck zum Download bereit” says the data can be used freely but does not clearly say that downloading it is free of charge.  
  Proposed fix: Sie können die Daten kostenlos herunterladen und für jeden Zweck nutzen.
- **F3** (major, segment 6): “Addieren Sie drei Spalten” can mean adding the columns together rather than totaling each separately. “Rechnen Sie eine kleine Formel” does not clearly convey the simple calculation that follows.  
  Proposed fix: Wählen Sie in einer Tabellenkalkulation die Zeilen von 2025 für kleine Beträge aus, bilden Sie für jede der drei Spalten eine eigene Summe und führen Sie eine kurze Rechnung aus. So kommen Sie auf 3,9 %, dieselbe Zahl, die die Studie nennt.
- **F4** (major, segment 12): “Summieren Sie die Spalten” can be read as combining the columns. The next calculation needs a separate total for each.  
  Proposed fix: Bilden Sie für jede der Spalten <code>n</code>, <code>usd_near</code> und <code>usd_bg</code> jeweils die Summe.
- **F5** (major, segment 13): “Dieser Coins” is the first use of “Coin” and lacks the required gloss. A reader could take the percentage to refer to whole bitcoins rather than to separate pieces of bitcoin of any size.  
  Proposed fix: Berechnen Sie (<code>usd_near</code> minus die Hälfte von <code>usd_bg</code>) geteilt durch <code>n</code>. Sie sollten 3,9 % erhalten: Das ist der um zufällige Treffer bereinigte Anteil der betrachteten Coins (einzelner Bitcoin-Stücke beliebiger Größe) mit einem runden Betrag in US-Dollar. Die Studie nennt denselben Wert.
- **F6** (major, segment 25): “10.000 sats” is the first use of “sats”, but the unit is left undefined.  
  Proposed fix: Die Spalten <code>btc_round_*</code> schließen einander aus: Ein Output wird nur einmal gezählt, und zwar bei seiner größten runden Einheit. Ein sat ist der hundertmillionste Teil eines Bitcoin. Für „Vielfaches von 10.000 sats“ werden die Spalten ab 10.000 aufwärts summiert; für „Vielfaches von 1.000 sats“ kommt <code>btc_round_1000</code> hinzu.
- **F7** (major, segment 29): “Nach Abzug des Zufalls” does not clearly state what was adjusted. The 3.9% share is corrected for matches expected by chance; the individual dollar amounts are not adjusted.  
  Proposed fix: Der erste Befund der Studie lautet: „Unter den kleinen Outputs (unter 100 $) in einfachen Transaktionen im Jahr 2025 lag der um zufällige Treffer bereinigte Anteil mit einem runden Betrag in US-Dollar bei 3,9 %; 2,0 % waren Vielfache von 10.000 sats.“
- **F8** (major, segment 39): “Einzeilige Importanweisungen” can be read as one-line written directions. The English says the README provides the one-line imports themselves.  
  Proposed fix: Die README enthält außerdem fertige Einzeiler, mit denen sich die Daten in Tabellenkalkulationsprogramme importieren lassen.
- **F9** (major, segment 44): “Die Grenzen gelten auch für die Daten” says that the limits apply to the source data. The English heading says those limits carry over to work done with the data.  
  Proposed fix: <b>Die Einschränkungen gelten auch für Auswertungen dieser Daten.</b>
- **F10** (major, segment 44): The Lightning gloss introduces “Blockchain” at its first use on the page without explaining it.  
  Proposed fix: Die Tabelle zählt Outputs, einschließlich Wechselgeld, bewertet sie zum jeweiligen Tagesschlusskurs und erfasst keine Zahlungen über Lightning (ein Zahlungsnetz außerhalb der Blockchain, des öffentlichen Transaktionsregisters von Bitcoin) oder innerhalb von Verwahrkonten.
- **F11** (major, segment 47): “Ihre Datendatei” can be read as the reader’s file in a guide that addresses the reader as “Sie”. “Its data file” refers to the linked study.  
  Proposed fix: In jedem Beispiel auf dieser Seite wird die Datendatei dieser Studie verwendet.

## Could not verify

- Whether “Was die Studie nicht zeigt” in segment 44 exactly matches the heading on the German study page; that heading was not supplied.
- Whether the bracketed German titles match the titles on the linked German pages, and whether the English link text in segment 41 is the exact title of the linked note.
- Preservation of the Python, DuckDB and R example blocks, which were not included in the supplied segments.

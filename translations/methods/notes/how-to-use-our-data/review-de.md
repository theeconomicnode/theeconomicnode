# Translation review: /de/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0ccb3b3658da7aac0914c380f0bde5f551fa30b5d942ef59fe679813bb66ae52`; 8359 tokens in, 2159 out; about $0.02.

## Verdict

Only after the fixes below. The translation should preserve the stated limits of what the data can observe and clarify the instructions on spreadsheet imports and dataset citation.

## Findings

- **F1** (major, segment 32): „einzeilige Importe für Tabellenkalkulationen“ can be read as imports of single rows. The English means the README provides one-line instructions for importing the data into spreadsheets.  
  Proposed fix: Die README enthält außerdem einzeilige Importanweisungen für Tabellenkalkulationsprogramme.
- **F2** (critical, segment 37): „erfasst weder Zahlungen über Lightning noch Zahlungen über Verwahrdienste“ says the table does not record these payments. It drops the explicit limitation in „cannot see“: the table cannot observe them.  
  Proposed fix: Die Tabelle zählt Outputs, Wechselgeld eingeschlossen, bewertet sie zum täglichen Schlusskurs und kann weder Zahlungen über Lightning noch Zahlungen über Verwahrdienste erfassen.
- **F3** (major, segment 38): „Arbeiten zitieren, die auf den Daten aufbauen“ suggests that the section explains how to cite work based on the data. The following paragraph instead explains how to cite the dataset in your own work.  
  Proposed fix: Den Datensatz in eigenen Arbeiten zitieren

## Could not verify

- The code examples introduced by the Python, DuckDB SQL, and R sections are not included in the supplied segments, so their unchanged reproduction could not be checked.

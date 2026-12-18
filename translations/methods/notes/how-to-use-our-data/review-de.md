# Translation review: /de/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c6bd976314968fec08cf6a6c05edd9ae2b2cc6f60bd7945ccae88d61cdc55c2b`; 8273 tokens in, 4069 out; about $0.03.

## Verdict

Only after the fixes below. The German can be published as a labelled translation once it states the 10,000-sats finding unambiguously, preserves the limits of what the table captures, and corrects the references and instructions identified below.

## Findings

- **F1** (major, segment 5): The citation gives only “Does anyone price in bitcoin?”. The glossary requires the German title in square brackets after the English title when citing one of the project's own pages.  
  Proposed fix: Als Beispiel dient unsere Studie <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Setzt jemand Preise in Bitcoin fest?].
- **F2** (major, segment 9): The citation again gives only “Does anyone price in bitcoin?”, omitting the required bracketed German title.  
  Proposed fix: Für <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Setzt jemand Preise in Bitcoin fest?] enthält dieser Ordner:
- **F3** (major, segment 12): “Die Spaltentypen und ihre Bedeutung” makes “ihre Bedeutung” refer to the types. The file describes both the data type and the meaning of each column.  
  Proposed fix: damit Software die Datentypen und die Bedeutung der Spalten auslesen kann;
- **F4** (critical, segment 22): “Rund auf 10.000 sats” can be read as an amount of about 10,000 sats or as a value rounded to that amount. The finding counts exact multiples of 10,000 sats, as defined in segment 18. “Nach Abzug des Zufalls” should also make clear that the chance contribution is subtracted from the dollar-roundness share.  
  Proposed fix: Befund F1 der Studie lautet: „Von den kleinen Outputs (unter 100 $) in einfachen Transaktionen im Jahr 2025 waren 3,9 % in Dollar rund (um den Zufallsanteil bereinigt), und 2,0 % waren Vielfache von 10.000 sats.“
- **F5** (major, segment 34): “Sobald die veröffentlichte Zahl stimmt” makes the condition sound like a judgment that the published number is correct. The instruction is to proceed once the reader's calculation matches that number.  
  Proposed fix: Sobald Ihr Ergebnis mit der veröffentlichten Zahl übereinstimmt, ändern Sie jeweils nur eine Sache.
- **F6** (major, segment 34): “Wenn eine Transaktion keine Zahlung ist” replaces the English title of the linked methods note rather than following it in square brackets.  
  Proposed fix: (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [Wenn eine Transaktion keine Zahlung ist] erklärt, warum das wichtig ist).
- **F7** (major, segment 36): “Ein neuer Schnitt” does not clearly identify a new way of selecting or grouping the data. “Der Dollar erstmals vorn liegt” can sound like a statement about the currency's performance rather than about the measured share of outputs that are round in dollars.  
  Proposed fix: <b>Eine neue Auswertung nach anderen Auswahl- oder Gruppierungskriterien ist explorativ.</b> Replace “etwa die Regel für das Jahr, in dem der Dollar erstmals vorn liegt” with “etwa die Regel für das Jahr, in dem der Anteil der in Dollar runden Outputs erstmals vorn liegt”.
- **F8** (critical, segment 37): “Kann Lightning- oder Custodial-Zahlungen nicht erkennen” can mean that those payments are in the table but cannot be identified as such. The English says the table does not observe those payments.  
  Proposed fix: Die Tabelle zählt Outputs, Wechselgeld eingeschlossen, bewertet sie zum täglichen Schlusskurs und erfasst weder Zahlungen über Lightning noch Zahlungen über Verwahrdienste.
- **F9** (major, segment 38): “Das Gebaute zitieren” reads like a reference to a physical construction and obscures that the section is about citing work based on the data.  
  Proposed fix: Arbeiten zitieren, die auf den Daten aufbauen
- **F10** (major, segment 39): “Genau nachvollziehen, was Sie verwendet haben” says readers can understand or trace what was used. The English specifically says the citation lets them locate the exact dataset version.  
  Proposed fix: Wenn Sie etwas veröffentlichen, das auf den Daten aufbaut, können Ihre Leserinnen und Leser anhand der Angabe des Datensatzes und seiner Version genau die Fassung finden, die Sie verwendet haben;
- **F11** (major, segment 50): “Mit jeder Publikation” can be read as saying that the note is listed each time something is published. The register lists this note alongside all other publications.  
  Proposed fix: Zusammen mit allen anderen Publikationen im <a href="/research/#methods-notes">Forschungsregister</a> aufgeführt
- **F12** (major, segment 52): The suggested citation omits the required bracketed German translation of the page title and leaves the publication type as “Methods note” instead of the glossary term “Methodennotiz”.  
  Proposed fix: The Economic Node (2026). Explore our data yourself, with free tools [Unsere Daten selbst erkunden, mit kostenlosen Werkzeugen]. Methodennotiz. https://theeconomicnode.com/methods/notes/how-to-use-our-data/

## Could not verify

- The code examples referred to in the text were not supplied, so their translation, formatting and stated outputs could not be checked.
- The published German titles of the linked pages and the German heading corresponding to “What it doesn't show” were not supplied.

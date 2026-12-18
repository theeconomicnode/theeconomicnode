# Translation review: /de/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `15f5c1c95b6f4580acd09d9146a6b2afbaad12691445abb92bb18e4f2b63dbcd`; 7871 tokens in, 3180 out; about $0.02.

## Verdict

Only after the fixes below. The translation omits that the data and code are published in the description and leaves that condition unstated for the code in the final limitation. Several references and citation labels also need correction.

## Findings

- **F1** (critical, segment 2): “aus Daten und Code” omits that both the data and the code used to rebuild the tables and charts are the study’s published materials.  
  Proposed fix: Sie müssen unseren Zahlen nicht blind vertrauen: So erstellen Sie jede Tabelle und jede Grafik einer Bitcoin-Studie aus den veröffentlichten Daten und dem veröffentlichten Code der Studie erneut und vergleichen sie mit den veröffentlichten Fassungen.
- **F2** (major, segment 5): “Preist jemand in Bitcoin?” uses “preisen,” which ordinarily means to praise, rather than asking whether anyone sets prices in bitcoin.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Legt jemand Preise in Bitcoin fest?]
- **F3** (major, segment 10): In “Diese Notiz behandelt sie,” “sie” can refer to the immediately preceding tables and charts. The English says the note covers reproduction, the first of the three checks.  
  Proposed fix: Diese Notiz behandelt die Reproduktion.
- **F4** (major, segment 21): “eine einzige Zahl” refers to any number, but the English example specifically refers to a single count in the daily table.  
  Proposed fix: Hätte sich auch nur ein einziger Zählwert in der Tabelle geändert, wäre der Fingerabdruck völlig anders.
- **F5** (major, segment 23): “warum wir unsere Tests mit Zeitstempeln versehen” replaces the English wording of the reference to the project’s own page. The glossary requires retaining the English wording and adding the translation in brackets.  
  Proposed fix: (<a href="/methods/notes/why-we-timestamp-protocols/">why we timestamp our tests</a> [Warum wir unsere Tests mit Zeitstempeln versehen]).
- **F6** (critical, segment 30): In “aus ihren veröffentlichten Daten und ihrem Code,” only the data are identified as published. The English limits what reproduction establishes to results obtained from the published data and the published code.  
  Proposed fix: Die Reproduktion einer Studie zeigt, dass ihre veröffentlichten Ergebnisse aus ihren veröffentlichten Daten und ihrem veröffentlichten Code folgen.
- **F7** (major, segment 41): “Mit jeder Veröffentlichung” can be read as saying that the listing happens each time something is published. The English says that this note is listed alongside all the other publications.  
  Proposed fix: Zusammen mit allen anderen Veröffentlichungen im <a href="/research/#methods-notes">Forschungsregister</a> aufgeführt
- **F8** (major, segment 43): The citation retains the English title without the required bracketed German translation, and leaves the publication-type label “Methods note” in English instead of using “Methodennotiz.”  
  Proposed fix: The Economic Node (2026). Check our results yourself, on your own computer [Unsere Ergebnisse selbst prüfen, auf Ihrem eigenen Rechner]. Methodennotiz. https://theeconomicnode.com/methods/notes/how-to-reproduce-a-study/

## Could not verify

- The script introduced in segment 17 and the terminal output introduced in segment 18 were not included in the supplied segments.

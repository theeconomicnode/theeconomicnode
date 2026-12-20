# Translation review: /de/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `82dea4471baf3f5238fa74f25ba91abe620c6cd700f8ac87ed1fc4e1a5f069de`; 9626 tokens in, 2441 out; about $0.02.

## Verdict

Only after the fixes below. The translation obscures part of the subject in the standalone description and leaves two distinctions about the evidence unclear: which data were reserved for testing and when protocols were fixed or timestamped relative to the analysis.

## Findings

- **F1** (major, segment 2): In the standalone description, “Bitcoins Geldstruktur” is unclear: it can suggest the composition of a money supply rather than how Bitcoin is structured as a monetary system.  
  Proposed fix: Hier finden Sie empirische Studien zur Struktur von Bitcoin als Geldsystem, zu seinem wirtschaftlichen Verhalten, zu seinen Transaktionskosten und dazu, wie sich seine Nutzung verändert – mit Befunden, Daten und Code.
- **F2** (major, segment 8): “Vor dem Lauf” does not identify what was run, leaving unclear that the protocol was fixed before the analysis was carried out.  
  Proposed fix: Originäre empirische Befunde, geprüft anhand eines Protokolls, das vor der Durchführung der Analyse festgelegt wurde.
- **F3** (major, segment 19): “Zurückgehaltene Daten” can mean data withheld from public access. The distinction here is between data already explored and data set aside from that exploration for testing.  
  Proposed fix: <b>Die Frage und eine kurze Antwort,</b> zusammen mit dem Ergebnistyp, der angibt, ob der Test bereits untersuchte Daten oder Daten verwendete, die von der vorherigen Untersuchung ausgenommen und für den Test zurückgehalten worden waren.
- **F4** (major, segment 21): “Vor dem Lauf” leaves the event that the Bitcoin timestamp must precede unclear; “wo wir einen haben” reads as a reference to place rather than a condition on whether such a timestamp is available.  
  Proposed fix: <b>Die Methode und ihr eingefrorenes Protokoll.</b> Die Tests und die Regeln dafür, wann sie als bestanden oder nicht bestanden gelten, samt Nachweis, wann beides festgelegt wurde: sofern vorhanden, ein vor der Durchführung der Analyse gesetzter Bitcoin-Zeitstempel, andernfalls unsere interne Aufzeichnung. Die Studie gibt an, welcher Nachweis verwendet wird.
- **F5** (major, segment 29): “Ob sein Bitcoin-Zeitstempel vor oder nach dem Lauf kam” leaves the comparison point unclear. The register records whether the timestamp was set before or after the analysis was carried out.  
  Proposed fix: Unser öffentliches Hauptbuch für Protokolle führt für jedes von uns eingefrorene Protokoll den Fingerabdruck und die tatsächlichen Datumsangaben auf und vermerkt, ob der jeweilige Bitcoin-Zeitstempel vor oder nach der Durchführung der Analyse gesetzt wurde.

## Could not verify

Nothing listed.

# Translation review: /de/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `baa1ceae370c5a8eab514a2ae4bf114960237bff9c3d350c6ce5e58871aceaad`; 12997 tokens in, 3086 out; about $0.03.

## Verdict

Nur nach den unten genannten Korrekturen als gekennzeichnete Übersetzung veröffentlichen. Die Kurzbeschreibung lässt den Veröffentlichungsstatus des Befunds weg, und zwei Formulierungen im Text können den Befund beziehungsweise die untersuchte Transaktionsform missverständlich wiedergeben.

## Findings

- **F1** (major, segment 2): „Daten laden“ sagt nicht ausdrücklich, dass die Daten heruntergeladen werden. „Einen Befund“ lässt in der eigenständig verwendeten Beschreibung aus, dass der Befund bereits veröffentlicht wurde.  
  Proposed fix: Sehen Sie sich selbst die Zahlen an, auf denen eine Bitcoin-Studie beruht: Laden Sie die zugehörigen Daten herunter, reproduzieren Sie in wenigen Zeilen einen veröffentlichten Befund und gehen Sie eigenen Fragen nach.
- **F2** (major, segment 27): „Nach Abzug des Zufalls“ kann so verstanden werden, als seien einzelne zufällige Treffer erkannt und herausgerechnet worden. Gemeint ist eine Korrektur um den Anteil, der allein durch Zufall zu erwarten war.  
  Proposed fix: „nach Bereinigung um den durch Zufall zu erwartenden Anteil“
- **F3** (major, segment 39): „Bei gebündelten Transaktionen“ legt nahe, dass mehrere Transaktionen zu einem Bündel zusammengefasst wurden. Gemeint ist die Form einzelner Transaktionen, die mehrere Outputs bündeln.  
  Proposed fix: „um zu sehen, was bei Transaktionen anders ist, die mehrere Outputs bündeln“

## Could not verify

- Aus dem vorliegenden Material geht nicht hervor, wie der in Segment 42 zitierte Abschnitt „What it doesn't show“ in der deutschen Fassung der Studie überschrieben ist.

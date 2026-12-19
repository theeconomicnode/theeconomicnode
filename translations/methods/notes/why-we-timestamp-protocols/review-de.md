# Translation review: /de/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `18f4adac7102eaf371f074cd656737b305a4c0eada9b60563e7469e15038d1ef`; 9048 tokens in, 2871 out; about $0.02.

## Verdict

Only after the fixes below. The title must distinguish timestamping before the authors look at the results from timestamping before the results exist.

## Findings

- **F1** (critical, segment 1): “vor den Ergebnissen” omits “before looking at.” It implies that the tests are timestamped before the results exist, whereas the English title says they are timestamped before the authors look at the results.  
  Proposed fix: Warum wir unsere Tests mit einem Zeitstempel versehen, bevor wir die Ergebnisse ansehen
- **F2** (major, segment 23): “spätestens zu diesem Block” does not clearly express a time cutoff in German. The English uses the block as the latest point by which the file is shown to have existed.  
  Proposed fix: Wer das Protokoll und seinen Nachweis hat, kann anhand der Block-Header von Bitcoin prüfen, dass die Datei spätestens zum Zeitpunkt dieses Blocks bereits existierte.
- **F3** (major, segment 33): “eine Definition, die sich … nicht berechnen lässt” makes the definition itself sound like the object of a calculation. The example is about not being able to implement the definition as written.  
  Proposed fix: Manchmal hat ein Protokoll einen Fehler, der erst später erkennbar wird, zum Beispiel eine Definition, die sich in der vorliegenden Form rechnerisch nicht umsetzen lässt.
- **F4** (major, segment 36): “beschreibt <a href="/methods/">how our methods work</a> [wie unsere Methoden funktionieren]” treats a descriptive link as a cited page title. The result reads as if “wie unsere Methoden funktionieren” were the subject of “beschreibt,” rather than directing readers to the methods page.  
  Proposed fix: Den vollständigen Ablauf, den jede Studie durchläuft, finden Sie unter <a href="/methods/">So funktionieren unsere Methoden</a>.

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 are not included, so their preservation and order could not be checked.

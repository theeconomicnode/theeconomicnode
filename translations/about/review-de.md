# Translation review: /de/about/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `7c4baedf98d9e9dd74d91b777bc5c0c55d266c4446071a1463e97261ef5a8832`; 7657 tokens in, 4653 out; about $0.03.

## Verdict

Only after the fixes below. The German needs to distinguish what has been demonstrated from what has merely been shown, avoid implying an extra layer of AI review, and clarify the verification reference and result categories.

## Findings

- **F1** (major, segment 18): In the distinction between what is designed, built and demonstrated, “was gezeigt wurde” can mean what was presented, rather than what has been demonstrated.  
  Proposed fix: Wir halten drei Dinge auseinander: was entworfen ist, was gebaut ist und was nachgewiesen wurde.
- **F2** (critical, segment 24): “Zusätzlich” implies that the second developer’s AI systems perform checks on top of the reviews already mentioned. The English identifies who conducts reviews without asserting a separate, additional round.  
  Proposed fix: Der größte Teil der Forschungsarbeit (Analyse, Code, Entwürfe, Reproduktion und Prüfungen) wird von KI-Systemen erledigt, wobei KI-Systeme eines zweiten, anderen Entwicklers Prüfungen durchführen.
- **F3** (major, segment 27): “Wie sich eines verifizieren lässt” makes “eines” refer to a protocol. The English “one” could instead refer to a timestamp, so the German may direct readers to verify the wrong thing.  
  Proposed fix: <a href="/methods/">Unsere Methoden</a> erklären, wie sich das überprüfen lässt.
- **F4** (major, segment 29): In “auch Nullergebnisse, engere und nicht eindeutige,” the last two labels can be read as types of null result. The English lists null, narrower and inconclusive results as three separate categories.  
  Proposed fix: Das <a href="/research/">Forschungsregister</a> listet jedes Ergebnis auf, darunter Nullergebnisse, Ergebnisse mit engerem Geltungsbereich und nicht eindeutige Ergebnisse.

## Could not verify

- Segment 27: The supplied text does not establish whether “verify one” refers to a protocol or a timestamp.
- Segment 33: “Early-stage investor in Bitcoin and technology companies” can refer to investments in bitcoin itself and in technology companies, or to investments in Bitcoin companies and technology companies. The German chooses the latter reading.

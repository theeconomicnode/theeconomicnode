# Translation review: /pt/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `9e4dfc9057721df1589e2bc786e00b5e347a137c580836666651e0575fa8ce04`; 7555 tokens in, 2122 out; about $0.02.

## Verdict

Only after the fixes below. The December 13 update should distinguish what the late timestamp proves from when the file actually existed, and make clear that the other protocols were timestamped after their respective runs.

## Findings

- **F1** (critical, segment 39): “O protocolo existia naquela data posterior” says the protocol existed on that later date. “Existed by that later date” gives only an upper bound: the protocol already existed no later than that date.  
  Proposed fix: Essa prova mostra apenas que o protocolo já existia, no mais tardar, naquela data posterior.
- **F2** (major, segment 39): In the sentence about the other protocols, “depois da execução” can refer back to the second study’s run. “After their run” refers to each protocol’s own run.  
  Proposed fix: Vários outros protocolos congelados desde 10 de dezembro também só receberam o carimbo de tempo depois das respectivas execuções.

## Could not verify

- The two OpenTimestamps commands referenced in segments 24–25 were not included, so their preservation could not be checked.

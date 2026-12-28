# Translation review: /tr/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ad2be6a0970b60acdfc7ff9e23a36a66b8422557c692f05d68051b2654e423cd`; 12616 tokens in, 2977 out; about $0.06.

## Verdict

Only after the fix below. The translation makes the register’s policy on listing results that fell short of expectations sound narrower than it is in the English.

## Findings

- **F1** (major, segment 4): “Beklediğimizden daha sınırlı bir şey saptanan” can be read as referring specifically to a finding with narrower scope. “Less than we expected” also covers, for example, an effect smaller than expected.  
  Proposed fix: Çalışmalar en yeniden en eskiye sıralanır; hiçbir şey saptamayan ya da beklediğimizden daha azını ortaya koyan çalışmaların sonuçları da listelenir.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [4, 10, 12, 29] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The Turkish narrows the description of which results are listed and leaves unclear what the Bitcoin timestamp is compared with.

- **F2** (major, segment 4): “Beklediğimizden daha sınırlı bir şey saptanan” implies that the thing detected was narrower in scope. “Less than we expected” also covers cases where the study detected less of what it was looking for.  
  Proposed fix: Hiçbir şey saptamadığımız ya da beklediğimizden daha azını saptadığımız çalışmaların sonuçları da listelenir.
- **F3** (major, segment 29): “Çalıştırmadan önce mi sonra mı” leaves unclear what was run. The same phrase, “the run,” refers to the running of the tests in segments 8 and 21.  
  Proposed fix: Herkese açık protokol defterimiz, yayımlanan her çalışmanın protokolünün parmak izini ve gerçek tarihlerini listeler; ayrıca protokole Bitcoin üzerinde testler yürütülmeden önce mi yoksa yürütüldükten sonra mı zaman damgası vurulduğunu belirtir.

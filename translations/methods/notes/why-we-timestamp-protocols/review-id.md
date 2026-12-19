# Translation review: /id/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a15bd8f36f0f257d3e892fce10816ffedf38ed8fad6fe0cbfde7494bee642964`; 9075 tokens in, 2621 out; about $0.02.

## Verdict

Only after the fixes below. The description should state where the authors fell short of their standard, and the verification paragraph should make clear that readers can check the evidence against records on Bitcoin.

## Findings

- **F1** (critical, segment 2): “di mana kami kurang menerapkannya” recasts “where we have fallen short” as a matter of applying the procedure insufficiently, rather than acknowledging where the work did not meet the stated standard.  
  Proposed fix: Mengapa kami mencatat uji setiap studi sebelum putaran konfirmasi dan memberi cap waktu pada uji tersebut di Bitcoin, apa yang dibuktikan oleh cap waktu itu, dan dalam hal apa kami tidak memenuhi standar tersebut.
- **F2** (major, segment 36): “memeriksanya terhadap Bitcoin” is a literal rendering that obscures what readers check against: the records on the Bitcoin blockchain, not Bitcoin in the abstract.  
  Proposed fix: sehingga siapa pun dapat memeriksanya dengan mencocokkannya dengan catatan di blockchain Bitcoin.

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 are not included, so their preservation could not be checked.

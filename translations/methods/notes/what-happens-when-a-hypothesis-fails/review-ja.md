# Translation review: /ja/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `2f7e68f70c76e17513c799eab704c3a0b3f217b4fe139318409bf3395bc3c83f`; 8585 tokens in, 5507 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish a test with frozen rules from a suspended test, keep the rounding comparison within the study period, and preserve the scope of the coin exclusion and the meaning of an unsupported hypothesis.

## Findings

- **F1** (major, segment 16): 「最初の凍結した検定」 can read as a test that was put on hold. The English refers to the first test whose rules were frozen before it was run.  
  Proposed fix: 最初にルールを凍結した検定では、ビットコインでも同じ傾向が見られると予測しました。
- **F2** (critical, segment 20): 「今も」 suggests that bitcoin rounding continues to lead at the time of publication. The English reports the lead under the finer measure in the same 2025 comparison.  
  Proposed fix: 一方、同じ年の小口の出力について、ビットコイン側をより細かい1,000 satsの整数倍で判定すると、ビットコインで切りのいい金額のほうが多く見られます。
- **F3** (critical, segment 21): 「今もビットコインが上回る」 makes the quoted finding sound like an assertion about the present rather than a qualification about which measure is used.  
  Proposed fix: 「ビットコイン側の基準をより細かくすると、ビットコインで切りのいい金額のほうが多い」。
- **F4** (critical, segment 23): 「とりわけ金額の大きいコイン」 means particularly large coins, not necessarily the very largest. This changes which coins were excluded to obtain the reported reduction.  
  Proposed fix: 「とりわけ金額の大きいコインを除いても」を「金額が最上位のコインを除いても」に置き換えてください。
- **F5** (critical, segment 31): 「外れた仮説」 suggests that the hypothesis was shown to be wrong. Here the English describes how a hypothesis that fails its test is reported, not how a hypothesis is established to be false.  
  Proposed fix: このノートは、検定で支持されなかった仮説を研究の中でどう報告するかを説明するものです。

## Could not verify

Nothing listed.

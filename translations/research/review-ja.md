# Translation review: /ja/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `31e77651996ebd5ee9bb43dff0b639aab98fa25060e299945654a8e2f7b839d2`; 4213 tokens in, 1888 out; about $0.01.

## Verdict

Only after the fixes below. The translation narrows the scope of Bitcoin use, leaves the status of held-out data unclear, omits the statement that DOIs are forthcoming, and obscures two requirements for methods notes.

## Findings

- **F1** (major, segment 2): 「変化する用途」 limits “changing use” to changes in what Bitcoin is used for. The English also covers changes in how it is used.  
  Proposed fix: Replace 「変化する用途」 with 「利用の変化」.
- **F2** (critical, segment 16): 「取っておいたデータ」 says the data were set aside but does not make clear that they had not previously been used. That distinction is what the result type reports.  
  Proposed fix: Replace 「取っておいたデータ」 with 「それまで使わずに取っておいたデータ」.
- **F3** (critical, segment 17): 「DOI はまだ付与されていません」 reports only that DOIs have not yet been assigned. “DOIs are still to come” also says they are forthcoming.  
  Proposed fix: DOI は今後付与されます。
- **F4** (major, segment 23): 「この一覧の対象外」 can be read as saying that methods notes are excluded from the register. The English says they are not required to meet the preceding study checklist.  
  Proposed fix: 方法ノートには、上記の研究の掲載基準は適用されません。
- **F5** (critical, segment 23): 「そのノート自体に明記されている場合」 leaves unclear what must be stated. The English requires the note itself to state that it includes the protocol, data or code in question.  
  Proposed fix: プロトコル、データ、コードを含むのは、その旨がノート自体に明記されている場合に限ります。

## Could not verify

Nothing listed.

# Translation review: /ja/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `47756b5a9941eab64cf953b2f84d633dd941cdaaa0ad683fdc15af5c18f00cbc`; 7501 tokens in, 3756 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to clarify what transaction shape can establish, distinguish an unchanged measure from unchanged measured values, and preserve the disclosure that the authors did not try to guess.

## Findings

- **F1** (major, segment 26): 「形は構成の幅を狭めます」 leaves it unclear what is narrowed. The English says that grouping transactions by shape narrows the possible mix of uses, not that shape changes the composition or identifies the purpose of an individual transaction.  
  Proposed fix: 形で分類すると、各グループにどのような用途のトランザクションが混在し得るかは絞れますが、個々のトランザクションの目的までは特定できません。
- **F2** (major, segment 30): 「指標は2013年でも2025年でも同じ」 can be read as saying that the measured values were the same in both years. The English says that the same measure was used, not that it gave the same value.  
  Proposed fix: その代わり、2013年にも2025年にも同じ定義の指標を用いており、誰の仮定もその中に隠れていません。
- **F3** (critical, segment 40): 「私たちも推測しようとはしていません」 reads as a statement of current intent or effort. The English disclosure, “we have not tried to guess,” states that no attempt was made for this work.  
  Proposed fix: チェーンの記録からは判別できず、私たちも推測は試みていません。

## Could not verify

- The annual table rows and the Python script body were not supplied, so their translation and preservation could not be checked.

# Translation review: /ja/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `541c410563c00ce6d8dccf9fe9a5d0d97d6ac36b57b6b5c1f88d340a5efd2e93`; 11699 tokens in, 2227 out; about $0.05.

## Verdict

Only after the fixes below. Segment 4 needs to distinguish recorded transactions from economic dealings, explain what “spent” means on the ledger, and make clear that the question about bitcoin and dollars concerns the unit used to reckon monetary amounts.

## Findings

- **F1** (major, segment 4): 「承認されたすべての取引」 uses 「取引」 instead of the fixed term 「トランザクション」, which can make the ledger sound like a record of commercial dealings. 「承認」 can also suggest authorization rather than network confirmation.  
  Proposed fix: ビットコインは管理者のいない通貨システムで、その公開台帳には 2009 年以降にネットワークで確認されたすべてのトランザクションが記録されています。
- **F2** (major, segment 4): 「ビットコインは使われているのか」 omits the required first-use gloss for “spent.” A reader could take it to mean bitcoin was used to pay someone, whereas the ledger shows that it moved.  
  Proposed fix: ビットコインは使われているのでしょうか、それとも貯められているのでしょうか。ここで「使われる」とは、台帳上で移動することで、必ずしも支払いを意味しません。
- **F3** (major, segment 4): 「ビットコインで数えるのか、ドルで数えるのか」 can be read as literal counting. The English asks which unit people use to reckon monetary amounts.  
  Proposed fix: 人々は金額を計算するとき、ビットコインとドルのどちらを単位にするのでしょうか。

## Could not verify

Nothing listed.

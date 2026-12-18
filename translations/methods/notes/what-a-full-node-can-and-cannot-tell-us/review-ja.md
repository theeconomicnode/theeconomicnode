# Translation review: /ja/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6fccabe4bf1aada402e406665593560474619bede5babc5f57730c9fa6015dc1`; 8977 tokens in, 3483 out; about $0.03.

## Verdict

Only after the fixes below. The translation changes how the stock-reconstruction check is reported and shifts the scope of the limitation about historical fee bids.

## Findings

- **F1** (critical, segment 14): 「ほぼ一致することを確認しました」 adds “almost” to the description of what the study checked. The English describes a check for agreement with issuance, then reports 99.9996% as the observed result. Keep the check and its outcome separate.  
  Proposed fix: 検定を一つも実行する前に、再構成したストックがプロトコルによるビットコインの発行量と一致するかを確認しました。
- **F2** (major, segment 17): 「置き換えられたトランザクションや一度も承認されなかったトランザクションで提示された手数料」 makes replacement and non-confirmation describe the transactions. In the English, those qualifiers apply to the fee bids, which are the historical records the sentence says are absent.  
  Proposed fix: 過去に何が承認待ちだったかは、ブロックチェーンには記録されていません。手数料の提示も、差し替えられたものや、一度も承認に至らなかったものは記録されていません。

## Could not verify

- Segment 31: The supplied material does not show whether 「示していないこと」 matches the heading used in the Japanese versions of the studies.
- Segment 35: The English does not make clear whether “it” in “the machine it runs on” refers to the full node or the data-extraction process.

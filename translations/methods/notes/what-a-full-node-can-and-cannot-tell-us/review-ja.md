# Translation review: /ja/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `18de1fdf32889663199aedfdfcdc9a9f74959feeda293b7d60b7eebab054679e`; 7362 tokens in, 4965 out; about $0.03.

## Verdict

Only after the fixes below. The Japanese needs to make clear what the node measures, what the stock-reconstruction percentage refers to, and what the project publishes from node data.

## Findings

- **F1** (major, segment 10): 「それが」can refer to the node rather than the transaction, and 「金額は satoshi 単位で正確にわかります」does not make clear that the exact amount is known for each earlier and new output, not just for the transaction as a whole.  
  Proposed fix: そのトランザクションが入力として消費する既存の出力（アウトプット）、新たに作る出力、およびそれぞれの正確な金額（satoshi 単位）。
- **F2** (critical, segment 14): 「一致するかを確認し」frames the check as asking whether the figures were equal, while 「99.9996% に達しました」leaves the numerator unstated and can read as a level reached over time. The English reports a pre-test check against issuance and gives the reconstructed stock as a share of issuance at a specific block.  
  Proposed fix: 検定を一つも実行する前に、再構成したストックをプロトコルによるビットコインの発行量と照合し、整合性を確認しました。ブロック 979,414 の時点で、再構成したストックは、その時点までに発行されたビットコインの 99.9996% に相当しました。
- **F3** (major, segment 17): 「承認を待っているトランザクション（その mempool）」blurs the distinction between the node's mempool and the transactions it contains. 「承認されなかった手数料の提示」also sounds as if the fee offer itself was denied; confirmation applies to the transaction carrying that fee offer.  
  Proposed fix: <b>未承認のトランザクション。</b>ノードが自身の mempool 内のトランザクションを観察できるのは、それらが承認を待っている間だけです。ノードはその履歴を残しません。過去の承認待ちの一覧も、置き換えられたトランザクションや一度も承認されなかったトランザクションで提示された手数料も、ブロックチェーンには記録されていません。
- **F4** (major, segment 28): 「取引所などのカストディアル口座」can be read as accounts belonging to exchanges, rather than custodial accounts provided by services such as exchanges. 「それに資金を入れたり」also leaves it unclear what is funded and can read as depositing funds into an individual payment.  
  Proposed fix: <b>チェーン外の支払い。</b>Lightning 経由の支払いや、取引所などが管理するカストディアル口座内での支払いは、資金供給や決済に使われるトランザクションを通じてしか観察できません。
- **F5** (major, segment 32): 「ノードから公開しているもの」can imply that the node itself serves the published data. The English identifies the node as the data source and the project as the publisher.  
  Proposed fix: ノードのデータをもとに私たちが公開するもの

## Could not verify

- In segment 35, the English does not make clear whether “the machine it runs on” refers to the machine running the full node or the machine running the data-extraction process.

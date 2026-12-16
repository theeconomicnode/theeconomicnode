# Translation review: /ja/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `4a8d105260ce0ebd1f86fd065000449c0d7589dfbf69f9794e7f7e90b977aa9f`; 7399 tokens in, 4351 out; about $0.03.

## Verdict

Only after the fixes below. The translation should make clear that the record starts with Bitcoin’s first-ever block, that inputs spend earlier outputs, that fees are calculated from amounts rather than counts, and that the mempool is the node’s set of transactions awaiting confirmation.

## Findings

- **F1** (critical, segment 9): 「2009 年の最初のブロック」 can mean the first block of 2009. The English identifies Bitcoin’s first-ever block as the starting point and dates it to 2009.  
  Proposed fix: フルノードは、ビットコインで最初に作られたブロック（2009年）から、すべてのブロックをダウンロードし、その中のすべてのトランザクションをプロトコルのルールに照らして検証します。
- **F2** (major, segment 10): 「入力として使う」 does not make clear that the transaction spends the earlier outputs, rather than merely referencing them as inputs.  
  Proposed fix: そのトランザクションが入力として消費する過去の出力（アウトプット）と、新たに作る出力、およびそれぞれの正確な金額（satoshi 単位）。
- **F3** (major, segment 13): 「入力から出力を引いた」 can be read as subtracting the number of outputs from the number of inputs. The fee is the difference between their total amounts.  
  Proposed fix: その手数料（入力の合計額から出力の合計額を引いたもの）と、そのサイズ。
- **F4** (major, segment 17): 「自身の mempool 内のトランザクション」 assumes readers already know what a mempool is. The English introduces it as the node’s set of transactions waiting to be confirmed. 「過去の承認待ちの列」 also obscures that the missing record is the past state of that queue.  
  Proposed fix: <b>未承認のトランザクション。</b>ノードは、承認待ちのトランザクションの集まり（そのノードの mempool）を、承認待ちの間しか観察できず、その履歴は残しません。過去の承認待ちの状態も、置き換えられたトランザクションや一度も承認されなかったトランザクションで提示された手数料も、ブロックチェーンには記録されていません。

## Could not verify

- Segment 35: The English does not make clear whether “it” in “the machine it runs on” refers to the full node or to the data extraction process.

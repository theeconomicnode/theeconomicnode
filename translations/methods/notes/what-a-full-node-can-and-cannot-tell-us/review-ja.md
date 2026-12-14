# Translation review: /ja/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `1d2855033a0694ec2c798f1767935dcb60190a1aabbb5f2da9e86c46fa79c491`; 7170 tokens in, 5672 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish what the node records from what researchers infer, preserve the scope of the limitations, clarify the aggregation unit, and restore the English titles of cited pages.

## Findings

- **F1** (major, segment 2): 「フルノードが…推測しかできないもの」 can make the node sound like the one doing the inferring. 「各証拠をどう表示するか」 also shifts from labelling kinds of evidence to displaying individual pieces of evidence.  
  Proposed fix: ビットコインのフルノードが正確に記録すること、その記録から推測するしかないこと、ノードには決して観察できないことを説明します。また、私たちの研究で証拠の種類ごとにどのようなラベルを付けるかを示します。
- **F2** (major, segment 5): 「これはブロックチェーンの完全なコピー」 most readily refers to the data just mentioned. The complete, rule-checked copy is what the full node holds, not the data extracted for each study.  
  Proposed fix: 私たちの研究はすべて、自前のビットコインのフルノードから読み取ったデータを出発点とします。このフルノードは、ビットコインのルールに照らして検証したブロックチェーンの完全なコピーを保持しています。
- **F3** (major, segment 11): 「スクリプト」 replaces the fixed term `script`. 「データの運び手」 is also unclear as a description of what those outputs contain.  
  Proposed fix: 各出力に設定されている支出条件の種類（script の種類）。それによって、どの出力がビットコインの金額を表すのではなく、データを格納するためのものかがわかります。
- **F4** (major, segment 14): 「これまでに…任意のブロックでの」 leaves it unclear that both sets of outputs are taken as of the selected block, not as of the present.  
  Proposed fix: あるブロックまでに作られたすべての出力から、そのブロックまでに使われたすべての出力を差し引くと、その時点の未使用のコインを、それぞれの経過期間と金額とともにすべて把握できます。
- **F5** (major, segment 14): The translated link text replaces the cited study’s English title. 「大口」 can also suggest large holders rather than coins with larger amounts.  
  Proposed fix: 研究 #9「<a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [ビットコインでは、金額の大きいコインほど早く動くが、その差は縮まっている]」は、まさにこの再構成を行っています。
- **F6** (major, segment 16): 「直前の十一ブロックの中央値」 leaves the quantity being compared unclear, and 「先に進まない」 reads as a constraint on how a clock advances rather than on the timestamp’s value.  
  Proposed fix: ビットコインのルールでは、タイムスタンプは直前の十一ブロックのタイムスタンプの中央値より後で、かつネットワークの時刻の二時間後を超えないことが求められます。ただし、その時刻は正確ではありません。
- **F7** (critical, segment 19): 「誰がビットコインを持ち、動かしているか」 can read as a single question about who both holds and moves bitcoin. The limitation applies to either question independently.  
  Proposed fix: 誰がビットコインを保有しているか、あるいは誰がビットコインを動かしているかについては、すべて推測するしかなく、どの推測も誤っている可能性のある仮定です。
- **F8** (major, segment 20): 「バッチ」 does not clearly name batching as a process, and the Japanese-only link text drops the cited page’s English title.  
  Proposed fix: お釣り、複数の支払いの一括処理、出力の集約、自分のウォレット間の送金は、いずれも誰への支払いにもならない出力を作ります（<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [トランザクションが支払いではないとき]）。
- **F9** (critical, segment 21): 「おそらく同じ主体が管理している」 narrows probable shared control to control by a single entity. The English describes what the heuristic groups without making that additional attribution.  
  Proposed fix: 経験則を使えば、同じ管理下にある可能性が高いコインをまとめることはできますが、そのグループ分けは推測にすぎません。ウォレットのソフトウェアはそうした推測を妨げるように機能し、その精度は時間とともに変わります。
- **F10** (major, segment 25): The Japanese-only link text replaces the cited study’s English title, and 「すべての出力を評価」 does not clearly state that the closing price is used to give each output a dollar value.  
  Proposed fix: ある金額がドルで切りのよい金額だったかを知るために、研究 #1「<a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [ビットコイン建てで価格を付ける人はいるのか？]」では、外部の情報源から得た日次終値を使って、各出力の金額をドルに換算しています。
- **F11** (critical, segment 31): 「それを避けて推定する」 does not clearly convey the methodological limitation: the studies state these limits rather than trying to work around them by estimating what the data cannot show.  
  Proposed fix: これらはデータそのものの限界であり、調査の努力が足りないためではありません。そのため、推定で補おうとするのではなく、限界を明記します。
- **F12** (major, segment 33): 「UTC の一日、トランザクションの形、ドルでの大きさの区分ごとに一行」 does not clearly identify a row as one combination of the three fields. 「ドルでの大きさ」 also obscures that the class is based on the dollar amount.  
  Proposed fix: たとえば研究 #1 の日次表では、UTC 基準の日付、トランザクションの形態、ドル換算額の区分の組み合わせごとに一行があり、<a href="/data/does-anyone-price-in-bitcoin/v1/README.md">README</a> がすべての列を説明しています。

## Could not verify

- Segment 35: The English does not specify whether “it” in “the machine it runs on” refers to the full node or the data extraction process. The Japanese 「それ」 leaves the same question open.

# Translation review: /ja/work-with-us/sample-focused/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `cbfb00ec76f6da131f7b1fb87723a6089d319821e02440964b1659d31a3717cd`; 16691 tokens in, 10224 out; about $0.07.

## Verdict

Only after the fixes below. The Japanese needs to distinguish mining pace from recorded block times, preserve the scope and strength of the findings, and state the publication condition and methodological limitations precisely. The standalone title, description and chart title also need clearer references to what was studied.

## Findings

- **F1** (major, segment 1): Read on its own, 「マイナーと難易度のリセット」 does not identify Bitcoin mining. 「マイナー」 has unrelated common meanings in Japanese, and 「リセット」 can suggest restoring an original setting rather than adjusting mining difficulty.  
  Proposed fix: フォーカス分析のサンプル：ビットコインの採掘を担うマイナーと難易度の再調整
- **F2** (major, segment 2): In the standalone description, 「マイナーは難易度のリセット前に減速するのか」 leaves both the activity and what slows down unstated.  
  Proposed fix: フォーカス分析の報告書のサンプルです。クライアントは、ビットコインの採掘難易度が調整される前に、マイナーが採掘のペースを落とすのか、落とすとすればどの程度かを尋ねます。根拠は、私たちが公表した研究です。
- **F3** (major, segment 5): 「研究の問いを依頼した」 can sound as if the client commissioned the formulation of a question, rather than research into a question.  
  Proposed fix: ある問いを調べるよう依頼すると、クライアントに何が提供されるかを示します。
- **F4** (critical, segment 7): 「業界としてのマイナーには…動機がある」 can attribute a motive to miners. The English says there appears to be an industry-wide incentive, then asks whether miners act on it.  
  Proposed fix: 採掘業界全体で見ると、マイナーには、採掘難易度の調整前に採掘のペースを落とすメリットがあるように見えます。実際にペースを落とすのでしょうか。落とすとすれば、どの程度でしょうか。
- **F5** (major, segment 10): 「任意の30分の通話」 does not clearly say that the client can choose whether to have the call; 「任意の」 can also mean an arbitrary call.  
  Proposed fix: クライアント向けの報告書は、コード、データの抜粋と出典を添えて納品します。希望に応じて30分の通話も行います。
- **F6** (critical, segment 10): 「早い時期に」 leaves the trigger for immediate publication undefined. “Sooner” means before the scheduled publication six months after delivery.  
  Proposed fix: クライアントが納品から六か月が経過する前に結果を公に引用または使用した場合は、直ちに公表します。
- **F7** (critical, segment 14): In 「問題になるほどの減速も、記録時刻の遅れも見つかりませんでした」, the size qualification reads as applying only to the slowdown, so the sentence can deny any recorded-time shift. It also drops “no sign of.”  
  Proposed fix: ネットワーク全体の平均では、意味のある大きさの減速も、意味のある大きさの記録時刻の後ずれも、その兆候は見られませんでした。
- **F8** (major, segment 17): 「チェーンの独立した読み取り」 introduces 「チェーン」 without identifying it as the blockchain, obscuring the distinction between independently reading the source and rerunning the published data.  
  Proposed fix: ここでは、チェーン（ブロックチェーン）を独立に読み取る作業は行っていません。
- **F9** (critical, segment 18): 「動機は存在します」 presents an incentive as an actual motive. 「遅い期間」 and 「最終日の平均は…遅く」 leave the measured pace unnamed, and 「各区切りの最後のブロックの時刻は…74秒遅く」 can make the average shift sound like the result in every period. Segment 43 identifies it as an average.  
  Proposed fix: 要点：問いは、二週間ごとの採掘難易度の調整直前に、マイナーがそろって採掘のペースを落とすかどうかです。ペースを落とすメリットはあります。ブロックの生成ペースが落ちると、その後はすべてのマイナーにとって採掘が容易になるからです。検証した235期間では、最終日のブロック生成ペースは、その前の五日間より平均で1.6%遅くなっていました。これは、各期間の中ほどで同じ比較をして得た値を差し引いた結果です。また、各期間の最後のブロックに記録された時刻は、その前後の間隔から予想される時刻より平均で74秒遅くなっていました。これは、同じ期間のほかのブロックについて同じ指標を求め、その平均を差し引いた結果です。意味があるとみなす最小の効果は、事前に5%と600秒に定めていました。
- **F10** (major, segment 31): 「次の難易度のリセットを容易にする」 makes the reset procedure itself easier, rather than making mining easier after the adjustment. The qualifier can also be read as describing only the slowdown, not the later recorded times.  
  Proposed fix: <strong>問い。</strong>各二週間の期間の終盤に、次の難易度調整後の採掘を容易にするような変化、つまりブロックの生成ペースの低下や記録時刻の後ずれは見られるでしょうか。見られるとすれば、どの程度でしょうか。特定のマイナーではなく、ネットワーク全体の平均として検証しました。
- **F11** (major, segment 32): 「凍結したプロトコル、コード、データとともに読み取った」 makes the data sound like an instrument used to read the blockchain and can imply that the data were frozen. The source distinguishes the blockchain read from the study materials that accompany it.  
  Proposed fix: <strong>証拠。</strong>私たちが公表した研究で読み取った公開ブロックチェーンです。その研究には、凍結済みのプロトコル、コード、データが付属しています。実際の案件では、範囲をクライアントと合意し、公開データから何が確立できるかを見極めます。
- **F12** (critical, segment 34): 「最後のブロックに入る間隔と出る間隔」 does not identify the endpoints of the two intervals used in the calculation.  
  Proposed fix: 一つ前のブロックから最後のブロックまでの間隔と、最後のブロックから次のブロックまでの間隔との差の半分を求め、そこから同じ期間内のほかのブロックについて同じ方法で求めた値の平均を引きます。
- **F13** (critical, segment 36): 「検証するデータを実行する前」 makes data the thing executed and obscures the order of operations: the protocol fixed the tests and thresholds before the tests were run on the data. 「最終日が5%遅い」 also fails to name the pace to which 5% applies.  
  Proposed fix: <strong>凍結したプロトコルを読みました。</strong>検証対象のデータに検証手順を適用する前に、検証内容と、意味があるとみなす最小の効果を定めたものです。最終日のブロック生成ペースが5%遅いこと、または最後のブロックの記録時刻が600秒ずれることです。
- **F14** (major, segment 37): 「検証が使う二つの列だけ…入っています」 can say the package contains only two columns. The English says only that the tests use no other columns.  
  Proposed fix: データパッケージには、私たち自身のノードから読み取ったブロック高とブロックヘッダーの時刻が入っています。検証で使う列はこの二つだけです。
- **F15** (critical, segment 42): 「最終日は…1.6%遅く」 describes the day itself as later or slower. The percentage refers to the pace of block production, not to the timing of the day.  
  Proposed fix: 最終日のブロック生成ペースは、その前の五日間より1.6%遅くなっていました。これは、同じ期間の中ほどで同じ比較をして得た値を差し引いた結果で、区間は−0.7%〜+3.9%でした。
- **F16** (critical, segment 43): 「その前後の間隔から…同じ指標を引いた」 says the adjustment was subtracted from the flanking gaps. It was subtracted from the recorded-time shift estimated using those gaps.  
  Proposed fix: 各期間の最後のブロックに記録された時刻は、その前後のブロック間隔から予想される時刻より平均で74秒遅くなっていました。この値は、同じ期間のほかのブロックについて同じ指標を求め、その平均を差し引いたものです。区間は18〜132秒でした。
- **F17** (major, segment 44): In the standalone chart title, 「各区切り」 can mean division points rather than periods, and 「年のグループ」 does not clearly say that years are grouped for the comparison.  
  Proposed fix: ビットコインの採掘難易度が調整される直前のブロック：記録時刻のずれ（複数年ごとの集計、秒）
- **F18** (critical, segment 53): 「最終日が遅く見えました」 and 「最終日が5.1%遅く」 make it sound as though the last day occurred later. Both percentages refer to the slowdown in block production, not to a date or recorded-time shift.  
  Proposed fix: <strong>ある複数年の区分では、最終日のブロック生成ペースが遅く見えました。</strong>2018〜2021年について同じ調整後の指標で見ると、最終日のブロック生成ペースは、検証対象の半分（49期間）で5.1%、もう半分で0.8%遅くなっていました。
- **F19** (major, segment 54): 「検証した半分は74秒遅い側に傾き」 leaves it unclear whether the halves differed in mining pace or recorded time. The result concerns recorded block times.  
  Proposed fix: 検証対象の半分では、ブロックの記録時刻は74秒後ろにずれる傾向を示し、もう半分では逆に早いほうにずれる傾向を示しました。
- **F20** (major, segment 57): The result label 「除外」 can mean that the tests or observations were excluded. “Ruled out” refers specifically to effects at or above the chosen thresholds.  
  Proposed fix: 二つの検証はいずれも「基準以上の効果は除外できる」という結果でした。効果は、意味があると定めた大きさを下回るということです。
- **F21** (critical, segment 61): 「単発の」 limits “isolated” to one-off events. The limitation also covers effects confined to part of the network, even if they recur.  
  Proposed fix: 一部に限られた効果や、より小さな効果があるかどうか。
- **F22** (critical, segment 64): 「事前に定めた検証です」 reads as if the follow-up test has already been specified. The English describes a possible test whose method would be set in advance.  
  Proposed fix: 検証方法を事前に定めたうえで、同じ期間を対象に、個々のマイニングプールを追跡する方法です。
- **F23** (critical, segment 67): 「どう依存するか」 can presuppose that successive periods are dependent. The English leaves that dependence possible, not established.  
  Proposed fix: ある期間が次の期間と依存関係にある可能性はモデルに組み込んでいないため、そのような依存関係が区間にどの程度影響するかはわかりません。

## Could not verify

Nothing listed.

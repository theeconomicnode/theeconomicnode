# Translation review: /ja/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `466ec0a2d1461cdfc7b57175cf8649dee3fd6701f7bc4bc408467a4e2e2349b0`; 32019 tokens in, 9953 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to distinguish block production pace from block delivery speed, preserve the scope and strength of the findings, and make clear what the chart ranges and reported percentages refer to.

## Findings

- **F1** (major, segment 1): 「ブロックが遅かった」 can mean that individual blocks were late or slow to arrive. The headline is about the rate at which blocks were produced.  
  Proposed fix: ビットコインのブロックの生成ペースが遅いとき、手数料は高かった
- **F2** (major, segment 4): 「ブロックが遅かった」 describes the blocks as slow or late without identifying the production pace being compared.  
  Proposed fix: ビットコインのブロックの生成ペースが遅いとき、手数料は高かった
- **F3** (critical, segment 23): 「期間ごとに一日約 104〜175 ブロックの幅があります」 reads as a range within each period. The endpoints are the lowest and highest period-level rates across the periods.  
  Proposed fix: 期間別の値は、最も少ない期間で一日あたり約 104 ブロック、最も多い期間で一日あたり約 175 ブロックです。
- **F4** (critical, segment 25): 「期間ごとに一日約 104〜175 ブロックの幅があります」 puts the range within each period rather than across periods.  
  Proposed fix: 期間別の値は、最も少ない期間で一日あたり約 104 ブロック、最も多い期間で一日あたり約 175 ブロックです。
- **F5** (major, segment 32): 「ブロックが速い」 does not identify what is faster. The chart compares how frequently blocks were produced, not how fast individual blocks propagated or were processed.  
  Proposed fix: ブロックの生成ペースが速いと手数料は安い
- **F6** (major, segment 34): 「ブロックが速く届いたとき」「遅く届いたとき」 can be read as differences in network delivery time. The scatterplot compares changes in blocks per day.  
  Proposed fix: ブロックの生成ペースが上がったときには手数料率の中央値が下がり、生成ペースが落ちたときには上がりました。
- **F7** (major, segment 36): 「ブロックが遅い」 can label slow or late blocks rather than a decrease in the block production rate.  
  Proposed fix: ブロックの生成ペースが低下
- **F8** (major, segment 37): 「ブロックが速い」 can label fast blocks rather than an increase in the block production rate.  
  Proposed fix: ブロックの生成ペースが上昇
- **F9** (major, segment 40): 「速く届いた」「遅く届いた」 can refer to delivery latency rather than the change in block production pace measured by the scatterplot.  
  Proposed fix: ブロックの生成ペースが上がったときには手数料率の中央値が下がり、生成ペースが落ちたときには上がりました。
- **F10** (major, segment 42): 「ブロックが遅い」 does not identify a decrease in the rate of block production.  
  Proposed fix: ブロックの生成ペースが低下
- **F11** (major, segment 43): 「ブロックが速い」 does not identify an increase in the rate of block production.  
  Proposed fix: ブロックの生成ペースが上昇
- **F12** (critical, segment 51): 「検定の実施方法を変えても保たれました」 says the gap persisted when the method was varied, but omits that it held in every version of the test the authors ran.  
  Proposed fix: 安い側と高い側の差は、私たちが試したすべての検定方法で保たれました。
- **F13** (critical, segment 94): 「上昇幅が最も大きい」 can be read as the largest absolute price increase. The cheap-end comparison is proportional; the study expressly does not establish that the absolute increase was largest.  
  Proposed fix: ブロックが少ないと、入札者は限られたスペースを取り合うため価格が上がり、上昇率が最も大きいのは、それまで最も低い手数料率で支払っていた入札者です。
- **F14** (major, segment 103): 「ブロックが遅く来る」 can suggest late delivery of individual blocks instead of a lower production rate. The proposed test concerns the latter.  
  Proposed fix: まだ誰も見ていない2027年の各期間のデータで検定しても、ブロックの生成ペースが落ちると手数料は上がるのでしょうか？
- **F15** (major, segment 107): 「最も安い取引」「次の取引」 depart from the fixed term トランザクション and can be read as Bitcoin trades. Both references are to on-chain transactions.  
  Proposed fix: 調べた期間では、ブロックの生成ペースが遅い状態が続いていたときに手数料率が高く、その差は、手数料率が最も低いトランザクションで最大でした。これは観察されたパターンであり、次のトランザクションにかかる費用の予測ではありません。
- **F16** (critical, segment 137): 「反応が手数料市場の安い側で強い」 says that the response at the cheap end is strong. The supported finding is comparative: the response is stronger there.  
  Proposed fix: ブロックの供給と手数料率の関係は支持され、手数料市場では手数料率が低い側のほうが反応が強いという知見も支持されました。
- **F17** (major, segment 149): In 「後から得られた証拠によって知見が再現された場合、その知見に留保や条件を付ける必要が生じた場合」, the requirement for later evidence can be read as applying only to replication. It also governs qualification and contradiction.  
  Proposed fix: ステータスが変わるのは、後から得られた証拠によって、知見が再現された場合、知見に留保や条件を付ける必要が示された場合、または知見との矛盾が示された場合に限られます。
- **F18** (critical, segment 152): 「中央値の傾きに対する割合」 can be read as a share of the median of several slopes, or as division by the signed slope. The denominator for −49% is the absolute value of the slope estimated for the median fee rate, as specified in segment 164.  
  Proposed fix: 満杯ブロックの比率が高い期間群の傾きから、比率が低い期間群の傾きを引き、手数料率の中央値について推定した傾きの絶対値で割ると、-49%（-144% から +14%）です。
- **F19** (critical, segment 153): 「下限は +44%」「上限は +28%」 reads as two bounds on the same effect. The numbers are separate estimates under the lower and upper concentration assignment scenarios, each with its own interval.  
  Proposed fix: 集中度の四分位範囲にわたる傾きの変化を、各モデルの傾きの絶対値に対する割合で示すと、集中度の下限シナリオでは +44%（-13% から +148%）、上限シナリオでは +28%（+12% から +199%、スペース制限の予測とは逆方向）です。事前に定めたルールのもとでは、全体として未解決です。
- **F20** (major, segment 193): 「凍結前の容量制限に関する段階 B」 can be read as a check about capacity restriction before the freeze. It was the stage B check itself that took place before the freeze.  
  Proposed fix: 先行研究のチェック：開始時に段階 A を実施し、凍結前に容量制限について段階 B を実施
- **F21** (major, segment 239): The quoted 「ブロックが遅かったとき、手数料は高かった」 repeats the ambiguous headline wording. The revision log should quote the corrected production-pace wording.  
  Proposed fix: 「ブロックの生成ペースが遅いとき、手数料は高かった」

## Could not verify

- Segment 167: The English does not unambiguously say whether one concentration scenario classified as opposite and the other as having no material interaction jointly count as “not supported.” The full P020 decision rules were not supplied.
- The supplied strings could be checked, but the rendered charts were not supplied, so their in-image text and placement could not be verified.

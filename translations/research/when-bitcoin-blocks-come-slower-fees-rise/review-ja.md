# Translation review: /ja/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `9e86ca6870d7e1f17067dfee13cdd3d969345a3b2c75a8438e2f4e42702a5a24`; 27428 tokens in, 15465 out; about $0.10.

## Verdict

Only after the fixes below. The translation strengthens several qualified claims, introduces a causal explanation that the study explicitly says it cannot establish, and misstates some of the statistical quantities and decision rules.

## Findings

- **F1** (major, segment 1): 「ブロックが遅れる」 suggests that individual blocks miss a schedule. The title refers to a lower rate of block production.  
  Proposed fix: ビットコインのブロックの生成ペースが落ちると、手数料は上がります
- **F2** (critical, segment 2): 「安い側ほど大きく動きます」 turns the largest observed change at the cheap end into a general, present-tense gradient across the market.  
  Proposed fix: 2016〜2024年、ビットコインの手数料率は、ブロックの生成ペースが遅いときに上がり、速いときに下がりました。変化が最も大きかったのは、手数料率が低い市場の端でした。ブロックの満杯度とマイニングプールの集中度については、結論が出ていません。
- **F3** (major, segment 4): 「ブロックが遅れる」 suggests a missed schedule rather than slower block production, as in segment 1.  
  Proposed fix: ビットコインのブロックの生成ペースが落ちると、手数料は上がります
- **F4** (major, segment 7): 「最も大きく動いたのは最も安いトランザクションです」 makes the transactions themselves what changed and leaves 「安い」 open to being read as a low transaction amount. The finding concerns changes in fee rates.  
  Proposed fix: <b>2016年から2024年にかけて、ビットコインの手数料率は、ブロックの生成ペースが通常より遅いときに上がり、速いときに下がりました。手数料率の変化が最も大きかったのは、手数料率が最も低いトランザクションでした。</b>
- **F5** (major, segment 11): 「トランザクションが最も大きく動いた」 makes the transactions what moved, and 「約 79% 高く」「約 16% 高く」 do not identify what was higher. These figures refer to fee rates, not transaction counts or amounts.  
  Proposed fix: <b>手数料率が最も低いトランザクションで変化が最大：</b>市場の安い側では手数料率が約 79% 高く（<dfn>95% 区間</dfn>：46% から 104%）、高い側では約 16% 高くなりました（<dfn>95% 区間</dfn>：8% から 24%）。
- **F6** (major, segment 15): 「この研究の層」 reads as layers of the research or model, rather than navigation through the three parts of the page.  
  Proposed fix: この研究の構成
- **F7** (major, segment 18): After 「トランザクションを取り込みます」, 「これが手数料率です」 can identify the selection process, rather than the fee per unit of space, as the fee rate.  
  Proposed fix: 各ブロックに収められるデータ量には限りがあり、マイナーは主に、使うブロックスペース一単位あたりの手数料が最も高いトランザクションを取り込みます。この単位あたりの手数料が<b>手数料率</b>です（ブロックスペース一単位あたりの sats で測ります。一 sat は一ビットコインの一億分の一です）。
- **F8** (major, segment 27): 「数えているのはブロックと手数料率」 says that fee rates were counted. The source identifies what the statistics describe, not how each quantity was measured.  
  Proposed fix: 統計の対象はブロックと手数料率であり、人ではありません。
- **F9** (major, segment 28): 「ブロックが遅れる」 again suggests delayed individual blocks, not a drop in the rate of production.  
  Proposed fix: ブロックの生成ペースが落ちると、手数料は上がります
- **F10** (critical, segment 30): 「ブロックが 10% 遅く来た」 can be read as a 10% longer wait per block. As segment 10 specifies, the 10% is a decrease in blocks per day.  
  Proposed fix: 2016年から2024年にかけて、一日あたりのブロック数が 10% 少ないとき、典型的な（中央値の）手数料率は約 36% 高く、範囲は 21% から 46% でした。
- **F11** (major, segment 45): 「ブロックが遅いときほど手数料は高かった」 reads as a comparison of levels. The dots plot changes from one period to the next, not absolute block rates or fee levels.  
  Proposed fix: 点の分布は左上から右下に伸びています。前の期間よりブロックの生成ペースが落ちたペアほど、手数料が上がる傾向が見られました。
- **F12** (major, segment 46): 「数えているのはブロックと手数料率」 incorrectly describes fee rates as counts, as in segment 27.  
  Proposed fix: 統計の対象はブロックと手数料率であり、人ではありません。
- **F13** (major, segment 48): 「最も安いトランザクションが最も大きく動いた」 describes transactions as moving and can be read as referring to low transaction amounts rather than low fee rates.  
  Proposed fix: 手数料率の変化が最も大きかったのは、手数料率が最も低いトランザクションでした
- **F14** (critical, segment 50): 「ブロックが 10% 遅い」 can mean a 10% longer interval rather than 10% fewer blocks per day. 「どのような方法で行っても」 also generalizes to any method, whereas the source claims robustness only across the variants actually run.  
  Proposed fix: 一日あたりのブロック数が 10% 少ないとき、安い側の手数料は約 79% 高く（範囲 46% から 104%）、中央では約 36%、高い側では約 16% 高くなりました（範囲 8% から 24%）。安い側と高い側の差は、実際に行ったどの検定でも保たれました。
- **F15** (critical, segment 61): 「ブロックが 1% 速く来た」 can mean a 1% shorter wait between blocks. The chart estimates the response to 1% more blocks per day.  
  Proposed fix: <b>読み方：</b>各点は、一日あたりのブロック数が 1% 増えたときの手数料率の推定変化を示し、それぞれに推定値の範囲が付いています。
- **F16** (major, segment 62): 「数えているのはブロックと手数料率」 incorrectly describes fee rates as counts, as in segment 27.  
  Proposed fix: 統計の対象はブロックと手数料率であり、人ではありません。
- **F17** (critical, segment 66): 「立証しませんでした」「立証されず」 frame the decision as a failure to prove the effect. The stated result is that the data did not establish the predicted strengthening, and no direction is reported.  
  Proposed fix: 「データからは、効果が強まるとは確認できませんでした。」／「そのため、ここでは効果が強まるか弱まるかを報告しません。<b>確認できず</b>。」
- **F18** (critical, segment 67): 「反応はむしろ弱かったのです」 asserts that the response was weaker, dropping the tentativeness of “if anything.” 「年々上がってきました」 can also imply an increase in every year, rather than an increase over the years.  
  Proposed fix: どちらの測り方でも、推定値はスペース制限の仮説が予測する方向とは逆で、マイニングの集中度が高いとき、反応はどちらかといえば弱い方向でした。ただし、一つ目の測り方では推定値の範囲が広く、反応が強まる可能性も含まれます。また、集中度は、2023–24年の手数料が低かったことなど、ほかの変化と並行して、年を追うなかで上昇しました。
- **F19** (major, segment 82): 「高い測り方」「低い測り方」 do not identify the two assignment scenarios. The passage compares where the two estimate ranges lie, not whether a method or level of concentration is high or low.  
  Proposed fix: 集中度については、二つの測り方で判定が一致することがルールの条件でした。上限シナリオの区間は全体がゼロより右にあります（反応が弱まる方向で、スペース制限の仮説の予測とは逆です）が、下限シナリオの区間はゼロをまたぐため、この問いも未決着のままです。
- **F20** (major, segment 83): 「数えているのはブロックと手数料率」 incorrectly describes fee rates as counts, as in segment 27.  
  Proposed fix: 統計の対象はブロックと手数料率であり、人ではありません。
- **F21** (critical, segment 85): 「2024年以降」 includes 2024. “After 2024” excludes it; the descriptive period starts in 2025.  
  Proposed fix: 2024年より後：手数料の下限
- **F22** (critical, segment 86): 「下限に張り付いていたため」 says the floor caused the lack of a clear response, contradicting the express limitation later in the segment. 「26 ペアの期間」 also obscures that 26 counts pairs of periods, not periods.  
  Proposed fix: 価格がその下限に張り付いていたこの時期、手数料の中央値には、ブロックの生成ペースに対する明確な反応は見られませんでした（期間のペアは 26 組、生成ペースの 1% の変化あたりの反応は約 0%）。
- **F23** (critical, segment 90): 「なぜ結果はこう見えるのか？」 drops “might” and introduces ordinary competition as the explanation rather than a possible explanation.  
  Proposed fix: <b>どのような仕組みで、このような結果が生じ得るのでしょうか？</b>ブロックの供給が少ないと、入札者は限られたスペースを取り合い、価格が上がります。上昇幅が最も大きいのは、それまでの支払額が最も少なかった入札者です。
- **F24** (critical, segment 92): 「集中度の検定は未解決」 can suggest the test was not completed. 「制限とは逆の向き」 fails to distinguish evidence pointing against a prediction of restriction from evidence that restriction itself did not occur.  
  Proposed fix: 集中度については、検定から結論は出ませんでした。時間の経過を考慮した感度分析では、推定結果はスペース制限の仮説が予測する方向とは逆を示しました。
- **F25** (critical, segment 96): 「最終的な検定はどちらも立証しませんでした」 substitutes failure to prove for the stated result that neither proposed answer was established.  
  Proposed fix: 初期の探索では満杯度と集中度について答えが示唆されましたが、最終的な検定では、どちらの答えも確認できませんでした。
- **F26** (major, segment 97): 「容量制限の運用上の予測」 reads as a forecast about operations. Here the prediction is a measurable implication of the capacity-restriction mechanism.  
  Proposed fix: 容量制限の仮説から導かれる検証可能な予測の一つ（プールの集中度が高いときに反応が強まること）を、二つの割り当てシナリオのもとで検定しました。
- **F27** (critical, segment 103): 「覚悟してください」 adds an alarmed directive to a plain expectation. 「いつも」 changes “usually” to an exceptionless habit, and 「到着が遅くなっている」 can imply a recently worsening delay rather than a sustained slow pace.  
  Proposed fix: ブロックの生成ペースが遅い状態が続いているときにビットコインを送ると、ふだん最低水準の手数料を払っている場合は特に、手数料が高くなると見込まれます。
- **F28** (major, segment 106): 「大きなトランザクション」 can refer to a larger amount of bitcoin sent. The comparison is by transaction size in virtual bytes.  
  Proposed fix: 手数料率が同じなら、使うブロックスペースが大きいトランザクションほど、手数料の総額は高くなります。
- **F29** (critical, segment 110): 「予測の検定は未解決」 attaches the inconclusive status to the running of the test rather than its outcome. 「より敏感になる」 leaves unclear what fees would be more sensitive to.  
  Proposed fix: マイニングが集中していると、スペース制限によって手数料がブロック供給の変化により強く反応する、という予測を検定しましたが、結論は出ませんでした。ここでは誰の意図も測っていません。
- **F30** (critical, segment 116): In 「専用の実行スクリプトと、それらの期間を見る前に定めたルール」, the timing requirement applies only to the rules. The source also places the dedicated runner before inspection of those periods.  
  Proposed fix: 2027年の検定には、その年の期間データを見る前に用意する専用の実行スクリプトと、同じくデータを見る前に定めるルールを使います。検定結果は日付入りの新しいバージョンとして公開し、このバージョンも残します。
- **F31** (critical, segment 131): 「高さ」「タイムスタンプの期間」 do not clearly identify block height and the elapsed time used as the supply denominator. 「ブロックウェイトに対して」 also leaves the basis of the fee-rate percentiles unclear.  
  Proposed fix: ブロック高 979,892 までの全ブロックについて、ブロックごとの統計（getblockstats の手数料率パーセンタイル。Bitcoin Core が coinbase を除外し、ブロックウェイトを基準に算出します。ほかに、ブロックウェイトと coinbase タグ）から、2,016 ブロックで構成される完全な難易度期間を作ります。供給 = 2,015 個のブロック間隔 ÷ 期間の両端のタイムスタンプの差（日数）（一日あたりブロック数）。
- **F32** (major, segment 131): 「同一歴史の分析」 does not clearly convey that the frozen analysis reused the data already examined in exploration.  
  Proposed fix: プロトコル P020 は、同じデータを使った三回の探索セッションの後に凍結されたもので、そのデータを再び使う分析について、四つの仮説とその判定ルールを定めています。
- **F33** (critical, segment 131): 「下限 +44%」「上限 +28%」 can be read as endpoints of one effect estimate. They are separate estimates from two concentration-assignment scenarios.  
  Proposed fix: H3 HHI の四分位範囲にわたる集中度の交互作用を |傾き| に対する割合で示すと、下限シナリオでは +44%（-13% から +148%）で未解決、上限シナリオでは +28%（+12% から +199%）で予測とは逆方向です。全体として<b>未解決</b>です。
- **F34** (critical, segment 133): 「同一歴史の分析」 obscures the reuse of explored data, and 「事前に定め支持された安い側の結果」 says the result itself was fixed in advance. What was fixed was the check, not its outcome.  
  Proposed fix: すでに探索したデータを再び使った、凍結済みの分析（P020）一つに基づく結果です。ブラインドではなく、まだ使っていないデータを取っておいて行う確認でもありません。すべてのブロックは探索時に調べていました。事前に定めた解釈ルール（H3 が未解決なら、供給と手数料率の関係、および満杯度に絞り、H2 と H1b の結果に応じて結論を限定する）に従い、H2 が支持されなかったため、満杯度についての文は結論から外します。結論は供給と手数料率の関係であり、事前に定めた検定 H1b が支持した「手数料市場の安い側で反応が強い」という結果を添えて、その関係を限定します。満杯度は知見として報告しません。
- **F35** (critical, segment 136): 「相対的な満杯度の区間」 sounds like an interval for fullness itself. The new interval is for the fullness-related difference in slopes expressed relative to the reference slope.  
  Proposed fix: 今回の実行で新たに得られたのは、ブートストラップ区間、固定した満杯度による区分、安い側と高い側の傾きの差（安い側から高い側を引いた値）の区間、満杯度による傾きの差を基準の傾きに対する割合で表した区間、そして感度分析です。
- **F36** (critical, segment 136): 「条件を満たす最小標本」 describes a particular sample. The commitment is to set the minimum eligible sample size before examining any 2027 period.  
  Proposed fix: 単年用の実行スクリプト、分析に必要な適格ペアの最小数、解釈ルールについては、2027年のどの期間のデータも調べる前に、バージョン管理とテストを行い、タイムスタンプを付けます。
- **F37** (critical, segment 139): 「低い水準での大きな割合」 obscures the distinction between a larger percentage change and a larger absolute change. 「承認済みブロックから外れれば」 can imply removal after confirmation rather than low-fee transactions not being included in confirmed blocks.  
  Proposed fix: 基準となる手数料率が低ければ、変化率が大きくても、sat/vB や手数料総額で見た変化が大きいとは限りません。誰も入札額を変えなくても、手数料率の低いトランザクションが承認されたブロックに取り込まれなくなるだけで、ブロックの p10 は上がり得ます。したがって、入札額の変化と、取り込まれるトランザクションの選別は、どちらも考えられる仕組みです。
- **F38** (major, segment 141): 「承認された手数料率」 suggests approval of fee rates. The source refers to the mix of fee rates among confirmed transactions. 「制御しません」 can also be read as physical control rather than statistical adjustment.  
  Proposed fix: 「承認されたトランザクションの手数料率の分布や、一つのブロックに収められる量を変え得ます。」／「二つ目の期間のビットコイン価格リターンをモデルに入れても、トランザクション需要、ボラティリティ、局面の変化の影響を調整したことにはなりません。」
- **F39** (critical, segment 142): 「約 16 週のブロック」 and 「ブロック長」 can refer to Bitcoin blocks in this study. Here they refer to contiguous blocks of observations used for bootstrap resampling.  
  Proposed fix: 「推定値が特定の時期のデータ（再標本化では約 16 週分をひとまとまりとして扱います）にどれだけ左右されるか」／「2,000 回の再標本化と、再標本化のブロック長や満杯度の定義を変えた分析を再現した監査」
- **F40** (critical, segment 146): 「ブロックの中央値の手数料率」 can be read as the fee rate of a median block. The coefficient relates a change in the median fee-rate measure to a change in blocks per day across consecutive periods.  
  Proposed fix: 2016–2024年の連続する難易度期間を比べると、一日あたりのブロック数の変化の対数ポイントあたり、手数料率の中央値は -2.89 対数ポイント変化しました（-3.62 から -1.82、価格リターンの影響を調整済み）。
- **F41** (critical, segment 148): 「中央値の傾き」 can be read as the median of several slopes. The denominator is the slope estimated for the median fee rate; “fuller” and “slacker” refer to the two period groups.  
  Proposed fix: 満杯ブロック比率が高い期間群の傾きから低い期間群の傾きを引いた差を、手数料率の中央値について推定した傾きに対する割合で示すと、-49%（-144% から +14%）です。
- **F42** (critical, segment 149): 「下限 +44%」「上限 +28%」 can be mistaken for the two endpoints of one effect rather than results under separate concentration assignments.  
  Proposed fix: 集中度の四分位範囲にわたる傾きの変化を傾きに対する割合で示すと、下限シナリオでは +44%（-13% から +148%）、上限シナリオでは +28%（+12% から +199%、スペース制限の予測とは逆方向）です。事前に定めたルールでは、全体として未解決です。
- **F43** (critical, segment 157): 「反証」 reads as a definitive refutation. “Contradicted” is the decision label for an interval lying wholly in the direction opposite to the prediction.  
  Proposed fix: 上限 &lt; 0 なら支持、下限 &gt; 0 なら予測と矛盾
- **F44** (critical, segment 160): 「期間内の満杯ブロック比率の中央値（≥ 3,998,000 WU）」 makes the weight cutoff look like a property of the median share. The weight cutoff defines a full block, while the median share across the test window defines the two period groups.  
  Proposed fix: H2：傾き（満杯ブロック比率が高い期間群）− 傾き（満杯ブロック比率が低い期間群）を、手数料率の中央値について推定した傾きの絶対値に対する割合で示します。満杯ブロック（ウェイト ≥ 3,998,000 WU）の比率について、検定対象期間全体の中央値で区分します。上限 ≤ −25% なら支持。ほかの区分はプロトコルを参照。
- **F45** (critical, segment 163): 「実質的に制限の向き」 makes “material” sound like approximate agreement with a direction. The decision requires an interaction large enough to matter and in the predicted direction, under both assignment scenarios.  
  Proposed fix: 集中度の下限・上限シナリオそれぞれに、互いに排他的な五つの判定区分があります。両シナリオで交互作用が実質的な大きさに達し、かつスペース制限の予測と同じ方向にある場合に限り、全体として「整合」とします。両シナリオの判定が「予測とは逆方向」または「実質的な交互作用なし」に該当する場合に限り「不支持」とし、それ以外は未解決とします。
- **F46** (critical, segment 164): 「下限 +44%」「上限 +28%」 label assignment scenarios as if they were interval endpoints.  
  Proposed fix: 下限シナリオ：+44%（-13% から +148%）、未解決。上限シナリオ：+28%（+12% から +199%）、予測とは逆方向。
- **F47** (critical, segment 168): 「絶対値」 means mathematical absolute value, but the fullness interval contains negative values. “Absolute” here means the unnormalized difference in slopes. 「傾きの分母」 also reverses the relationship: the slope is the denominator of the reported share.  
  Proposed fix: <b>HC1 正規区間：</b>手数料率の中央値について推定した傾きは -3.56 から -2.22。満杯度による傾きの差は -2.82 から 0.01（割合に換算する前の値）。集中度は下限シナリオで -6% から +93%、上限シナリオで +9% から +47%。集中度の区間は、割合の分母に使う傾きを固定して求めています。
- **F48** (critical, segment 169): 「3,990,000 WU での満杯度」 can be read as an estimate at that particular block weight. The weight is the alternative threshold used to classify blocks as full.  
  Proposed fix: <b>満杯ブロックの判定基準を 3,990,000 WU とした場合：</b>
- **F49** (critical, segment 170): 「下限 +102%」「上限 +31%」 again look like the endpoints of one effect. They are estimates from different concentration-assignment scenarios.  
  Proposed fix: 下限シナリオでは +102%（+16% から +293%）、上限シナリオでは +31%（+8% から +198%）。
- **F50** (critical, segment 171): 「満杯度の割合 -29% から -68%」 can be read as a negative share of full blocks. The numbers are the fullness-related difference in slopes relative to the reference slope. 「両方の境界」 also obscures that the concentration range covers two assignment scenarios.  
  Proposed fix: 満杯度による傾きの差を基準の傾きに対する割合で示すと -29% から -68%。集中度による傾きの変化の割合は、下限・上限の両シナリオで +17% から +119%。
- **F51** (critical, segment 175): 「ブロックウェイトの第 10、50、90 パーセンタイル」 can be read as percentiles of block weights across blocks. Bitcoin Core takes the fee-rate percentiles by weight within each block.  
  Proposed fix: <b>手数料率：</b>getblockstats の手数料率パーセンタイル（Bitcoin Core が各ブロック内で coinbase を除外し、累積ブロックウェイトの第 10、50、90 パーセンタイルに対応する手数料率を算出。単位は sat/vB）。
- **F52** (critical, segment 177): 「期間全体の中央値」 does not distinguish the test window from a single difficulty period. The split uses the median of the period-level full-block shares across the test window.  
  Proposed fix: 満杯ブロック比率が高い期間群と低い期間群を分ける基準は、検定対象期間全体での、難易度期間ごとの満杯ブロック比率の中央値（0.095）に固定しています。
- **F53** (critical, segment 178): 「手数料の結果を見る前にコミットした」 says only that the authors had not looked at the results. The source dates the pool-list commit to before any fee result, not merely before inspection.  
  Proposed fix: プール自身が書き込む coinbase タグを、手数料に関する結果が出る前にコミットしたプール一覧と照合しています。
- **F54** (critical, segment 181): 「約一週間の出来事」 leaves it unclear whether the two episodes lasted about a week each or about a week in total. The duration describes the individual episodes.  
  Proposed fix: 2017年8月と11月にそれぞれおよそ一週間続いたブロック生成ペースの低下を自然実験として使い、ビットコインのトランザクション需要の弾力性を約 0.4–0.7 と推定しました。
- **F55** (critical, segment 181): 「供給と手数料の反応が集中度とともに強まる」 can mean that supply and fees both respond to concentration. The prediction is that concentration strengthens the response of fees to supply. 「検定は未解決」 also obscures that this was the outcome of a completed test.  
  Proposed fix: 私たちは、彼らのメカニズムから導かれる予測の一つ、すなわち、集中度が高いとブロック供給の変化に対する手数料の反応が強まるという予測を検定しましたが、結論は出ませんでした。
- **F56** (major, segment 182): 「容量制限の運用上の予測」 again reads as a forecast about operations rather than a testable implication of the proposed mechanism.  
  Proposed fix: 容量制限の仮説から導かれる検証可能な予測の一つ（プールの集中度が高いときに反応が強まること）を、二つの割り当てシナリオのもとで検定しました。
- **F57** (major, segment 201): 「集中度の二つの境界」 suggests two limits on true concentration. The table contains results from the two conditional assignments defined in segment 178.  
  Proposed fix: 集中度の下限・上限シナリオそれぞれの値
- **F58** (major, segment 209): 「ブロック間の中央値」 can be read as a statistic of differences or intervals between blocks. The measure takes the median of the per-block values.  
  Proposed fix: <a href="/methods/measures/#period-fee-rate-percentile">期間の手数料率パーセンタイル（各ブロックの値の中央値）</a> <span class="muted">(第 1 版)</span>

## Could not verify

- The chart itself was not supplied. Segment 37 labels both axes as changes, while segment 43 omits “change” in the English. The Japanese follows each source label; the supplied text does not establish whether they describe different chart variants.
- In segment 163, the English does not explicitly resolve whether a mixed pair of classifications—one opposite and one with no material interaction—satisfies the overall “not supported” rule. The protocol or runner would be needed to verify that case.

# Translation review: /ja/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ac0694e7dce0ec2c9748ebe3c816f524233053d51a19303ed55ad81759384c43`; 22189 tokens in, 10091 out; about $0.15.

Segments reviewed this round: [1, 2, 4, 10, 15, 21, 24, 49, 50, 52, 66, 84, 87, 88, 91, 102, 110, 130, 136, 142, 157, 173, 197, 198, 217, 219, 230, 232, 235, 237, 238, 239, 241, 242, 245, 246, 248, 251, 252, 261, 263, 267, 269, 271, 273, 275, 276, 317] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The main result is recognizable, but some passages change what was measured or imply greater certainty than the English. The description and several chart labels also need clarification to work on their own.

## Findings

- **F1** (major, segment 1): 「処理ペースが落ちたとき」 folds the slowdown into the question and drops the headline’s explicit statement that Bitcoin sometimes ran slowly.  
  Proposed fix: ビットコインの処理が遅くなることがありました。そのとき、手数料は上がったのでしょうか？
- **F2** (major, segment 2): 「ブロックの生成ペース」 drops the explanation that blocks are batches of transactions, and 「スペース単位」 does not say what space is being priced. Both matter in a standalone search description.  
  Proposed fix: 2016–2024年、ビットコインでは、トランザクションをまとめたブロックができるペースが遅かったときに、ブロック内のスペース一単位あたりの手数料が上がり、速かったときに下がりました。上がり下がりが最も大きかったのは、最も安いスペースの手数料でした。
- **F3** (critical, segment 2): 「満杯のブロックや大手マイナーの影響は未解決です」 can be read as saying there was an effect and only its nature is unresolved. The English leaves open whether either factor mattered at all.  
  Proposed fix: ブロックが満杯だったことや大手マイナーが手数料の動きに関係していたかどうかは、確定していません。
- **F4** (critical, segment 10): 「上昇率が最も大きく」 specifies a percentage increase, whereas this English summary says only that the lowest fees rose the most.  
  Proposed fix: <b>2016–2024年、ビットコインでは、ブロックができるペースが遅かったときに手数料が高く、最も低い手数料が最も大きく上がりました。</b>
- **F5** (major, segment 15): 「より満杯だったときほど」 sounds like a graded relationship with increasing fullness. The English asks for a comparison between times when blocks were fuller and other times.  
  Proposed fix: ブロック（トランザクションのまとまり）の空きが少なかったとき、手数料はさらに大きく上がったのでしょうか。
- **F6** (major, segment 24): 「次のブロックにまとめて取り込まれる」 does not explicitly define a block as a batch of transactions. 「通常の手数料」 can also sound like a standard charge rather than the typical fee observed.  
  Proposed fix: トランザクションは、次のブロックに入るまで待ちます。ブロックはトランザクションのまとまりです。ブロックができるペースが遅かったときのほうが、典型的な手数料は高くなっていました。
- **F7** (critical, segment 49): 「最も低い手数料率を提示したトランザクションからブロックに入れなくなり」 describes the lowest offers as becoming unable to get in. The hypothesis is that they may be the first left out when space is short.  
  Proposed fix: 一つの可能性は、スペースが足りないときに、手数料率が最も低いトランザクションが先に除外されることです。そうだとすれば、誰も提示額を変えなくても、ブロックに入ったトランザクションの手数料率は高くなります。
- **F8** (major, segment 52): 「一日あたりのブロック数と手数料」 adds axis details the English caption does not give and identifies the fee measure as the fee itself rather than a fee rate.  
  Proposed fix: 各点は、ビットコインのある二週間と、その直前の二週間との比較を示しています（2016–2024年）。
- **F9** (major, segment 66): 「上にある点ほど、前の期間に比べて典型的な手数料率が高くなった」 can make a point’s higher position sound like evidence that fees increased in that period. The vertical position represents the change, which can be positive or negative.  
  Proposed fix: 各点：ある二週間とその直前の二週間との比較。縦軸：前の期間からの典型的な手数料率の変化。
- **F10** (critical, segment 87): The break after 「一つの読み方は、通常の希少性です」 leaves 「ブロックが希少になると手数料率が上がり」 reading as a general causal statement. In the English, it is part of one possible explanation.  
  Proposed fix: 一つの解釈は、通常の需給によるスペース不足で、手数料率が上がり、特に手数料率の低いところで上昇が大きくなった、というものです。
- **F11** (critical, segment 91): 「関係は変わりませんでした」 can mean that the estimated relationship was unchanged. The English says only that the direction persisted when each year was dropped.  
  Proposed fix: 2016–2024年の各年を一年ずつ除いて推定し直した場合も、いずれもブロックの生成ペースが遅い期間ほど手数料率が高いという結果でした。
- **F12** (critical, segment 130): For H2, 「高い期間群の傾きから低い期間群の傾きを引いた差」 and 「手数料率の中央値について推定した傾き」 assert a subtraction order and identify a denominator that the English does not specify here. These additions affect how readers interpret the sign and the percentage.  
  Proposed fix: H2 満杯度で分けた期間群の傾きの差を |傾き| に対する割合で示した値は -49%（-144% から +14%）：<b>未解決</b>。
- **F13** (major, segment 136): 「データを取っておく確認」 can mean keeping or collecting data during the check. The disclosure is that this was not a check on unused data set aside for confirmation.  
  Proposed fix: <b>結果を知らない状態での分析でも、確認用に取っておいた未使用データでの分析でもありません：</b>
- **F14** (critical, segment 136): 「基準の傾きに対する割合」 can be read as dividing by the signed slope. The relative-fullness measure described in segment 130 uses the absolute value of the slope.  
  Proposed fix: 満杯度による傾きの差を、基準となる傾きの絶対値に対する割合で表した値の区間
- **F15** (major, segment 136): 「一年の窓を実行できません」 is a literal rendering that obscures what the frozen script cannot do: run the analysis on a one-year data window as written.  
  Proposed fix: 凍結されたスクリプトは、そのままでは一年分のデータを対象に分析を実行できません。
- **F16** (critical, segment 157): 「誰かが払った額」 switches from the fee rate being defined to a total amount paid. The limitation is that the statistic does not represent any individual user’s actual fee rate.  
  Proposed fix: 期間全体のトランザクションをまとめて求めたパーセンタイルではなく、個々の利用者が実際に支払った手数料率を示すものでもありません。
- **F17** (major, segment 197): 「日次の手数料率を混雑、価格、SegWit の採用に対して推定」 is a literal rendering of “estimate … against” that obscures what the cited study estimated: the relationship of daily fee rates to those factors.  
  Proposed fix: 2016–2021年について、日ごとの手数料率と、混雑、価格、SegWit の採用との関係を推定し
- **F18** (major, segment 197): 「その検定は未解決でした」 can suggest the test itself remained unfinished. The test was run; its result did not settle the prediction.  
  Proposed fix: 私たちは、そのしくみから導かれる予測の一つ、すなわち集中度が高いほど供給の変化に対する手数料の反応が強まるという予測を検定しましたが、結論は出ませんでした。
- **F19** (major, segment 198): 「手数料市場の三つの点」 does not identify what the three points are and can sound like three market locations. The comparison is at three levels of the fee-rate distribution.  
  Proposed fix: 手数料率の低い水準、中央値、高い水準の三つについて、供給と手数料の関係を測り
- **F20** (critical, segment 230): 「関係は変わりませんでした」 can mean that the estimate was unchanged, not merely that the estimated direction was the same in each leave-one-year-out run.  
  Proposed fix: 2016–2024年の各年を一年ずつ除いて推定し直した場合も、いずれもブロックの生成ペースが遅い期間ほど手数料率が高いという結果でした。
- **F21** (major, segment 232): 「手数料率が最も低い層」 drops the transactions named in the English. On its own, the heading leaves readers to guess what is grouped into tiers.  
  Proposed fix: トランザクションの手数料率は、最も低い水準で最も大きく変動しました
- **F22** (critical, segment 235): 「最も低い手数料率を提示したトランザクションからブロックに入れなくなり」 makes the lowest offers sound unable to get in. The English proposes that they may be the first left out, not that inclusion becomes impossible.  
  Proposed fix: 一つの可能性は、スペースが足りないときに、手数料率が最も低いトランザクションが先に除外されることです。そうだとすれば、誰も提示額を変えなくても、ブロックに入ったトランザクションの手数料率は高くなります。
- **F23** (major, segment 235): 「ウォレットの初期設定」 can refer to settings the user chooses during initial setup. The alternative in the English is the wallet’s default settings.  
  Proposed fix: ウォレットのデフォルト設定
- **F24** (major, segment 242): The standalone alt text replaces the English explanation of the ranges with the unexplained term 「95% 区間」. It should tell readers that the ranges show uncertainty in the estimates, without implying a 95% probability that the true value is inside.  
  Proposed fix: 2016–2024年のビットコインの推定値を点で示し、推定の不確かさを95%区間で示しています。ブロック（トランザクションのまとまり）の空きが少なかったときや、少数の大手マイナーがブロックの大半を作ったときに、手数料がさらに大きく上がったかどうかは、どの区間からも判断できません。
- **F25** (major, segment 245): 「少数のマイニングプール」 conveys the number of pools but drops “big,” the size qualifier in the chart label.  
  Proposed fix: 大手マイニングプールへのブロック生成の集中（下限シナリオ）
- **F26** (major, segment 246): 「少数のマイニングプール」 conveys the number of pools but drops “big,” the size qualifier in the chart label.  
  Proposed fix: 大手マイニングプールへのブロック生成の集中（上限シナリオ）
- **F27** (major, segment 248): The standalone alt text replaces the English explanation of the ranges with the unexplained term 「95% 区間」. It should tell readers that the ranges show uncertainty in the estimates, without implying a 95% probability that the true value is inside.  
  Proposed fix: 2016–2024年のビットコインの推定値を点で示し、推定の不確かさを95%区間で示しています。ブロック（トランザクションのまとまり）の空きが少なかったときや、少数の大手マイナーがブロックの大半を作ったときに、手数料がさらに大きく上がったかどうかは、どの区間からも判断できません。
- **F28** (major, segment 251): 「少数のマイニングプール」 conveys the number of pools but drops “big,” the size qualifier in the chart label.  
  Proposed fix: 大手マイニングプールへのブロック生成の集中（下限シナリオ）
- **F29** (major, segment 252): 「少数のマイニングプール」 conveys the number of pools but drops “big,” the size qualifier in the chart label.  
  Proposed fix: 大手マイニングプールへのブロック生成の集中（上限シナリオ）
- **F30** (major, segment 261): 「少数のマイニングプール」 conveys the number of pools but drops “big,” the size qualifier in the chart label.  
  Proposed fix: 大手マイニングプールへのブロック生成の集中（下限シナリオ）
- **F31** (major, segment 263): 「少数のマイニングプール」 conveys the number of pools but drops “big,” the size qualifier in the chart label.  
  Proposed fix: 大手マイニングプールへのブロック生成の集中（上限シナリオ）
- **F32** (critical, segment 269): 「ほぼゼロの、不確かな反応を示しました」 can describe an observed, erratic response rather than uncertainty about a near-zero estimate. The range is uncertainty around the estimate, not a description of how the response behaved.  
  Proposed fix: 手数料がその下限に近かったとき、ブロックの生成ペースの変化に対する典型的な手数料率の反応は、推定ではほぼゼロでしたが、不確かさがありました（26 ペア。ブロックの生成ペースが 1% 変化するごとに約 0%、おおよそ −1% から +1%）。
- **F33** (major, segment 276): 「集中度の検定は未解決でした」 can suggest that the test was unfinished rather than that the completed test did not settle the question. 「時間の効果」 can also be read as the effect of waiting, rather than effects associated with the time period.  
  Proposed fix: 集中度については、検定を行いましたが結論は出ませんでした。また、供給 × 年の項を加えた追加の確認（時期による影響を取り除くものではありません）は、スペース制限の予測とは逆の方向を示しました。

## Could not verify

- Whether segment 235’s 「検証していない代替説明」 exactly matches the Japanese heading it references; the destination heading was not supplied.
- The subtraction order and exact reference slope for H2 in segment 130; the supplied English reports a difference as a share of |slope| without defining either in that segment.

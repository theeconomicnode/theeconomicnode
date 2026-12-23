# Translation review: /ja/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `eda1e6778d2a498479c6774c0c6eb098393a230b59c895daa08e34e434c8632d`; 45828 tokens in, 14437 out; about $0.24.

## Verdict

Only after the fixes below. The translation loses the comparison in the headline, sometimes makes a slower rate of block production sound like a delay in individual blocks, and blurs several distinctions between an estimate, a possible explanation and a finding. Some standalone chart text also obscures what was measured or compared.

## Findings

- **F1** (critical, segment 1): 「ビットコインが遅い」does not identify what slowed, and「手数料は上がったのでしょうか」drops “when it did,” turning the comparison into a general question about fees.  
  Proposed fix: ビットコインでは、トランザクションをまとめて処理するペースが落ちることがありました。そのとき、手数料は上がったのでしょうか？
- **F2** (critical, segment 2): 「遅く来る」can mean that individual blocks arrived late, and「最も安いスペースで最大でした」can mean fees were highest there, rather than that the fee change was greatest there. 「影響は未解決」also leaves unclear that the study did not settle whether either factor mattered.  
  Proposed fix: 2016–2024年のビットコインでは、トランザクションをまとめたブロックの生成ペースが遅くなったとき、ブロック内のスペース一単位あたりの手数料は上がり、生成ペースが速くなったときは下がりました。変動が最も大きかったのは、手数料が最も安いスペースでした。満杯のブロックや大手マイナーがこの関係に影響したかどうかは、確定していません。
- **F3** (critical, segment 4): As in the title,「ビットコインが遅い」does not identify what slowed, and the second sentence drops the condition “when it did.”  
  Proposed fix: ビットコインでは、トランザクションをまとめて処理するペースが落ちることがありました。そのとき、手数料は上がったのでしょうか？
- **F4** (major, segment 10): 「ブロックが遅い」does not tell a standalone reader that the finding concerns how frequently Bitcoin produced blocks. 「最も大きく上がりました」also leaves room to read the result as the biggest increase in absolute fee units.  
  Proposed fix: <b>2016–2024年、ビットコインでブロックの生成ペースが遅かった時期には手数料が高く、最も低い手数料の上昇率が最も大きくなりました。</b>
- **F5** (critical, segment 15): In the question about large miners,「大きく上がった」asks whether fees rose substantially, not whether they rose more under that condition.  
  Proposed fix: それとも、少数の大手マイナーがブロックの大半を作っていたときに、手数料はより大きく上がったのでしょうか。
- **F6** (major, segment 21): 「前の期間よりブロックが遅く来た」can be read as blocks arriving late, and「安い側」does not name the part of the fee market whose rate changed most.  
  Proposed fix: 調べた2016–2024年には、前の期間よりブロックの生成ペースが遅かった期間に手数料率が上がり、変動が最も大きかったのは手数料率の低い部分でした。
- **F7** (major, segment 24): 「トランザクションは、トランザクションのまとまりである次のブロックを待ちます」obscures that transactions are waiting to be included. 「ブロックが遅く来た」can mean individual blocks arrived late rather than that they were produced less frequently.  
  Proposed fix: トランザクションは、次のブロックにまとめて取り込まれるまで待ちます。ブロックが生成されるペースが遅かった時期には、通常の手数料はより高くなっていました。
- **F8** (critical, segment 49): 「残ったものの手数料率が上がる」can mean the remaining transactions individually increased their rates, even though this explanation holds bids fixed and changes which transactions make it into blocks.  
  Proposed fix: 一つの可能性は、スペースが足りないとき、最も低い手数料率を提示したトランザクションからブロックに入れなくなり、誰も提示額を変えなくても、ブロックに入ったトランザクションについて測った手数料率が上がる、というものです。
- **F9** (major, segment 50): 「出し惜しみしていても」can read as “even despite withholding.” The English presents withholding as another possible mechanism that could affect the low-fee end first.  
  Proposed fix: マイナーがスペースを出し惜しみすることでも、手数料率の低い部分が先に影響を受ける可能性があります。
- **F10** (major, segment 52): 「ビットコインの二週間」is a literal rendering that does not tell a standalone chart reader what the two weeks contain or what the dots compare.  
  Proposed fix: 各点は、ビットコインの一日あたりのブロック数と手数料を、ある二週間とその直前の二週間とで比べた結果です（2016–2024年）。
- **F11** (critical, segment 66): 「縦軸：典型的な手数料率」reads as a fee-rate level, not the direction of change relative to the preceding period.  
  Proposed fix: 各点：ある二週間とその直前の二週間との比較。上にある点ほど、前の期間に比べて典型的な手数料率が高くなったことを示します。
- **F12** (critical, segment 84): 「変化を、対数で記録」can be read as taking the logarithm of each change. The changes are differences between the logged values for the two periods.  
  Proposed fix: 期間のペアごとに、一日あたりのブロック数と、最も安い十分の一を区切る手数料率、中央値の手数料率、最も高い十分の一を区切る手数料率について、それぞれ対数値の差を記録しています。
- **F13** (major, segment 87): 「出し惜しみしても」makes withholding sound concessive rather than a possible cause. In the next sentence,「両者」appears to refer to mining and demand, which the clause has already said move together, rather than the block-supply and fee relationship being explained.  
  Proposed fix: マイナーやマイニングプールがスペースを出し惜しみすることでも、手数料が上がり、手数料率が最も低いトランザクションが先に影響を受ける可能性があります。価格が変動する際の活動の急増など、マイニングと需要の両方を動かす要因によっても、ブロックの供給と手数料が連動する可能性があります。
- **F14** (critical, segment 88): 「検定した年全体の中央の水準」can refer to the level at the chronological midpoint. The comparison is to the median share of full blocks across the periods studied.  
  Proposed fix: 満杯のブロックが多い期間（その期間の満杯ブロックの比率が、調査対象の全期間における同じ比率の中央値を上回る場合）では、効果は強かったのでしょうか。
- **F15** (critical, segment 91): 「手数料率は高いままでした」can mean fees remained at a high level. The leave-one-year-out check found that the relationship kept the same direction in each re-estimation.  
  Proposed fix: 2016–2024年の各年を一年ずつ除いて推定し直しても、ブロックの生成ペースが遅い期間ほど手数料率が高いという関係は変わりませんでした。これは全期間をまとめた推定値のチェックであり、年ごとの推定ではありません。
- **F16** (major, segment 102): 「それを上回るトランザクション」does not say what is above the floor. It is the fee rates offered by those transactions, not the transactions or their total amounts.  
  Proposed fix: 手数料率が下限（観測された最低の手数料率）にあるとき、どれだけのブロックスペースが使われず、下限を上回る手数料率を提示するトランザクションは、どの程度の手数料率を提示しているのでしょうか。
- **F17** (critical, segment 110): 「スペース制限によって……反応する」frames restriction as the operative cause in concentrated mining. The test concerns what would happen if space were restricted, not whether an observed restriction caused the response.  
  Proposed fix: 仮にスペースが制限されているなら、マイニングが集中しているときほど手数料がブロック供給の変化に強く反応するはずだ、という予測を検定しましたが、結論は出ませんでした。
- **F18** (critical, segment 130): 「ブロックあたり 8 ペア」can be read as eight pairs per Bitcoin block. The eight pairs make up one block of consecutive observations for bootstrap resampling.  
  Proposed fix: 区間は、連続する 8 ペアをひとまとまりとする循環移動ブロック・ブートストラップで、2,000 回再標本化し、パーセンタイル法で求めています。
- **F19** (critical, segment 136): 「安い側と高い側の差および相対的な満杯度の区間」can say that the cheap–dear difference itself was new and that the other interval describes fullness itself. What was new was the interval for each slope contrast, with the fullness contrast expressed relative to the reference slope.  
  Proposed fix: 実行で新たに得られたのは、ブートストラップ区間、満杯度の固定区分、安い側と高い側の傾きの差の区間、満杯度による傾きの差を基準の傾きに対する割合で表した値の区間、そして感度分析です。
- **F20** (major, segment 142): 「ブロック長と満杯度の変種を再生した」does not make clear that the audit reran the resampling and also checked variants of the resampling block length and the fullness definition.  
  Proposed fix: 2,000 回の再標本化を再実行し、再標本化で使うひとまとまりの長さや満杯度の定義を変えた場合も検証した監査では、推定値が未定義になったり、階数不足が生じたりした再標本はありませんでした。そのため、未定義の再標本に関するプロトコルの 2.5% ルールは適用されず、区分は一つも変わっていません。
- **F21** (critical, segment 157): 「ウェイトで重み付けした手数料率の第 10、50、90 パーセンタイル」can mean percentiles of rates that were first multiplied by weight. The percentile positions are determined by cumulative weight; the reported quantities are fee rates.  
  Proposed fix: <b>手数料率：</b>getblockstats の手数料率パーセンタイル（Bitcoin Core が coinbase を除き、手数料率順にトランザクションのウェイトを積み上げて、ブロックウェイトの第 10、50、90 パーセンタイルに当たる手数料率を求めます。単位は sat/vB）。
- **F22** (critical, segment 173): 「ブロックあたり 8 ペア」can be read as a count per Bitcoin block rather than the size of a resampling block.  
  Proposed fix: 区間は、連続する 8 ペアをひとまとまりとする循環移動ブロック・ブートストラップで、2,000 回の再標本化とパーセンタイル法を用いて求めた 95% 区間です。
- **F23** (critical, segment 197): 「プールの集中とともに広がる手数料の開きと『超過手数料』」applies “widen” to excess fees as well as fee spreads. The cited work reports that spreads widen and excess fees increase.  
  Proposed fix: プールの集中度が高いほど手数料の開きが大きくなり、「超過手数料」も増えること
- **F24** (critical, segment 198): 「二週間のペア」can mean a pair spanning two weeks in total. Each pair comprises two periods of two weeks each.  
  Proposed fix: この研究は、2016–2024年の、条件を満たす二週間の期間を二つずつ組にしたペアについて、手数料市場の三つの点で供給と手数料の関係を測り、
- **F25** (major, segment 217): 「次のブロックに入りたい人」literally makes people, rather than their transactions, the things included in blocks. The shorthand is especially misleading here because this paragraph explains the mechanism.  
  Proposed fix: つまり手数料率は価格であり、次に生成されるブロックに自分のトランザクションを入れたい人がどれだけいるかと、それらのブロックがどれだけのスペースを提供するかで決まります。
- **F26** (major, segment 219): 「二週間の期間ごとに上下しました」can mean that block production fluctuated within each period. The chart title refers to changes between the rates measured for different two-week periods.  
  Proposed fix: ビットコインの一日あたりのブロック数は、二週間ごとの期間を比べると増減していました
- **F27** (critical, segment 230): 「手数料率は高いままでした」suggests that fee rates stayed high. What persisted when each year was omitted was the direction of the combined estimate.  
  Proposed fix: 2016–2024年の各年を一年ずつ除いて推定し直しても、ブロックの生成ペースが遅い期間ほど手数料率が高いという関係は変わりませんでした。これは全期間をまとめた推定値のチェックであり、年ごとの推定ではありません。
- **F28** (critical, segment 232): 「手数料率の変化が最も大きかったのは……トランザクションでした」explicitly attributes rate changes to transactions. The result compares changes at points in the distribution, not changes to the bids of individual transactions.  
  Proposed fix: 手数料率の変動が最も大きかったのは、手数料率が最も低い層でした
- **F29** (critical, segment 235): 「提示額が最も低い」can refer to the smallest total fee rather than the lowest fee per unit of space. 「残ったものの手数料率が上がる」can then suggest that those individual bids rose, which is precisely what this explanation does not require.  
  Proposed fix: 一つの可能性は、スペースが足りないとき、最も低い手数料率を提示したトランザクションからブロックに入れなくなり、誰も提示額を変えなくても、ブロックに入ったトランザクションについて測った手数料率が上がる、というものです。
- **F30** (critical, segment 237): 「二週間のペアが約 26 組」can be read as about 26 pairs of weeks, rather than about 26 pairs of two-week periods. That is the sample-size limitation of the planned test.  
  Proposed fix: まだ実施しておらず、一年分のデータから得られるのは、二週間の期間を二つずつ組にしたペアが約 26 組だけなので、結論が出ないかもしれません。
- **F31** (critical, segment 238): 「確認できず」turns “not established” into a confirmation label. The point is that the data do not establish either direction, not that a confirmation exercise failed.  
  Proposed fix: データからは、効果が強まるとは結論づけられませんでした。推定値の不確実性が大きく、まったく差がない可能性を排除できません。また、「満杯」のブロックの定義を少し変えると、推定結果の方向が逆になります。そのため、方向は報告しません。<b>効果の強まりは確立されていません</b>。
- **F32** (critical, segment 239): 「反応は、どちらかといえば弱かったのです」asserts a weaker response as an observed result. The English's “if anything” describes the direction of the estimates, with one interval still allowing a stronger response.  
  Proposed fix: どちらの測り方でも、推定値はスペース制限の予測とは逆で、マイニングの集中度が高いときに反応がむしろ弱まる方向を示しました。ただし、一つ目の測り方では、反応が強まる場合も区間に含まれます。
- **F33** (major, segment 241): 「より満杯のブロックが、より高い手数料を意味するとは、はっきりしませんでした」is a literal construction that obscures the comparison the subtitle is meant to convey.  
  Proposed fix: ビットコインのブロックは、トランザクションのまとまりです。ブロックの空きが少なかったときに手数料がより高かったかどうかは、はっきりしませんでした。
- **F34** (major, segment 242): 「95% の区間を付けた点」does not say what the points estimate, and「大半を作っていた」leaves the object implicit. The standalone alt text should identify the Bitcoin blocks and the two comparisons.  
  Proposed fix: 2016–2024年のビットコインについて、ブロック（トランザクションのまとまり）の空きが少なかった場合と、少数の大手マイナーがブロックの大半を作った場合の推定値を、点と 95% 区間で示しています。どちらの場合も、手数料がより大きく上がったかどうかは区間から判断できません。
- **F35** (major, segment 245): 「大手マイニングプールの集中」sounds as though concentration was measured only among large pools. The scenario measures how much block production is concentrated in a few pools.  
  Proposed fix: 少数のマイニングプールにブロック生成が集中（下限シナリオ）
- **F36** (major, segment 246): 「大手マイニングプールの集中」suggests a measure restricted to large pools, rather than concentration of block production in a few pools.  
  Proposed fix: 少数のマイニングプールにブロック生成が集中（上限シナリオ）
- **F37** (major, segment 248): As in segment 242,「95% の区間を付けた点」does not say what the points estimate, and「大半を作っていた」leaves the object implicit in standalone alt text.  
  Proposed fix: 2016–2024年のビットコインについて、ブロック（トランザクションのまとまり）の空きが少なかった場合と、少数の大手マイナーがブロックの大半を作った場合の推定値を、点と 95% 区間で示しています。どちらの場合も、手数料がより大きく上がったかどうかは区間から判断できません。
- **F38** (major, segment 251): 「大手マイニングプールの集中」suggests a measure restricted to large pools.  
  Proposed fix: 少数のマイニングプールにブロック生成が集中（下限シナリオ）
- **F39** (major, segment 252): 「大手マイニングプールの集中」suggests a measure restricted to large pools.  
  Proposed fix: 少数のマイニングプールにブロック生成が集中（上限シナリオ）
- **F40** (major, segment 261): 「大手マイニングプールの集中」misidentifies the table row as concentration among large pools only.  
  Proposed fix: 少数のマイニングプールにブロック生成が集中（下限シナリオ）
- **F41** (major, segment 263): 「大手マイニングプールの集中」misidentifies the table row as concentration among large pools only.  
  Proposed fix: 少数のマイニングプールにブロック生成が集中（上限シナリオ）
- **F42** (major, segment 267): 「これらの合計」suggests literal sums. The limitation is that an individual pool's behavior might not register in the aggregate results.  
  Proposed fix: 一つのプールがそうしていても、今回の集計結果に表れるとは限りません。
- **F43** (critical, segment 269): 「下限が効いていた」does not distinguish a binding floor from a floor that merely had some effect, and「平らな結果」does not identify the near-zero response. The English expressly rules out inferring either a binding floor or a causal explanation for the flat estimate.  
  Proposed fix: どちらの件数も、下限が手数料率の動きを実際に制約していたことを示しません。手数料率がブロックの生成ペースに反応できなかったことも、推定された反応がほぼゼロだった原因が下限にあったことも示しません。
- **F44** (critical, segment 271): 「左から右へ、ブロックが前の期間より遅く……来ました」can imply that every point represents a slowdown. The horizontal axis runs from faster to slower relative to the previous period, and the vertical direction indicates the change in the median fee rate.  
  Proposed fix: <b>ブロックの生成ペースが遅い期間ほど、手数料は高くなっていました。</b>各点は、連続する期間の一組です。右に行くほど、前の期間に比べてブロックの生成ペースが遅く（一日あたりのブロック数が少なく）、上に行くほど、前の期間に比べて手数料率の中央値が高くなっています。点は全体として左下から右上に分布しており、ブロックの生成ペースが遅かったことと手数料が高かったことに関連が見られます。線は、ビットコイン価格の動きを考慮したうえで当てはめた関係を示します。件数は凍結した検定の実行後に、データの記述として加えたもので、新しい検定ではありません。
- **F45** (critical, segment 273): 「最も大きい百分率の上昇」can be read as a rise in a percentage-valued measure. The comparison is between proportional increases in fee rates.  
  Proposed fix: この期間には、ブロックの生成ペースが比較的小幅に落ちたときに手数料率が大きく上がり、上昇率が最も大きかったのは、手数料率の低い部分でした。
- **F46** (major, segment 275): 「出し惜しみしても」obscures withholding as an alternative mechanism, and「打撃を受ける」adds a claim of harm where the English says that the cheapest transactions could be affected first.  
  Proposed fix: マイナーやマイニングプールがスペースを出し惜しみすることでも、手数料が上がり、手数料率が最も低いトランザクションが先に影響を受ける可能性があります。
- **F47** (critical, segment 276): 「制限とは逆の向き」drops “prediction.” The sensitivity result points in the opposite direction from what restriction predicts; it does not directly contradict the existence of restriction.  
  Proposed fix: また、供給 × 年の項を加えた追加の確認（時間の効果を取り除くものではありません）は、スペース制限の予測とは逆の方向を示しました。
- **F48** (major, segment 317): 「外部 AI レビュー、方法と編集」reads like a list of activities rather than saying that the outside AI review covered methods and editorial matters.  
  Proposed fix: 方法面と編集面についての外部 AI レビュー（AI レビューであり、査読ではありません）

## Could not verify

- The exact Japanese titles and headings on linked pages not included in the supplied segments.
- How the chart text, labels and alt text appear in the rendered charts and embeds; only the text strings were supplied.

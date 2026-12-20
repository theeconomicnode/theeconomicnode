# Translation review: /ja/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `8d51295de863bf0d7a28f9fbd5d77792c39fc1bd3c3d3b3e3852a28c003e4fa9`; 34461 tokens in, 13551 out; about $0.10.

## Verdict

Only after the fixes below. The translation needs to distinguish block production pace from the speed or delay of individual blocks, preserve comparisons without turning them into price changes or general rules, and clarify what several chart values and statistical estimates refer to.

## Findings

- **F1** (major, segment 1): 「ブロックが遅かった」 can mean that individual blocks were late. The headline is about a slower rate of block production.  
  Proposed fix: ビットコインのブロック生成ペースが遅かったとき、手数料は高めでした
- **F2** (major, segment 2): 「満杯度とプール集中度は未決着」 leaves a standalone reader to guess what is full, what a pool is, and what remains unresolved. The unresolved question is whether these factors change the fee-rate response.  
  Proposed fix: 2016年から2024年まで、ビットコインの手数料率は、ブロックの生成ペースが落ちると上がり、速まると下がりました。変化が最も大きかったのは、手数料率が低い層です。ブロックの埋まり具合や、採掘が少数のマイニングプール（共同採掘グループ）に集中することで、この反応が強まるかどうかは、どちらも結論が出ていません。
- **F3** (major, segment 4): 「ブロックが遅かった」 describes blocks as late or slow rather than naming the rate at which they were produced.  
  Proposed fix: ビットコインのブロック生成ペースが遅かったとき、手数料は高めでした
- **F4** (major, segment 5): 「マイナーが加わったり止めたり」 does not say what miners stop, and 「入るための価格」 leaves unclear what is being admitted. These are the two links in the opening explanation: miners start or stop mining, and transactions compete for inclusion.  
  Proposed fix: ネットワークは一日 144 ブロックを目標にしていますが、マイナーが加わったり稼働をやめたりすると生成ペースが変わり、一日あたりに供給されるブロックスペース（トランザクションを収める余地）は増減します。各ブロックのサイズ上限は変わりません。供給されるスペースが減ると、トランザクションをブロックに入れてもらうための価格はどうなるのでしょうか。
- **F5** (critical, segment 8): 「約 36% 高くなり」 reads as a rise in the fee rate; the finding states that the rate was about 36% higher in the comparison. The standalone sentence should keep that distinction.  
  Proposed fix: <b>2016年から2024年まで、ビットコインの一日あたりのブロック数が 10% 少なかったとき、典型的な手数料率は約 36% 高く、手数料率が最も低いトランザクションで変化が最も大きくなりました。</b>
- **F6** (critical, segment 11): 「ブロックが遅いと手数料は高い」 makes the result sound like a standing rule. 「ブロックが 10% 遅かった」 also suggests individual blocks were delayed, and 「36% 高くなりました」 turns a comparison into a rise.  
  Proposed fix: <b>ブロックの生成ペースが遅かったとき、手数料は高めでした：</b>ビットコインは一日 144 ブロックを目標にしていますが、採掘に使われる計算能力が変わると、実際の生成ペースも変わります。ビットコイン価格の変動を考慮すると、一日あたりのブロック数が 10% 少なかったとき、典型的な手数料率は約 36% 高いという推定でした（<dfn>95% 区間</dfn>：21% から 46%）。
- **F7** (major, segment 21): 「ブロックの供給は期間ごとにずれる」 suggests that supply is out of alignment or off schedule without saying how. The chart title is about variation in the rate of block production across periods.  
  Proposed fix: ビットコインのブロック生成ペースは期間ごとに変動しました
- **F8** (critical, segment 23): 「期間ごとに一日約 104〜175 ブロックの幅があります」 can be read as a range within each period. The endpoints are the range of the period-level rates across the periods.  
  Proposed fix: 各期間の一日あたりのブロック数は、期間によって約 104〜175 ブロックでした。
- **F9** (critical, segment 25): 「期間ごとに一日約 104〜175 ブロックの幅があります」 can be read as a range within each period rather than a range across period-level values.  
  Proposed fix: 各期間の一日あたりのブロック数は、期間によって約 104〜175 ブロックでした。
- **F10** (major, segment 32): As a standalone chart title, 「ブロックが遅い」 does not clearly identify production pace, and 「手数料は高い」 reads as a general rule rather than the pattern shown.  
  Proposed fix: ブロックの生成ペースが遅かったとき、手数料は高めでした
- **F11** (major, segment 34): 「ブロックが遅かったとき」 describes a block as late or slow, whereas the scatterplot compares changes in production pace between periods. 「点は右上がりに並ぶ」 also makes the points sound more orderly than the overall upward pattern described.  
  Proposed fix: 点の分布は全体に右上がりで、前の期間より一日あたりのブロック数が減ったとき、手数料率の中央値は上がりました。
- **F12** (major, segment 40): 「ブロックが遅かったとき」 does not express the comparison with the preceding period, and 「点は右上がりに並ぶ」 suggests an orderly alignment rather than the overall direction of the scatter.  
  Proposed fix: 点の分布は全体に右上がりで、前の期間より一日あたりのブロック数が減ったとき、手数料率の中央値は上がりました。
- **F13** (critical, segment 46): 「ブロックが遅いほど手数料は高くなりました」 reads as a graded rule rather than an association in the plotted pairs. The preceding 「左から右へ、直前の期間より…少なくなったことを表し」 also makes it sound as though every horizontal position represents a decrease.  
  Proposed fix: <b>読み方：</b>各点は連続する二つの期間のペアです。横軸は前の期間からの一日あたりのブロック数の変化で、右ほど減少する方向です。縦軸は手数料率の中央値の変化で、上ほど上昇する方向です。点の分布は全体に右上がりで、ブロックの生成ペースの低下と手数料の上昇が同時に見られる傾向がありました。線は、ビットコイン価格を考慮したうえで当てはめた関係を示します。
- **F14** (major, segment 50): 「手数料市場は一つの価格ではありません」 is a literal rendering that obscures the point: different transactions pay different rates. 「最も安い十分の一に払われた手数料率」 also obscures that the tenths are defined by block space, not by counting transactions.  
  Proposed fix: 手数料市場にはさまざまな価格があります。少ししか払わず待てるトランザクションもあれば、早く入るために多く払うものもあります。反応を測ったのは、手数料率の低い側、中央、高い側の三つです。低い側は各ブロックのスペースを手数料率の低い順に見たときの十分の一の境目、高い側は高い順に見たときの十分の一の境目に当たる手数料率です。
- **F15** (critical, segment 51): 「検定の実施方法を変えても保たれました」 says the gap survived changes to the test, but omits that it held in every version the researchers actually ran.  
  Proposed fix: 手数料率の低い側と高い側の差は、実施したすべての検定方法で保たれました。
- **F16** (major, segment 52): 「手数料市場の安い側が…上がりました」 does not say what rose. Read on its own, the chart title should identify fee rates as the measured quantity.  
  Proposed fix: もともと手数料率が低い層で、手数料率の上昇が最も大きくなりました
- **F17** (critical, segment 53): 「ブロックが 10% 遅かった」 can mean a 10% delay or a 10% longer interval. The 10% refers to fewer blocks per day.  
  Proposed fix: 一日あたりのブロック数が 10% 少なかったとき、手数料率は低い層・中央・高い層でそれぞれどれだけ高かったか（2016–2024年）
- **F18** (critical, segment 54): 「ブロックが 10% 遅かった」 misidentifies the quantity that changed. In the standalone alt text, 「最も安い十分の一」 and 「最も高い十分の一」 also leave unclear that the tenths refer to block space ranked by fee rate.  
  Proposed fix: ビットコインのブロック供給と手数料率：一日あたりのブロック数が 10% 少なかったとき、手数料率がどれだけ高かったかを示す 95% 区間つきの点グラフ。ブロックスペースのうち手数料率が最も低い十分の一では +79%（46% から 104%）、中央値では +36%（21% から 46%）、手数料率が最も高い十分の一では +16%（8% から 24%）。
- **F19** (critical, segment 58): 「ブロックが 10% 遅かった」 can refer to delay rather than daily block count. The standalone labels 「最も安い十分の一」 and 「最も高い十分の一」 do not identify what the tenths are of.  
  Proposed fix: ビットコインのブロック供給と手数料率：一日あたりのブロック数が 10% 少なかったとき、手数料率がどれだけ高かったかを示す 95% 区間つきの点グラフ。ブロックスペースのうち手数料率が最も低い十分の一では +79%（46% から 104%）、中央値では +36%（21% から 46%）、手数料率が最も高い十分の一では +16%（8% から 24%）。
- **F20** (major, segment 66): 「同じ年を探索」 and 「同じ歴史に照らして」 are literal renderings that obscure the disclosure: the data for those years had already been explored, and the final run reused those data.  
  Proposed fix: 最終的な検定ルールを定める前に、私たちはすでに同じ年のデータを探索していました。最終検定ではそのルールを同じデータに適用しました。まだ見ていないデータで行った独立した検定ではありません。
- **F21** (major, segment 69): 「満杯度と集中度」 leaves a reader to infer what is fuller and what is concentrated. The title can name both without introducing study shorthand.  
  Proposed fix: ブロックの埋まり具合とマイニングプールへの集中：どちらも結論は出ませんでした
- **F22** (major, segment 71): 「より満杯のブロック、集中度の下限と上限のどの区間も」 makes it sound as though the intervals may be for fullness and concentration themselves. The plotted intervals are for changes in the fee response under those comparisons.  
  Proposed fix: ビットコインのブロック供給と手数料率：ブロックがより埋まっている場合と、マイニングプール集中度の下限・上限の各シナリオについて、手数料の反応の変化を通常の反応に対する割合で示した、95% 区間つきの点グラフです。-25% から +25% は網掛けです。いずれの区間も、それぞれの問いに決着をつけるものではありません。
- **F23** (major, segment 73): 「より満杯」 can sound like more than full. The comparison is with blocks that have more unused space.  
  Proposed fix: より空きの少ないブロック
- **F24** (major, segment 77): 「より満杯のブロック、集中度の下限と上限のどの区間も」 does not clearly distinguish the scenarios from the outcome whose intervals are plotted: the change in the fee response.  
  Proposed fix: ビットコインのブロック供給と手数料率：ブロックがより埋まっている場合と、マイニングプール集中度の下限・上限の各シナリオについて、手数料の反応の変化を通常の反応に対する割合で示した、95% 区間つきの点グラフです。-25% から +25% は網掛けです。いずれの区間も、それぞれの問いに決着をつけるものではありません。
- **F25** (major, segment 79): 「より満杯」 can sound like more than full, rather than having less unused space.  
  Proposed fix: より空きの少ないブロック
- **F26** (major, segment 87): 「平坦な結果」 does not clearly name the near-zero response, and 「どちらの方向の証拠」 can be taken to mean positive versus negative slopes rather than evidence for or against the main relationship.  
  Proposed fix: この結果は、手数料が反応し得なかったことも、反応がほぼゼロだった原因が手数料の下限にあることも示していません。この2年は別に記述し、ブロックの生成ペースと手数料の関係を支持する証拠にも、反証する証拠にも含めません。
- **F27** (major, segment 90): 「両方」 appears to refer to the two things just named in Japanese, mining and bitcoin price. In context the limitation concerns other influences on both block pace and fees.  
  Proposed fix: 価格の変動は考慮しましたが、ブロックの生成ペースと手数料率の両方に影響するほかの要因を、すべて排除できるわけではありません。
- **F28** (major, segment 92): 「これらの同じ年を探索しました」 obscures what the researchers had already seen: the data from those years.  
  Proposed fix: 最終的な検定方法を定める前に、同じ年のデータをすでに探索していました。
- **F29** (major, segment 95): In 「マイニングと需要を同時に動かす何かも、両者を結び付け得ます」, 「両者」 reads as mining and demand. In context the point is that a common influence on mining and demand could account for the observed link between block supply and fees.  
  Proposed fix: 価格が変動しているときの活動の急増など、マイニングと需要を同時に動かす要因によっても、ブロックの供給と手数料が連動する可能性があります。
- **F30** (critical, segment 107): 「特に顕著」 weakens “most of all” to “especially.” 「取引」 also replaces the glossary term 「トランザクション」 and can make the finding sound like one about trades or trade amounts.  
  Proposed fix: 調べた期間では、ブロックの生成ペースが遅い状態が続いていたとき、手数料率は高く、差が最も大きかったのは手数料率が最も低いトランザクションでした。これは観察されたパターンであり、次のトランザクションにいくらかかるかを予測するものではありません。この研究から、マイナーの意図については何もわかりません。また、投資対象としてのビットコインに対する見解でもありません。
- **F31** (critical, segment 108): 「希少だったときほど、手数料率はずっと高くなりました」 suggests a graded increase as scarcity intensified. The source says fee rates were much higher when space was scarcer, not that they rose according to a rule.  
  Proposed fix: 2016年から2024年まで、ブロックスペースの供給が少なかったときには、手数料率は大幅に高い水準にありました。
- **F32** (major, segment 113): 「どれだけの計算能力がマイニングしているか」 makes computing power itself the actor instead of naming how much of it is devoted to mining. 「一日 144」 also leaves the target's unit unstated.  
  Proposed fix: ブロックが見つかるかどうかは偶然に左右されますが、見つかるペースは採掘に使われる計算能力の大きさで決まります。難易度は 2,016 ブロックごとに調整され、生成ペースを目標の一日 144 ブロックに近づけます。調整と調整の間は、マイナーが稼働を始めたりやめたりすると、ペースが速まったり遅くなったりします。
- **F33** (major, segment 117): 「どちらの方向の証拠としても数えません」 can be read as referring to the sign of a slope. The exclusion applies to evidence for or against the relationship.  
  Proposed fix: この2年は別に示し、ブロックの生成ペースと手数料の関係を支持する証拠にも、反証する証拠にも含めません。
- **F34** (major, segment 127): 「ビットコインを通じてお金を、一つずつの知見で理解する」 is a literal, machine-like rendering that obscures how the findings relate to the publication's purpose.  
  Proposed fix: 知見を一つずつ積み重ねながら、ビットコインを通じてお金への理解を深めます。新しい研究は、メールのほか、<a href="/feed.xml">RSS</a> や<a href="/subscribe/">そのほかの配信チャンネル</a>でお届けします。
- **F35** (critical, segment 134): The equation translates the dependent variable as 「Δlog 手数料<sub>q</sub>」, a change in log fees. The preceding definition and the English equation refer to the q-th percentile fee rate, not a fee amount.  
  Proposed fix: 連続する期間について、Δlog 手数料率<sub>q</sub> = a + b·Δlog(ブロック/日) + c·(BTC 価格の対数リターン) を OLS で推定しました（2016–2024年、241 ペア）。
- **F36** (critical, segment 136): 「安い側で強い」 makes H1b a claim that the response was strong at the cheap end, omitting the comparative finding that it was stronger there. 「混合」 is also not a clear outcome label in Japanese.  
  Proposed fix: <b>支持された結果と未解決の問いがあります。ブロックの供給と手数料率の関係は支持され、手数料率が高い側より低い側で反応が強いという知見も支持されました。ブロックの埋まり具合やマイニングプールの集中度がその反応を変えるかどうかは、未解決のままです。</b>
- **F37** (critical, segment 139): 「バージョン管理とテストを行い」 can mean merely placing the materials under version control. The disclosure commits to establishing versions of the runner, sample minimum, and reading rules before any 2027 period is examined.  
  Proposed fix: 2027年のどの期間のデータも調べる前に、単年用の実行スクリプト、適格なサンプルの最小規模、判定ルールについて、それぞれ版を定め、テストし、タイムスタンプを付けます。
- **F38** (critical, segment 144): 「その一部は主に安い側に作用します」 states as fact that some of the untested alternatives act mainly at the cheap end. The source presents this as a possible effect.  
  Proposed fix: これらの要因の中には、手数料率が低い側を主に変える可能性があるものもあります。
- **F39** (major, segment 146): 「より満杯 -3.39、より空き -1.98」 does not identify the two estimates as belonging to groups of periods split by their share of full blocks. 「3,990,000 WU の定義」 also leaves unclear what the threshold defines.  
  Proposed fix: <b>ブロックの埋まり具合：探索的な結果の方向のみ：</b>点推定値（満杯ブロックの比率が高い期間群では -3.39、低い期間群では -1.98）は、探索時と同じく、通常の競争が予測する方向を示唆しています。ただし H2 は未解決で、満杯とみなす基準を 3,990,000 WU とすると符号が逆転します（+31%、-16% から +114%）。この方向は知見として報告しません。
- **F40** (critical, segment 151): 「中央値の傾き」 can mean the median of several slopes. The reference value is the slope estimated for the median fee rate, and the groups are periods with higher or lower shares of full blocks.  
  Proposed fix: 満杯ブロックの比率が高い期間群の傾きから、比率が低い期間群の傾きを引いた差は、手数料率の中央値について推定した傾きの大きさに対して -49%（-144% から +14%）です。
- **F41** (critical, segment 152): 「下限は +44%」「上限は +28%」 reads as two bounds on one slope-change estimate, and appears inverted. These are separate estimates under two pool-assignment scenarios, each with its own interval.  
  Proposed fix: 集中度の四分位範囲にわたる傾きの変化を、傾きに対する割合で示すと、集中度の下限シナリオでは +44%（-13% から +148%）、上限シナリオでは +28%（+12% から +199%、スペース制限の予測とは逆方向）です。事前に定めたルールのもとでは、全体として未解決です。
- **F42** (major, segment 181): 「各ブロックを別々のマイナーとする」 and 「それらすべてを…単一のマイナーとする」 equate blocks with miners instead of making clear that this is an assignment of blocks to hypothetical miners.  
  Proposed fix: 下限シナリオでは、タグのないブロックやタグを照合できないブロックは、それぞれ別のマイナーが生成したとみなします。上限シナリオでは、それらすべてを、照合済みのプールとは別の一つのマイナーが生成したとみなします。
- **F43** (major, segment 182): 「使用済みブロックウェイト」 sounds like weight that has already been spent or exhausted. The excluded measure was how much block weight was actually occupied per day, as distinct from the capacity on offer.  
  Proposed fix: <b>解釈から除外：</b>一日あたりに実際に使われたブロックウェイトを供給の尺度とする方法。需要に左右されるため、供給を判断する材料にはなりません。探索時に記録しました。

## Could not verify

- The English referents of “both” in segment 90 and “the two” in segment 95 are not explicit. The proposed fixes use the referents indicated by the surrounding discussion.
- The English decision rule in segment 166 does not unambiguously say whether a mixed pair of classifications—one opposite-direction and one no-material-interaction—suffices for “not supported.” The protocol itself was not supplied.
- Rendered charts and their shared versus page-only settings were not supplied; the review covers the chart text provided.

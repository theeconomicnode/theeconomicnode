# Translation review: /ja/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d3e0217bba040d4e751e8ea6639315ef20245c7bf65f86ef406a3e31c44a80b3`; 43698 tokens in, 16103 out; about $0.12.

## Verdict

Only after the fixes below. The translation needs to distinguish block production from Bitcoin being slow in general, preserve what the 10% comparison and the fee-rate cutoffs measure, and keep tentative explanations separate from observed results.

## Findings

- **F1** (major, segment 1): 「ビットコインが遅くなったとき」 drops the opening statement that this happened sometimes and, on its own, can be read as referring to slow payments rather than slow block production.  
  Proposed fix: ビットコインのブロック生成が遅い時期がありました。そのとき、手数料は上がったのでしょうか？
- **F2** (major, segment 2): 「プール集中度の影響」 leaves a reader of the standalone description guessing what a pool is, what is concentrated, and which relationship is unresolved.  
  Proposed fix: ブロックに空きが少ないときや、少数の大きなマイナー集団がブロックの大半を生成するときに、手数料率がより強く反応するかどうかは、まだ分かっていません。
- **F3** (major, segment 4): 「ビットコインが遅くなったとき」 drops the opening statement that this happened sometimes and leaves the kind of slowdown unclear.  
  Proposed fix: ビットコインのブロック生成が遅い時期がありました。そのとき、手数料は上がったのでしょうか？
- **F4** (critical, segment 6): 「およそ十分に一つ」 can be read with 「十分に」 meaning ‘sufficiently.’ It does not clearly say that the target is about one block every ten minutes.  
  Proposed fix: ビットコインは一日 144 ブロック、つまりおよそ十分間に一ブロックを目標としていますが、いつもそのペースを保てるとは限りません。
- **F5** (major, segment 7): 「入るための相場」 does not say what goes into what and can still sound like a question about boarding the ferry, rather than about the going fee rate for inclusion in a block.  
  Proposed fix: そこで、単純な問いを立てました。ブロックの生成ペースが落ちたとき、トランザクションをブロックに入れるための手数料率はどうなったのでしょうか。
- **F6** (major, segment 10): 「手数料市場の安い側が最も上がりました」 leaves unclear what rose. In this standalone finding, the subject of the increase needs to remain the fee rate.  
  Proposed fix: <b>2016〜2024年、ビットコインが一日に生成するブロック数が少なかった期間には手数料率が高く、その差は手数料率の低い側で最も大きくなりました。</b>
- **F7** (critical, segment 13): 「10 ブロックに対して 9 ブロックだった」 can read as literal totals for the two periods, rather than nine for every ten. 「約 136 を伴っていました」 also obscures that 136 is the corresponding typical fee rate, not an increment or a separate quantity.  
  Proposed fix: ある二週間に生成されたブロック数が、その前の二週間に生成された 10 ブロックにつき 9 ブロックの割合だったとします。これを「10% 遅い」と呼びます。平均すると、最初の二週間の典型的な手数料率が 100 だった場合、次の二週間の典型的な手数料率は約 136 でした。
- **F8** (critical, segment 14): 「最も安い手数料率」 can mean the single minimum, and 「最も安い十分の一の手数料率」 can mean rates throughout the bottom tenth. The reported comparisons use the fee rates at the two cutoffs. 「生成が 10% 遅い」 can also be read as taking 10% longer per block rather than producing 10% fewer blocks per day.  
  Proposed fix: <b>手数料率の低い側で上昇が最も大きくなりました。</b>2016〜2024年、一日あたりのブロック数が 10% 少ないとき、各ブロックのスペースを手数料率の低い順に見て、下から十分の一の境目の手数料率は約 79% 高く、上から十分の一の境目では約 16% 高くなりました。
- **F9** (major, segment 15): 「少数の大きなマイナーのグループ」 can mean groups of large miners. The English says a few groups that are themselves large.  
  Proposed fix: マイナーがつくる少数の大規模なグループがブロックの大半を生成しているとき、効果は強まるのでしょうか。
- **F10** (major, segment 30): 「データが残す範囲」 is an opaque calque in the chart note. It does not tell the reader that the thin lines represent uncertainty in the estimates.  
  Proposed fix: 棒はゼロから始まります。細い線は、推定値の不確かさを表す範囲（95% 区間）です。
- **F11** (major, segment 35): 「データが残す範囲」 does not tell the chart reader that the thin lines represent uncertainty in the estimates.  
  Proposed fix: 細い線は、推定値の不確かさを表す範囲（95% 区間）です。
- **F12** (critical, segment 39): 「ブロックの生成が 10% 遅い」 can mean that a block takes 10% longer to generate. The column refers to 10% fewer blocks per day, as defined in segment 13.  
  Proposed fix: 一日あたりのブロック数が 10% 少ないとき、手数料率がどれだけ高かったか
- **F13** (critical, segment 49): 「最も安い十分の一にあたる地点」 does not clearly identify the boundary of the lowest tenth. The 79% estimate concerns the rate at that boundary, not a rate across the whole bottom tenth. 「生成が 10% 遅い」 also leaves it unclear whether the comparison is about production per day or time per block.  
  Proposed fix: 一日あたりのブロック数が 10% 少ないとき、安い側の手数料率は約 79% 高く、高い側では約 16% 高くなりました。安い側とは、各ブロックのスペースを手数料率の低い順に見たとき、下から十分の一の境目にあたる手数料率です。
- **F14** (major, segment 67): 「縦軸：典型的な手数料率」 identifies the vertical axis as the fee-rate level. The chart compares periods: upward means a higher typical fee rate relative to the preceding period.  
  Proposed fix: 各点は、ある二週間をその直前の二週間と比べたものです。上向きは、典型的な手数料率が高くなる方向です。
- **F15** (major, segment 82): 「端の 3 ペアは、端に描いています」 suggests that the three pairs already lie at the edge. The English describes where they are drawn, not where their values lie.  
  Proposed fix: オレンジの線：平均的なパターン。3 ペアはグラフの端に描いています。
- **F16** (critical, segment 88): 「上昇幅が最も大きい」 reads as the largest absolute rise, whereas the cheap-end result is a larger proportional rise. In 「二つを結びつけている」, the natural antecedents are mining and demand, but those are the two things the proposed factor moves together; the association to explain is between block supply and fees.  
  Proposed fix: 最も単純な解釈は、通常の品不足です。ブロックが少ないと、入札者は限られたスペースを取り合い、手数料率が上がります。上昇率が最も大きいのは、それまで手数料率が最も低かった入札者です。しかし、ほかの要因でも同じ結果が生じ得ます。マイナーやプールがスペースを出し惜しみしても、手数料が上がり、手数料率が最も低いトランザクションが真っ先に影響を受ける可能性があります。価格が変動する時期の活動の急増など、マイニングと需要を同時に動かす要因が、ブロック供給と手数料を結びつけている可能性もあります。
- **F17** (critical, segment 89): 「そしてなぜなのか」 leaves the reason as a second, unqualified question and can suggest that restriction did occur. The question of why is conditional on first finding that anyone restricted space.  
  Proposed fix: したがって、未解決の問いは、スペースを制限したマイナーがいたのか、いたとすればなぜ制限したのか、ということです。
- **F18** (critical, segment 111): 「マイニングが集中していると、スペース制限によって…反応する」 makes restriction sound like a mechanism already operating when mining is concentrated. The stronger response was a prediction conditional on restriction, not an observed mechanism.  
  Proposed fix: スペースが制限されているとすれば、マイニングが集中しているときには、ブロック供給の変化に対する手数料の反応がより強くなるはずだ、という予測を検定しましたが、結果は未解決でした。
- **F19** (major, segment 117): 「実行の直前」 is more specific than ‘shortly before,’ and 「独自の実行スクリプト」 can suggest a novel or proprietary script rather than a separate script for the 2027 test.  
  Proposed fix: この検定は、同じ年のデータをすでに探索した後、実行の少し前に固定したもので、今後変更しません。したがって、事前に定めたチェックであり、ブラインドの検定ではありません。2027年の期間を対象とする検定は、そのための実行スクリプトとルールを、対象期間のデータを見る前に定めます。結果は日付を付けた新しい版として公開し、この版も残します。
- **F20** (critical, segment 130): 「最も安い十分の一では」「最も高い十分の一では」 read as results for the entire lowest and highest tenths. This exact statement of the finding refers to the fee rate at each cutoff.  
  Proposed fix: 各ブロックのスペースを手数料率の低い順に見たとき、下から十分の一の境目では約 79% 高く（46% から 104%）、上から十分の一の境目では約 16% 高くなりました（8% から 24%）。
- **F21** (major, segment 134): 「効果が数えられるため」 reads as counting effects. The ‘bar’ is a threshold an effect had to meet to count as material in the decision.  
  Proposed fix: 「基準」とは、判定で効果を実質的なものとみなすために必要な大きさです。
- **F22** (major, segment 138): 「セッション 1–3 を見た後」 sounds like watching the sessions. The disclosure is that the thresholds were set after the results of those exploration sessions had been seen.  
  Proposed fix: 探索セッション 1–3 の結果を見た後に定めました。
- **F23** (major, segment 143): 「ブロック長と満杯度の変種」 can suggest changes to the length of Bitcoin blocks. The audit replayed variants of the bootstrap block length and of the fullness definition.  
  Proposed fix: 2,000回の再標本化を再現し、ブートストラップのブロック長や満杯の定義を変えた場合も調べた監査では、未定義または階数不足の抽出は見つかりませんでした。そのため、プロトコルが定めた未定義の抽出に関する 2.5% のルールは適用されず、結果の区分は一つも変わりませんでした。
- **F24** (major, segment 152): 「一度だけ行う実行の直前」 sharpens the timing disclosure from ‘shortly before’ to ‘immediately before.’  
  Proposed fix: 同じブロックを対象とした三回の探索セッションの後、一度だけ実行する少し前に固定したものです。したがって、すでに探索したデータに対する事前に定めたチェックであり、ブラインドの検定ではありません。
- **F25** (critical, segment 197): 「より空きのグループ」 does not identify the group used to break ties at the median. The rule assigns those periods to the group with the lower share of full blocks.  
  Proposed fix: 満杯ブロック比率が中央値とちょうど同じ期間は、満杯ブロック比率が低い期間群に入れます。
- **F26** (critical, segment 212): 「ずれていきました」 suggests a progressive drift in one direction. The chart title describes the pace varying from one two-week period to the next.  
  Proposed fix: ビットコインのブロック生成ペースは、二週間ごとに変動しました
- **F27** (critical, segment 226): 「最初の十分の一に払われた手数料率」 describes rates paid for an entire slice of block space. The sentence introduces three measured points, and the cheap and dear points are rates at the two cutoffs.  
  Proposed fix: 反応を測ったのは三つの点です。安い側は、各ブロックのスペースを手数料率の低い順に見たとき、下から十分の一の境目にあたる手数料率です。残る二つは中央と、高い側、つまり上から十分の一の境目にあたる手数料率です。
- **F28** (critical, segment 228): 「出し惜しみする市場でも…打撃を受けるからです」 presents the consequence as a plain assertion. The English gives a hypothetical consequence of miners holding back space, not a second observed result.  
  Proposed fix: 仮にマイナーがスペースを出し惜しみしている市場なら、その場合も、手数料率が最も低いトランザクションから先に影響を受けることになります。
- **F29** (critical, segment 232): 「反応はむしろ弱かったのです」 drops ‘if anything’ and turns the direction of uncertain estimates into a finding that the response was weaker.  
  Proposed fix: どちらの推定値もスペース制限の予測とは逆方向で、マイニングがより集中しているときに反応が強まるというより、弱まる可能性を示すものでした。
- **F30** (major, segment 233): 「より満杯のブロック」 is not a clear comparison in Japanese: 「満杯」 describes an absolute state. The chart concerns blocks with less room left.  
  Proposed fix: 空きの少ないブロックとマイニングの集中度：ビットコインの手数料への影響はまだ分かっていません
- **F31** (major, segment 235): 「プール集中度の下限・上限の各シナリオ」 adds unexplained pool jargon to standalone alt text and does not identify what is concentrated.  
  Proposed fix: 比較したのは、ブロックに空きが少ない場合と、少数のマイナー集団にブロック生成がどれだけ集中しているかを、二通りの仮定で低めと高めに見積もった場合です。
- **F32** (major, segment 241): 「プール集中度の下限・上限の各シナリオ」 adds unexplained pool jargon to standalone alt text and does not identify what is concentrated.  
  Proposed fix: 比較したのは、ブロックに空きが少ない場合と、少数のマイナー集団にブロック生成がどれだけ集中しているかを、二通りの仮定で低めと高めに見積もった場合です。
- **F33** (major, segment 258): 「ゼロより下」「ゼロより上」 sound like positions on the chart, where the comparison is actually left versus right. This table note refers to values below and above zero.  
  Proposed fix: ゼロ未満は手数料の反応が強いことを、ゼロを超える値は反応が弱いことを示します。
- **F34** (critical, segment 264): 「ブロックが遅いと、手数料は高い」 reads as a present-tense rule rather than a description of the plotted association. 「左から右へ…なり、上へは…上がりました」 also makes the axes sound like successive events rather than directions of comparison.  
  Proposed fix: <b>ブロックの生成ペースが遅かったとき、手数料は高かった。</b>各点は、連続する二つの期間を比べたものです。右に行くほど、前の期間に比べて一日あたりのブロック数が少ない方向です。上に行くほど、手数料率の中央値が高い方向です。点は全体として右上がりで、ブロックの生成ペースが遅かったときには手数料が高かったことを示します。線は、ビットコイン価格を考慮して当てはめた関係です。
- **F35** (critical, segment 267): 「上昇幅が最も大きい」 suggests the largest absolute increase. The contrast discussed here is proportional, not a claim that the cheapest transactions saw the largest change in absolute units.  
  Proposed fix: ブロックが少ないと、入札者は限られたスペースを取り合い、手数料率が上がります。上昇率が最も大きいのは、それまで手数料率が最も低かった入札者です。
- **F36** (critical, segment 279): 「2016年から2024年までの二週間のすべての期間」 can be parsed as periods within a single two-week span. The English refers to every two-week period across the 2016–2024 window.  
  Proposed fix: この研究は、2016年から2024年までのすべての二週間区間を対象に、手数料市場の三つの点で供給と手数料の関係を測り、
- **F37** (major, segment 302): 「外部 AI レビュー、方法と編集」 reads like a list of three activities and can suggest that editing was performed. The English identifies the two areas covered by the outside AI review.  
  Proposed fix: 研究方法と記事の編集面を対象とした外部 AI レビュー（AI レビューであり、査読ではありません）

## Could not verify

- Exact wording of headings or page titles on linked pages not supplied, and how the chart text appears in the rendered chart assets.
- Segment 167: the English does not unambiguously say whether one concentration scenario in the opposite-direction class and the other in the no-material-interaction class jointly count as “not supported.” The linked protocol would be needed to verify that case.

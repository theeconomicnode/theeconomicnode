# Translation review: /ja/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `2084470803cd7d2ca861de3773728ef73472fa89f7ef9ca3036d1915c0565455`; 34900 tokens in, 8806 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs corrections to the study’s central comparison, the interpretation of several chart labels, and the wording of two methodological rules before it can be published as a labelled translation.

## Findings

- **F1** (major, segment 2): In the standalone description, 「プール集中度の影響は未解決です」 neither identifies what kind of pool is meant nor says which response remains in question. 「影響」 can also suggest that an effect exists and only its size is unknown.  
  Proposed fix: ブロックの埋まり具合や、ブロックの生成が少数のマイニングプール（共同で採掘するグループ）に集中する度合いによって、手数料率の反応が変わるかどうかは未解明です。
- **F2** (major, segment 8): In the standalone finding, 「最も安いトランザクション」 does not say whether “cheap” refers to the amount sent, the total fee, or the fee rate. The finding is about the low end of the fee-rate market.  
  Proposed fix: 手数料率の変化が最も大きかったのは、手数料率が最も低いトランザクションでした。
- **F3** (critical, segment 11): 「手数料は高めでした」 means fees were on the high side, weakening the explicit comparison in “higher fees.”  
  Proposed fix: <b>ブロックの生成ペースが遅かったとき、手数料はより高くなっていました：</b>
- **F4** (major, segment 36): 「ブロック生成が速い」 can label an absolutely fast pace. This chart compares the pace with that of the preceding period.  
  Proposed fix: ← ブロック生成が前の期間より速い
- **F5** (major, segment 37): 「ブロック生成が遅い」 can label an absolutely slow pace rather than a slower pace than in the preceding period.  
  Proposed fix: ブロック生成が前の期間より遅い →
- **F6** (major, segment 38): After 「ブロック数の変化」, 「右ほど少ない」 can mean that the change itself is smaller to the right. The rightward direction instead indicates a decrease in blocks per day.  
  Proposed fix: 横軸：前の期間と比べた一日あたりのブロック数の変化（右が減少方向）。縦軸：手数料率の中央値の変化。
- **F7** (major, segment 42): 「ブロック生成が速い」 does not convey that the plotted pace is faster relative to the preceding period.  
  Proposed fix: ← ブロック生成が前の期間より速い
- **F8** (major, segment 43): 「ブロック生成が遅い」 does not convey that the plotted pace is slower relative to the preceding period.  
  Proposed fix: ブロック生成が前の期間より遅い →
- **F9** (major, segment 53): In a standalone chart subtitle, 「手数料市場の三つの点」 does not tell a Japanese reader that these are positions in the fee-rate distribution.  
  Proposed fix: 一日あたりのブロック数が 10% 少なかったとき、手数料率は低い側・中央・高い側でそれぞれどれだけ高かったか（2016–2024年）
- **F10** (major, segment 71): 「比較したのは、ブロックがより埋まっている場合と、プール集中度の下限・上限の各シナリオです」 suggests that fullness was compared directly with concentration. The chart shows separate estimates relative to the usual fee response.  
  Proposed fix: ブロックに空きが少ない場合と、マイニングプールへの集中度を下限・上限の二通りで見積もった場合について、それぞれ通常の手数料の反応からの変化を示しています。
- **F11** (major, segment 77): 「比較したのは、ブロックがより埋まっている場合と、プール集中度の下限・上限の各シナリオです」 suggests a direct comparison between fullness and concentration, rather than separate estimates relative to the usual fee response.  
  Proposed fix: ブロックに空きが少ない場合と、マイニングプールへの集中度を下限・上限の二通りで見積もった場合について、それぞれ通常の手数料の反応からの変化を示しています。
- **F12** (critical, segment 108): 「ブロックスペースが希少だったとき」 drops the comparison in “scarcer,” and 「ずっと高い水準にありました」 can be read as saying rates stayed high. The finding compares periods with less space against periods with more space.  
  Proposed fix: 2016年から2024年にかけて、ブロックスペースがより少なかったときには、手数料率は大幅に高くなっていました。
- **F13** (critical, segment 121): 「データを見る前に用意する専用の実行スクリプト」 promises preparation, not that the runner itself will be set before the 2027 data are seen. This weakens the safeguard against changing the test after seeing the data.  
  Proposed fix: 2027年の各期間のデータを見る前に、この検定専用の実行スクリプトとルールを確定します。
- **F14** (major, segment 142): 「比例的な傾き」 can suggest that the slopes are themselves proportional. The point is that both slopes describe relative changes on the same log scale, so their magnitudes can be compared.  
  Proposed fix: H1b は同じ対数尺度と同じ期間ペアで p10 と p90 を比べるため、供給の変化率に対する手数料率の変化率を表す傾きを比較できます。
- **F15** (critical, segment 178): 「トランザクションのウェイトで重み付けした手数料率の第 10、50、90 パーセンタイル」 can be read as weighting the fee-rate values themselves before ranking them. In the English, the percentiles are positions in cumulative block weight, and the reported values are the fee rates at those positions.  
  Proposed fix: （Bitcoin Core は coinbase を除外し、トランザクションを手数料率順に並べ、累積ウェイトの第 10、50、90 パーセンタイルに当たる手数料率を求めます。単位は sat/vB）
- **F16** (critical, segment 179): 「より空きのグループ」 does not clearly assign periods exactly at the median to the lower-fullness group. This is the rule for ties at the split.  
  Proposed fix: 満杯ブロック比率が中央値とちょうど同じ期間は、満杯ブロック比率が低い期間群に入れます。
- **F17** (major, segment 181): 「真の集中度の境界ではありません」 obscures the distinction between the scenario labels and actual lower and upper bounds on concentration.  
  Proposed fix: これらは条件付きの割り当てシナリオであり、真の集中度の下限・上限を示すものではありません。
- **F18** (major, segment 184): 「逆向きに読めば」 can suggest reversing the direction or sign of the effect. The English is converting a demand elasticity into the corresponding fee response to a capacity change.  
  Proposed fix: この弾力性を容量の変化に対する手数料の反応に換算すると、容量の 1% の変化あたり約 1.4–2.5% です。

## Could not verify

- Segment 166: The English “both are opposite or no material interaction” does not make clear whether one bound in each of those two classes is sufficient for an overall “not supported” decision. The full P020 decision rule was not supplied.

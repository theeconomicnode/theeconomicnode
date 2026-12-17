# Translation review: /ja/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d0296eac14dc19e620c79ff4eb7e35fba40d2bf49affaf273f9c8edf4774651f`; 30022 tokens in, 10415 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to distinguish fee rates from total payments, identify which statistics the reported slopes refer to, and clarify the concentration scenarios and the scope of the planned 2027 publication.

## Findings

- **F1** (major, segment 2): 「手数料率は」 drops “Bitcoin” from the description, which can be displayed without the title.  
  Proposed fix: 2016〜2024年、ビットコインの手数料率はブロックの生成ペースが遅いと上がり、速いと下がりました。
- **F2** (major, segment 50): 「実際に行ったどの検定でも」 implies that the result held across all tests the researchers ran. The English says it held across different ways of running this particular test.  
  Proposed fix: この検定は実施方法を変えても、安い側と高い側の差が保たれました。
- **F3** (major, segment 67): 「それらすべてを一つとして数える」 can mean counting all unlabelled blocks as one block. The same miner is assigned to those blocks; the blocks themselves are still counted separately.  
  Proposed fix: ラベルのないブロックについて、各ブロックをそれぞれ別のマイナーが見つけたとみなす方法と、すべてを同じ一人のマイナーが見つけたとみなす方法です。
- **F4** (major, segment 73): 「集中度（低）」 reads as a group of periods with low concentration. The plotted estimate instead uses the lower-bound assignment scenario.  
  Proposed fix: 集中度（下限シナリオ）
- **F5** (major, segment 74): 「集中度（高）」 reads as a group of periods with high concentration. The plotted estimate instead uses the upper-bound assignment scenario.  
  Proposed fix: 集中度（上限シナリオ）
- **F6** (major, segment 79): 「集中度（低）」 labels the estimate as if it were for low-concentration periods rather than for the lower-bound assignment scenario.  
  Proposed fix: 集中度（下限シナリオ）
- **F7** (major, segment 80): 「集中度（高）」 labels the estimate as if it were for high-concentration periods rather than for the upper-bound assignment scenario.  
  Proposed fix: 集中度（上限シナリオ）
- **F8** (critical, segment 90): 「支払額が最も少なかった」 identifies bidders by their total payment. In context, “those who were paying least” refers to the low end of the fee-rate market, not to who paid the smallest total fee.  
  Proposed fix: 価格の上昇が最も大きいのは、それまで最も低い手数料率で支払っていた入札者です。
- **F9** (major, segment 108): 「マイナーの参入や撤退」 suggests entry into or exit from the mining business. In context, “miners joining or leaving” refers to mining capacity coming online or going offline between adjustments.  
  Proposed fix: 難易度は 2,016 ブロックごとに調整され、生成ペースを一日 144 ブロックに近づけますが、調整と調整の間は、マイナーが稼働を始めたり止めたりすると、ペースが速まったり遅くなったりします。
- **F10** (major, segment 116): 「検定結果は日付入りの新しいバージョンとして公開」 narrows the publication commitment to the results. The English says the 2027 test will be published as a new version.  
  Proposed fix: この検定は日付入りの新しいバージョンとして公開し、現行版も残します。
- **F11** (major, segment 131): 「中央値の傾き」 can be read as the median of several slope estimates. Both occurrences refer to the slope estimated for the median fee rate.  
  Proposed fix: Use 「手数料率の中央値について推定した傾き」 for both H1 and the 2025–26 descriptive result.
- **F12** (critical, segment 133): 「事前に定め支持された安い側の結果」 reads as though the result itself was decided in advance. What was fixed in advance was the check, not its outcome.  
  Proposed fix: 結論は、事前に定めた安い側の検定（H1b）で支持された結果を踏まえ、ブロックの供給と手数料率の関係に限ります。
- **F13** (major, segment 136): 「一年の期間を実行できません」 says a period cannot be executed. The limitation is that the frozen script, as written, cannot run the test on a one-year data window.  
  Proposed fix: 凍結したスクリプトは、現状のままでは一年分のデータを対象に検定を実行できません。
- **F14** (major, segment 139): 「誰も入札額を変えなくても」 can be read as holding total fee amounts fixed. The point of the selection caveat is that the block's p10 can rise even if no one changes the fee rate they offer.  
  Proposed fix: 誰も提示する手数料率を変えなくても、手数料率の低いトランザクションが承認されたブロックに取り込まれなくなるだけで、ブロックの p10 は上がり得ます。
- **F15** (major, segment 140): 「中央値の傾きに対する割合」 can be read as using the median of the slope estimates as the denominator. It refers to the slope estimated for the median fee rate.  
  Proposed fix: H2 と H3 は、手数料率の中央値について推定した傾きに対する割合で示します。
- **F16** (major, segment 141): 「価格の付け直し」 does not say what is repriced and can be read as a change in the bitcoin price. Here “repricing” refers to wallet fee setting.  
  Proposed fix: ウォレットの既定の手数料設定と手数料の再設定
- **F17** (critical, segment 146): 「一日あたりのブロック数の変化の対数ポイント」 can be read as the log of a change in block count rather than a change in the log of blocks per day. 「手数料率の中央値」 also drops the block-level basis of the fee-rate measure.  
  Proposed fix: <span class="fmeta"><a href="#finding-F1">F1</a> · 観察 · <b>支持</b></span><br>2016–2024年の連続する難易度期間を比較すると、一日あたりのブロック数の対数が一ポイント増えるごとに、ブロック単位の手数料率の中央値は -2.89 対数ポイント変化しました（-3.62 から -1.82、価格リターンを調整）。
- **F18** (major, segment 148): 「より満杯な期間」「より空いた期間」 do not identify what places a period in either group, and 「中央値の傾き」 can be mistaken for a median of slopes. The groups are defined by their shares of full blocks, and the denominator is the slope for the median fee rate.  
  Proposed fix: 満杯ブロック比率が高い期間群の傾きから低い期間群の傾きを引き、手数料率の中央値について推定した傾きに対する割合で示すと、-49%（-144% から +14%）です。
- **F19** (critical, segment 171): 「下限・上限の両シナリオで +17% から +119%」 can be read as giving that range for each scenario separately. The English reports one range covering both scenarios.  
  Proposed fix: 集中度による傾きの変化の割合は、下限・上限の両シナリオを通じて +17% から +119% でした。
- **F20** (major, segment 175): 「累積ブロックウェイトの第 10、50、90 パーセンタイル」 can be read as taking percentiles of cumulative-weight values. The percentiles are of fee rates, weighted by block weight after excluding the coinbase.  
  Proposed fix: getblockstats の手数料率パーセンタイル（Bitcoin Core は coinbase を除外し、ウェイトで重み付けした手数料率の第 10、第 50、第 90 パーセンタイルを算出します。単位は sat/vB）
- **F21** (major, segment 176): 「手数料パーセンタイルがゼロ」 can be read as a filter on total fees. The exclusion rule uses the fee-rate percentile defined in segment 175.  
  Proposed fix: 価格リターンが欠けているペアや、手数料率のパーセンタイルがゼロのペアは除外します。
- **F22** (major, segment 181): 「中央値の傾き 2.9」 can be mistaken for the median of a set of slopes. The figure is the slope for the median fee rate.  
  Proposed fix: この研究で手数料率の中央値について推定した傾き 2.9（約 0.35 の弾力性に相当）
- **F23** (major, segment 201): 「手数料パーセンタイル」 can make readers expect percentiles of total fees in the downloadable table. The table contains the fee-rate percentiles defined in the methods.  
  Proposed fix: 手数料率のパーセンタイル
- **F24** (major, segment 209): 「ブロック間の中央値」 can suggest a median of differences or intervals between blocks. The measure takes the median across the individual blocks in the period.  
  Proposed fix: <a href="/methods/measures/#period-fee-rate-percentile">期間の手数料率パーセンタイル（期間内の各ブロックの値の中央値）</a> <span class="muted">(第 1 版)</span>

## Could not verify

- The scatterplot itself was not supplied. Segment 43 labels the axes as levels, while segments 37 and 45 describe changes; the Japanese follows the supplied English in each case.
- The linked methods note was not supplied, so I could not verify whether the link text in segment 120 is its formal title or descriptive text.

# Translation review: /ja/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e1810dfa292e3a838c29d43ce53b4ef1ce8e85503be56ea7bdf01ab78ead205d`; 43292 tokens in, 10809 out; about $0.10.

## Verdict

Only after the fixes below. The translation generally preserves the study’s results and qualifications, but several passages could mislead readers about what was measured, how the corrected analysis differed from the first run, or what the study can establish.

## Findings

- **F1** (major, segment 1): 「小口のビットコインは動きが増え」 drops the coin as the unit and can be read as saying that the volume of small bitcoin transfers rose. The first half of the headline is about how often small coins move.  
  Proposed fix: ビットコインの小口コインは以前より頻繁に動き、全体では動くビットコインの量が減っています
- **F2** (major, segment 4): 「小口のビットコインは動きが増え」 obscures the contrast between how often individual small coins move and how much bitcoin moves overall.  
  Proposed fix: ビットコインの小口コインは以前より頻繁に動き、全体では動くビットコインの量が減っています
- **F3** (critical, segment 50): 「4 年以上のコイン：2016 年に価値の 21%」 can make the value of the 4+-year-old coins look like the denominator. The percentages are shares of all bitcoin in the existing coins covered by the chart.  
  Proposed fix: 既存コインに含まれるビットコインの総量に占める、作成から 4 年以上経ったコインの割合：2016 年は 21%、2025 年は 39%。ラベル：2026 年。
- **F4** (major, segment 61): 「同じ年齢どうしの比較」 describes matching coins of the same age. The second comparison instead holds the whole stock’s age distribution fixed at the reference mix and lets spending rates within age groups vary.  
  Proposed fix: <b>二つ目は、年齢構成を固定した比較</b>（一つ目の問い、特定の年齢のコインについて）
- **F5** (critical, segment 100): In 「352,633 BTC が含まれていて、これまでに作られたビットコインの総量を上回っていました」, the unstated subject of 「上回っていました」 can be read as 352,633 BTC. It is each inflated starting total, not the already-spent amount alone, that exceeded issuance.  
  Proposed fix: そのため、2010 年以降の各期初の合計には、すでに使われて存在しなくなったコインに相当する 352,633 BTC が含まれていました。その結果、各期初の合計は、その時点までに作られたビットコインの総量を上回っていました。
- **F6** (major, segment 131): 「作られる小口のコインの種類が変わったため」 narrows the hypothesis to a change in the kinds of coins created. The English more broadly asks whether the result reflects what kinds of small coins are being created rather than faster spending of comparable coins.  
  Proposed fix: 小口のコインの結果は、同じようなコインが以前より早く使われるようになったためではなく、どのような種類の小口のコインが作られているかによるものかもしれません（たとえば、ウォレットでのお釣りの出し方の変化や、データを含むコインなど）。
- **F7** (major, segment 140): 「その後の数か月」 can mean the few months immediately following the first weeks. The question is about a shift to later months within the coin’s first year, without specifying how many months.  
  Proposed fix: コインが作られてから最初の一年のうち、コインが使われる時期は、最初の数週間から、作成から何か月かたった時期へと移ったのでしょうか。
- **F8** (critical, segment 154): 「アドレス、トランザクション、保有者は一切特定していません」 can be read as a blanket claim about what the researchers did internally. The English describes what is disclosed alongside the published aggregates.  
  Proposed fix: 公開資料では、個別のアドレス、トランザクション、保有者を特定できる形では示していません。
- **F9** (major, segment 168): 「結果をどうレビューするか」 limits review to the results of the rerun. The English says how each finding is reviewed, which includes the claim drawn from the results.  
  Proposed fix: <a href="/methods/">私たちの研究方法：各知見をどのように検定し、その分析を再実行し、知見そのものをレビューするか。</a>
- **F10** (major, segment 180): 「価値流通速度」 obscures which metric underlies the two unresolved findings and can be confused with the broader circulation measure distinguished in segment 18. It is the study’s BTC-amount-based spending rate for existing coins.  
  Proposed fix: 「価値流通速度の低下」を「既存ストックの BTC 金額ベースの支出速度の低下」に、「構成固定の速度は約 18% 低い」を「年齢構成を固定した場合の支出速度は約 18% 低い」に変更。
- **F11** (major, segment 191): 「価値流通速度」 obscures that this is the existing-stock spending measure based on BTC amounts. 「基準は…否定もされていません」 can also read as saying the decision rule is not disputed, rather than that the evidence does not rule out the hypothesis.  
  Proposed fix: コインの高齢化だけで予測される低下は、2016–17 年から 2023–25 年にかけて実際に生じた BTC 金額ベースの支出速度の低下の 0.54（0.39–0.96）に当たります。支持基準（区間の下限が少なくとも 0.5）は満たしていませんが、半分以上を説明するという仮説も否定できません。27 通りの設定のうち 12 通りで半分以上です。
- **F12** (major, segment 192): 「価値流通速度」 does not identify the fixed-age-mix measure as BTC-amount-based spending, rather than general bitcoin circulation.  
  Proposed fix: 2013–16 年の年齢構成に固定すると、2023–25 年の BTC 金額ベースの支出速度は、2016–17 年の水準の 0.82（0.68–0.99）です。
- **F13** (critical, segment 193): 「出力の日付を各四半期の初めちょうどではなく、1,000 ブロック区間の開始点で近似したところ」 reads as though the exact method dated outputs at quarter starts and switching to the bin-start proxy produced 0.54. The surrounding results assign 0.74 to the proxy and 0.54 to the correction that split bins at quarter starts.  
  Proposed fix: 出力の作成時点を 1,000 ブロック区間の開始点で近似した最初の実行では、高齢化で説明される割合は 0.74（支持）でした。各四半期の開始時点で区間を分割したデータでは、0.54（未解決）に変わりました。BTC 金額ベースの結果を経済的にどう解釈するかは、この測定方法の選択に左右されます。
- **F14** (major, segment 198): 「価値流通速度」 leaves unclear that H1 applies to the BTC-amount-based spending measure, not bitcoin circulation generally.  
  Proposed fix: H1：2016–17 年から 2023–25 年にかけての、既存ストックの BTC 金額ベースの支出速度の低下のうち、コインの高齢化だけで予測される割合。
- **F15** (major, segment 201): 「構成固定の価値流通速度」 does not clearly identify either what is held fixed or that the rate measures spending by BTC amount.  
  Proposed fix: H2：年齢構成を固定した場合の BTC 金額ベースの支出速度の比（2023–25 年 ÷ 2016–17 年）。
- **F16** (major, segment 207): 「期間別の価値流通速度」 can be mistaken for the general circulation measure. The table reports the same BTC-amount-based spending measure as the study’s other value results.  
  Proposed fix: 期間別の支出速度（BTC 金額ベース、四半期の開始時点で区間を分割した版）
- **F17** (major, segment 228): 「レッドチームによるチェック」 attributes the check to a team. The English describes the type of check; segment 248 identifies the reviewer as a single Claude agent.  
  Proposed fix: 「それとは別のレッドチームによるチェック」を「それとは別に行ったレッドチーム方式のチェック」に変更。
- **F18** (major, segment 238): 「件数と価値」 leaves the counted unit unspecified and obscures the comparison. In this study the contrast is between spending measured by output count and spending measured by BTC amount, not transaction counts versus market value.  
  Proposed fix: 創設者との探索セッション（1% のサンプル、次にチェーン全体。出力数ベースと BTC 金額ベースの比較、コインの残存状況）
- **F19** (major, segment 289): 「レッドチームによるチェック」 can imply that an actual team conducted the review. The English specifies a red-team check, and the audit trail identifies a single agent.  
  Proposed fix: 「方法の検討とレッドチームによるチェックの両方」を「方法の検討とレッドチーム方式のチェックの両方」に変更。
- **F20** (major, segment 290): 「2026 年の記述的な価値流通速度」 makes the corrected number sound like a general circulation statistic. It is the descriptive value-based spending rate of the existing stock.  
  Proposed fix: 「2026 年の記述的な価値流通速度」を「2026 年の既存ストックの支出速度（BTC 金額ベース、記述のみ）」に変更。
- **F21** (major, segment 293): 「経済的に意味のある取引に結び付いていない」 substitutes a claim about linkage to transactions for this log entry’s characterization of the on-chain volume itself.  
  Proposed fix: &quot;ブロックチェーンからはわからないこと&quot;の一文で、オンチェーンで動いたビットコインの量の大半は経済的に意味のある移転を表さない、という彼らの推計を引用するようにしました。
- **F22** (critical, segment 294): 「必ずしも経済的な移転を意味するわけではない」 weakens the distinction between the two concepts. The caution is that coin movement is not the same measure as economic transfer, not merely that exceptions occur.  
  Proposed fix: 新しい情報源は、既存の注意点（コインの移動と経済的な移転は同じものではなく、コインの年齢は保有期間ではないこと）を裏付けるものです。
- **F23** (major, segment 305): 「一度も検定していない選択肢」 narrows “never tested” to not having undergone a formal statistical test. A reader could infer that these alternatives were tried but not formally tested.  
  Proposed fix: 結果を弱める選択肢や、まだ試していない選択肢も含めています。
- **F24** (critical, segment 317): 「より少なく使われているか」 can refer to a smaller amount being spent. The revision specifically changed the reader question to ask about spending frequency at each coin age.  
  Proposed fix: 読者への問いを、人々がビットコインをより長く保有しているかどうかではなく、各年齢のコインが使われる頻度が以前より下がったかどうかを問う形にしました。
- **F25** (major, segment 321): 「どの期間と標本か」 reads as a reference to a statistical sample. Here “sample” is the set of coins covered by the chart; the study says it includes every eligible output rather than drawing a population sample.  
  Proposed fix: 各図表の画像内に、何が分かったか、何を測っているか（ビットコインに関するものであること）、対象期間と対象データ、用語の意味を示すようにしました。

## Could not verify

- The English in segment 193 places “instead of” in a way that can reverse the direction of the correction. The proposed wording follows the assignments stated in segments 199–200 and 274.
- The supplied English gives version 2.2 in segment 3 and version 2.3 in segment 225. It also associates block 979,718 with December 9 in segment 181 and December 11 in segment 215. The Japanese preserves these references; the intended live-page metadata cannot be determined from the segments alone.
- In segment 277, “figure” could mean a numerical figure or a graphic. The Japanese chooses the numerical meaning, which the supplied wording does not settle.
- The rendered chart images, the contents of the referenced “What survives the alternatives” table, and the linked materials were not supplied for review.

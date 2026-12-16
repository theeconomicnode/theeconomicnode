# Translation review: /ja/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `cf77401f32e55b53cc8e02cc3001e858015f128fd50055e347cea0ce10c268e3`; 39070 tokens in, 11924 out; about $0.10.

## Verdict

Only after the fixes below. The headline and summaries can be read as reporting a decline in the absolute quantity of bitcoin spent, rather than a decline relative to the existing stock. The translation also needs to state the per-coin threshold unambiguously, preserve the distinction between exact quarter-start dating and validated stock totals, and clarify several labels that identify figures excluded from the tests.

## Findings

- **F1** (critical, segment 1): 「動く量が減っている」 makes the aggregate finding an absolute-volume claim. The study measures the bitcoin spent relative to the bitcoin in existing coins.  
  Proposed fix: 小口のコインは以前より頻繁に動き、ビットコイン全体では動く割合が下がっています
- **F2** (critical, segment 2): 「ビットコイン全体で使われる量は減りました」 reports a decrease in absolute volume. The unresolved question concerns how much of the decline in the measured share is explained by older coins.  
  Proposed fix: ビットコイン全体では、既存のコインに含まれるビットコインのうち使われる割合は下がっていますが、その低下のどれだけが単にコインが古くなったことで説明できるかは未解決です。
- **F3** (critical, segment 4): 「動く量が減っている」 repeats the absolute-volume reading of the headline instead of referring to the decline in the measured share.  
  Proposed fix: 小口のコインは以前より頻繁に動き、ビットコイン全体では動く割合が下がっています
- **F4** (critical, segment 7): 「ビットコイン全体では使われる量が減っています」 states the decline as a change in absolute volume, so 「その減少」 also gives the ageing question the wrong referent.  
  Proposed fix: <b>ビットコインの小口コインは以前の同じ年齢のコインより頻繁に使われています。一方、ビットコイン全体では、既存のコインに含まれるビットコインのうち使われる割合が下がっていますが、その低下のどれだけが単にコインが古くなったことで説明できるかは、まだ分かっていません。</b>
- **F5** (critical, segment 11): 「使われる量は減っています」 labels the result as an absolute decline. In the explanation, 「その約三分の二」 can also take the 2016–17 stock as its denominator, whereas each period is compared with its own existing stock.  
  Proposed fix: <b>ビットコイン全体では、使われる割合が下がっています：</b>既存のコインから年間に使われたビットコインは、その時期の既存コインに含まれるビットコインの総量に対し、2016–17 年にはほぼ全量に相当しましたが、2023–25 年には約三分の二に下がりました。
- **F6** (major, segment 16): 「支出が減ったのか」 can be read as a question about a decline in economic payments. The section distinguishes less use of existing coins at a given age from a change in the stock’s age mix.  
  Proposed fix: コインが使われにくくなったのか、単に古くなったのか？
- **F7** (major, segment 24): 「追加支出回数」 reads like a count of additional payments or repeat spends. The chart plots a difference in the annual number of coins spent per coin, compared with the same-age baseline.  
  Proposed fix: コイン1枚当たりの年間使用回数の差（2013–16 年の同じ年齢のコインとの比較）、金額帯別、2014 年から 2026 年
- **F8** (critical, segment 37): 「一枚ずつ数えたとき、…少なくとも年 0.05 回多く」 describes how the coins are counted but leaves the denominator of the threshold unclear. The threshold is 0.05 additional spends per coin per year, across all size classes pooled.  
  Proposed fix: 検定ではさらに、すべての金額帯のコインをまとめて1枚ずつ数えたとき、コイン1枚当たりの年間使用回数が、年齢だけから予測される回数を少なくとも 0.05 回上回ることを求めました。
- **F9** (major, segment 67): 「記述のみ」 does not clearly tell a chart reader that the partial-year points are descriptive and not included in the test.  
  Proposed fix: 白抜きの点：2026 年12月11日までのデータで、傾向を示すためのものであり、検定には含めません。網掛け：検定で比較した期間。
- **F10** (major, segment 72): 「2026 年（記述）」 leaves the status of the hollow markers unclear. They show descriptive figures, not observations used in the test.  
  Proposed fix: 白抜き：2026 年の参考値（検定対象外）。網掛け：検定で比較した期間。
- **F11** (critical, segment 98): 「実際より大きく」 treats the revised estimate as the known true slowdown, and 「高齢化で説明される割合は約四分の三でした」 states the artefact as a measured fact. The English describes how the first run made the slowdown and its attribution look.  
  Proposed fix: そのため、最初の分析では鈍化がより大きく、コインの高齢化によるものだという見方もより明確に支持されるように見えました。高齢化で説明される割合は約四分の三と推定されていました。
- **F12** (critical, segment 127): 「そうしたコインがより速く使われるようになったからではなく」 can read as ruling out faster spending. The English offers a possible change in the mix of coins created as an alternative to faster spending of comparable coins.  
  Proposed fix: 小口のコインについては、同じ種類のコインが以前より早く使われるようになったという説明のほかに、作られる小口のコインの種類が変わったという説明も考えられます。たとえば、ウォレットのお釣りの出し方が変わったり、データを持つコインが作られたりしている可能性があります。
- **F13** (major, segment 174): 「チェーン全体のコホートスキャン…から、…区間を…分割し」 makes the sequence unclear: it can read as though bins were split after the scan. The English says the spending measure is computed from a scan that uses the split creation bins.  
  Proposed fix: チェーン全体（ブロック 0 から 979,718）のコホートスキャンでは、作成ブロックを 1,000 ブロック幅で区切り、各区間を暦上の各四半期の開始時点でさらに分割しました（四半期の開始後に作られた出力をその期初ストックから除くためです。何と照合し、何を検証していないかは「検証の限界」に記載しています）。このスキャンのデータから、既存ストックの四半期ごとの支出速度を年齢帯別に計算します。
- **F14** (major, segment 174): 「凍結した出力結果は公開したままにしています」 says the results remain public but does not say that the frozen results were retained unchanged alongside the corrected version.  
  Proposed fix: 凍結版の実行結果は、公開時の内容を変更せずに残しています。
- **F15** (major, segment 178): 「2020–22 年の期間も抽出」 and 「指定した三つの期間だけを抽出」 sound as if the routine samples whole calendar windows. The bootstrap resamples quarters within those windows.  
  Proposed fix: 主コードは、同じ乱数シードを使うループ内で 2020–22 年の期間についても四半期の再標本抽出を行います（外部レビューの指摘事項 3）。指定された三つの期間に限って再標本抽出したチェックでは、v1 の区間の変化は 0.01 未満でした。
- **F16** (critical, segment 179): 「各四半期の初めの発行量」 can mean issuance at the start of the quarter, rather than cumulative issuance as of that date. The omitted validation check was a stock-to-stock comparison.  
  Proposed fix: ストックの合計は、各四半期の開始時点までの累積発行量とは照合していませんでした。
- **F17** (major, segment 180): 「新しい過去データではありません」 reads as an assertion about what specifications and intervals are, rather than disclosing that the run did not use new historical data. 「2026 年は記述のみ」 also leaves its exclusion from the tests implicit.  
  Proposed fix: 今回の実行で新たに加わったのは代替の設定と区間で、新たな過去データを使ったわけではありません。2026 年のデータは傾向を示すためのもので、検定には含めていません。
- **F18** (critical, segment 187): In 「基準…は満たされず、否定もされません」, the thing not ruled out appears to be the decision rule itself. The result falls short of the lower-bound rule but does not rule out ageing explaining at least half of the decline.  
  Proposed fix: 支持の基準（区間の下限が少なくとも 0.5）は満たしていませんが、高齢化が低下の半分以上を説明する可能性も排除できません。
- **F19** (critical, segment 192): 「期初ストックを正確に算出」 claims that the stock totals were calculated accurately. “Exact quarter starts” labels the dating method, not the accuracy of the totals, which are subject to the loader error and validation limits.  
  Proposed fix: 四半期の開始時点で区間を分割したデータ（このバージョン）
- **F20** (critical, segment 203): 「期初ストックを正確に算出した版」 again turns the exact-quarter-start method into an assurance about the accuracy of the starting-stock totals.  
  Proposed fix: 期間別の価値流通速度（四半期の開始時点で区間を分割した版）
- **F21** (major, segment 210): 「（記述）」 does not clearly identify the partial-year row as descriptive and outside the tests.  
  Proposed fix: 2026 年12月11日まで（参考値、検定対象外）
- **F22** (major, segment 217): 「主要な基準」 can refer to the 0.5% cutoff rather than the primary base period. The parenthesis identifies which age band borrows a hazard under the primary baseline.  
  Proposed fix: 主要な基準期間では、これに該当するのは 8 年以上の年齢帯です。
- **F23** (major, segment 218): After describing the frozen calculation, 「2026 年は記述のみ」 does not clearly state that the 2026 figures are not part of the tests.  
  Proposed fix: 2026 年の数値は傾向を示すためのもので、検定には含めていません。
- **F24** (critical, segment 226): 「経済的に意味のあるトランザクションの量の約 75%」 can be read as a share of the number of transactions. The denominator is the amount of bitcoin moved in economically meaningful activity.  
  Proposed fix: 経済的に意味のあるトランザクションで動いたビットコインの総量のうち、約 75% が取引所や同様の仲介業者に関連していました。
- **F25** (major, segment 226): 「四半期の初めの対象となる出力」 can mean outputs created at the beginning of the quarter. The novelty claim is about eligible outputs already present at quarter start, regardless of when they were created.  
  Proposed fix: 私たちが読んだ研究の中には、各四半期の開始時点ですでに存在し、対象条件を満たす出力の流通速度の長期的な低下に、基準に基づく年齢標準化を適用したものはありませんでした。
- **F26** (critical, segment 250): 「期初ストックに含まれる出力を正確に判定するスキャン」 implies that quarter-start membership was established without error. The English names the revised scan method; the validation disclosure says membership was not independently established.  
  Proposed fix: 四半期の開始時点で作成区間を分割したスキャンから得た集計値です。
- **F27** (critical, segment 297): The quoted new headline repeats 「動く量が減っている」, the absolute-volume reading. The revision log should quote the corrected headline used in segments 1 and 4.  
  Proposed fix: 新しい見出しの引用を「小口のコインは以前より頻繁に動き、ビットコイン全体では動く割合が下がっています」に置き換えます。

## Could not verify

- Segment 99: “more than all the bitcoin ever created” could grammatically refer to 352,633 bitcoin or to the inflated starting totals. The Japanese attaches it to the totals and reads issuance as cumulative to each date, consistent with segments 174, 224 and 285. The intended attachment cannot be verified from segment 99 alone.
- Segment 189: “Dating outputs at the start of their 1,000-block bin instead of exactly at quarter starts moved … from 0.74 … to 0.54” appears to assign the change to the proxy. The Japanese assigns it to replacing the proxy, consistent with segments 192–196 and 270. The intended direction in the English sentence needs author confirmation.

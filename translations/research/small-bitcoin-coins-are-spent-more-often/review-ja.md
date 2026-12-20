# Translation review: /ja/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `757e8de8553087ae35352ec607815b2f5bd244178b042e00c5c29a206057d933`; 41785 tokens in, 10222 out; about $0.09.

## Verdict

Only after the fixes below. The title blurs the distinction between how often small coins move and how much bitcoin moves overall. Several passages also need corrections to measurement units or comparison references. Confirm the intended comparator in segments 177 and 188 before changing those lines.

## Findings

- **F1** (major, segment 1): 「小口のビットコインは動きが増え」 drops the individual coins and can read as an increase in the total amount of small-denomination bitcoin moving. The headline contrasts how often small coins move with how much bitcoin moves overall.  
  Proposed fix: ビットコインの小口コインは以前より頻繁に動き、全体で動いたビットコインの量は減りました
- **F2** (major, segment 4): 「小口のビットコインは動きが増え」 can be read as an increase in total volume rather than an increase in how often individual small coins move.  
  Proposed fix: ビットコインの小口コインは以前より頻繁に動き、全体で動いたビットコインの量は減りました
- **F3** (critical, segment 40): 「ほぼ同じ価値でした」 can make 0.99 and 0.63 sound like ratios of market value. Both compare the quantity of bitcoin spent in a year with the quantity held in the existing coins.  
  Proposed fix: ビットコインの量で比べると、2016–17 年には、既存のコインから年間に使われた量は、それらのコインに含まれていたビットコインの総量とほぼ同じでした（0.99 倍）。2023–25 年には、その総量の約三分の二でした（0.63 倍）。
- **F4** (major, segment 50): 「既存のコインに含まれるビットコインの 2016 年に 21%」 is grammatically broken and does not clearly state what the percentages are shares of.  
  Proposed fix: 作成から 4 年以上たったコインが、既存のコインに含まれるビットコインの総量に占めた割合は、2016 年に 21%、2025 年に 39% でした。ラベルは 2026 年の値です。
- **F5** (critical, segment 100): 「その時点までに作られた」 explicitly makes the issuance comparison as of each quarter start. The English says “all the bitcoin ever created” without specifying that cutoff. The technical account supports reading the comparison as applying to the inflated totals, not to the 352,633 BTC alone.  
  Proposed fix: 2010 年以降のどの期初合計にも、すでに使われて存在しなくなった 352,633 BTC が含まれていました。そのため、期初合計はいずれも発行済みのビットコインの総量を上回っていました。
- **F6** (major, segment 140): 「もっと後の時期」 omits “later months.” As written, the question could be about a shift from the first weeks to later weeks rather than to later months.  
  Proposed fix: コインが作られてからの最初の一年のうち、使われる時期は、最初の数週間から、その後の数か月へと移ったのでしょうか？
- **F7** (critical, segment 177): 「ほかの二つの大きさのクラスの残差のうち高いほう」 selects the higher residual. The English here names the larger size class. Those are different comparators; segment 203 explicitly uses the higher residual.  
  Proposed fix: If “larger” means the larger size class as worded here, use 「ほかの二つの金額帯のうち、金額が大きいほうの残差との差は +0.22（+0.14 から +0.33）」. If it means the higher residual as in segment 203, retain the Japanese and confirm that reading before publication.
- **F8** (critical, segment 182): 「2,776 個のキーが一致しません」 reads as a mismatch between key identifiers. The validation result concerns balance differences at 2,776 keys.  
  Proposed fix: 2,776 個のキーで残高に差がありました
- **F9** (critical, segment 188): 「ほかの二つの大きさのクラスの残差のうち高いほう」 makes +0.22 the gap to the higher residual, whereas this finding in English names the larger size class.  
  Proposed fix: If the larger size class is intended, use 「ほかの二つの金額帯のうち、金額が大きいほうの残差との差は +0.22（+0.14 から +0.33）でした。」 If the higher residual is intended, retain the Japanese and confirm that reading before publication.
- **F10** (major, segment 192): 「0.74（支持）と 0.54（未解決）で異なりました」 gives two values but drops the reported change from the first estimate to the second when the measurement was corrected.  
  Proposed fix: 出力の作成時点を 1,000 ブロック区間の開始点で近似する方法から、各四半期の初めに存在した出力を正確に特定する方法に切り替えると、コインの年齢構成の変化で説明される割合は 0.74（支持）から 0.54（未解決）に下がりました。
- **F11** (major, segment 229): 「対象条件を満たす出力の流通速度の長期的な低下」 uses the same term as the conventional velocity measure in segment 18, which this study explicitly does not test. The literature claim here concerns the study's spending measure for outputs already present at quarter start.  
  Proposed fix: 各四半期の開始時点ですでに存在し、対象条件を満たす出力の支出速度の長期的な低下

## Could not verify

- The intended comparator for +0.22: segment 38 leaves the referent of “larger” implicit, segments 177 and 188 refer to size classes, and segment 203 explicitly selects the higher residual.
- In segment 192, “instead of” appears to point in the opposite direction from “from 0.74 … to 0.54.” The proposed Japanese follows the direction stated by the values and corroborated by the correction history.

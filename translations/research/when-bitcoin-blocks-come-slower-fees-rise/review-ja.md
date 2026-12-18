# Translation review: /ja/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a5600736733f9e824c6f2fb38ea809236c1811ba68162e0c43174a80f1b3b647`; 30719 tokens in, 9656 out; about $0.08.

## Verdict

Only after the fixes below. The headline finding needs to state what changed and what the percentages refer to. The translation also needs to restore the limit on unseen-data testing, preserve the uncertainty of the proposed explanations, and clarify several technical definitions.

## Findings

- **F1** (critical, segment 8): 「ブロックが 10% 遅く来た」 can mean that blocks took 10% longer to arrive; the study means 10% fewer blocks per day, as segment 11 specifies. 「最も安いトランザクションが最も大きく動きました」 also leaves it unclear that the largest change was in fee rates, not in the movement of transactions.  
  Proposed fix: <b>2016年から2024年まで、一日あたりのブロック数が 10% 少ないとき、典型的な手数料率は約 36% 高く、手数料率の変化が最も大きかったのは、手数料率が最も低いトランザクションでした。</b>
- **F2** (critical, segment 51): 「検定のやり方をどう変えても」 can be read as saying that the gap would hold however the test was changed. The English limits the claim to the versions the researchers actually ran.  
  Proposed fix: 実際に行ったどの検定でも、安い側と高い側の差は保たれました。
- **F3** (major, segment 64): 「入札額を上げ」 suggests raising the total amount offered. In this explanation, bidding up means offering a higher fee rate for the block space used.  
  Proposed fix: ブロックに入るには、提示する手数料率を引き上げなければなりません。
- **F4** (critical, segment 92): 「誰もまだ見ていないデータでの検定は、2027年の各期間のデータで行います」 omits “the only test.” It gives the year but does not say that no other test uses unseen data.  
  Proposed fix: まだ誰も見ていないデータを使う唯一の検定は、2027年の各期間のデータを使って行います。
- **F5** (major, segment 94): 「最も低い手数料率で入札していた人たち」 describes the lowest bidders, which could include bids that were never accepted. The English refers to those who had actually been paying the least.  
  Proposed fix: 価格の上昇が最も大きいのは、それまで最も低い手数料率で支払っていた入札者です。
- **F6** (critical, segment 95): 「手数料は上がり、…真っ先に打撃を受けます」 states the consequences of withholding space as definite. The English says withholding space could produce both effects.  
  Proposed fix: マイナーやプールがスペースを出し惜しみすることでも、手数料が上がり、手数料率が最も低いトランザクションが真っ先に打撃を受ける可能性があります。
- **F7** (major, segment 135): 「タイムスタンプの期間（日数）」 does not clearly identify the denominator as the elapsed time measured from the timestamps, rather than the nominal length of the difficulty period.  
  Proposed fix: 供給 = 2,015 個の間隔 ÷ タイムスタンプから求めた経過日数（一日あたりブロック数）。
- **F8** (critical, segment 135): 「p10 − p90 の傾き -4.10」 reads as the slope of the difference between the percentile values. The number labels the difference between the two estimated slopes, in the order specified in segment 161.  
  Proposed fix: H1b p10 の傾きから p90 の傾きを引いた差は -4.10（-5.11 から -2.53）：<b>支持</b>。
- **F9** (major, segment 141): 「実質的な基準」 does not identify the numbers as thresholds for whether an effect is large enough to matter economically. That distinction is part of the disclosure about what was set after exploration.  
  Proposed fix: 効果が経済的に意味のある大きさかどうかを判定する閾値（H1 は −0.5、H2 と H3 は傾きの 25%）は、セッション 1–3 の結果を見た後に定めました。
- **F10** (major, segment 143): 「入札額の変化」 suggests a change in the total fee bid, although the sentence contrasts changes in offered fee rates with changes in which transactions are included. That distinction matters because the paragraph explicitly separates fee-rate changes from changes in total fees.  
  Proposed fix: したがって、提示される手数料率の変化と、ブロックに取り込まれるトランザクションの選別は、どちらも考えられる仕組みです。
- **F11** (major, segment 179): 「期間の値はそのブロック群の中央値です」 names the blocks but not the values whose median is taken. The period statistic takes the median of the corresponding per-block fee-rate percentile values.  
  Proposed fix: 期間ごとの値は、対象となる各ブロックの対応するパーセンタイルの手数料率を取り、その中央値を求めたものです。
- **F12** (critical, segment 182): 「それらすべてを同じ一人のマイナーとする」 says that the blocks are grouped under one miner but omits that this miner is separate from the mapped pools. Assigning those blocks to a known pool would give a different concentration estimate.  
  Proposed fix: 上限：それらすべてを、照合済みのプールとは別の単一のマイナーに割り当てます。
- **F13** (major, segment 231): 「見出しの数字を示す知見」 points readers to a number in the headline. “Headline number” here means the main numerical result, which is stated in the finding rather than in the headline.  
  Proposed fix: 主要な数値を盛り込んだ知見

## Could not verify

- The rendered charts and linked pages were not supplied, so I could not compare chart labels with the plotted figures or verify whether linked wording is an official page title.

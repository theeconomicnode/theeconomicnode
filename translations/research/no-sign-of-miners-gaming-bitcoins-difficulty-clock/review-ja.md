# Translation review: /ja/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `074fbbbe817587ce8d213f1357462d00dee727b40f9d749050c1ac37d0ba9489`; 30379 tokens in, 9971 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to preserve the direction of the 5.1% subgroup result, make clear that the decision rules exclude effects at the pre-set thresholds rather than exclude the tests, and keep the interpretation within the scope of the evidence.

## Findings

- **F1** (major, segment 2): 「次の難易度調整後のマイニングを楽にするため」 describes easier mining after the reset but leaves out the point of the proposed action: influencing the difficulty set at the next reset.  
  Proposed fix: ビットコインのマイナーが、次の調整で難易度を本来より低くするために、マイニングの稼働を落としたり記録時刻をずらしたりした証拠はありません（2009〜2026年）。小さな効果や個別の事例に限る効果は否定できません。
- **F2** (major, segment 5): 「直前の二週間にかかった時間」 reads as the time taken by two calendar weeks, rather than the elapsed time for the preceding roughly two weeks’ worth of blocks. 「遅い時刻」 also leaves out the comparison in “a later time.”  
  Proposed fix: Replace 「直前の二週間にかかった時間」 with 「直前の約二週間分のブロックの生成にかかった時間」 and 「最後のブロックに遅い時刻を書き込む」 with 「最後のブロックに実際より後の時刻を書き込む」.
- **F3** (major, segment 21): 「その後の楽になったマイニングは、…すべてのマイナーのものになります」 sounds like a change in who owns or controls the mining. The point is that every miner shares the benefit, including those who did not switch off.  
  Proposed fix: その後にマイニングが楽になる恩恵は、稼働を続けたマイナーも含め、すべてのマイナーが受けます。
- **F4** (critical, segment 22): 「そろって活動を抑えれば全員が得をする」 makes the gain certain if competitors hold back together. The English says they “could all gain.”  
  Proposed fix: 競争相手がそろって活動を抑えれば全員が利益を得られる可能性がある一方、単独で活動を抑えれば、その代価は自分で負うことになります。
- **F5** (major, segment 26): 「一つのブロックを通常の二時間分だけ押し上げる」 makes the block itself, rather than its recorded time, the thing being moved. 「通常の二時間分」 also sounds as if a two-hour adjustment is routine, rather than permitted under the ordinary rule.  
  Proposed fix: 通常の規則の範囲内で、一つのブロックの記録時刻を二時間先にずらすことは、引き続き認められます。
- **F6** (major, segment 79): 「最終日は次の期間の最初のブロックまでつながっています」 does not clearly state where the measured last-day window ends.  
  Proposed fix: 最終日の測定区間は、次の期間の最初のブロックで終わります。
- **F7** (major, segment 131): 「一人のマイナーやプール」 counts the miner as a person and does not clearly limit the other alternative to one pool. The limitation applies to the conduct of either one miner or one pool.  
  Proposed fix: <b>単独のマイナーまたは一つのプールが何をしたか。</b>
- **F8** (critical, segment 168): The result labels 「除外」 and 「どちらも除外と読めます」 can read as excluding results from the analysis. The decision concerns the specified size of the average effect; the exploration results would receive that classification if the same rule were applied.  
  Proposed fix: 結果（確認）：H1 D1 = 0.0155（95% 区間 −0.0074〜0.0386）、1.6% 遅い。基準以上の平均効果は除外。H2 D2 = 74 秒（18〜132 秒）。基準以上の平均効果は除外。探索：H1 −0.0080、H2 −48 秒。同じ判定ルールに照らすと、どちらも「基準以上の平均効果を除外」に当たります。
- **F9** (critical, segment 170): The prominent outcome label 「H1 は除外、H2 も除外」 reads as if H1 and H2 were dropped. Both tests were run; their intervals rule out the specified economically meaningful average effects under the decision rule.  
  Proposed fix: <span class="label">研究結果</span> <b>H1、H2 ともに、基準以上の平均効果は除外。</b>
- **F10** (major, segment 181): 「H1 は除外、H2 も除外」 can be read as excluding the tests, even though the parenthesis identifies the specified effects as what the evidence is against. The classification itself should name the object of exclusion.  
  Proposed fix: 研究結果：H1、H2 ともに、基準以上の平均効果は除外（定めた経済的に意味のある平均効果に反する証拠）。
- **F11** (critical, segment 182): 「協調はありません」 reads as a categorical statement about what miners do. The terse English “No … coordination” appears under “Interpretation” with status “Unresolved”; the Japanese should keep the statement within the scope of the observed results.  
  Proposed fix: 難易度の時計をめぐる系統的な協調は、経済的に意味のある規模では認められませんでした。
- **F12** (major, segment 185): 「結果を見る前に」 only says the tests were set before the results were seen. In this section, “before looking” refers to setting the tests before opening the confirmation data, after exploring the other half.  
  Proposed fix: 確認データを見る前に定めた検定
- **F13** (critical, segment 205): The standalone H1 result 「除外」 can mean the test or row was excluded, rather than that the specified average effect was ruled out.  
  Proposed fix: 基準以上の平均効果を除外
- **F14** (critical, segment 209): The standalone H2 result 「除外」 can mean the test or row was excluded. It is the average effect at or above the threshold that was ruled out, not the smaller measured shift.  
  Proposed fix: 基準以上の平均効果を除外
- **F15** (major, segment 214): 「除外（検定ではありません）」 can read as an exclusion from testing, rather than the classification the exploratory H1 result would receive under the decision rule.  
  Proposed fix: 「基準以上の平均効果を除外」に相当（検定ではありません）
- **F16** (major, segment 218): 「除外（検定ではありません）」 can read as an exclusion from testing, rather than the classification the exploratory H2 result would receive under the decision rule.  
  Proposed fix: 「基準以上の平均効果を除外」に相当（検定ではありません）
- **F17** (major, segment 237): 「二つの検定とも『除外』」 can be read as both tests having been excluded. Here the text compares how the estimates from both halves classify under the same rule.  
  Proposed fix: どちらのデータ区分でも、二つの指標はいずれも、判定ルールに照らすと「基準以上の平均効果を除外」に当たります。
- **F18** (critical, segment 238): 「最終日の超過の平均は 5.1% でした」 omits that the 5.1% is a slowdown. 「同じ時代は 0.8% でした」 then gives the exploratory comparison without clearly naming what the value measures.  
  Proposed fix: 検定した半分では、H1 の指標で見た最終日のブロック生成は平均で 5.1% 遅くなっていました（49 期間）。 In the later sentence, use 「探索した半分の同じ時代では、同じ指標で 0.8% の減速でした。」
- **F19** (major, segment 255): 「マニフェストに凍結」 does not clearly distinguish what was frozen from what received the Bitcoin timestamp. The protocol, script and tests were frozen; the manifest recording them was timestamped.  
  Proposed fix: 確認用に分けた半分のデータを開く前に、プロトコル、分析スクリプト、テストを凍結し、それらを記載したマニフェストにビットコイン上でタイムスタンプを付けました。
- **F20** (critical, segment 258): In the audit trail, 「H1 は除外、H2 も除外」 can read as saying the two tests were omitted from the completed confirmation run, rather than stating its outcome.  
  Proposed fix: 完了（2026年12月15日）：H1、H2 ともに、基準以上の平均効果は除外

## Could not verify

- The rendered charts and tables and the live link destinations were not supplied; the review covers the paired segment text and markup.

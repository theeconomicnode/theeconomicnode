# Translation review: /ja/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `39954330767b887ceefca4e358a2a284b256816720cf94555edcaf44f44206ec`; 36341 tokens in, 12651 out; about $0.10.

## Verdict

Only after the fixes below. The Japanese title and description should distinguish turnover from literal movement speed and keep the claim about coins, not holders. Several passages also need corrections to preserve which bands changed, how the stock and turnover measures were calculated, and what the tests and correction record establish.

## Findings

- **F1** (major, segment 1): 「金額の大きいコインほど速く動く」 can be read as a rule that each increase in coin size makes a coin move faster. The title compares large and small coins by turnover, not by literal transfer speed.  
  Proposed fix: ビットコインでは、金額の大きいコインのほうが回転が速いものの、その差は縮まりました
- **F2** (critical, segment 2): 「大口ほど」 leaves it unclear whether the comparison is between large coins or large holders. The opening 「ビットコインのコインは、金額の大きさで動く頻度を予測できるか」 also obscures what predicts what.  
  Proposed fix: ビットコインのコインが動く頻度は、その金額から予測できるのでしょうか。2014–2025 年を通じて、金額の大きいコインのほうがはるかに回転が速かったものの、その差は約 54 倍から、2023–25 年には 6.5 倍に縮まりました。
- **F3** (major, segment 4): 「金額の大きいコインほど速く動く」 can be read as a rule that each increase in coin size makes a coin move faster. The title compares large and small coins by turnover, not by literal transfer speed.  
  Proposed fix: ビットコインでは、金額の大きいコインのほうが回転が速いものの、その差は縮まりました
- **F4** (major, segment 7): 「2014–19 年以降」 leaves it unclear whether the gap was already narrowing during 2014–19. The English uses that period as the baseline for the narrowing.  
  Proposed fix: その差は 2014–19 年の水準から大幅に縮まりました
- **F5** (major, segment 17): 「送られた金額とお釣りから決まります」 can read as saying that each coin's size is determined by combining the sent amount and the change. The English describes sent amounts and any change as amounts of separate coins.  
  Proposed fix: コインの金額は紙幣の額面のように決まっていません。送られる金額に応じてコインが作られ、お釣りがあれば、その金額のコインも別に作られます。
- **F6** (critical, segment 24): 「最も小さい大きさ」 points to a single smallest band, whereas “the smallest sizes” describes several bands at the small end of the heatmap.  
  Proposed fix: 2020 年以降、中間の大きさ（0.01 から 1 BTC）の帯のセルは薄くなり、小さいほうの複数の帯のセルはわずかに濃くなります。
- **F7** (critical, segment 36): 「最も小さい大きさ」 points to a single smallest band, whereas “the smallest sizes” describes several bands at the small end of the heatmap.  
  Proposed fix: 2020 年以降、中間の大きさ（0.01 から 1 BTC）の帯のセルは薄くなり、小さいほうの複数の帯のセルはわずかに濃くなります。
- **F8** (major, segment 49): 「コインを数えています」 can make the value-turnover chart sound like a count of coins. “Coins, not people” identifies what the chart describes, not what is totaled.  
  Proposed fix: 出典：The Economic Node。人ではなく、コインの動きを示しています。同じ所有者のウォレット間の送金も含みます。
- **F9** (critical, segment 50): 「最も大きい大きさ」 points to one largest band. The English places the darkest cells in multiple bands at the large end.  
  Proposed fix: 2022 年までは、最も濃いセル、つまり回転が最も高かった年のセルは、金額の大きいほうの複数の帯に集まっています。
- **F10** (major, segment 74): 「コインを数えています」 can make the value-turnover plot sound like a count of coins. “Coins, not people” identifies what the plot describes, not what is totaled.  
  Proposed fix: 出典：The Economic Node。人ではなく、コインの動きを示しています。同じ所有者のウォレット間の送金も含みます。
- **F11** (major, segment 77): 「内部のやりくり」 can suggest budgeting or cash management rather than internal movement of coins. 「検定しておらず」 can also suggest only that no formal statistical test was run, rather than that the proposed resemblance was not tested.  
  Proposed fix: 非常に大きなコインが短時間で動く様子は、<a href="https://fs.hubspotusercontent00.net/hubfs/5264302/Coin%20Metrics%20-%20On-Chain%20Volume.pdf">Coin Metrics</a> などが述べている、取引所やカストディアンのウォレット内での資金の移動に似ているかもしれません。この可能性は検証しておらず、誰がコインを動かしたかもブロックチェーンからはわかりません。
- **F12** (major, segment 78): 「最も大きいコイン」 does not distinguish “the very largest coins” from the largest regular band. 「再支出」 can also be read as spending the same output twice, rather than spending a newly created coin soon after creation.  
  Proposed fix: 最大級のコイン：作成後すぐに使われるコインが一時期に集中
- **F13** (major, segment 91): 「コインを数えています」 can imply that the bars show shares of coin counts. They show shares of bitcoin spent; the coin count is relevant only to how the mean age is calculated.  
  Proposed fix: 出典：The Economic Node。人ではなく、コインの動きを示しています。
- **F14** (critical, segment 92): 「支出率は最大でも 47% しか下がらず、74 から 39 を下回ることはありません」 does not clearly distinguish the percentage reduction from the starting turnover and the lowest possible remaining turnover.  
  Proposed fix: それらのコインを、そこから使われたビットコインと保有されていたビットコインの両方ごと除くと、2020–22 年の 100 BTC 以上のコインの回転の低下幅は最大 47% です。年 74 回から下がっても、年 39 回を下回ることはありません。
- **F15** (major, segment 118): 「コインを数えています」 can make the value-turnover chart sound like a count of coins. “Coins, not people” identifies what the chart describes, not what is totaled.  
  Proposed fix: 出典：The Economic Node。人ではなく、コインの動きを示しています。同じ所有者のウォレット間の送金も含みます。
- **F16** (critical, segment 121): 「パターンを改めて検定したというより」 makes the distinction sound relative, as if the check partly retested the pattern. The English says it shows no return to the busy period rather than retesting the pattern.  
  Proposed fix: 2023–25 年の水準はすでに基準を大きく下回っていました。このチェックが示すのは活発だった時期の水準に戻っていないことであり、パターンを改めて検定したわけではありません。
- **F17** (major, segment 131): 「コインを数えています」 can make the turnover figure sound like a count of coins rather than a measure based on amounts spent and held.  
  Proposed fix: 出典：The Economic Node。人ではなく、コインの動きを示しています。
- **F18** (critical, segment 134): 「誰がある大きさの帯を持っているのか、なぜそれが動くのか」 makes the band itself the thing held and moved. Later, 「すぐに再び使われるコインの率」 can mean the proportion of coins re-spent quickly, rather than the turnover rate that same-day spending pushes up.  
  Proposed fix: Use 「各帯のコインを誰が保有し、なぜそのコインが動くのかはわかりませんし、誰かを特定しようともしません。」 and 「同じ日に作られて使われたコインは、使われた金額には含まれますが、日末の保有量には一度も含まれないため、短時間で使われるコインの回転率を押し上げます。失われたコインや長期間動いていないコインは保有量に残るため、回転率を押し下げます。」
- **F19** (major, segment 136): 「金額を固定したビットコイン建ての帯の間で移動させる価格の変動」 leaves it unclear what price changes shift and can imply that existing coins change bands. Also, 「コイン選択やお釣りの既定設定」 can attach “defaults” only to change handling, although it applies to both.  
  Proposed fix: ウォレットでのコイン選択とお釣りの処理に関する既定設定、まとめて送る処理やコインの統合、価格変動によって異なる金額のコインが作られ、ビットコイン建ての固定区分のうち別の帯に入ることも、差が縮まった理由として考えられます。
- **F20** (major, segment 138): 「ビットコインのコインの大きさは、そのようには並んでいません」 sounds like a claim about how sizes are ordered. The intended comparison is with the way banknote denominations relate to paying and saving.  
  Proposed fix: ビットコインでは、コインの大きさと使われ方の関係は、紙幣の場合と同じではありません。
- **F21** (major, segment 149): 「未使用トランザクション出力」 is the first occurrence of the technical term on the page, but it lacks the glossary's first-use gloss. The gloss currently appears at the later occurrence in segment 177.  
  Proposed fix: （専門的には「未使用トランザクション出力（アウトプット）」と呼ばれます。）
- **F22** (critical, segment 177): 「74.4 から少なくとも 39.3 へ」 can be read as saying the rate falls at least as far as 39.3. The English makes 39.3 the lower bound on the remaining rate.  
  Proposed fix: 2020–22 年の b8 の回転の低下幅は最大 47% です（74.4 から下がっても 39.3 を下回りません）。
- **F23** (critical, segment 180): 「作られ使われたすべての出力」 can restrict the stock reconstruction to outputs that were both created and spent, excluding outputs that remained unspent. The reconstruction accounts for all creations and all spends.  
  Proposed fix: ブロック 0 から 979,414（2026年12月9日）までに作られた出力と使われた出力をそれぞれすべて集計し、ストックを再構成
- **F24** (critical, segment 196): 「74.4、2023–25 年の 16.8 と比べた値」 makes 18.0 sound like a value calculated relative to the earlier periods. All three numbers are turnover levels.  
  Proposed fix: 2026 年（12月8日まで）の 100+ BTC の回転は 18.0 でした。これに対し、2020–22 年は 74.4、2023–25 年は 16.8 でした。
- **F25** (major, segment 236): 「元の限界」 and 「最も有利な限界」 obscure that these are calculated bounds. 「打ち切り日に合わせられたのが十一月まで」 also leaves it unclear that the 2026 figures could be aligned only through November, not through the December cutoff.  
  Proposed fix: <b>実行後の上下限のチェック（外部レビュー）：</b>当初の上下限の計算では 1 日未満の端数も数えますが、100+ BTC の回転の分母には日末の保有量を使います。同じ日末ベースで上下限を計算し直しても、低下幅が最も大きくなる境界値で最大 47.2% です（判定は変わりません）。もう一方の境界値からは、依然として有限の限界値は得られません。2026 年の 10,000+ BTC の数値は、分析対象期間とそろえられたのが11月分までだったため、このページにはこれらのコインの 2026 年の割合も使用時の年齢も掲載していません。
- **F26** (critical, segment 239): 「2014–19 年は 49.4–57.0 ですが、有限の上限はありません」 places the no-upper-bound qualification immediately after the bounded 2014–19 result. It applies to 2020–22.  
  Proposed fix: それらのコインを除くと、2020–22 年の回転は少なくとも 39.3 ですが、有限の上限はありません。一方、2014–19 年の回転は 49.4–57.0 です。
- **F27** (major, segment 242): 「コインベースを含む」 can be mistaken for a reference to the company rather than to coinbase transactions. In the turnover definition, 「十二の年平均日次ストックの平均」 obscures the order of the two averaging steps.  
  Proposed fix: Use 「コインベーストランザクションを含む、あらゆるトランザクションから作られた、1,000 sats 以上の使用可能なトランザクション出力。」 and 「その帯の日次ストックを年ごとに平均し、その 12 年分の年平均をさらに平均した値で割ったもの」.
- **F28** (major, segment 277): 「価値加重の使われたときの平均年齢」 obscures what is weighted and by what. The measure is the mean age at spending weighted by the amount of bitcoin in each coin, not a simple mean by coin count.  
  Proposed fix: 尺度：帯ごとに、コインが使われた時点での経過日数をコインの金額で加重平均し、その値を 2014–2025 年全体のトランザクションの種類の構成（単純な一入力、単純、複数入力、バッチ、統合、インスクリプション、その他）に標準化したもの。
- **F29** (critical, segment 289): 「勾配の弱まり」 describes weakening of the gradient across all the bands. This test compares the adjusted age ratio between the two end bands across periods.  
  Proposed fix: 支持（調整後の使用時の年齢差が縮小）
- **F30** (major, segment 293): 「平均休眠度」 and 「休眠度」 can suggest a degree or proportion of inactivity rather than a duration-based dormancy measure.  
  Proposed fix: Replace 「平均休眠度」 with 「平均休眠期間」 and the later 「休眠度」 with 「休眠期間」.
- **F31** (critical, segment 310): 「元の確認結果に代わる新たな確認結果」 calls the original machine-readable output a confirmatory result. The English does not give it that status; it says the correction file is neither a rerun nor a replacement confirmatory result.  
  Proposed fix: 別ファイルであり、再実行ではなく、元の出力に代わる確認結果でもありません。

## Could not verify

- The rendered charts and linked materials were not supplied, so I could compare the provided labels and descriptions with their English counterparts, but not verify them against the rendered figures or linked files.

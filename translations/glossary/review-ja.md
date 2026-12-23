# Translation review: /ja/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `7554ae6d2958719b709a680c8a0f2dd76940883710f1cdd24e2538c57d0fe961`; 24352 tokens in, 6463 out; about $0.06.

## Verdict

Only after the fixes below. The description should retain the promise of exact counting rules, and the entries should make clear what changes class, what is measured per year, and how the timestamp shift is calculated relative to other blocks.

## Findings

- **F1** (major, segment 2): 「数え方」 omits “exactly.” The English promises the precise counting rules, not just a general description of how the measures are counted.  
  Proposed fix: 当サイトのビットコインの指標と主要な用語の意味を平易な言葉で説明し、何をどのように数えるかを正確に示します。各項目の限界と引用方法も示します。
- **F2** (major, segment 91): 「値動きの大きい日」 interprets the ambiguous “busy day” specifically as a day with large price movements. 「区分が入れ替わる」 can also suggest that the classes swap, rather than that a coin moves into a different class.  
  Proposed fix: 日々の終値を使うため、市場が活発な日には、境界に近いコインが別の区分に移ることがあります。
- **F3** (major, segment 101): 「一年間に使い切られたコインの数」 can be read as the count for one particular year rather than the count per year. The sentence also makes it hard to see that the two stages of averaging apply to the daily stock in the denominator.  
  Proposed fix: 分母は、そのサイズ帯にある未使用コインの日ごとの個数を年ごとに平均し、その年平均を対象期間の全年度でさらに平均した値です。一年あたりに使い切られたコインの数を、この値で割ります。
- **F4** (major, segment 156): 「一期間あたりの秒数で測り、…同じ値と比べます」 presents the comparison as a separate step after measurement. In the English, the comparison with other blocks is part of the measure: the value in seconds per period is the shift relative to that baseline.  
  Proposed fix: 最後のブロックとその前後のブロックとの間隔から求めた値を、同じ期間内のほかのブロックについて同じ方法で求めた値と比較し、そのずれを一期間あたりの秒数で表します。

## Could not verify

- Whether the separately supplied Japanese accessibility labels are applied on the rendered page.
- The contents of the linked studies and measures registry were not supplied.

## Minimal-diff review, 2026-12-23

Segments [4, 15, 21, 28, 36, 49, 55, 63, 78, 90, 96, 102, 116, 122, 130, 137, 143, 156, 168, 175, 183, 189, 197, 204, 212, 224, 231, 239, 245, 253, 259, 267, 278, 284, 290, 302, 314, 320, 328, 334, 342, 348, 354, 369, 376, 384, 391, 397] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.11.

Only after the fixes below. Several translated titles lose the study period or change what the question asks, and several definitions blur what was counted or what it was compared with.

- **F5** (major, segment 28): 「古いコインと新しいコインの割合を同じに保つ」 can read as making the two shares equal to each other. The comparison keeps the age mix constant across years.  
  Proposed fix: 年ごとの使用を公平に比べるための方法です。作られてからの期間が長いコインと短いコインの構成比を、比較する年の間で一定に保ちます。こうすると、古いコインが増えただけで使用が減ったように見えることはありません。
- **F6** (major, segment 36): 「それとも少なくなっている」 can ask whether there is less bitcoin, rather than whether bitcoin is used less. Both alternatives in the English concern use.  
  Proposed fix: [以前に比べて、ビットコインの使用は増えたのでしょうか、それとも減ったのでしょうか。]
- **F7** (critical, segment 90): 「この期間」 leaves 2014–25 out of the Japanese title, which also fails to identify the coins as bitcoin. 「大きなコインほど」 implies a size-by-size progression rather than a comparison of larger and smaller coins, and 「近ごろはその差が小さくなっています」 can extend the finding beyond the study period.  
  Proposed fix: [2014–25年、ビットコインでは金額の大きいコインのほうがよく使われましたが、期間の終わりごろにはその差が小さくなりました]
- **F8** (major, segment 96): 「ウォレットは、たいてい複数のコインからなります」 says a wallet is made up of coins, not that it usually holds several coins.  
  Proposed fix: ウォレットには、通常、複数のコインがあります。
- **F9** (major, segment 102): 「それとも少なくなっている」 can ask whether there is less bitcoin, rather than whether bitcoin is used less. Both alternatives in the English concern use.  
  Proposed fix: [以前に比べて、ビットコインの使用は増えたのでしょうか、それとも減ったのでしょうか。]
- **F10** (major, segment 122): 「どれだけ使われるか」 can refer to an amount of bitcoin rather than a count of coins. 「そのサイズ帯が保有する数」 also makes the size group a holder rather than a category whose coins are counted.  
  Proposed fix: ある金額帯で一年間に使われたコインの数を、その金額帯に属するコインの総数と比べたものです。
- **F11** (critical, segment 130): 「この期間」 leaves 2014–25 out of the Japanese title, which also fails to identify the coins as bitcoin. 「大きなコインほど」 implies a size-by-size progression rather than a comparison of larger and smaller coins, and 「近ごろはその差が小さくなっています」 can extend the finding beyond the study period.  
  Proposed fix: [2014–25年、ビットコインでは金額の大きいコインのほうがよく使われましたが、期間の終わりごろにはその差が小さくなりました]
- **F12** (major, segment 143): 「マイナーが共同で速度を落とす」 leaves it unclear what they could slow down. 「実際にそうなった」 asks whether the slowdown occurred, not whether the miners jointly brought it about.  
  Proposed fix: [ビットコインのマイナーは、協力すればブロックの追加ペースを落とすことが可能でした。実際にそうしたのでしょうか。]
- **F13** (major, segment 168): 「マイナーが共同で速度を落とす」 leaves it unclear what they could slow down. 「実際にそうなった」 asks whether the slowdown occurred, not whether the miners jointly brought it about.  
  Proposed fix: [ビットコインのマイナーは、協力すればブロックの追加ペースを落とすことが可能でした。実際にそうしたのでしょうか。]
- **F14** (major, segment 183): 「マイナーが共同で速度を落とす」 leaves it unclear what they could slow down. 「実際にそうなった」 asks whether the slowdown occurred, not whether the miners jointly brought it about.  
  Proposed fix: [ビットコインのマイナーは、協力すればブロックの追加ペースを落とすことが可能でした。実際にそうしたのでしょうか。]
- **F15** (major, segment 189): 「最後のブロックの時刻」 can mean the actual time the block was added. The measure uses the time recorded on the block.  
  Proposed fix: 二週間の期間の最後のブロックに記録された時刻が、予想される時刻よりどれだけ遅かったかです。
- **F16** (major, segment 197): 「マイナーが共同で速度を落とす」 leaves it unclear what they could slow down. 「実際にそうなった」 asks whether the slowdown occurred, not whether the miners jointly brought it about.  
  Proposed fix: [ビットコインのマイナーは、協力すればブロックの追加ペースを落とすことが可能でした。実際にそうしたのでしょうか。]
- **F17** (major, segment 204): 「平均して何日たっていたか」 leaves out when the count starts. The English measures the days from coin creation to use.  
  Proposed fix: コインが作られてから使われるまでに、平均して何日たったかです。
- **F18** (critical, segment 212): 「この期間」 leaves 2014–25 out of the Japanese title, which also fails to identify the coins as bitcoin. 「大きなコインほど」 implies a size-by-size progression rather than a comparison of larger and smaller coins, and 「近ごろはその差が小さくなっています」 can extend the finding beyond the study period.  
  Proposed fix: [2014–25年、ビットコインでは金額の大きいコインのほうがよく使われましたが、期間の終わりごろにはその差が小さくなりました]
- **F19** (major, segment 224): 「マイナーが共同で速度を落とす」 leaves it unclear what they could slow down. 「実際にそうなった」 asks whether the slowdown occurred, not whether the miners jointly brought it about.  
  Proposed fix: [ビットコインのマイナーは、協力すればブロックの追加ペースを落とすことが可能でした。実際にそうしたのでしょうか。]
- **F20** (critical, segment 245): 「10,000 sats ちょうどの区切り」 does not clearly say that 10,000 sats is the unit of which the coin amount must be an exact multiple, not the required coin amount itself.  
  Proposed fix: 金額が 10,000 sats の整数倍であるコインの割合です。たとえば、ちょうど 50,000 sats や 120,000 sats です。sat は、ビットコインの一億分の一です。
- **F21** (major, segment 259): 「運だけで生じる分」 sounds like an observed portion attributed to luck. The English compares the observed share with the share that chance alone would be expected to produce.  
  Proposed fix: ドル換算の金額が $20 のようなきりのよい数字に近いコインの割合が、偶然だけで見込まれる割合をどれだけ上回るかです。
- **F22** (critical, segment 302): 「この期間」 leaves 2014–25 out of the Japanese title, which also fails to identify the coins as bitcoin. 「大きなコインほど」 implies a size-by-size progression rather than a comparison of larger and smaller coins, and 「近ごろはその差が小さくなっています」 can extend the finding beyond the study period.  
  Proposed fix: [2014–25年、ビットコインでは金額の大きいコインのほうがよく使われましたが、期間の終わりごろにはその差が小さくなりました]
- **F23** (major, segment 314): 「マイナーが共同で速度を落とす」 leaves it unclear what they could slow down. 「実際にそうなった」 asks whether the slowdown occurred, not whether the miners jointly brought it about.  
  Proposed fix: [ビットコインのマイナーは、協力すればブロックの追加ペースを落とすことが可能でした。実際にそうしたのでしょうか。]
- **F24** (major, segment 320): 「すべてのコインを同じ一つとして数えます」 can read as counting all coins together as one. Each individual coin counts as one, regardless of its amount.  
  Proposed fix: 金額にかかわらず、コインは一枚ずつ数えます。
- **F25** (major, segment 328): 「それとも少なくなっている」 can ask whether there is less bitcoin, rather than whether bitcoin is used less. Both alternatives in the English concern use.  
  Proposed fix: [以前に比べて、ビットコインの使用は増えたのでしょうか、それとも減ったのでしょうか。]
- **F26** (major, segment 334): 「大きいコインは小さいコインより重く扱われます」 suggests that larger coins are deliberately given more weight. They count for more because the measure adds up bitcoin amounts, not coins.  
  Proposed fix: コインの枚数ではなくビットコインの量で集計するため、金額の大きいコインは小さいコインよりも合計に占める分が大きくなります。
- **F27** (major, segment 342): 「それとも少なくなっている」 can ask whether there is less bitcoin, rather than whether bitcoin is used less. Both alternatives in the English concern use.  
  Proposed fix: [以前に比べて、ビットコインの使用は増えたのでしょうか、それとも減ったのでしょうか。]
- **F28** (major, segment 348): 「小さすぎて問題にならない」 says that something is too small to cause concern. The result label says it was too small to matter, without implying it would have been a problem if larger.  
  Proposed fix: 検定結果を平易に示すラベルです。「私たちの検定の基準を満たした」「判断できなかった」「意味があるとみなせるほど大きくなかった」のいずれかです。
- **F29** (major, segment 376): 「サイズ帯が一年間に使った」「サイズ帯が保有する」 and 「保有量の十倍を使った」 turn a category into an actor that spends and holds bitcoin. The ratio compares amounts associated with coins in that category.  
  Proposed fix: ある金額帯で一年間に使われたコインに含まれるビットコインの量を、その金額帯のコインに含まれるビットコインの量で割ったものです。10 なら、一年間に使われた量が分母の十倍だったことを意味します。
- **F30** (critical, segment 384): 「この期間」 leaves 2014–25 out of the Japanese title, which also fails to identify the coins as bitcoin. 「大きなコインほど」 implies a size-by-size progression rather than a comparison of larger and smaller coins, and 「近ごろはその差が小さくなっています」 can extend the finding beyond the study period.  
  Proposed fix: [2014–25年、ビットコインでは金額の大きいコインのほうがよく使われましたが、期間の終わりごろにはその差が小さくなりました]

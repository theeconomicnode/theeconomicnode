# Translation review: /zh/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `5310e0f87ac5afc4c10e09bfe816f8472e803bc31f2deadfb2b4f7dd427d9f7a`; 8140 tokens in, 3757 out; about $0.03.

## Verdict

Only after the fixes below. The translation should distinguish the strength of statistical evidence from detection capability and make clear that the coin-size comparisons refer to the BTC amount in each coin.

## Findings

- **F1** (major, segment 13): “无论统计强度如何” can be read as referring to the power of the test. The English refers to the strength of the statistical evidence for the result, regardless of whether the effect is large enough to matter.  
  Proposed fix: Replace “无论统计强度如何” with “无论支持该结果的统计证据有多强”.
- **F2** (major, segment 16): “币的大小” leaves the dimension unclear: the example is about the amount of BTC in a coin, not its physical size or data size.  
  Proposed fix: 一个实例：币的金额与周转
- **F3** (major, segment 17): “存放在不同大小的币中的比特币” makes coins sound like containers of different sizes rather than holdings grouped by BTC amount. “按币大小划分的行为” likewise suggests that the behavior itself is classified, rather than described across coin-amount groups.  
  Proposed fix: Replace “存放在不同大小的币中的比特币被花费得有多快” with “各金额档的币所包含的比特币被花费得有多快”, and “如何描述按币大小划分的行为” with “如何描述各金额档的币的周转表现”.
- **F4** (critical, segment 20): “100+ BTC 币” can be read as a quantity of bitcoins rather than a group defined by a minimum amount per coin. The 100 BTC cutoff applies to each coin in the group whose turnover was tested.  
  Proposed fix: Replace “是否会使 2020–22 年 100+ BTC 币的周转至少减半” with “是否会使 2020–22 年金额至少为 100 BTC 的币的周转至少减半”.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [5, 6, 8, 9, 14, 17, 19, 26, 27, 32, 38, 39] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to distinguish a twofold ratio from an additive change, keep economic importance separate from statistical detectability, and make clear that the coin study measures movement on the blockchain, not necessarily payments.

- **F5** (critical, segment 6): “差距至少要变化两倍” and “变化约为八倍” can be read as additive changes. The threshold and the measured result both compare the larger gap with the smaller gap as a ratio.  
  Proposed fix: <b>例如：</b>一项研究事先规定，不同时期的差距中，较大的差距至少要达到较小差距的两倍才算数。测得的较大差距约为较小差距的八倍，所以算数。
- **F6** (major, segment 9): “有意义的最小效应” is too broad here: readers could take it to mean statistically meaningful, which would blur the distinction between the two numbers. This is the same economic threshold defined as “有经济意义的最小效应” in segment 15.  
  Proposed fix: 有经济意义的最小效应，以及检验能检测到的最小效应。
- **F7** (major, segment 19): “存放在不同大小的币中的比特币被花费得有多快” can read as bitcoin being deposited and then spent on purchases. The study measures how quickly the bitcoin contained in coins of different sizes was moved, not whether it was used for payment.  
  Proposed fix: 考察的是：不同金额档的币所包含的比特币被花费（即在链上转移，不一定是支付）的速度，以及这一速度在三个时期（2014–19、2020–22 和 2023–25 年）之间是否发生了变化。
- **F8** (critical, segment 19): Applying “<b>2 倍</b>” to “这一比值在不同时期之间的变化” leaves it unclear whether the threshold is a twofold ratio between periods or an additive change of two times the starting value.  
  Proposed fix: 在这项分时期检验中，无论比较不同金额档的币的周转速度，还是比较这一周转比值在不同时期的高低，较大值都至少要达到较小值的<b>2 倍</b>，差异才有经济意义。
- **F9** (major, segment 19): “按币大小划分的行为” sounds as though the behavior itself is sorted by coin size. The protocol is explaining why a smaller difference would not change how readers describe turnover across coin sizes.  
  Proposed fix: 方案用一行字说明了理由：如果差异更小，读者也无需改变对不同金额档的币的周转情况的描述。
- **F10** (critical, segment 26): “大小比值约为 8 到 100 以上” can be read as a ratio of coin amounts. The figures refer to turnover ratios between coin-size groups, not the ratio of their amounts.  
  Proposed fix: 在探索阶段观察到的效应（不同金额档的币之间的周转比值，从约 8 倍到超过 100 倍）远远超过 2 倍
- **F11** (major, segment 26): “即使检验失败” can mean that the test procedure failed. The English means that a result falling short of the threshold would itself have been informative.  
  Proposed fix: 因此，如果检验结果未达到门槛，这一点本身就会提供有用的信息。

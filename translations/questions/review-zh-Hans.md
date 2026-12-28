# Translation review: /zh/questions/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d3d45bd9522a08fe9d2bd0eb8a1fc2599c0ce7b3573b6a76746b7cc1a51b91b2`; 14145 tokens in, 7672 out; about $0.05.

## Verdict

Only after the fixes below. The translation changes what several results count or compare, most notably by turning a per-coin amount into a coin count and reversing the direction of fee assignment.

## Findings

- **F1** (critical, segment 9): “100 美元以下” can include exactly $100, which “under $100” excludes.  
  Proposed fix: 低于 100 美元
- **F2** (critical, segment 9): “整数美元” assumes all whole-dollar amounts qualify as round, and “取整” suggests the amounts were rounded rather than observed at exact multiples. “则不然” also leaves the smaller-step comparison unclear.  
  Proposed fix: 美元整额比恰好是较大比特币金额间隔整数倍的金额更常见；但与较小间隔的整数倍相比，美元整额并不更常见。
- **F3** (critical, segment 12): “被花费的次数” narrows the question to a count of spends. The English leaves the measure open, and the answer distinguishes spending frequency from the share of all bitcoin spent. This is also the first use of “花费”, without the required clarification that it means movement, not necessarily payment.  
  Proposed fix: <a href="/questions/bitcoin-spent-less/">与过去相比，比特币的花费（指转移，不一定是支付）是否减少了？</a>
- **F4** (critical, segment 13): “一枚独立的比特币” reads as one whole bitcoin. A coin here is a separate piece that can contain any amount.  
  Proposed fix: 小额币（这里的「币」指单独记录的一份比特币，金额可大可小）
- **F5** (critical, segment 13): “全部现有比特币” can be read as today's supply. The comparison uses the share of all bitcoin in existence in each respective year.  
  Proposed fix: 但近来每年被花费的比特币占当年已存在的全部比特币的比例，比 2016 年至 2017 年低。
- **F6** (major, segment 16): “动得更快” reads as movement or transfer speed. The answer measures how often the bitcoin in the coins was moved, not how long a transfer took.  
  Proposed fix: <a href="/questions/big-coins-move-faster/">在比特币中，大额币比小额币更常被转移吗？</a>
- **F7** (critical, segment 17): “100 枚及以上” makes 100 a count of coins. It is the amount of bitcoin in each qualifying coin.  
  Proposed fix: 十二年间，单枚金额达到或超过 100 BTC 的币所含的比特币，被花费的频率约为最小额币所含比特币的 39 倍。
- **F8** (major, segment 17): “大额币仍然动得更快” can be read as a claim about transfer speed. The preceding comparison is about frequency.  
  Proposed fix: 大额币仍然更常被转移。
- **F9** (major, segment 20): “区块变慢” can suggest that individual blocks take longer to process. The question is about blocks being produced less frequently.  
  Proposed fix: <a href="/questions/slow-blocks-fees/">比特币生成区块的频率降低时，手续费会上升吗？</a>
- **F10** (critical, segment 29): “币到账” implies receipt into someone's account, which the study does not observe. “刚好之前或之后” also leaves it unclear whether the comparison is around arrival or around the one-hour mark.  
  Proposed fix: 2015 年至 2018 年，在区块链上出现约一小时后（经过六至七个区块）被花费的币，比在这一时点稍早或稍晚被花费的币更多；这一现象后来大体消退了。
- **F11** (critical, segment 33): “10,000 美元以下” can include exactly $10,000, which “under $10,000” excludes.  
  Proposed fix: 低于 10,000 美元
- **F12** (critical, segment 33): “每 100 笔” suggests a count of transactions or payments rather than amount observations. “整数美元” assumes a whole-dollar definition, and “附近金额所能给出的” does not make clear that nearby amounts are used to estimate an expected count.  
  Proposed fix: 每 100 个金额中，美元整额的个数比根据相近金额推算的预期多约 2.7 个。
- **F13** (critical, segment 33): “欧元、日元、英镑或人民币则少得多” can mean there were fewer observations in those currencies. The English says the excess over the expected count was much smaller.  
  Proposed fix: 以欧元、日元、英镑或人民币计时，超出预期的幅度要小得多。
- **F14** (major, segment 36): “较大的比特币币更常使用多重签名” makes size sound physical and makes the coins sound like users of multisig. The question concerns how coins of different amounts are locked.  
  Proposed fix: <a href="/questions/multisig-by-coin-size/">在比特币中，金额较大的币更常以多重签名方式锁定吗？</a>
- **F15** (major, segment 37): “中等大小” does not name the size measure, and “锁定给多个密钥” makes the keys sound like recipients rather than part of the locking conditions.  
  Proposed fix: 2017 年至 2025 年，中等金额的币采用多密钥锁定的频率，是极小额币的四倍多。
- **F16** (major, segment 37): “一种较新的币” can be read as a newer cryptocurrency, and “这一点” does not make clear what may be hidden. The limitation concerns whether multi-key locking is visible for a newer type of Bitcoin coin.  
  Proposed fix: 对于比特币中一种较新类型的币，从区块链上可能看不出是否采用了多密钥锁定。
- **F17** (critical, segment 41): “币被归入了……手续费” reverses the allocation. About 57% of Bitcoin's fees were assigned to the coins in the under-0.01-bitcoin group, not the other way around.  
  Proposed fix: 2025 年，比特币约 57% 的手续费被分配给金额不足 0.01 比特币的币，而这些币所含的比特币不到当年全部比特币的百分之零点五。
- **F18** (major, segment 47): “钱包有动静” can cover any wallet activity, including receiving funds. The question refers to funds moving out of an old wallet.  
  Proposed fix: <span>一个存在已久的比特币钱包里的资金被转出时，是否意味着有人在卖出比特币？</span><span class="qst qst-in-progress">检验进行中</span>
- **F19** (major, segment 48): In the standalone question, “减半之后” leaves the reader to guess what is halved, and “支撑比特币的安全” makes the funding question less explicit than “pay for Bitcoin's security”.  
  Proposed fix: <span>每挖出一个区块可获得的新发行比特币减半后，手续费能否支付维持比特币网络安全的成本？</span><span class="qst qst-planned">计划中</span>

## Could not verify

- The supplied segments do not define exactly which values qualify as “round dollar figures” in segments 9 and 33.

## Minimal-diff review, 2026-12-28

Segments [17, 37, 44, 45, 55, 56] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to distinguish how often coins moved from how quickly transfers completed, make the signature and fee assumptions clear, and avoid adding a direction to the price-target question.

- **F20** (major, segment 17): “这些较大的币仍然动得更快” can suggest that transfers took less time. The comparison is about how often the larger-denomination coins moved.  
  Proposed fix: 这些较大额的币仍然更常被转移。
- **F21** (major, segment 37): “中等大小的币” suggests physical size rather than amount, and “写明多个密钥的锁” can be read as a literal lock rather than a condition for spending the coin.  
  Proposed fix: 2017 年至 2025 年，锁定条件列明多个密钥的币，在中等金额的币中所占的比例，是在极小额币中的四倍多。
- **F22** (critical, segment 37): “可能会掩盖这一点” makes concealment sound like a possible occurrence. The English describes a capability: the newer kind can leave it unobservable that the lock involves several keys.  
  Proposed fix: 在一种较新的币上，可以不显示锁定条件涉及多个密钥这一点。
- **F23** (major, segment 37): “它不能说明安全性” can make the safety limitation sound as though it applies to the newer kind of coin rather than to what the count shows.  
  Proposed fix: 这项统计不能说明安全性。
- **F24** (critical, segment 44): “量子升级” does not tell a standalone reader that the upgrade is meant to protect Bitcoin against quantum computing attacks. “贵到无法花费” can imply that spending becomes impossible, whereas the question is whether the fees make it uneconomical.  
  Proposed fix: <a href="/questions/new-signatures-small-coins/">如果比特币升级签名以抵御量子计算攻击，小额币会不会因为手续费太高而不值得花费？</a>
- **F25** (major, segment 45): “签名证明你可以花费” can be read as proving that spending is feasible. The signature proves authorization to spend, not whether spending is practical.  
  Proposed fix: 签名证明你有权花费一枚币。
- **F26** (major, segment 45): “更大的签名正在起草中” sounds as though individual signatures are being drafted. What is being drafted is signature designs that require more data.  
  Proposed fix: 数据量更大的签名方案正在拟订中。
- **F27** (critical, segment 45): “固定手续费价格” can be understood as a fixed total fee rather than a fixed fee rate. “最轻的那一种” does not specify data size, and “全都极小” does not clearly say that all the affected coins are tiny in denomination.  
  Proposed fix: 在手续费费率固定的模型中，若采用数据量最小的签名方案，比特币中会有近一半的币，其花费时所需的手续费会超过各自所含的金额；这些币全是极小额币。
- **F28** (major, segment 56): “涨到某个目标价” assumes the price must rise. The English asks whether bitcoin will reach a set target without specifying the direction.  
  Proposed fix: <span>比特币价格今年会达到设定的目标价吗？</span><span class="qst qst-out-of-scope">我们不研究这个</span>

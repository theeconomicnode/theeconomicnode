# Translation review: /zh/research/explore/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-31; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f9e0d1781bea630fe6e7e424fba7668ea17bfe07872ea383db750e1ae37f125d`; 15671 tokens in, 9379 out; about $0.06.

## Verdict

Only after the fixes below. Several passages change what was measured or what the evidence supports, and some reader-facing questions introduce jargon or imply payments where the English does not.

## Findings

- **F1** (major, segment 37): “步长” and “更细的步长” leave a general reader without a clear way to understand how the study decides which amounts count as round.  
  Proposed fix: 2025 年，按一种金额间隔划定整额时，按美元计恰好落在整额上的情况比按比特币计的更常见；换用更小的金额间隔后，情况则相反。
- **F2** (major, segment 39): “被花费” appears here without the required first-use gloss. A reader can take the question to be about purchases rather than movement on the blockchain.  
  Proposed fix: 与过去相比，被花费（即在链上转移，不一定是支付）的比特币是更多了，还是更少了？
- **F3** (major, segment 40): “小额币” is the first use of “币” in the supplied sequence, but it does not explain that each coin is a separate piece of bitcoin, not a whole bitcoin or a type of currency.  
  Proposed fix: 小额币（这里的“币”指一份独立的比特币，金额不限）
- **F4** (critical, segment 40): “被花费的比例下降了” specifies a proportional decline. The English says less of the bitcoin that already existed was spent; it does not explicitly identify the measure as a proportion or describe a decline within the period.  
  Proposed fix: 而在当时已有的比特币中，被花费的部分却更少；原因尚未弄清。
- **F5** (major, segment 53): “到账” introduces an account-credit event. The English describes coins arriving on Bitcoin without identifying a deposit or a payment.  
  Proposed fix: 自 2015 年起的四年间，在比特币链上出现约一小时后被花费的币，枚数超过预期
- **F6** (major, segment 53): “这一隆起” reads like a reference to the shape of a chart. On its own, it does not clearly name the excess over the expected number of coins spent.  
  Proposed fix: 到 2025 年，超出预期的部分只剩下一小部分。
- **F7** (major, segment 55): “锁定脚本” introduces specialist jargon into a reader question where the English uses an ordinary word for the lock. “涉及的密钥” also leaves unclear whether the question is about keys listed in the lock or keys actually needed to unlock it.  
  Proposed fix: 比特币中，金额较大的币，其锁定条件列出的密钥更多吗？
- **F8** (critical, segment 56): “锁定脚本涉及多个密钥” makes the measured feature sound like general involvement of several keys. The reported comparison is specifically about locks that visibly list several keys.  
  Proposed fix: 2017–25 年，在比特币链上单独被花费的币中，锁定条件明确列出多个密钥的比例，在金额中等的币中是金额极小的币中的四倍多；不过，有些多密钥的情况可能看不出来。
- **F9** (major, segment 57): “小额比特币” can mean small amounts in general rather than separate small coins. “承担了超出其比例的手续费” also makes the bitcoin sound like the fee payer and does not name the share being compared.  
  Proposed fix: 归到小额币上的手续费份额，是否高于这些币所占的比特币份额？
- **F10** (major, segment 59): “小额币” broadens “tiny coins” to small coins generally, whereas the question concerns coins with very small amounts.  
  Proposed fix: 新的比特币签名所需的手续费，会超过金额极小的币所含的比特币数额吗？
- **F11** (major, segment 65): “小额付款转移到比特币之外” can read as a switch away from bitcoin as a currency, rather than a shift in where small payments take place. “付款” also departs from the fixed term “支付”.  
  Proposed fix: 这关系到本研究结果的另一个可能解释：随着手续费上涨，小额支付转到比特币网络之外进行。两项研究都没有检验这一解释。
- **F12** (major, segment 68): “难度重设时是否出现放慢” does not say what might slow down and can be read as a slowdown of the reset itself. The check concerns block production at the reset.  
  Proposed fix: 沿用最初为手续费与区块供应研究收集的区块表：使用相同的区块和两周难度周期，检验难度重设时出块是否放慢、时间戳是否偏移。
- **F13** (critical, segment 69): “即六个区块” treats one hour and six blocks as interchangeable. The question depends on those two measures coming apart when blocks take longer.  
  Proposed fix: Replace “约一小时（即六个区块）之后” with “之后约一小时（按通常的出块速度算，约为六个区块）”.
- **F14** (major, segment 69): “币到账” implies an account credit, “额外的花费” can mean additional costs, and “隆起” does not say what exceeded expectations. The question is whether an above-expected count of coins spent still appears.  
  Proposed fix: 比特币链上曾出现过这样的现象：币在链上出现约一小时后被花费的枚数高于预期；按通常的出块速度算，这大约是六个区块。当产生六个区块需要超过一小时时，被花费的币是否仍会多于预期？如果会，是在第六个区块时、满一小时时，还是两个时间点都不是？
- **F15** (major, segment 70): “以美元整额创建” can imply that the coins were denominated in dollars when created. The question instead classifies them by what their bitcoin amounts were worth in dollars at creation.  
  Proposed fix: 创建时折合美元恰好为整额的币，是否比创建时折合美元不为整额的币更早被花费？
- **F16** (critical, segment 71): “区块出现得较少时” can refer to a smaller total number of blocks. The finding concerns how frequently blocks arrived.  
  Proposed fix: 那项研究考察比特币手续费何时较高，发现出块频率较低时，手续费往往较高。
- **F17** (critical, segment 74): “单笔金额” can mean the total amount of a transaction. The English contrasts amounts examined individually with repeated amounts to one address; it does not say the first study measured whole-transaction totals.  
  Proposed fix: 第一项研究逐个考察金额，比较 2025 年按美元计为整额和按比特币计为整额的情况各有多常见。
- **F18** (major, segment 74): “它们保持的是美元价值还是比特币数量” presupposes that one of the two stays fixed. The English asks whether either does. The fixed term here is “比特币数额”.  
  Proposed fix: 本研究提出的是另一个问题：它追踪发往同一地址的重复金额，考察价格波动时，美元价值是否保持不变，或比特币数额是否保持不变。
- **F19** (critical, segment 75): “单笔金额” again suggests whole-transaction totals. That changes what the $10,000 cutoff applies to and obscures the contrast between one amount viewed on its own and repeated amounts.  
  Proposed fix: 那项研究逐个考察低于 10,000 美元的金额，发现落在美元整额上的比落在相邻数值上的更多。本研究检验仅凭一个金额无法判断的问题：发往同一地址的重复金额，在价格波动后是否保持原有的美元价值。
- **F20** (major, segment 75): “两项结果互不印证” can suggest that the results fail to agree or offer no corroboration. The English makes the narrower point that neither result confirms the other.  
  Proposed fix: 这两项结果都不构成对另一项结果的确认。
- **F21** (major, segment 76): “定期付款” adds a regular schedule to “recurring payments,” which need only recur. The fixed term “支付” should also be used consistently in the limitation.  
  Proposed fix: 第一项研究留下了一个未解答的问题：价格变动时，反复发生的支付是按美元固定，还是按比特币固定？本研究通过检验发往同一地址的重复金额，间接探讨这个问题，但并未确定这些金额对应的是支付。

## Could not verify

- The rendered page was not supplied, so the display order and independent reuse of strings labelled only “text” or “attr” could not be verified.
- In segment 56, the English does not specify whether “some may be hidden” refers to keys, locks, or instances of multi-key locking. The proposed wording leaves that referent open.

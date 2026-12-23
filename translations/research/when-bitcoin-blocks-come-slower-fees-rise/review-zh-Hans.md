# Translation review: /zh/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c233e3ba88cf65924d2b2bc3717da0d9213e2ba277511189318d496572381e51`; 16942 tokens in, 7902 out; about $0.11.

Segments reviewed this round: [2, 10, 23, 24, 25, 30, 34, 51, 53, 68, 87, 95, 136, 141, 151, 156, 164, 197, 235, 237, 238, 239, 240, 242, 245, 246, 248, 251, 252, 261, 263, 269, 271, 274] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation changes two observation disclosures, adds an absolute-value claim to a reported slope, and misstates what the lower- and upper-bound chart labels refer to.

## Findings

- **F1** (major, segment 87): “哪些交易被纳入区块” describes the outcome of selection, not selection as a mechanism. “矿工有意少提供一部分区块空间” also specifies an actor where this list leaves the actor unspecified; the next sentence names miners or pools.  
  Proposed fix: 在这里，出价、筛选纳入区块的交易，以及限制区块空间的供给，都是可能的机制
- **F2** (critical, segment 87): “没有直接观测” leaves open whether any of the mechanisms was observed indirectly. The English says none was observed, without that qualification.  
  Proposed fix: 本研究没有观测到其中任何一种机制。
- **F3** (major, segment 95): “是手续费费率，不是人” reads as a contrast between what something is and is not, rather than between what was measured and what was not.  
  Proposed fix: <b>衡量的是手续费费率，不是个人的支付情况。</b>
- **F4** (major, segment 136): “低费率端与高费率端斜率之差” does not make the subtraction order explicit. “Cheap-minus-dear” specifies low minus high, not an unsigned gap or a difference in either direction.  
  Proposed fix: 低费率端减去高费率端所得差值的区间
- **F5** (major, segment 141): “交易所的批量支付” narrows “exchange batching” to payments. The English does not say that what the exchanges batch is necessarily payments.  
  Proposed fix: 交易所的批量处理与服务需求
- **F6** (major, segment 151): “是手续费费率，不是人” reads as a contrast between what something is and is not, rather than between what was measured and what was not.  
  Proposed fix: <b>衡量的是手续费费率，不是个人的支付情况。</b>
- **F7** (major, segment 164): “不含 coinbase” leaves the excluded item implicit when it first appears. The calculation excludes the block’s entire first transaction, not just the subsidy or a field in that transaction.  
  Proposed fix: 按区块权重计算，不计区块的第一笔交易（coinbase 交易）
- **F8** (critical, segment 197): “斜率的绝对值为 2.9” makes 2.9 the slope’s magnitude. The English gives 2.9 as the slope itself, which is also the quantity whose reciprocal is about 0.35.  
  Proposed fix: 我们对手续费费率中位数得出的斜率为 2.9，高于这一范围（其倒数约为 0.35，这只是算术结果，并不是识别出的需求弹性）
- **F9** (critical, segment 235): “没有采集……的数据” claims that the study did not collect those data. The English states an observation limit, not a claim about what data were collected.  
  Proposed fix: 本研究没有观测到出价、等待中的交易或延迟
- **F10** (major, segment 235): “服务商的批量支付” narrows “service batching” to payments, a distinction the English does not make.  
  Proposed fix: 服务商的批量处理
- **F11** (major, segment 239): “与限制预测的方向相反” can read as the reverse of a prediction being restricted. The finding is that the estimates ran opposite to what the hypothesis of miners restricting space predicted.  
  Proposed fix: 两种衡量方式得到的估计方向，都与矿工限制区块空间这一假设所预测的方向相反
- **F12** (major, segment 242): “区块（成批处理的交易）” describes transactions that undergo batch processing, rather than explaining that a block is a batch of transactions. That distinction matters when the alt text is read on its own.  
  Proposed fix: 比特币区块（每个区块是一批交易）
- **F13** (major, segment 245): “出块集中在少数大型矿池的程度” makes the label a measure of how much block production is concentrated in a few large pools. The source labels the miner grouping under the lower bound; it does not restrict the measure to a few identified pools.  
  Proposed fix: 大型矿工群体（下界）
- **F14** (major, segment 246): “出块集中在少数大型矿池的程度” makes the label a measure of how much block production is concentrated in a few large pools. The source labels the miner grouping under the upper bound; it does not restrict the measure to a few identified pools.  
  Proposed fix: 大型矿工群体（上界）
- **F15** (major, segment 248): “区块（成批处理的交易）” describes transactions that undergo batch processing, rather than explaining that a block is a batch of transactions. That distinction matters when the alt text is read on its own.  
  Proposed fix: 比特币区块（每个区块是一批交易）
- **F16** (major, segment 251): “出块集中在少数大型矿池的程度” changes the lower-bound miner-group label into a measure restricted to a few large pools.  
  Proposed fix: 大型矿工群体（下界）
- **F17** (major, segment 252): “出块集中在少数大型矿池的程度” changes the upper-bound miner-group label into a measure restricted to a few large pools.  
  Proposed fix: 大型矿工群体（上界）
- **F18** (major, segment 261): “出块集中在少数大型矿池的程度” changes the lower-bound miner-group label into a measure restricted to a few large pools.  
  Proposed fix: 大型矿工群体（下界）
- **F19** (major, segment 263): “出块集中在少数大型矿池的程度” changes the upper-bound miner-group label into a measure restricted to a few large pools.  
  Proposed fix: 大型矿工群体（上界）
- **F20** (major, segment 271): “区块更慢” can be read as individual blocks taking longer to process. The chart compares how frequently blocks arrived.  
  Proposed fix: In the heading, use “<b>区块生成较慢时，手续费较高。</b>”. In the later summary, use “区块生成较慢时，手续费也较高。”
- **F21** (major, segment 274): “哪些交易被纳入区块” describes the outcome rather than the selection mechanism. “矿工有意少提供一部分区块空间” adds a specific actor to a list that does not name one.  
  Proposed fix: 在这里，出价、筛选纳入区块的交易，以及限制区块空间的供给，都是可能的机制
- **F22** (critical, segment 274): “没有直接观测” leaves open whether any mechanism was observed indirectly. The English says none was observed.  
  Proposed fix: 本研究没有观测到其中任何一种机制。

## Could not verify

- The exact statistic abbreviated as “relative-fullness” in segment 136 is not defined in the supplied excerpts, so I could not verify whether “满载分组斜率相对差异” is the correct expansion.
- Whether glossary terms were explained at their first use on the full page cannot be verified from the follow-up excerpts.

# Translation review: /zh/questions/slow-blocks-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `1f2b4ecb4fed182f55dd3e40050e92d0d7921862f075cbe05637059e3cdab9b7`; 11870 tokens in, 4982 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve what was counted, describe the fee result as an observed association, and make clear that a bitcoin coin need not be one whole bitcoin.

## Findings

- **F1** (major, segment 1): “区块变慢时” makes the blocks themselves sound slow and suggests a change in speed. The question is about periods when Bitcoin produced blocks less frequently.  
  Proposed fix: 比特币生成区块的频率较低时，手续费会上升吗？
- **F2** (major, segment 2): In this standalone description, “每单位空间” leaves the fee denominator unclear. It is space in a block, not space in general.  
  Proposed fix: 每单位区块空间的典型手续费更高
- **F3** (major, segment 4): “部分回答” can label an excerpt or a portion of an answer rather than report that the question has been only partly answered.  
  Proposed fix: <span class="qst qst-partly">已部分解答</span>
- **F4** (major, segment 5): “区块变慢时” does not say what is slower: the rate at which Bitcoin produces blocks.  
  Proposed fix: 比特币生成区块的频率较低时，手续费会上升吗？
- **F5** (critical, segment 6): “一枚独立的比特币” can mean one whole bitcoin, but a coin here is a separate piece of bitcoin of any size. “花费” also lacks the first-use gloss and can be read as making a payment.  
  Proposed fix: 币是指一份独立的、尚未花费的比特币，金额可大可小。这里的“花费”指转移，不一定是支付。
- **F6** (critical, segment 8): “每天的区块少 10%” can mean that the count was 10% lower on each individual day. The comparison is between daily block rates over two-week periods. “每单位空间” also leaves the fee denominator unclear.  
  Proposed fix: 以两周为一个周期，日均区块数少 10% 时，对应的每单位区块空间的典型手续费约高出三分之一。
- **F7** (major, segment 9): “它没有确立什么” can be read as saying that the study established little or nothing. The heading introduces specific conclusions the study does not establish.  
  Proposed fix: 这项研究没有确定什么？
- **F8** (major, segment 10): “扣留了区块中的部分空间” suggests seizing or retaining space. The possibility the study cannot rule out is that some miners left some block space unused.  
  Proposed fix: 这项研究不能排除有些矿工让区块中的一部分空间空着的可能性。
- **F9** (critical, segment 10): “可能解释了这一规律的一部分” calls the observed pattern a regular rule and makes the possible explanation sound like something that may already have been established. The English leaves demand changes as a possible partial explanation.  
  Proposed fix: 这项研究只对比特币价格的变化做了调整，因此需求变化可能解释观察到的部分关联。
- **F10** (critical, segment 12): “一种规律” and “较早的规律” make the earlier association sound like an established rule. The English describes a pattern observed in 2016–2024 and does not establish that it later disappeared.  
  Proposed fix: 这是 2016 年至 2024 年观察到的关联，不是对你下一笔交易手续费的预测。在对 2025 年和 2026 年的另一项检验中，手续费很低，变化接近零且不确定。这并不表明此前观察到的关联已经消失。
- **F11** (critical, segment 13): “比特币有时会变慢” turns the cited title’s past observation into a general tendency. The English title asks what happened on past occasions.  
  Proposed fix: 根据研究 <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did?</a> [比特币过去有时运行较慢。运行较慢时，手续费上涨了吗？] 写成，2026 年 12 月 15 日。

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [6, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 13 should make clear that the alternative period applies to the data, and segment 14 should distinguish the data source from the scope of the analysis.

- **F12** (major, segment 13): “在另一个时期……来检验” can mean doing the test at a different time, rather than testing data from a different period. “用数据的另一种切分” also leaves it unclear that the reader can request a different selection or grouping of the data.  
  Proposed fix: 想换用另一时段的数据，或用不同的方式选取或分组数据，再做一次检验吗？
- **F13** (major, segment 14): “针对比特币公开区块链” makes the blockchain sound like the subject of the analysis rather than its data source. “只回答一个问题” describes what the analysis answers, while “one-question” defines what it investigates.  
  Proposed fix: 我们使用比特币公开区块链上的数据开展分析，每项分析只针对一个问题。

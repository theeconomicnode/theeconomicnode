# Translation review: /zh/questions/small-coins-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4ccc4deea7b7f684449bdd63057128e14f981198a1a020aa773376a65e78435a`; 11928 tokens in, 5237 out; about $0.04.

## Verdict

Only after the fixes below. The description and results reverse which way fees were assigned, the coin definition can be read as one whole bitcoin, and the cited study title changes a comparison of shares into a comparison of fees with coin value. The English description is also cut off, so its final sentence needs to be checked against the complete source before publication.

## Findings

- **F1** (major, segment 1): In the standalone title, “最小额的币” can be read as referring to currencies or tokens rather than separate pieces of bitcoin. “比特币的” modifies the fees, not the coins.  
  Proposed fix: 比特币的手续费有多少来自金额最小的币（每枚币是单独的一份比特币）？
- **F2** (critical, segment 2): “币被归入了比特币约 57% 的手续费” reverses the allocation: fees were assigned to coins, not coins to fees. The standalone description also leaves “币” undefined.  
  Proposed fix: 2025 年，比特币手续费总额的约 57% 被分摊给了金额不足 0.01 比特币的币（每枚币是单独的一份比特币），但这些币所含的比特币占当年比特币总量的比例不到百分之零点五。
- **F3** (major, segment 5): The repeated question leaves “最小额的币” open to being read as currencies or tokens rather than separate pieces of bitcoin.  
  Proposed fix: 比特币的手续费有多少来自金额最小的币（每枚币是单独的一份比特币）？
- **F4** (critical, segment 6): “一枚独立的比特币” reads as one whole bitcoin, whereas a coin is a separate piece of any size. “被花费” is also left unexplained and can be read as payment rather than movement.  
  Proposed fix: 一枚币是单独的一份比特币，尚待花费（这里的“花费”指通过比特币交易转移，不一定涉及支付）。
- **F5** (major, segment 8): “其交易所花费” can be read as “spent by its exchange.” The English refers to the coins spent by the transaction to which the fee belongs.  
  Proposed fix: 每笔交易的手续费都按该交易中各枚被花费的币的价值比例，分摊给这些币。
- **F6** (critical, segment 8): “不足 0.01 比特币的币，2018 年被归入约 16% 的手续费，2025 年约 57%” reverses the allocation in both years. The percentages are shares of fees assigned to these coins.  
  Proposed fix: 2018 年，约 16% 的手续费被分摊给了金额不足 0.01 比特币的币；2025 年，这一比例约为 57%。
- **F7** (major, segment 9): “它没有确立什么” can read as a statement that the study established little or nothing, rather than a heading identifying which conclusions the study does not establish.  
  Proposed fix: 哪些结论不能从这项研究中得出
- **F8** (major, segment 10): “大额持有者” can be read as holders of high-value coins rather than holders of large amounts of bitcoin. “是谁的钱支付的” also obscures the limitation: the study cannot identify whose funds were used for any given fee.  
  Proposed fix: 交易所、支付服务机构和比特币持有量较大的持有者也会花费金额不足 0.01 比特币的币，因此这项研究无法确定支付任何一笔手续费所用的资金属于谁。
- **F9** (major, segment 12): “按币的大小落在哪里” does not clearly describe fee allocation by coin value, and “小额持有者” can mean holders of small coins rather than holders of small amounts of bitcoin. “币闲置时” also suggests economic inactivity rather than simply that the coins had not been spent.  
  Proposed fix: 这里说的是不同金额的币各被分摊了多少手续费，而不是说比特币持有量较少的持有者支付了更多手续费。差异的一部分可能来自统计方式：手续费在币被花费时计入，比特币的量则按尚未花费的币所含的比特币计算。
- **F10** (critical, segment 13): “小额币承担的手续费远多于其价值” says that the fees exceed the coins’ value and that the coins bear those fees. The title compares the share of fees assigned to small coins with their share of all bitcoin.  
  Proposed fix: [在比特币网络中，分摊给小额币的手续费占比远高于小额币所含比特币占总量的比例]

## Could not verify

- Segment 2: The English ends at “That shows where”. The remainder of the translated final sentence cannot be verified from the supplied text.
- Segment 8: “Five years tested in advance” does not make clear whether the years were selected in advance or the tests were performed in advance. The translation assumes advance specification.

## Minimal-diff review, 2026-12-28

Segments [2, 6, 8, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description and results paragraph both reverse the direction of fee allocation, and two later segments misstate the proposed analysis period or the role of the blockchain.

- **F11** (critical, segment 2): “币被归入了比特币约 57% 的手续费” reverses the assignment: about 57% of the fees were allocated to the coins, not the other way around.  
  Proposed fix: 2025 年，比特币手续费中约有 57% 被分摊给了单枚金额不足 0.01 比特币的币，而这些币当年所含的比特币不到比特币总量的百分之零点五。
- **F12** (major, segment 2): In the standalone description, “不足 0.01 比特币的币” can be read as referring to another currency worth less than 0.01 bitcoin, rather than to separate pieces of bitcoin below that size.  
  Proposed fix: In the corrected sentence, use “单枚金额不足 0.01 比特币的币（这里每枚币指一份独立的比特币）”.
- **F13** (critical, segment 8): “2018 年被归入约 16% 的手续费，2025 年约 57%” again makes the coins the things assigned to the fees. The percentages are shares of fees allocated to those coins.  
  Proposed fix: 2018 年，约 16% 的手续费被分摊给了单枚金额不足 0.01 比特币的币；2025 年，这一比例约为 57%。
- **F14** (major, segment 13): “在另一个时期……检验” can mean carrying out the test at a different time. The English asks about testing with data from a different period.  
  Proposed fix: 想用其他时期的数据，或用按另一种方式划分的数据，来检验这个问题吗？
- **F15** (major, segment 14): “针对比特币公开区块链” makes the blockchain itself the subject of the analyses, rather than the source of the data used to investigate each question.  
  Proposed fix: 我们使用比特币公开区块链上的数据，每次分析只研究一个问题。

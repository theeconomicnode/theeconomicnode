# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `fda4cc7a888d86b0503553488277e36d599fe3ff66293282ada866885befac94`; 13546 tokens in, 6877 out; about $0.10.

Segments reviewed this round: [101, 105, 192, 201, 239, 240, 270, 278, 300] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation omits the period from two citations, blurs the distinction between the amount moved and the frequency of movement, and leaves several standalone chart texts open to being read as measures of payments.

## Findings

- **F1** (critical, segment 101): The Chinese title in brackets omits “In 2014–25,” the period for the cited finding. The date remains in the English link text but is missing from the Chinese rendering.  
  Proposed fix: [2014–25 年，所含比特币数额较大的币被花费得更多，但近来差距缩小]
- **F2** (major, segment 105): “在链上转移得更多” can mean the coins moved more often. The question contrasts a rise in the share of bitcoin moved in the smallest size groups with how often individual small coins moved relative to what their ages predicted.  
  Proposed fix: 2022 年之后，在所含比特币数额最小的几组币中，被转移的比特币所占比例上升。这和小额币被花费（即被转移，不一定用于支付）的频率高于按这些币此前未被转移的时长推算的频率，是同一种变化吗？
- **F3** (critical, segment 105): The Chinese title in brackets omits “In 2014–25,” the period for the cited finding.  
  Proposed fix: [2014–25 年，所含比特币数额较大的币被花费得更多，但近来差距缩小]
- **F4** (major, segment 192): “比特币输出的队列表” can be read as a queue or list of outputs. “Cohort tables” are tables that group the outputs by cohort.  
  Proposed fix: 按同期群编制了比特币输出表，并给出了一种流通速度定义
- **F5** (major, segment 192): “单独的计数结果” can sound like a standalone tally. The English refers to a separate result obtained by counting coins one by one rather than by weighting them by the amount of bitcoin they contain.  
  Proposed fix: 以及另行按币的枚数计算得出的结果。
- **F6** (critical, segment 201): “另外两组中较大的一组” points readers to the group with larger coins, or possibly to the group with more observations. The comparison is with whichever of the two other groups had the higher estimate.  
  Proposed fix: （按年计，小额币相对于另外两组中估计值较高的那组，差值为 +0.22，区间为 +0.14 至 +0.33）
- **F7** (major, segment 201): “不是在未看过数据的情况下作出的预测” says the researchers had seen the data. The disclosure is more specific: they had seen rough estimates before choosing the threshold, so the prediction was not blind.  
  Proposed fix: 我们是在看过粗略估计之后才选定这个门槛的，因此这不是盲预测。
- **F8** (critical, segment 201): “结果也就仍未确定” adds “still,” implying that the result was already unresolved under the original calculation. The English says the result would have been unresolved under the alternative calculation, whereas it narrowly passed under the original one.  
  Proposed fix: 如果当时计算区间时以连续四个季度而不是连续两个季度为一组，下限就会是 0.042，结果也就不会明确。
- **F9** (major, segment 270): In standalone alt text, “每年被花费的比例” can be read as the share used for purchases. The chart measures the share moved, whether or not a payment took place.  
  Proposed fix: 显示各组所含比特币每年被花费（即被转移，不一定用于支付）的比例
- **F10** (major, segment 278): In standalone alt text, “每年被花费的比例” can be read as the share used for purchases. The chart measures the share moved, whether or not a payment took place.  
  Proposed fix: 显示各组所含比特币每年被花费（即被转移，不一定用于支付）的比例
- **F11** (major, segment 300): The standalone caption opens with “每年被花费的比例” without saying that this measures bitcoin moved, not necessarily bitcoin used for purchases. That reading would also carry over to the comparisons in the caption.  
  Proposed fix: <b>在较早年份产生的比特币，近来每年被花费（即被转移，不一定用于支付）的比例低于 2016–17 年。</b>

## Could not verify

- In segments 270 and 278, “jumps by ten” could mean an increase of ten units or a tenfold increase. The Chinese chooses a tenfold increase, but no chart or axis tick labels were supplied to verify that reading.
- The excerpts do not establish where the glossary terms first appear on the full page, so page-level first-use glosses could not be verified.

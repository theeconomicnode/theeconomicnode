# Translation review: /zh/questions/amounts-round-currency/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `02185bbe39c60703cdbd65663ea198ae315a70bf8208c27a6b8c271518b9d404`; 11831 tokens in, 5510 out; about $0.04.

## Verdict

Only after the fixes below. The translation changes what was counted, what qualifies as a round amount, and how strongly the result supports the interpretation. The description also needs to be checked against the complete English before publication.

## Findings

- **F1** (critical, segment 2): 「10,000 美元以下」 can include exactly $10,000, which “under” excludes. 「整数美元」 includes any whole-dollar figure, not just round figures. 「每 100 笔约多 2.7 笔」 reads as a count of transactions rather than amounts, and 「附近金额所能给出的」 does not clearly identify the comparison as an estimate based on nearby amounts.  
  Proposed fix: 2020 年至 2026 年 11 月，每 100 个低于 10,000 美元的金额中，整十、整百之类的圆整美元金额，比根据相近金额的出现次数估算的数量约多 2.7 个。
- **F2** (critical, segment 2): The English ends at “Far less for eu”. Segment 8 supports reading “eu” as “euro”, but the supplied description does not support adding 「日元、英镑或人民币」 or the disclosure 「这不是使用情况的排名」. Also, 「则少得多」 does not say that it is the excess that was smaller.  
  Proposed fix: For the comparison supported by the visible text, use 「按欧元计算时，这一差值小得多。」 Remove the rest of the added text unless the complete English description supports it.
- **F3** (critical, segment 6): 「一枚独立的比特币」 suggests one whole bitcoin, not a separate piece of any size. The first use of 「花费」 also lacks the required gloss, so readers may take it to mean a purchase or payment.  
  Proposed fix: 币是尚未被花费的一份独立的比特币，数额可大可小。这里的「花费」指在区块链上转移，不一定是支付。
- **F4** (critical, segment 8): 「10,000 美元以下」 can include the excluded endpoint. 「整数美元金额」 broadens round figures to all whole-dollar amounts, and 「每 100 笔约多 2.7 笔」 makes the observation sound like a transaction count. 「上下相邻金额所能给出的」 obscures that the comparison is with an estimate based on amounts just above and below.  
  Proposed fix: 2020 年至 2026 年 11 月，每 100 个低于 10,000 美元的比特币金额中，像 50 美元这样的圆整美元金额，比根据略高和略低的金额出现次数估算的数量约多 2.7 个。
- **F5** (critical, segment 8): 「欧元、日元、英镑和人民币则少得多」 can be read as saying that there were fewer amounts in those currencies. The English says the excess over the comparison was much smaller.  
  Proposed fix: 按欧元、日元、英镑和人民币分别计算时，这一差值要小得多。
- **F6** (major, segment 9): 「它没有确立什么」 can read as a statement that the study established nothing, rather than a heading introducing specific limits on what can be inferred.  
  Proposed fix: 哪些结论不能从这项研究中得出？
- **F7** (critical, segment 12): 「整数美元金额」 changes the observed pattern from round figures to all whole-dollar figures. 「说明」 is more definitive than “suggests,” and the separate phrase 「由某个人或某个软件设定」 leaves it unclear whether that attribution is also tentative.  
  Proposed fix: 圆整美元金额比预期多，这提示其中有些金额可能是由人或软件以美元为单位设定的。
- **F8** (critical, segment 12): 「所以不能说大多数人使用美元」 turns “the study does not say” into a broader statement about what cannot be said. The English limits the claim to what this study concludes.  
  Proposed fix: 研究无法确定具体是哪些金额，因此并未得出大多数人使用美元的结论。
- **F9** (major, segment 13): The bracketed study title uses 「整数美元金额」, which asks about any whole-dollar amount rather than a round dollar figure.  
  Proposed fix: [比特币金额与 50 美元这样的圆整美元金额相符吗？]

## Could not verify

- Segment 2: The English description is truncated after “Far less for eu”; the complete comparison and any subsequent disclosure could not be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 6, 8, 12, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to make clear that the study counts amounts, not transactions or payments, explain what the observed counts are compared with, and preserve the distinction between what the study suggests and what it does not claim.

- **F10** (critical, segment 2): “每 100 笔约多 2.7 笔” reads as a count of transactions or payments, but the English counts amounts. In this standalone description, “比附近金额所能给出的” also fails to say clearly that nearby amounts are used to estimate the expected count.  
  Proposed fix: 2020 年至 2026 年 11 月，在低于 10,000 美元的金额中，每 100 个金额里，按美元计为整额的比根据相近金额的出现次数估算的多约 2.7 个。
- **F11** (critical, segment 8): “每 100 笔约多 2.7 笔” makes the unit sound like transactions or payments rather than amounts, and “比上下相邻金额所能给出的” obscures that the comparison is with a count estimated from amounts just above and below.  
  Proposed fix: 2020 年至 2026 年 11 月，在低于 10,000 美元的比特币金额中，每 100 个金额里，按美元计为整额的（例如 50 美元）比根据略高和略低的金额的出现次数估算的多约 2.7 个。
- **F12** (critical, segment 8): “欧元、日元、英镑和人民币则少得多” can mean that there were far fewer amounts in those currencies. The English says the excess over the expected count was far smaller, not that the total count was smaller.  
  Proposed fix: 按欧元、日元、英镑或人民币计，整额金额多出的幅度都小得多。
- **F13** (critical, segment 12): “提示其中一些可能是以美元定的” adds a second hedge inside the inference. The English says the excess suggests that some amounts were set in dollars, not that it suggests they may have been.  
  Proposed fix: 按美元计为整额的金额偏多，这提示有些金额是由人或软件以美元设定的。
- **F14** (critical, segment 12): “所以不能说大多数人使用美元” shifts from what this study does not claim to a broader statement about what can be said. The English limits the statement to the study.  
  Proposed fix: 研究无法确定具体是哪些金额，因此并没有说大多数人使用美元。
- **F15** (major, segment 13): “在另一个时期” can mean carrying out the test at another time. The English asks about testing the same question using data from another period.  
  Proposed fix: 想用另一个时段的数据，或换一种划分数据的方式来检验这个问题吗？

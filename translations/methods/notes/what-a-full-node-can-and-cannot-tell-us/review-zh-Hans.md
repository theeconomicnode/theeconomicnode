# Translation review: /zh/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `734eaa0a178dbbb5ab7be5167195510086431c312bf790a886a032cc2d31a0ee`; 6537 tokens in, 3435 out; about $0.02.

## Verdict

仅在完成以下修正后，才适合标明为译文发布。第 16 段把区块时间戳上限的方向译反了；另外几处措辞容易让读者误解存量的统计范围、美元整档金额的判定标准，以及研究局限一节的标题。

## Findings

- **F1** (major, segment 14): “任一区块上全部未花费的币”容易被理解为某个区块内的未花费币，而原文指截至该区块的全部未花费币，即当时的存量。  
  Proposed fix: 就得到截至任一区块的全部未花费币，以及每枚币的币龄和金额。
- **F2** (critical, segment 16): “最多比网络时间早两个小时”把时间方向译反了。原文限制的是区块时间戳可以比网络时间晚多久，而不是早多久。  
  Proposed fix: 且最多比网络时间晚两个小时
- **F3** (major, segment 25): “按美元计是否为整额”和“以美元计的整额”容易被理解为只要金额没有美分就符合条件。原文说的是折合美元后是否为整档金额；后文所述的漏判也针对这一类金额。  
  Proposed fix: 将“为了判断一个金额按美元计是否为整额”改为“为了判断某个金额按美元计是否为整档金额”；将“每日收盘价会漏掉一些以美元计的整额”改为“用每日收盘价折算会漏判一些按美元计的整档金额”。
- **F4** (major, segment 31): “它没有表明什么”可以读成“这项研究没说明任何事”。原文引用的是列明研究未能说明哪些事项的章节标题，并非否定研究结果。  
  Proposed fix: 每项研究的“本研究未能说明的事项”一节都会列出与其结果相关的局限。

## Could not verify

- 未提供所引用研究的中文正文，无法核对第 31 段引用的章节标题与各研究页面上的实际标题是否一致。

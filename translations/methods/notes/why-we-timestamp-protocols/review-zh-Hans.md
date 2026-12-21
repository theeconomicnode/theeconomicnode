# Translation review: /zh/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `90500b0fcd883d6bb29cbda4fb31705014a85887ca08bf867d00652e3838e471`; 15258 tokens in, 4244 out; about $0.04.

## Verdict

Only after the fixes below. The description needs to distinguish the tests written down in advance from the later run that checks the results. The note also needs to name the Bitcoin record readers can check and explain what “coin” and “spent” mean in the cited study title.

## Findings

- **F1** (major, segment 2): In the standalone description, “执行确认检验之前写下每项研究的检验” blurs the distinction between the tests being documented and the later run that checks the results. “在比特币上” also leaves a reader unfamiliar with Bitcoin to guess where the timestamp is recorded.  
  Proposed fix: 为什么我们在运行检验以核查结果之前，先写下每项研究要做的检验，并利用比特币区块链为这份记录加盖时间戳；这种做法能证明什么；以及我们在哪些地方做得不够。
- **F2** (major, segment 36): “对照比特币进行核查” does not identify what readers can consult to check the timestamp evidence. In Chinese, it can read as a comparison with bitcoin the currency rather than a check against the blockchain.  
  Proposed fix: 任何人都可以对照比特币区块链进行核查。
- **F3** (major, segment 37): “小额币更常被花费” is the first use of both terms on this page, but neither is glossed. A reader could take “币” to mean a whole bitcoin and “花费” to mean making a purchase, rather than moving a separate piece of bitcoin.  
  Proposed fix: Keep the linked title and its bracketed translation unchanged. After “没有达到这一标准。”, add: 这里的“币”指一份可单独转移的比特币，不一定是整枚比特币；“花费”指在比特币区块链上转移，不一定涉及支付。

## Could not verify

- Segment 9: The English “output size” does not specify whether it means the amount in an output or its size in bytes. The Chinese “输出大小” leaves the same distinction unresolved.
- Segments 24–25: The two OpenTimestamps commands are not included in the supplied segments, so their preservation could not be checked.
- Segments 36–37: The linked studies’ Chinese headings were not supplied, so the bracketed titles could not be checked against them.

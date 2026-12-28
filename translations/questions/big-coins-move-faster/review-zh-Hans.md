# Translation review: /zh/questions/big-coins-move-faster/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `e0861a7086a2d4cad3745246324d3da5be4f776d3021cca9bf55e6e231b92fe3`; 11801 tokens in, 3131 out; about $0.03.

## Verdict

Only after the fixes below. The translation misstates what the 100-bitcoin threshold measures, makes a coin sound like one whole bitcoin, and blurs the distinction between how often coins moved and how quickly they moved.

## Findings

- **F1** (major, segment 1): “动得更快” can read as a question about how quickly a transfer happens. The study compares how often coins were transferred.  
  Proposed fix: 比特币的大额币比小额币更常被转移吗？
- **F2** (critical, segment 2): “100 枚及以上” counts separate coins. As segment 8 makes explicit, the threshold is at least 100 bitcoin in each coin.  
  Proposed fix: Replace “100 枚及以上的大额币中的比特币” with “每枚含有至少 100 比特币的大额币中的比特币”.
- **F3** (major, segment 2): In the standalone description, “被花费” lacks the required gloss and can be read as payment rather than movement.  
  Proposed fix: At first use, write “被花费（即被转移，不一定是支付）”.
- **F4** (major, segment 2): “大额币仍然动得更快。” supplies a complete claim where the supplied English stops at “Big coins still”.  
  Proposed fix: End the description at “近来这一差距缩小了。” until the complete English sentence is available.
- **F5** (major, segment 5): “动得更快” can suggest faster transfers rather than more frequent transfers.  
  Proposed fix: 比特币的大额币比小额币更常被转移吗？
- **F6** (critical, segment 6): “一枚独立的比特币” suggests one whole bitcoin, not a separate piece of bitcoin of any size. The first body use of “花费” also lacks the required gloss distinguishing movement from payment.  
  Proposed fix: 币是比特币中尚未被花费（即被转移，不一定是支付）的独立一份，数额不限。
- **F7** (critical, segment 8): “一枚等待被花费的比特币” suggests one whole bitcoin and misdefines the unit being compared.  
  Proposed fix: 这里的币是比特币中尚未被花费的独立一份，数额不限。
- **F8** (major, segment 8): “大额币仍然动得更快” can imply that large coins took less time to transfer. The comparison is about how often they were transferred.  
  Proposed fix: 大额币仍然更常被转移。
- **F9** (major, segment 9): “它没有确立什么” can be read as saying the study established nothing, rather than introducing specific conclusions it did not establish.  
  Proposed fix: 这项研究未确立的结论
- **F10** (major, segment 12): “大额持有者” can be read as holders of large individual coins. “Big holders” refers to people who hold a large total amount of bitcoin, regardless of the size of any individual coin.  
  Proposed fix: 大额币被转移，并不等于持有大量比特币的人在花费比特币。
- **F11** (critical, segment 13): “十二年间” replaces the explicit study period “2014–25” with an unanchored duration. “被花费得更多” can also suggest a greater amount rather than a higher frequency, and the translated title does not identify the coins as Bitcoin coins.  
  Proposed fix: 根据研究 <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 年，比特币的大额币更常被花费，但近来差距缩小了]写成，2026 年 12 月 14 日。

## Could not verify

- The intended ending of the English description in segment 2, which stops after “Big coins still”.

## Minimal-diff review, 2026-12-28

Segments [2, 6, 8, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description needs to make clear what the 39-fold comparison measures, and the recent-period finding needs to stay within the period studied.

- **F12** (critical, segment 2): “约为最小额币的 39 倍” makes the comparison read as one between bitcoin in large coins and the smallest coins themselves. The English compares the spending frequency of the bitcoin contained in each group.  
  Proposed fix: 约为金额最小的币中比特币被花费频率的 39 倍。
- **F13** (major, segment 2): In the standalone description, “大额币” does not tell a general reader what counts as one coin, and “被花费” can be read as payment rather than transfer.  
  Proposed fix: Replace “100 比特币及以上的大额币中的比特币，被花费” with “单枚含 100 比特币或以上的币（一枚币是一份独立的比特币）中的比特币，被花费（即被转移，不一定是支付）”.
- **F14** (critical, segment 8): “近来这一差距小得多。大额币仍然动得更快” can be read as a claim about current activity rather than the recent part of the study period. “动得更快” can also sound like transfers took less time, rather than that transfers occurred more often.  
  Proposed fix: 在研究涵盖的最近一段时间内，这一差距小得多，但大额币被转移的频率仍然更高。
- **F15** (major, segment 14): “针对比特币公开区块链” makes the blockchain itself sound like the subject of every commissioned analysis. The English identifies it as the source used to investigate each question.  
  Proposed fix: 我们使用比特币公开区块链上的数据开展分析，每项分析只研究一个问题。

## Minimal-diff review, 2026-12-28

Segments [2, 8, 14] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The standalone description needs to distinguish transfers from payments, the repeated definition of a coin needs to identify it as a separate piece of bitcoin, and the service description should not imply that every analysis yields an answer.

- **F16** (major, segment 2): Read on its own, “大额币被花费” can sound like large denominations were used to make purchases. The description does not explain that a 币 is a separate piece of bitcoin and that 被花费 counts transfers, not necessarily payments.  
  Proposed fix: 十二年间，按相同的比特币数额比较，单枚含有至少 100 比特币的币（即一份独立的比特币）被花费（即被转移，不一定是支付）的频率，约为检验中单枚金额最小的那组币的 39 倍。
- **F17** (major, segment 8): “一份等待被花费的比特币” can mean an unspecified portion of bitcoin. It leaves out the distinction that a coin is one separate piece, which the same definition in segment 6 preserves with “一份独立的比特币”.  
  Proposed fix: 这里的币是等待被花费（即被转移，不一定是支付）的一份独立的比特币。
- **F18** (critical, segment 14): “每次只回答一个问题” says each analysis answers a question. “One-question analyses” limits the scope to one question without promising that the analysis will answer it.  
  Proposed fix: 我们用比特币公开区块链的数据做分析，每次只研究一个问题。

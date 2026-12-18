# Translation review: /zh/reading-paths/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c525c9da91ce25b6452af5b29c5a7f247e7371fb2f89fcc588f38333f9b9acab`; 8993 tokens in, 4964 out; about $0.03.

## Verdict

Only after the fixes below. The translation narrows who the fee question is about, obscures the basis of the spending comparison, and changes how some findings and limitations are stated.

## Findings

- **F1** (major, segment 10): “小额用户” defines small users by the amounts they transact. The English does not specify that criterion.  
  Proposed fix: <a href="#fees">手续费对使用规模较小的用户公平吗？</a>
- **F2** (major, segment 11): “被储存” can mean that bitcoin is placed in storage, whereas “saved” contrasts keeping it as savings with spending it.  
  Proposed fix: <a href="#spent">比特币是被花掉，还是被存下来？</a>
- **F3** (major, segment 15): “被储存” suggests storage rather than saving as the alternative to spending.  
  Proposed fix: 比特币是被花掉，还是被存下来？
- **F4** (critical, segment 22): “相对于所持数量” leaves the denominator unclear and can be read as the number of coins held. The comparison is relative to the amount of bitcoin held in each size group.  
  Proposed fix: 按两类币各自所含的比特币总量衡量，大额币中的比特币被花费的频率远高于小额币中的比特币，但自 2014–19 年以来，这一差距已大幅缩小。
- **F5** (major, segment 36): “小额用户” limits “small users” to users who transact in small amounts, a criterion the heading does not specify.  
  Proposed fix: 手续费对使用规模较小的用户公平吗？
- **F6** (major, segment 37): “小额发送者” treats small transaction amounts as the defining feature of “small senders.” The English leaves the measure of scale open.  
  Proposed fix: 这种出价是否让发送规模较小的用户承担了超出应有水平的成本？
- **F7** (critical, segment 41): “无法证明” says the study cannot prove that pools never withhold space, leaving open whether it can nevertheless show this. The English says the study cannot show it.  
  Proposed fix: <b>它没有说明的：</b>这项研究不能说明矿池从不故意让部分区块空间空着；即使单个矿池这样做，也不一定会反映在这些汇总数据中。
- **F8** (major, segment 50): “记录的时间也几乎没有偏移” reads as a finding about time drift. “Were barely pushed” refers to how little the recorded times were shifted.  
  Proposed fix: 记录的时间也几乎没有被推移。
- **F9** (critical, segment 56): “无法证明” limits only what the study can prove. “Cannot show” also rules out treating the study as showing that pools never withhold space.  
  Proposed fix: <b>它没有说明的：</b>这项研究不能说明矿池从不故意让部分区块空间空着；即使单个矿池这样做，也不一定会反映在这些汇总数据中。

## Could not verify

- The excerpts do not define how “small users” or “small senders” are classified, so a more specific Chinese label cannot be verified.

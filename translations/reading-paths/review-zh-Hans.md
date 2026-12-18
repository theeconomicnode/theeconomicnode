# Translation review: /zh/reading-paths/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `812565eac3c45ff2fb96013c9d47506fd1e17fb22c32e9e56eae2db80e56664b`; 9014 tokens in, 4379 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve the open question about older coins, make clear that thinking in dollars is only a possibility, and describe the difficulty reset without implying an exact calendar schedule.

## Findings

- **F1** (major, segment 6): “便于跟读” suggests reading aloud after someone or following a model text. The English says the editors chose an order that readers would find easy to follow.  
  Proposed fix: <b>如何阅读一条路径。</b>编号表示编辑为方便读者阅读而安排的顺序，并不是一连串已被证明的步骤。每项研究都是独立的，彼此互不依赖。
- **F2** (critical, segment 18): “只是因为币龄增加” frames the unresolved explanation as coins becoming older. The English leaves open how much of the overall result can be explained by older coins; it does not specify an increase in coin age as the explanation being tested.  
  Proposed fix: 如今小额币被花费的频率高于过去同币龄的币，而比特币整体被花费得更少；整体的下降有多少仅仅可由币龄较长的币解释，仍无定论。
- **F3** (major, segment 30): “按美元思考” is a literal rendering that obscures the point: someone may pay in bitcoin while mentally reckoning amounts in dollars.  
  Proposed fix: 即使用比特币支付的人，心里也可能是按美元算的。区块链显示的是金额呈现出的整额模式。
- **F4** (critical, segment 43): “只是因为币龄增加” replaces the open question about how much older coins explain with a more specific question about the effect of coin age increasing.  
  Proposed fix: 如今小额币被花费的频率高于过去同币龄的币，而比特币整体被花费得更少；整体的下降有多少仅仅可由币龄较长的币解释，仍无定论。
- **F5** (major, segment 50): “记录的时间也几乎没有被推移” is unclear in Chinese: “时间推移” normally refers to the passage of time. The finding concerns how little the times recorded in blocks were shifted.  
  Proposed fix: 区块中记录的时间也几乎没有出现偏移。
- **F6** (critical, segment 51): “每两周一次” states an exact calendar frequency. The English describes a two-week difficulty reset without specifying that it occurs once every two calendar weeks.  
  Proposed fix: <b>为什么列入此路径：</b>它检验矿工是否联手操纵两周周期的难度重置。

## Could not verify

Nothing listed.

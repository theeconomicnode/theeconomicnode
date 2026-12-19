# Translation review: /zh/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `3f34ea9ade5b922b35f3170e84ee0c677b616c00c9d7cafb6a57ee2cf8dc3e11`; 8126 tokens in, 4129 out; about $0.03.

## Verdict

Publish as a labelled translation only after the fixes below. The translation should distinguish the full node’s complete record from the data read for each study, make clear that the day boundary is a time rather than a place, and preserve the distinction between what a study does not show and what it does not discuss.

## Findings

- **F1** (major, segment 5): In “从我们自己的比特币全节点读取的数据出发：一份完整的区块链副本”, the phrase after the colon reads as a description of the data used in each study. The complete, validated blockchain copy is what the full node holds; the studies read data from it.  
  Proposed fix: 我们的每一项研究都以从我们自己的比特币全节点读取的数据为起点。该节点保存着一份按照比特币规则校验过的完整区块链副本。
- **F2** (major, segment 16): “接近日界” can be read as geographic proximity to the date line. The limitation concerns activity occurring close to the time when one day ends and the next begins.  
  Proposed fix: 在两天交界时刻前后发生的活动，也可能被归到相邻的一天。
- **F3** (major, segment 31): “本研究未说明的内容” reads as topics the study did not explain or discuss. “What it doesn't show” refers to what the evidence does not establish.  
  Proposed fix: 每项研究的“本研究的结果不能说明什么”一节都会列出与该研究结果相关的局限。

## Could not verify

- Segment 35: The English does not make clear whether the final “it” refers to the full node or to the data-extraction system.

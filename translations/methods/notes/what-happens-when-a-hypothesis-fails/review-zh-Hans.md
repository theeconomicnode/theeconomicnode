# Translation review: /zh/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `01a01c306af86e93025ad7aa77907150006a8e47dbe1af4035cf71d2bd796c9b`; 7921 tokens in, 4181 out; about $0.03.

## Verdict

Yes. The Simplified Chinese translation is faithful enough to publish as a labelled translation. No critical or major translation problems were found.

## Findings

None.

## Could not verify

- Segment 17: The English gives turnover rates for the smallest and largest bands, but does not clearly establish whether the trend was also measured within each band. The translation leaves the same point open.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 18, 22, 34, 40, 41, 49] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to distinguish bitcoin transfers from payments, make clear what the study found and kept on the page, and restore the English title in the citation.

- **F1** (critical, segment 6): At its first use, “被花费” is left unexplained. In ordinary Chinese this can mean money was spent on purchases, whereas the finding concerns how often bitcoin was moved, not necessarily paid to anyone.  
  Proposed fix: 数据显示的却是相反的情况：大额比特币比小额比特币更常被花费（这里的“花费”指转移，不一定是支付）。
- **F2** (major, segment 6): In “该研究报告了这个未成立的预测，它至今仍在页面上”, “它” can be read as the study itself. The point is that the failed prediction remains visible on the study page.  
  Proposed fix: 该研究报告了这个未成立的预测，读者至今仍能在研究页面上看到这项预测。
- **F3** (major, segment 34): “首个预测结果恰好相反” leaves unclear what the result was opposite to and can be read as treating the prediction itself as a result. The observed result was the opposite of what the study first predicted.  
  Proposed fix: 这项研究检验首个预测时，得到的结果与预测恰好相反。
- **F4** (major, segment 49): The citation replaces the English title with “当预测错了，我们怎么做？”. Citations of The Economic Node’s own pages must retain the exact English title and add the Chinese title in square brackets.  
  Proposed fix: The Economic Node (2026). What do we do when a prediction turns out wrong? [当预测错了，我们怎么做？]. 方法说明. https://theeconomicnode.com/methods/notes/what-happens-when-a-hypothesis-fails/

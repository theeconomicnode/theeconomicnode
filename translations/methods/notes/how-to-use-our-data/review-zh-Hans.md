# Translation review: /zh/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `0cbc82241c1804012ed4e330d0ce59b209056413c59fc639b448029b93f34507`; 6495 tokens in, 2614 out; about $0.02.

## Verdict

Only after the fixes below. The reported percentages and their denominators are preserved, but several passages need clearer wording about how to explore the data and which analyses inherit the study’s limitations.

## Findings

- **F1** (major, segment 2): “尝试你自己的问题” reads like a literal instruction to try a question, rather than to investigate a question of your own using the data.  
  Proposed fix: 并用这些数据探究自己提出的问题。
- **F2** (major, segment 5): “尝试一个你自己的问题” has the same problem as segment 2: it does not idiomatically convey investigating a question of your own.  
  Proposed fix: 想亲自查看一项研究背后的数字，或者用这些数据探究自己提出的问题吗？
- **F3** (major, segment 17): “美元规模类别” does not clearly say what is being classified. The labels group outputs by the dollar value of each output, not by transaction size.  
  Proposed fix: Replace “美元规模类别” with “输出金额的美元档位”.
- **F4** (major, segment 33): “新的切分方式” can sound like a new split into exploration and confirmation datasets, whereas “a new cut” means examining the data under a new grouping or selection. “确认性运行” also obscures that the tests were fixed before the confirmatory analysis was run.  
  Proposed fix: <b>按新条件分析数据属于探索性分析。</b>研究所用的检验在进行确认分析之前就已确定。
- **F5** (major, segment 34): In “基于它构建的任何内容”, “它” can refer to the study or the section just named. The limitation applies to anything built from the data, not just work based on that section or the study’s interpretation.  
  Proposed fix: 该研究中“它没有表明什么”一节列出的每一项局限，都适用于你用这些数据做的任何分析或制作的其他内容。

## Could not verify

- The runnable examples and the dataset README were not supplied, so their output and the form of the one-line spreadsheet imports could not be checked.
- The study’s translated “What it doesn’t show” heading was not supplied, so the exact cross-reference wording could not be checked.

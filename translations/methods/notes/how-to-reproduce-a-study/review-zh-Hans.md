# Translation review: /zh/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `75ea4e2dc45f4dd6da8a8acca3fcc8ea3b989e9af4000270d74815457912252d`; 15377 tokens in, 3421 out; about $0.06.

## Verdict

Only after the fixes below. The opening should make clear that readers compare regenerated files with the published files, the headings should preserve the scope of the checks and the script, and the citation should retain the original English title.

## Findings

- **F1** (major, segment 5): “自己重建它们” sounds as though readers are being asked to reconstruct the numbers themselves. “看看表格和图表是否一致” can then be read as checking whether the tables agree with the charts, rather than comparing regenerated tables and charts with the published versions.  
  Proposed fix: 别光相信我们给出的数字：自己把结果重新生成一遍。每项研究都公开数据和代码，任何人都可以运行代码，检查重新生成的表格和图表是否与发布的版本一致。阅读研究不需要做这一步。
- **F2** (major, segment 12): “各自确立不同的事情” can sound as though the checks set different things in place. The English introduces a distinction in what each check can establish from the evidence.  
  Proposed fix: 有三种不同的检查，各自能确定的内容不同：
- **F3** (major, segment 25): “rebuild.py 做了什么” frames the heading as a question about what happened in a completed run. The English introduces what the script does whenever it runs.  
  Proposed fix: rebuild.py 的作用
- **F4** (major, segment 49): The citation replaces “How can you check our numbers yourself?” with “你如何自己核对我们的数字？”. The glossary requires the exact English title of a cited page from this site, followed by the translation in square brackets.  
  Proposed fix: The Economic Node (2026). How can you check our numbers yourself? [你如何自己核对我们的数字？]. 指南. https://theeconomicnode.com/methods/notes/how-to-reproduce-a-study/

## Could not verify

- The script and terminal-output example introduced in segments 20 and 21 were not supplied, so their preservation and the output labels quoted in segment 22 could not be checked against those blocks.
- The destination page titles for the descriptive links in segments 10 and 26 were not supplied, so it was not possible to verify whether those labels reproduce the exact page titles.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 9, 10, 34, 40, 41, 49] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 5 should make clear what readers compare, and segment 49 should retain the original English title in the citation.

- **F3** (major, segment 5): “看看表格和图表是否一致” can read as checking whether the tables agree with the charts. The English means checking whether the regenerated tables and charts match the published versions.  
  Proposed fix: 任何人都可以运行代码，核对重新生成的表格和图表是否与已发布的版本一致。
- **F4** (major, segment 49): The citation gives only “你如何自己核对我们的数字？”, omitting the original English title. The glossary requires the exact English title followed by its translation in square brackets.  
  Proposed fix: The Economic Node (2026). How can you check our numbers yourself? [你如何自己核对我们的数字？]. 指南. https://theeconomicnode.com/methods/notes/how-to-reproduce-a-study/

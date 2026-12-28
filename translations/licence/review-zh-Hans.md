# Translation review: /zh/licence/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9cff579d0ad4bd720cb6c14f19305527b1d975266210be84e51d9cdb34d8ca70`; 12089 tokens in, 2949 out; about $0.03.

## Verdict

Only after the fixes below. The MIT notice requirement is tied to the amount of code copied, not the number of copies. The title, reuse description and attribution instructions also need clarification.

## Findings

- **F1** (major, segment 1): “我们研究的许可” can mean permission to conduct the research rather than terms for reusing it. In a standalone title, “我们” also leaves the source unnamed.  
  Proposed fix: The Economic Node 研究成果使用许可
- **F2** (major, segment 2): “重复使用” can mean using the same material repeatedly, while “依据 CC BY 4.0” and the parallel phrases do not clearly say that the named licenses govern reuse.  
  Proposed fix: 如何再利用 The Economic Node 的研究成果：文本和图表采用 CC BY 4.0 许可，代码采用 MIT 许可，数据集采用 CC0 1.0 许可。
- **F3** (major, segment 4): “在其基础上继续创作” makes building on the research sound limited to creative work, rather than also covering follow-on research, analysis or software development.  
  Proposed fix: 你可以免费复制、分享我们的研究，并在其基础上开展后续工作；即使用于商业目的，也无需付费。
- **F4** (major, segment 10): “注明 The Economic Node” asks readers to include the name without explicitly saying that it must be credited as the source.  
  Proposed fix: 注明来源为 The Economic Node，提供指向该研究及其许可的链接，并说明是否作过改动。
- **F5** (critical, segment 13): “代码的大量副本” means a large number of copies. The English requirement applies when a copy contains a substantial portion of the code, even if there is only one copy.  
  Proposed fix: 复制全部代码或其中的实质性部分时，须随副本一并保留版权声明和许可声明。
- **F6** (major, segment 17): “如何注明我们的出处” makes “出处” refer to the organization itself, rather than telling readers how to credit the organization as the source of the material.  
  Proposed fix: 如何注明来源为 The Economic Node

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [13] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below. The translation makes the placement requirement more restrictive than the English does.

- **F7** (major, segment 13): “在……副本中保留” suggests that the notice must be inside the copy. The English says to keep it “with” the copy, so a separate accompanying notice is also allowed.  
  Proposed fix: 请将版权和许可声明与包含代码实质性部分的副本一并保留。

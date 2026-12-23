# Translation review: /zh/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `548aec1cad948d691ed26baf0cc297753b520699c4f9c3e9750b7d62dd68bb00`; 16603 tokens in, 5802 out; about $0.09.

## Verdict

Only after the fixes below. The translation overstates what the AI briefing ensures, leaves room for readers to misread the study’s limitations and the examples about round dollar amounts, and omits the English title from the recommended citation.

## Findings

- **F1** (major, segment 6): “这项研究没有表明什么？” can read as asking whether the study showed anything at all, rather than asking which conclusions the study does not support.  
  Proposed fix: Replace the second example with “哪些结论不能从这项研究中得出？”
- **F2** (critical, segment 9): “让对话始终忠实于” adds an explicit guarantee that the conversation will always stay faithful to the findings. The English gives the purpose of the briefing, not a guarantee about every answer.  
  Proposed fix: 每项研究都附有一份供助手参考的简短说明，让对话忠实反映我们实际发现的内容。
- **F3** (major, segment 12): “这项研究没有表明什么？” can be read as questioning whether the study showed anything, rather than asking what cannot be concluded from it.  
  Proposed fix: “哪些结论不能从这项研究中得出？”
- **F4** (major, segment 17): “按美元计是否为整额” can be understood as asking whether the amount is a whole number of dollars with no cents. The English asks whether it is a round amount in dollars.  
  Proposed fix: <b>提出你自己的问题。</b>“为什么金额以美元计时是否为整十、整百之类的数很重要？”“在什么情况下，这个结论会改变？”
- **F5** (major, segment 26): “以及它没有表明什么” can be read as a statement that the study did not show much, rather than as an item listing what the study does not show.  
  Proposed fix: <b>研究概要：</b>研究问题、用一句话概括的发现、研究结果、总体、时期和指标，以及哪些结论不能从这项研究中得出。
- **F6** (major, segment 29): “没有这种事先确认设计” can mean that the design was not confirmed beforehand. The distinction in English is whether a design for confirmation was put in place beforehand.  
  Proposed fix: <b>探索性</b>是指在未按上述方式预先设计确认检验的情况下注意到或调查的内容。
- **F7** (major, segment 43): “金额按美元计为整额” can make the result sound as though it concerns amounts with no fractional dollars, rather than whether the amounts are round when expressed in dollars.  
  Proposed fix: “关于比特币金额以美元计时是否为整十、整百之类的数的研究结果，为什么不能说明价格是以美元定的？”
- **F8** (major, segment 49): “比特币取整研究” sounds like a study that rounds bitcoin amounts to integers. The link refers to a study of whether recorded bitcoin amounts are already round when expressed in a given currency.  
  Proposed fix: <b>每项发现都按编号引用。</b>按编号找到页面上的对应位置（例如<a href="/research/does-anyone-price-in-bitcoin/#finding-F1">关于比特币金额是否为整齐数的研究：发现 1</a>），并对照措辞。
- **F9** (major, segment 73): The recommended citation replaces “Can you ask an AI to explain one of our studies?” with the Chinese title. The glossary requires the exact English title for a citation of a TEN page, followed by the translation in square brackets.  
  Proposed fix: The Economic Node (2026). Can you ask an AI to explain one of our studies? [可以请 AI 讲解我们的一项研究吗？]. 指南. https://theeconomicnode.com/methods/notes/asking-an-ai-about-a-study/

## Could not verify

- Segment 19: The English “output size” does not specify whether size means the amount in the output or its size in bytes.
- Segment 35: “That study” appears to refer to the example in segment 24, but it is not named in segment 35.
- Segments 51–52: The example answer introduced in segment 51 was not supplied, so its translation and the reference to its two sentences could not be checked.
- The rendered study pages were not supplied, so the displayed button labels and the published Chinese titles of the linked studies could not be independently checked.

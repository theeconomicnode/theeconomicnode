# Translation review: /zh/contact/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `eaa2c66fe15eeebc4590908da10a465426f7267a646a503dad493574fd361436`; 12085 tokens in, 2301 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to make clear who funds the research, what cannot be bought, and what level of data the project publishes. Several contact and service descriptions also risk being misread.

## Findings

- **F1** (major, segment 6): “研究由自己出资” leaves “自己” without a clear referent and can read as if the research itself pays. The English says the project funds its own research.  
  Proposed fix: <b>目前由谁出资：</b>研究经费由我们自行承担。没有人为任何结果付过费。
- **F2** (critical, segment 7): “一项发表的决定” can mean a decision that was published, not a decision to publish. The heading “没有人能买到什么” also obscures that the list names specific things nobody can buy.  
  Proposed fix: <b>任何人都买不到：</b>研究发现、标题或发表研究的决定。
- **F3** (major, segment 10): “可以写信告诉我们的事” frames the section as things readers can tell the project, rather than topics they can contact it about, including questions and requests.  
  Proposed fix: 可以就哪些话题联系我们
- **F4** (major, segment 16): “接受媒体交流” is not idiomatic and leaves it unclear whether the project is available to discuss these topics with the media or merely receives media inquiries.  
  Proposed fix: 我们可以与媒体交流，话题包括比特币、货币、经济学以及 The Economic Node 的研究发现。
- **F5** (major, segment 18): “为你的团队做简报” can be read as preparing a briefing document for the team. The English offers to brief the team.  
  Proposed fix: 向你的团队介绍相关情况
- **F6** (critical, segment 21): “只发表汇总结果” can mean that the project publishes only summaries of its findings. The English sets a limit on the level of detail published: only aggregates, not individual-level records.  
  Proposed fix: 识别或追踪个人、公司或地址。我们只发布经过汇总的数据。

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [18] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The link to the site's own Work With Us page needs its Chinese title alongside the English title.

- **F7** (major, segment 18): The link label “Work With Us” appears only in English. The glossary requires the Chinese title in square brackets after the exact English title so readers can identify the destination.  
  Proposed fix: <a href="/work-with-us/">Work With Us</a> [与我们合作] 列出了

## Minimal-diff review, 2026-12-28

Segments [7, 18] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 7 needs to state the prohibition directly and preserve the scope of the publication decision. Segment 18 needs the Chinese title alongside the English link text and should distinguish publication from disclosure more generally.

- **F8** (major, segment 7): “没有人能买到什么” reads like a malformed question or an indefinite statement, rather than a heading that introduces a list of things nobody can buy.  
  Proposed fix: <b>谁也买不到的东西：</b>
- **F9** (critical, segment 7): “是否发表的决定” means a decision whether to publish, including a decision not to publish. The English specifies an affirmative decision to publish.  
  Proposed fix: 一项发现、一个标题，或一项同意发表的决定。
- **F10** (major, segment 18): “Work With Us” appears without the required Chinese title for an internal page, leaving the link label untranslated for Chinese readers.  
  Proposed fix: <a href="/work-with-us/">Work With Us</a> [与我们合作]
- **F11** (major, segment 18): “哪些内容会公开” refers to what will be made public by any means. The English refers specifically to what is published, translated elsewhere on the page as “发表”.  
  Proposed fix: 以及关于哪些内容会发表、哪些内容不公开的规则。

# Translation review: /zh/privacy/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b59f2906f180ca560df505812f18df7287c7eaeddbbf90e08acc7634c9b9253f`; 14103 tokens in, 4627 out; about $0.04.

## Verdict

Publish as a labelled translation only after the fixes below. The translation needs to distinguish the limits on data sharing from the limits on data use, clarify when Google machine translation is offered and what referral information is recorded, and accurately state the research disclosure and app sign-in policies.

## Findings

- **F1** (critical, segment 4): “并且只用于这一目的” reads as a restriction on all uses of the information. The English limits the purpose for which the information is shared, not all uses of it.  
  Proposed fix: 我们只为运行本网站和发送我们的电子邮件而共享这些信息，且只与承担这些工作的服务商共享。
- **F2** (major, segment 10): “我们翻译的语言之一” does not clearly say that the browser language is a language the site translates into. “如果没有” also leaves unclear what must be missing before the same notice offers Google machine translation.  
  Proposed fix: 如果你的浏览器所用的语言是我们的目标翻译语言之一，英文页面可能会显示一条简短提示，提供我们审查过的该语言译文；如果该页面没有经我们审查的该语言译文，提示则会提供 Google 的机器翻译。
- **F3** (major, segment 14): In “从其他网站或我们的某篇帖子进来的，该网站的名称”, “该网站” points back to “其他网站”, leaving it unclear what is recorded when a reader arrives via a post. The English says the signup records the referring site's name in either case, not the name of the post.  
  Proposed fix: 订阅时还会记录你是从我们的哪个页面订阅的。如果你是从其他网站或我们的某篇帖子进入本网站的，还会记录来源网站的名称，以便我们了解哪些渠道带来读者。我们只查看这些数据的汇总统计。
- **F4** (critical, segment 20): “私营公司／公共公司” suggests a distinction between private-sector and public-sector companies, not between private and public companies. “从不识别” also reads as a promise never to ascertain identities or addresses, rather than a limit on what the research discloses.  
  Proposed fix: 我们从不在研究结果中披露非公众人士或非公众公司的身份，也不披露任何人未公开的地址；对于公众公司，我们可以根据其自行公开披露的信息列出公司名称。
- **F5** (major, segment 24): “它不让访客登录” says the app prevents visitors from signing in. The English says the app does not sign visitors in; it does not claim to block sign-ins.  
  Proposed fix: 该应用不会为访客执行登录操作，也不收集、存储或共享任何关于 YouTube 或 Google 用户的数据。

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [20] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 20 misstates which companies are protected from identification and makes the disclosure policy sound like a statement about internal data analysis.

- **F6** (critical, segment 20): “私营公司” refers to private-sector companies, not unlisted companies. It can include listed companies, making the prohibition overlap with the exception for “上市公司”.  
  Proposed fix: Replace “私营公司” with “非上市公司”.
- **F7** (major, segment 20): “从不识别私人个人……或任何人未公开的地址” can be read as saying the researchers never detect or recognize these people or addresses internally, rather than that they never identify them in what they publish. “私人个人” is also an unnatural rendering of “private individuals”.  
  Proposed fix: 我们从不公开指明以私人身份出现的个人或非上市公司的身份，也不披露任何人未公开的地址；对于上市公司，我们可能会根据其自行公开披露的信息提及其名称。

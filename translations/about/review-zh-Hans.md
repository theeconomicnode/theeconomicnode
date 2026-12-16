# Translation review: /zh/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `8a171748a773278ada658c4fe8b3dd6d1dc61782908d5f5aea3baa62e49a8e44`; 6026 tokens in, 5208 out; about $0.03.

## Verdict

Only after the fixes below. The translation changes an evidentiary limitation, the description of AI review, and parts of the founder’s experience and conflict-of-interest disclosures. It also obscures the timing of the confirming run and the distinction between a data source and an ongoing data feed.

## Findings

- **F1** (critical, segment 7): “还需要来自其他货币体系的哪些证据” makes the third category a list of evidence still needed. The English makes it a category of claims that cannot be made without evidence from other monetary systems.  
  Proposed fix: 以及哪些说法必须有来自其他货币体系的证据支持，才能提出。
- **F2** (major, segment 9): “用货币进行协调” makes money the means of coordination. In this clause, the English says people can coordinate monetary activity without anyone in charge.  
  Proposed fix: 自2009年以来，比特币让世界各地的人们能够在无人主导的情况下协调货币活动
- **F3** (major, segment 10): “组织货币” reads as organizing the currency itself, rather than arranging how money is handled alongside saving and spending.  
  Proposed fix: 人们如何储蓄、支出和安排资金
- **F4** (critical, segment 15): “确认运行之前” can be read as before checking that something is running, rather than before the analysis run used for confirmation. “独立的 AI 审查者” also asserts independence where the English says only that the reviewers are separate.  
  Proposed fix: <b>可核查的方法</b><span>检验在用于确认的分析运行开始前确定，随后由另外的 AI 审查者对这些检验提出质疑。</span>
- **F5** (critical, segment 18): “已证明的” implies proof. In this account of project progress, “what has been demonstrated” means what has been shown in practice.  
  Proposed fix: 我们区分哪些已有设计、哪些已经建成，以及哪些已经在实践中展示。
- **F6** (major, segment 21): “数据源” means a source of data, not an ongoing data feed. The distinction matters because segment 36 describes a maintained feed offered as a separate service.  
  Proposed fix: 我们不出售仪表板或数据馈送服务。
- **F7** (critical, segment 24): “另一家独立开发商” adds a claim that the developer is independent and implies a commercial developer. The English says the reviewing systems come from a second, distinct developer.  
  Proposed fix: 审查则由另一开发方的 AI 系统完成。
- **F8** (critical, segment 27): “在其确认运行之前” does not clearly identify the event that the protocol must precede: the analysis run used for confirmation, not a check that the analysis ran.  
  Proposed fix: 每项研究的方案都在用于确认的分析运行开始前确定，并与研究一同发布。
- **F9** (critical, segment 33): “十年以上” includes exactly ten years; “more than ten years” excludes it.  
  Proposed fix: 拥有超过十年的链上研究经验
- **F10** (critical, segment 34): “比特币相关公司的投资” can mean investments made by those companies. The disclosure says the founder has investments in them.  
  Proposed fix: 创始人持有比特币，也在比特币相关公司有投资。
- **F11** (critical, segment 34): “在委托工作开始前” makes the start of work the disclosure deadline. The English says before the engagement, which may begin before work starts.  
  Proposed fix: 并在委托开始前向客户披露。
- **F12** (major, segment 36): “一次性提取” names the extraction process rather than the data delivered, and “经维护和记录的数据源” replaces a maintained feed with a data source and does not clearly say that the feed comes with documentation.  
  Proposed fix: 它还可以按机构需要提供本项目的指标数据，供该机构自用：既可以提供一次性提取的数据，也可以提供持续维护且附有说明文档的数据馈送。

## Could not verify

- Segment 27: The English does not make clear whether “verify one” refers to a timestamp, its proof, or a protocol. The translation leaves the object unspecified.
- Segment 33: “Bitcoin and technology companies” can mean Bitcoin itself plus technology companies, or companies in the Bitcoin and technology sectors. The translation takes the first reading.

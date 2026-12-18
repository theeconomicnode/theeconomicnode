# Translation review: /zh/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `1da63a5a9deeb2daefd7bac54f465119bb2f1dd2e49cdb57b0b06692831c49f9`; 8890 tokens in, 3188 out; about $0.02.

## Verdict

Only after the fixes below. The translation broadens what the browser tools do without user input and what the facts file reproduces verbatim.

## Findings

- **F1** (major, segment 17): “无需任何输入” can imply that no user interaction is needed. The English says only that users do not have to type the citation details.  
  Proposed fix: 无需手动键入，即可获取标题、作者、日期、版本和报告编号。
- **F2** (major, segment 25): “逐字收录了每个发现及其标签、状态、链接和现成的引用” makes the verbatim guarantee apply to the accompanying metadata as well. The English applies it only to the wording of each finding.  
  Proposed fix: 每项研究的事实文件 <code>/data/&lt;study&gt;/facts.json</code> 逐字收录每个发现的原文，并为每个发现提供标签、状态、链接和可直接复制的引用格式。文件还收录了该研究的“没有表明”一行。

## Could not verify

- The example BibTeX entry, dataset citation entry, five lines of Python and their output are not included in the supplied segments.

# Translation review: /zh/independence/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `180eee029adeacc438d6144f72c8ef176bbaa5f6a1dcf180824e851e96d95ccc`; 13850 tokens in, 6762 out; about $0.05.

## Verdict

Only after the fixes below. The translation blurs the distinction between paying for research and buying a result, and it changes the scope of several confidentiality and disclosure rules.

## Findings

- **F1** (critical, segment 5): “没有人能为一个结果付费” reads as a ban on paying to receive a research result. The policy prohibits buying a desired outcome, not commissioning research.  
  Proposed fix: <b>简言之：</b>任何人都不能花钱买到自己想要的研究结果。
- **F2** (critical, segment 5): “客户的私有数据” suggests privately owned data, which can still be publicly available. The exception depends on whether the work materially relies on nonpublic client data, not on who owns the data.  
  Proposed fix: 如果付费工作实质上依赖客户的非公开数据，该工作就不对外公开。
- **F3** (major, segment 6): “没有受赞助的结论” can be read to mean that the project publishes no conclusions from sponsored research. The heading is about sponsors not being able to dictate the conclusions.  
  Proposed fix: 赞助不能左右研究结论
- **F4** (critical, segment 8): “客户的私有数据” makes private ownership, rather than nonpublic status, sound like the sole reason for withholding a result.  
  Proposed fix: 客户的非公开数据是研究结果不公开的唯一理由；结果是否公开，会在工作开始前商定。
- **F5** (critical, segment 13): “客户的私有数据” could include publicly available data owned by the client. The no-publication rule applies when the investigation materially relies on nonpublic data from the client.  
  Proposed fix: 如果一项调查实质上依赖客户提供的非公开数据，结果就不会公开，也不会以任何形式发表。
- **F6** (major, segment 13): “该工作也绝不会被当作已发表的研究” describes how the work will be regarded rather than committing the project not to present it as published research.  
  Proposed fix: 我们也绝不会把这项工作作为已发表的研究对外介绍。
- **F7** (major, segment 17): “承销” denotes securities or insurance underwriting in Chinese. Here the heading refers to financial support for independent research.  
  Proposed fix: 赞助与经费支持
- **F8** (major, segment 21): “提前的……发现” makes the findings themselves sound early, rather than saying sponsors do not get early access. “私有的工作材料” also suggests ownership rather than restricted access.  
  Proposed fix: 赞助者没有否决权，也不能审阅草稿。他们不能提前获知研究发现，不能获知保密的研究发现，也不能接触我们不对外公开的工作材料。
- **F9** (critical, segment 26): “可能合理地影响” suggests that the influence itself would be reasonable or legitimate. The disclosure threshold is whether there are reasonable grounds to think the interest could exert influence.  
  Proposed fix: 我们披露重大利益冲突：有合理理由认为可能影响某项具体研究、对该研究的解读或某项建议的利益。
- **F10** (major, segment 28): “绝不会被当作已发表的研究” describes how advisory and consulting work will be regarded. The English commits the project not to present that work as published research.  
  Proposed fix: 咨询和顾问服务独立于公开研究计划，我们绝不会把这类工作作为已发表的研究对外介绍。
- **F11** (critical, segment 28): “在某项研究所涉领域经营” can restrict the disclosure rule to clients doing business in that field. The English also covers clients active there in a noncommercial capacity.  
  Proposed fix: 如果客户在某项研究涉及的领域开展活动，我们会随该研究披露与该客户的合作。
- **F12** (critical, segment 28): “客户的私有数据保持私密” describes the data by ownership rather than by whether it is public, changing the scope of the confidentiality assurance.  
  Proposed fix: 客户的非公开数据不会对外披露
- **F13** (critical, segment 31): “可能引起关注” weakens “likely to draw attention” to mere possibility. “强化它” can also mean emphasizing or bolstering the conclusion rather than making a stronger claim.  
  Proposed fix: 或容易引起关注，就把结论说得更肯定。
- **F14** (major, segment 34): “更早的” can mean older data rather than data made available ahead of public release. “享有特权的数据” attributes privileges to the data rather than describing privileged access.  
  Proposed fix: 我们从不出售供人提前获取的数据、更详细的数据，或仅向有特殊权限者开放的数据。
- **F15** (critical, segment 37): “私营公司” and “公共公司” suggest a private-sector versus public-sector distinction, not the distinction between nonpublic and public companies. That changes which companies can be named. “从不识别” also reads as a ban on identifying them internally rather than a commitment not to reveal their identities.  
  Proposed fix: 我们只发表汇总结果。我们从不公开指明个人或非公众公司的身份，也不披露任何人未公开的地址。对于公众公司，我们可以依据其自行公开披露的信息列明公司名称，但不会把公司已公布的持有量与未公开的地址关联起来。

## Could not verify

- Segment 16: The linked page was not supplied, so the specific referent of “sizes” could not be checked.

## Minimal-diff review, 2026-12-28

Segments [17, 31, 37] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation changes the scope of the privacy pledge and needs corrections to the heading and the statement about what never influences the strength of a conclusion.

- **F16** (major, segment 17): “赞助与资助” turns “Sponsors” into the activity of sponsoring and leaves two near-synonyms. The English distinguishes the sponsors from the funding.  
  Proposed fix: 赞助者与经费资助
- **F17** (major, segment 31): “在政治上方便” reads as practical convenience rather than political expediency.  
  Proposed fix: Replace “在政治上方便” with “在政治上有利”.
- **F18** (critical, segment 31): “很可能引起关注” reads as “very likely to draw attention.” That raises the likelihood threshold in a pledge that also applies when attention is simply likely.  
  Proposed fix: Replace “很可能引起关注” with “有较大可能引起关注”.
- **F19** (critical, segment 37): “私营公司” describes private ownership, whereas “上市公司” describes listing status. The pair does not preserve the English distinction between private and public companies, changing which companies the pledge protects and which may be named.  
  Proposed fix: Replace “私营公司” with “非公众公司” and “上市公司可以依据其自身的公开披露被点名” with “我们可以依据公众公司自行公开披露的信息提及其名称”.
- **F20** (critical, segment 37): “识别私人个人、私营公司或任何人未公开的地址” reads as a promise not to recognize or detect them, rather than a promise not to disclose identities or unpublished addresses. “私人个人” also obscures the reference to individuals.  
  Proposed fix: 我们从不披露个人或非公众公司的身份，也不披露任何人未公开的区块链地址。

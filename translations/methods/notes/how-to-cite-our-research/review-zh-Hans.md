# Translation review: /zh/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `323b19e3b6ab3a88a0cf476529f8526de507882a8203cacdc96339d48f0c14e8`; 7064 tokens in, 3880 out; about $0.03.

## Verdict

Only after the fixes below. The translation misstates what the citation key encodes, obscures two rounding findings, and does not clearly preserve the distinctions between a prior test design and prior approval, between contradictory evidence and overturning a finding, or between adversarial review and journal peer review.

## Findings

- **F1** (major, segment 2): “要写一项比特币研究？” asks whether the reader is writing a Bitcoin study, rather than writing about one.  
  Proposed fix: 正在撰写与某项比特币研究有关的文章？
- **F2** (critical, segment 16): “1 和 v10，表示版本1.0” reads as though both components indicate the version. The 1 is the study number; only v10 indicates version 1.0.  
  Proposed fix: 这个引用键包含研究编号和版本（1 是研究编号，v10 表示版本 1.0）
- **F3** (major, segment 22): “比特币取整的下降” does not make clear what decreased. F2 concerns how often amounts expressed in bitcoin have a round value, not a reduction in the size of a rounding operation.  
  Proposed fix: 在第1项研究中，发现 F2 指出，以比特币为单位衡量时，金额呈现取整特征的情况变少了，见 <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">#finding-F2</a>。
- **F4** (critical, segment 23): “没有事先确认设计” can mean that the design was not approved or confirmed beforehand. The English says that no confirmation test had been designed in advance.  
  Proposed fix: <b>探索性</b>发现是在没有预先设计确认检验的情况下注意到或研究的。
- **F5** (critical, segment 24): “被推翻” and “推翻了该发现” turn contradiction into definitive overturning. The English does not claim that contradictory evidence settles the matter.  
  Proposed fix: Use “与后续证据不符” in the status list and “得出了与该发现相矛盾的结果” in the sentence describing what a later study did.
- **F6** (major, segment 24): “复制” can mean copying the finding. “Replicates” means that a later study reproduces the result.  
  Proposed fix: Replace “复制” with “复现”.
- **F7** (critical, segment 32): “以整美元出现的频率高于以10,000 sats为步长的整数” compares a frequency with integers rather than with another frequency. “整美元” also narrows the dollar-side criterion to exact whole-dollar amounts, which the English does not specify.  
  Proposed fix: 第1项研究发现，小额输出的金额按美元衡量时呈现取整特征的频率，高于以10,000 sats为步长衡量时的频率，但并不高于以1,000 sats为步长衡量时的频率。
- **F8** (critical, segment 33): “它们不是期刊的同行评审” can read as saying that the studies themselves are not peer review. It does not clearly state the disclosure that adversarial review is not journal peer review and that citations must not imply the studies underwent journal peer review.  
  Proposed fix: 这类审查不属于期刊同行评审，引用时也不应暗示这些研究经过了期刊同行评审。

## Could not verify

- The BibTeX entries referenced in segments 15 and 19 and the Python snippet and its output referenced in segments 25–26 were not supplied, so their preservation could not be checked.

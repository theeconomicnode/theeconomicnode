# Translation review: /zh/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `ce546b10e43de33f14bbfdcb6b74b0d116234f73e2dda6fe47f0bb4fe39f3b23`; 8890 tokens in, 3445 out; about $0.03.

## Verdict

Only after the fixes below. The translation should make clear how the citation-file addresses are formed, how dataset versions relate to study versions, and what the “contradicted” status means.

## Findings

- **F1** (major, segment 15): “放在研究页面所在的目录下，地址分别为” describes a directory location but leaves out the practical point that the file URLs follow a predictable pattern for each study.  
  Proposed fix: 这两个文件都与研究页面放在一起，网址遵循固定格式，分别为 <code>/research/&lt;study&gt;/cite.bib</code> 和 <code>/research/&lt;study&gt;/cite.ris</code>。
- **F2** (major, segment 20): “数据集的版本与研究的版本一致” can be read as saying the version identifiers are identical. The English says dataset versions follow study versions, not that the identifiers must match.  
  Proposed fix: 数据集的版本与研究版本相对应：
- **F3** (major, segment 24): “与证据相矛盾” can be read as a judgment about the evidence as a whole. “Contradicted” is a status that can be assigned when a later study contradicts the finding.  
  Proposed fix: 发现的<b>状态</b>（得到支持、有所限定、受到反驳等）与研究的版本不同。

## Could not verify

- The BibTeX examples referred to in segments 15 and 19 and the Python example and its output referred to in segments 25–26 were not supplied.

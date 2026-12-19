# Translation review: /zh/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `356da0d5693fb69f0d50d9cf723d7d612f2bfd833a4c77d4ad741142f092abe2`; 9119 tokens in, 3022 out; about $0.02.

## Verdict

Only after the fixes below. The translation changes what finding F2 measures and is less precise about what is archived, how citation errors are corrected, and what the guide covers.

## Findings

- **F1** (critical, segment 23): “比特币整数取整的减少” adds an integer-rounding operation. The finding concerns amounts expressed in bitcoin appearing as round amounts less often, not amounts being rounded to integers.  
  Proposed fix: 在该研究中，按比特币表示的金额呈整额的情况有所减少，这是其中一项有编号的发现，可通过<a href="/research/does-anyone-price-in-bitcoin/#finding-F2">该发现的专属链接</a>查看。
- **F2** (major, segment 31): “数据下载……保存到” names the act of downloading rather than the downloadable data, obscuring what is archived.  
  Proposed fix: 无论是否已有 DOI，每项研究发表后，其研究页面、研究材料页面、供下载的数据和代码文件都会保存到 <a href="https://web.archive.org/">Internet Archive</a>，公开代码库则会发送到 <a href="https://www.softwareheritage.org/">Software Heritage</a>。
- **F3** (major, segment 37): “会按与其他更正相同的方式处理” says the issue will be handled but does not clearly say that citation errors or omissions will be corrected.  
  Proposed fix: 如果某个引用文件有误或有遗漏，请<a href="/contact/">告诉我们</a>：我们会像更正其他问题一样，更正引用方式中的错误或遗漏。
- **F4** (major, segment 40): “重复使用我们研究成果” suggests repeated use of the results. The label describes a guide to reusing the research in other work, not just its results.  
  Proposed fix: <span class="badge b-guide">指南</span> 介绍如何在其他工作中使用我们的研究，并非实证发现

## Could not verify

- The BibTeX excerpt introduced in segment 16, the dataset citation entry introduced in segment 20, and the Python snippet and its output introduced in segments 26–27 were not supplied.

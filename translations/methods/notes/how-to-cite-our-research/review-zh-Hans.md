# Translation review: /zh/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `4b2ee302dc43fcfc0a43a3266843f9bdfb00656e89d543f6ea5a0b17ce2bcefc`; 7310 tokens in, 4405 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish the decline in bitcoin rounding from a decline in whole-BTC amounts, preserve the scope of the finding-status label, and clarify several instructions about citation files and archived material.

## Findings

- **F1** (major, segment 9): “早期版本” can mean versions from the study’s early stages. “The earlier versions” means all versions that precede the new one, including intermediate versions.  
  Proposed fix: 此前的版本仍可获取，并附有一份注明日期的说明，写明改了什么以及为什么改
- **F2** (major, segment 15): “都位于研究旁边一个可预测的地址” suggests that the two files share one address and does not clearly explain that each has its own predictable URL alongside the study page.  
  Proposed fix: 这两个文件都放在研究页面所在的目录下，地址分别为 <code>/research/&lt;study&gt;/cite.bib</code> 和 <code>/research/&lt;study&gt;/cite.ris</code>。
- **F3** (major, segment 16): “把该文件加入你的参考文献” can be read as an instruction to list the BibTeX file itself as a reference. The file supplies the bibliography entry, and the command cites the study.  
  Proposed fix: 把该文件添加为参考文献的数据源，再用 <code>\cite{economicnode1v10}</code> 引用该研究。
- **F4** (critical, segment 22): “以比特币计为整额的金额出现得越来越少” can be read as saying that whole-BTC amounts became progressively less frequent. The English identifies a decline in bitcoin rounding without specifying whole-BTC amounts or a progressive trend.  
  Proposed fix: 在第1项研究中，以比特币为单位衡量时，金额呈现整额特征的情况有所减少。这是发现 F2，见 <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">#finding-F2</a>。
- **F5** (critical, segment 24): “与后续证据不符” makes later evidence part of the definition of “contradicted” and can imply mere failure to match. The label itself denotes a contradiction; how a later study can change the status is explained separately.  
  Proposed fix: （得到支持、有所限定、有证据与之相矛盾等）
- **F6** (major, segment 30): “数据下载” can be read as a download link or page. The English lists the downloadable data itself among the material saved to the Internet Archive.  
  Proposed fix: 每项已发布研究的页面、研究材料页面、可下载的数据和代码文件都会在发布后保存到 <a href="https://web.archive.org/">Internet Archive</a>
- **F7** (major, segment 36): “关于如何引用我们的更正，会像其他任何更正一样处理” says that corrections are processed, but does not clearly say that errors in the citation information are actually fixed.  
  Proposed fix: 如果某个引用文件有误或缺少内容，请<a href="/contact/">告诉我们</a>：我们提供的引用信息如有错误，也会像其他错误一样予以更正。

## Could not verify

- The actual BibTeX and dataset citation entries introduced in segments 15 and 19 were not supplied.
- The five-line Python example and its printed output introduced in segments 25 and 26 were not supplied.

# Translation review: /zh/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `bf66bf41ddda2046bf6db5ad44d5faeca974bce577acf881d19940d8916ffac3`; 16375 tokens in, 6035 out; about $0.09.

## Verdict

Only after the fixes below. The translation misidentifies part of the citation key, changes what the rounding finding refers to, and replaces the official English title in the guide’s own citation. Several instructions also need clarification so readers can distinguish quoting from citing and identify what to preserve or include in a citation.

## Findings

- **F1** (major, segment 1): “引用或引述” reads as two near-synonyms in the standalone title. It does not clearly distinguish quoting the study’s words from citing it as a source.  
  Proposed fix: 如何摘引我们某项研究的原文，或注明该研究的出处？
- **F2** (major, segment 2): In this standalone description, “某个编号发现” does not clearly say that the finding has a number, and “发现链接” can be read as ‘discover links’ rather than ‘links to findings.’  
  Proposed fix: 正在写关于某项比特币研究的内容？这里说明如何引用该研究、研究数据或某条带编号的发现，并提供可直接复制的参考文献条目、BibTeX 和 RIS 文件，以及各项发现的链接。
- **F3** (major, segment 4): “引用或引述” obscures the heading’s distinction between quoting the original wording and citing the source.  
  Proposed fix: 如何摘引我们某项研究的原文，或注明该研究的出处？
- **F4** (major, segment 10): “三步即可” drops the instruction that these are three taps, and “打开文章之后的” makes the location sound like a sequence of actions rather than a section below the article.  
  Proposed fix: 试着点按三次：展开、选择格式、复制。在任何研究页面上，先展开正文下方的 <b>Cite this study</b>［引用本研究］，再选择一种格式（简单格式、APA 或 Chicago），然后点按复制按钮。将复制的引用粘贴到你的文档中。
- **F5** (major, segment 13): “作为机构书写，绝不作为个人书写” can be read as saying who does the writing. The instruction is about how to list the author in a citation.  
  Proposed fix: 作者一律写作“The Economic Node”，在引用中列为机构作者，而非个人作者。
- **F6** (critical, segment 19): “1 和 v14 表示版本 1.4” assigns both parts of the key to the version. The 1 identifies the study; v14 identifies version 1.4.  
  Proposed fix: 引用键包含研究编号和版本标识（1 是研究编号，v14 表示版本 1.4）
- **F7** (critical, segment 25): “比特币整数取整的减少” suggests that amounts were rounded to whole bitcoins, or that a rounding operation was performed less often. The English describes a decline in how often amounts were round when expressed in bitcoin.  
  Proposed fix: 在那项研究中，金额按比特币计为整额的情况减少，是带编号的发现之一，可通过<a href="/research/does-anyone-price-in-bitcoin/#finding-F2">该发现的专属链接</a>查看。
- **F8** (major, segment 28): “研究的"没有表明"一行” reads like a fragment or a literal label. It does not clearly identify the line that says what the study does not show.  
  Proposed fix: 另外还有说明该研究没有表明什么的那一行。
- **F9** (major, segment 30): “同时引用"没有表明"那一行” leaves unclear that the reader should quote the line explaining what the study does not show, not the words “没有表明.”  
  Proposed fix: 如果你引用一个数字，最简单的办法是同时引用说明该研究没有表明什么的那一行，以免读者从这个数字中得出超出研究证据支持范围的结论。
- **F10** (major, segment 33): “数据下载” can refer to the download action or link. The English lists the downloadable data itself among the materials archived.  
  Proposed fix: 每项已发表研究的页面、研究材料页面、可下载的数据和代码文件
- **F11** (major, segment 35): “10,000 sats” uses the unit for the first time without the required explanation, leaving general readers unable to place the two increments being compared.  
  Proposed fix: 该研究发现，小额输出中，金额按美元计为整额的比例，高于金额为 10,000 sats 整数倍的比例（一个 sat 等于一亿分之一比特币），但并不高于金额为 1,000 sats 整数倍的比例。
- **F12** (major, segment 39): “出处说明” tells readers to retain the chart’s source, but a source note need not credit its creator or publisher. The English says to retain the credit attached to the chart.  
  Proposed fix: 嵌入图表并保留随图附带的署名信息
- **F13** (major, segment 55): The copy-ready citation replaces the guide’s official English title with “如何引用或引述我们的一项研究？”. A citation to a TEN page must retain its exact English title and add the Chinese translation in square brackets.  
  Proposed fix: The Economic Node (2026). How do you quote or cite one of our studies? [如何摘引我们某项研究的原文，或注明该研究的出处？]. 指南. https://theeconomicnode.com/methods/notes/how-to-cite-our-research/

## Could not verify

- The exact Chinese title and citation-section label displayed on the linked study page, or the wording of the limitation line in its facts file; those materials were not supplied.
- The BibTeX excerpt, the five-line Python example, and its output are referenced but not included in the supplied segments.

## Minimal-diff review, 2026-12-28

Segments [10, 19, 25, 35] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Publish only after the fixes below. The wording in segments 25 and 35 can make readers mistake round amounts for whole BTC or whole US dollars, changing what the cited findings appear to measure.

- **F14** (major, segment 10): “演示” suggests a demonstration and does not clearly cover talks or slide presentations, both of which fall under “presentation” here.  
  Proposed fix: Replace “文章、报告、演示或帖子” with “文章、报告、演讲、演示文稿或帖子”.
- **F15** (critical, segment 25): “金额按比特币计为整额的情况减少” can be read as a decline in amounts equal to a whole number of BTC. The finding is about round amounts in bitcoin terms, not specifically whole BTC.  
  Proposed fix: Replace “金额按比特币计为整额的情况减少” with “以比特币计量时，金额落在整档上的情况减少”.
- **F16** (critical, segment 35): “按美元计为整额” suggests a whole-dollar test. The English compares how often amounts are round in dollar terms with how often they fall on each of two specified sat grids; it does not specify a whole-dollar test.  
  Proposed fix: 该研究发现，小额输出的金额以美元计落在整档上的比例，高于金额为 10,000 sats（一个 sat 是一亿分之一比特币）整数倍的比例，但并不高于金额为 1,000 sats 整数倍的比例。

## Minimal-diff review, 2026-12-30

Segments [19] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below. The translation needs to distinguish the study number from the version identifier.

- **F17** (critical, segment 19): “1 和 v16 表示 1.6 版” makes both “1” and “v16” sound like version identifiers. In the English, “1” is the study number, and only “v16” denotes version 1.6.  
  Proposed fix: 该引用键包含研究编号和版本标识（研究编号为 1，v16 表示 1.6 版）

## Minimal-diff review, 2026-12-31

Segments [10, 19, 25, 35] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation adds a separate use case in segment 10 and misstates what the two parts of the citation key mean in segment 19.

- **F18** (major, segment 10): “演讲、演示文稿” turns the single source item “presentation” into two distinct formats, adding speeches as a separate use case.  
  Proposed fix: 如果你在文章、报告、演示文稿或帖子中使用了某项发现，引用能让读者追溯到相应的证据。
- **F19** (critical, segment 19): “1 和 v16 表示 1.6 版” says that both parts of the key denote the version. The English identifies “1” as the study number and “v16” as the code for version 1.6.  
  Proposed fix: 该键包含研究编号和版本（1 是研究编号，v16 对应 1.6 版），因此后续版本会得到不同的键，旧的引用不会悄悄指向新的数字。

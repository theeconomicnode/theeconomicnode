# Translation review: /zh/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `b374a67d5668af4d54a542a65d2a0ba90a44112c7a0766239ebf400d8dffb28c`; 6787 tokens in, 6172 out; about $0.04.

## Verdict

仅在完成下列修正后，才适合标注为译文发布。现稿把临床试验的入组条件译成了招募条件，改变了一条参考文献的刊期，也缩窄了对尚未展示事项的说明。

## Findings

- **F1** (major, segment 5): “具体写明”只表示会写得具体，没有充分传达“exactly how”所要求的精确程度。  
  Proposed fix: 我们会写明判定该结果的确切方式
- **F2** (minor, segment 9): “一天中所处的小时”没有说明什么“所处”，也不自然。原文指按一天中的小时段划分数据。  
  Proposed fix: 按年份、输出大小、一天中的小时段或 script 类型拆分数据
- **F3** (critical, segment 10): “在招募患者之前”把登记期限提前到了招募开始前。原文的“before they enrol patients”指患者入组前，不是招募开始前。  
  Proposed fix: 自 2005 年起，主要医学期刊要求临床试验在首位患者入组前完成登记 [2]。
- **F4** (minor, segment 10): “顶级期刊”比“leading journals”更强调最高层级；“研究被重复”也没有自然地表达对研究进行复现。  
  Proposed fix: 对主要期刊上发表的 100 项研究进行复现时
- **F5** (major, segment 10): 两处“显著结果”都没有明确指出 97% 和 36% 所对应的是达到统计显著性的结果，而非效果明显或重要的结果。  
  Proposed fix: 97% 的原始研究报告了具有统计显著性的结果，而复现研究中只有 36% 报告了这样的结果 [3, 4]。
- **F6** (critical, segment 36): “尚未得到外部验证”把“Not yet demonstrated”缩窄为外部验证的状态。原文说的是尚未展示这套程序在已发表研究中的实施情况；外部人员尚不能核查是随后说明的原因。  
  Proposed fix: <b>尚未展示：</b>
- **F7** (minor, segment 36): “一份关于是否严格遵循方案的声明，并列出任何偏离之处”可读成研究另行列出偏离，而原文明确要求在声明中列出。  
  Proposed fix: 每项研究都将附上其方案、证明文件和一份声明。声明将说明是否完全遵循了方案，并逐一列出任何偏离。
- **F8** (minor, segment 38): “2026 年 12 月 10 日”不符合术语表规定的中文日期格式。  
  Proposed fix: <b>2026年12月10日更新：</b>
- **F9** (minor, segment 38): 本站研究的译名用了“（《……》）”，而术语表要求在英文标题后用方括号附上译名。  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [有人用比特币定价吗？]
- **F10** (minor, segment 38): “两个证明文件”只写了数量，没有明确体现“both”所指的一对证明文件均已发布；末尾“进行核验”也省略了“them”所指的文件。  
  Proposed fix: 现已发布，并附有确认方案、该方案的修订以及各自的证明文件，因此任何人都可以对照比特币核验这些文件。
- **F11** (critical, segment 40): “2000 年 2 月（一、二月合刊）”把“January–February 2000”这一刊期改成了 2 月，并擅自加上了“合刊”的说明。  
  Proposed fix: <i>NLM Technical Bulletin</i>，2000年1月至2月。
- **F12** (critical, segment 41): “开始招募受试者”把 2005 年 7 月 1 日这一适用界线系于开始招募，而原文系于开始入组。日期中的空格也不符合术语表格式。  
  Proposed fix: 该要求适用于首位受试者在2005年7月1日当天或之后入组的试验。

## Could not verify

- 第 24 至 25 段提到了两条 OpenTimestamps 命令，但所给片段没有包含命令本身，无法核对代码及其顺序。

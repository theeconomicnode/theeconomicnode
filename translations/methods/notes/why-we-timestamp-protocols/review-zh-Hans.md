# Translation review: /zh/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `b374a67d5668af4d54a542a65d2a0ba90a44112c7a0766239ebf400d8dffb28c`; 6787 tokens in, 7288 out; about $0.04.

## Verdict

Only after the fixes below. The translation changes the registration cutoff from enrollment to recruitment, narrows the label for what has not yet been demonstrated, and misstates a reference’s date range.

## Findings

- **F1** (minor, segment 1): “所用的检验” means “the tests used” rather than “our tests.”  
  Proposed fix: 为什么要在查看结果之前为我们的检验加盖时间戳
- **F2** (minor, segment 4): “所用的检验” again replaces “our tests” with “the tests used.”  
  Proposed fix: 为什么要在查看结果之前为我们的检验加盖时间戳
- **F3** (critical, segment 5): “具体写明” conveys that the authors give specifics, but not the full force of “exactly how” the result will be judged.  
  Proposed fix: 我们会写明判定该结果的确切方式
- **F4** (minor, segment 9): “一天中所处的小时” is a literal construction that obscures the grouping by hour of the day.  
  Proposed fix: 按年份、输出大小、一天中的小时段或 script 类型拆分数据
- **F5** (minor, segment 10): “标准防线” is a mechanical rendering of “the standard defence” in this research context.  
  Proposed fix: 预注册是实证研究中防范这一问题的标准做法：
- **F6** (critical, segment 10): “在招募患者之前” shifts the registration cutoff to recruitment. The English says registration is required before patients are enrolled.  
  Proposed fix: 自 2005 年起，一流医学期刊要求临床试验在纳入患者之前完成登记 [2]。
- **F7** (minor, segment 10): The two occurrences of “leading” are translated inconsistently as “主要” and “顶级”: the former means main, while the latter denotes the very top tier. “研究被重复” also reads like duplication rather than a replication study.  
  Proposed fix: Use “一流医学期刊” for “leading medical journals” and revise the replication clause to: “在对一流期刊发表的 100 项研究开展复现研究时，原始研究中有 97% 报告了显著结果，而复现研究中只有 36% 报告了显著结果 [3, 4]。”
- **F8** (critical, segment 36): “尚未得到外部验证” narrows “Not yet demonstrated” to a lack of external verification. The English label states the broader limitation; the following text explains what outsiders have not yet been able to check.  
  Proposed fix: <b>尚未证实：</b>
- **F9** (minor, segment 38): “2026 年 12 月 10 日” does not follow the glossary’s unspaced Chinese date format.  
  Proposed fix: <b>2026年12月10日更新：</b>
- **F10** (minor, segment 38): The cited study’s translated title appears in “（《…》）” rather than in square brackets as required for the project’s own pages.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [有人用比特币定价吗？]
- **F11** (minor, segment 38): “两个证明文件” gives the count but does not explicitly convey that both files in the pair were published.  
  Proposed fix: 现已发布，并附有确认方案及其修订，两份证明文件也均已随研究发布
- **F12** (critical, segment 40): “2000 年 2 月（一、二月合刊）” turns the January–February 2000 reference date into a February publication date and adds a claim that it was a combined issue.  
  Proposed fix: <i>NLM Technical Bulletin</i>，2000年1月至2月。
- **F13** (critical, segment 41): “开始招募受试者” makes the date cutoff apply to the start of recruitment, not the start of enrollment.  
  Proposed fix: 该要求适用于在2005年7月1日当天或之后开始纳入受试者的试验。
- **F14** (minor, segment 41): “2005 年 7 月 1 日” does not follow the glossary’s unspaced Chinese date format.  
  Proposed fix: 2005年7月1日
- **F15** (minor, segment 56): The bracketed title repeats “所用的检验” in place of “our tests.” It should match the corrected translation in segments 1 and 4.  
  Proposed fix: Why we timestamp our tests before looking at the results [为什么要在查看结果之前为我们的检验加盖时间戳]

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not supplied, so their exact preservation could not be checked.

# Translation review: /zh/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `20f20a1f190b41af03dd529e1a0422d7541b8d58ab157764754f41ec36c04ec9`; 5678 tokens in, 8123 out; about $0.05.

## Verdict

Only after the fixes below. The main issues are the description of how tests are selected, the one-use limit on confirming data, and the distinction between making outside checks possible and having those checks carried out.

## Findings

- **F1** (minor, segment 1): “为什么在查看结果之前为检验加盖时间戳” leaves out both the project's role and the fact that these are its tests. It also differs from the heading in segment 4.  
  Proposed fix: 我们为什么在查看结果之前为所用的检验加盖时间戳
- **F2** (minor, segment 4): “为检验” leaves “our tests” implicit. Use the same wording as the page title and the translated title in the citation.  
  Proposed fix: 我们为什么在查看结果之前为所用的检验加盖时间戳
- **F3** (major, segment 5): “规律” can imply an established regularity. The English says only that a pattern was found in the data.  
  Proposed fix: 在数据中发现的模式，几乎总能在事后找到解释。
- **F4** (major, segment 5): “准确写下评判方式” puts the emphasis on writing the procedure down accurately. The English says the document specifies exactly how the result will be judged.  
  Proposed fix: 我们会具体写明将如何判定该结果
- **F5** (minor, segment 7): “不带结果类型” sounds mechanical for a publication label, and “不计为研究” can sound as though the note is not considered research at all. The English says it is not counted as one study.  
  Proposed fix: 不标注结果类型，也不计作一项研究。
- **F6** (major, segment 9): “输出规模” can suggest the scale of output in aggregate. “Output size” is a property of an individual output; the English does not specify a unit.  
  Proposed fix: 按年份、输出大小、一天中所处的小时或 script 类型拆分数据
- **F7** (major, segment 9): “一天中的时段” could mean morning, afternoon, or another broader period. The English groups by hour of the day.  
  Proposed fix: 一天中所处的小时
- **F8** (minor, segment 9): “脚本类型” translates “script,” which the glossary requires to remain in English.  
  Proposed fix: script 类型
- **F9** (minor, segment 9): “总会有某些东西看起来令人意外” reads like a literal rendering of “something” rather than natural Chinese about what appears in the data.  
  Proposed fix: 总会有些现象看起来出人意料。
- **F10** (major, segment 9): “时间窗口” restricts “window” to time, and “对照组” suggests a control group rather than any group chosen for comparison. “规律” can also make an apparent pattern sound established, while “在无意中” does not make the English's “even without meaning to” contrast explicit.  
  Proposed fix: 如果等到能看到结果后才选择检验，即使不是有意为之，也很容易挑出让某种模式显得最强的分析窗口、阈值或比较组。
- **F11** (major, segment 10): “已发表结果未能被重复” sounds as though the results themselves were to be repeated. The English says subsequent research failed to reproduce them.  
  Proposed fix: 在许多已发表的结果未能重现之后，心理学界也广泛采用了预注册。
- **F12** (minor, segment 12): “它固定了” reads like a completed action and is an unnatural lead-in to a list of what every confirmation protocol specifies.  
  Proposed fix: 每项研究都有一份确认方案。方案预先确定以下内容：
- **F13** (major, segment 14): “确切的数据” does not clearly convey that the protocol specifies exactly which data to use. “观察值” suggests a measured value, whereas the English asks what counts as one observation.  
  Proposed fix: 对所用数据的确切界定：区块范围、什么算作一个观测单位，以及排除哪些内容；
- **F14** (minor, segment 17): “在那里看到的任何东西” is a literal rendering that leaves the reference to the separate data unnecessarily vague.  
  Proposed fix: 早期探索使用单独的数据；从这些数据中看到的任何现象都被视为候选观察，而不是发现。
- **F15** (critical, segment 17): In “确认数据只按书面方案使用一次,” “只” can be read as limiting use under the written protocol rather than limiting total use. The English places an unconditional one-use limit on the confirming data.  
  Proposed fix: 确认数据只使用一次，使用时遵循书面方案。
- **F16** (major, segment 20): “不会透露任何内容” can mean that the hash does not disclose the contents themselves. The English says it reveals nothing about the contents.  
  Proposed fix: 而哈希不会透露关于文件内容的任何信息。
- **F17** (minor, segment 22): “小小的证明文件” uses a colloquial diminutive where the English neutrally describes file size.  
  Proposed fix: 一个体积较小的证明文件（<code>.ots</code>）
- **F18** (major, segment 23): “最迟在那个区块时” does not clearly express the time bound. The reference is to when that block was produced.  
  Proposed fix: 该文件最迟在该区块产生时就已存在。
- **F19** (minor, segment 25): “由哪个比特币区块为其作证” reads like literal courtroom language and leaves the referent of “其” less clear than necessary.  
  Proposed fix: 第一条输出指纹；第二条确认哪个比特币区块为该指纹提供证明。
- **F20** (major, segment 29): “这份记录是我们自己保存的” describes who stores the log. The limitation in the English is that the log is the project's own account of what was examined and when.  
  Proposed fix: 但这只是我们自己的记录。
- **F21** (major, segment 30): “结果理想的那一份” adds a judgment that the results were desirable. The English says only that someone might release the protocol that worked.  
  Proposed fix: 有人可以为几份方案加盖时间戳，只公布奏效的那一份。
- **F22** (major, segment 30): “无效、范围更窄和无定论的结果” shortens the fixed label “无效结果” to “无效,” which can make a null result sound like an invalid result.  
  Proposed fix: 我们的防线是承诺在<a href="/research/">研究登记册</a>中公布无效结果、范围更窄的结果和无定论的结果，并随每项研究一起公布其方案。
- **F23** (major, segment 31): “检验本身设计得好” narrows “the tests were good ones” to design quality alone. Poor design is the example in the next sentence, not the limit of the qualification.  
  Proposed fix: <b>所用的检验本身是恰当的。</b>
- **F24** (minor, segment 31): “这正是技术审查和独立质疑的作用” makes the preceding statement sound like the effect of review. The English identifies the purpose of review and challenge.  
  Proposed fix: 技术审查和独立质疑正是为此而设。
- **F25** (minor, segment 33): “某个定义无法按照写下的方式计算” reads as though the definition itself is to be calculated. The problem is that the calculation cannot be performed as the definition is written.  
  Proposed fix: 比如，按某个定义的现有表述无法进行相应的计算。
- **F26** (major, segment 35): “已经需要修订” can read as a current need for a revision that is still pending. The English reports that an amendment was already needed and completed.  
  Proposed fix: 其中一份方案已经作过一次必要的修订；该修订单独成文并单独加盖时间戳，这两步同样都在查看任何确认结果之前完成。
- **F27** (critical, segment 36): “尚未证明” turns “not yet demonstrated” into a claim about proof. The limitation here is that the project has not yet demonstrated its procedure in a publication that outsiders can check.  
  Proposed fix: <b>尚未对外展示：</b>
- **F28** (major, segment 36): “它本应通过的检验” can imply that the result ought to have passed and did not. The English refers to the tests set for the result to pass, without implying failure.  
  Proposed fix: 也无法将已发表的结果与事先规定该结果须通过的检验进行比较。
- **F29** (critical, segment 36): “这将随第一项研究实现” can read as a promise that the checks will actually be carried out. The preceding English clause is about outsiders being able to make those checks.  
  Proposed fix: 第一项研究发表后，项目外的人就可以进行这些核查。
- **F30** (minor, segment 50): “[为什么我们在查看结果之前为检验加盖时间戳]” leaves “our tests” implicit and should match the corrected title. The English title should remain unchanged.  
  Proposed fix: Why we timestamp our tests before looking at the results [我们为什么在查看结果之前为所用的检验加盖时间戳].

## Could not verify

- Segment 9 does not specify whether “output size” means monetary amount or serialized byte size. The proposed wording leaves the measure unspecified.
- The two OpenTimestamps commands introduced in segment 24 and described in segment 25 are not included in the supplied segments, so their text and order could not be checked.

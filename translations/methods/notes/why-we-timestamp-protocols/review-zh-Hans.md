# Translation review: /zh/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `c1ebbabbe556c82fffb68cf4eb249113b26e2cd241f68edb904fa3fba0830b02`; 5759 tokens in, 5712 out; about $0.03.

## Verdict

仅在完成以下修订后，才可作为标明译文的版本发布。最重要的是明确三处小标题列出的是时间戳不能证明的命题，而不是项目作出的断言，并准确保留第36段对目前尚未展示的事项及其时间点的表述。

## Findings

- **F1** (minor, segment 1): “所用的检验”把“our tests”的归属关系改成了是否使用这些检验。  
  Proposed fix: 为什么要在查看结果之前为我们的检验加盖时间戳
- **F2** (minor, segment 4): 与第1段相同，“所用的检验”没有保留“our tests”的归属关系。  
  Proposed fix: 为什么要在查看结果之前为我们的检验加盖时间戳
- **F3** (minor, segment 5): “用于确认或否定”只说明数据的用途；原文说的是数据会确认或否定结果。“具体写明”也不如“exactly”明确强调判定方式须准确写下。  
  Proposed fix: 因此，在查看将确认或否定某个结果的数据之前，我们会确切写明如何判定该结果，并把该文件的数字指纹记录在比特币区块链上。
- **F4** (minor, segment 7): “没有结果类型”容易被读成没有可适用的结果类型；“carries no result type”说的是这篇说明不带结果类型标签。  
  Proposed fix: 它说明我们如何工作，不报告任何结果，也不标注结果类型，不计作一项研究。
- **F5** (minor, segment 9): “一天中所处的小时”生硬，且“所处”没有明确的主语；原文指按事件发生在一天中的哪个小时分组。  
  Proposed fix: 按年份、输出大小、一天中的时段（按小时划分）或 script 类型拆分数据，总会有些现象看起来出人意料。
- **F6** (minor, segment 24): “只需”额外强调了操作简便；原文只说明核验需要两条命令。  
  Proposed fix: 使用 OpenTimestamps 客户端核验一份证明需要执行两条命令：
- **F7** (critical, segment 29): “没有人提前看过。”写成了独立的肯定陈述。原文的“That nobody looked early”承接上段，列出的是时间戳无法证明的命题。  
  Proposed fix: <b>不能证明没有人提前看过。</b>
- **F8** (critical, segment 30): “我们公布了所有方案。”可被读成项目已经全部公布方案的断言；原文将此列为时间戳无法证明的命题。  
  Proposed fix: <b>不能证明我们公布了所有方案。</b>
- **F9** (critical, segment 31): “所用的检验本身是恰当的。”可被读成对检验质量的肯定；原文将此列为时间戳无法证明的命题。  
  Proposed fix: <b>不能证明所用的检验设计得当。</b>
- **F10** (major, segment 36): “尚未得到外部验证”把较宽泛的“Not yet demonstrated”限定为是否获得外部验证；原文是在下文才具体说明项目外的人还无法进行哪些核查。  
  Proposed fix: <b>尚未展示：</b>
- **F11** (major, segment 36): “第一项研究发表后，项目外的人就可以进行这些核查”把“with the first study”改成了发表之后，并把“That happens”明确解释为届时具备核查条件。原文未明确区分是核查届时发生，还是届时可以核查。  
  Proposed fix: 这要等到第一项研究发表时。
- **F12** (minor, segment 36): “是否严格遵循方案”侧重执行是否严格；“whether the protocol was followed exactly”明确问的是执行是否与方案完全一致。  
  Proposed fix: 每项研究都将包含其方案、证明文件，以及一份说明是否完全按方案执行的声明，并列出任何偏离之处。
- **F13** (minor, segment 50): 方括号内的译名同样以“所用的检验”代替了“our tests”的归属关系，应与修正后的页面标题一致。  
  Proposed fix: The Economic Node (2026). Why we timestamp our tests before looking at the results [为什么要在查看结果之前为我们的检验加盖时间戳]. 方法说明. https://theeconomicnode.com/methods/notes/why-we-timestamp-protocols/

## Could not verify

- 第24至25段提到的两条 OpenTimestamps 命令未随分段提供，无法核对命令文本是否原样保留。

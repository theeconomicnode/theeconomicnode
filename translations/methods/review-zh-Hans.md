# Translation review: /zh/methods/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-26; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `1b68ab4de37aad4cadc534407489917a5b2533153b91d9de3fc6cdc9d9683e34`; 17790 tokens in, 10239 out; about $0.07.

## Verdict

Only after the fixes below. The translation changes what some measurements count, what the evidence supports, and how several methodological and privacy rules apply.

## Findings

- **F1** (major, segment 2): “比特币的发现” can read as the discovery of Bitcoin itself. The standalone description is about testing research findings about Bitcoin.  
  Proposed fix: 我们如何检验关于比特币的研究发现：我们写下每项检验并加盖时间戳，由 AI 审查者设法找出检验的破绽，并公开数据、代码、质疑与更正。
- **F2** (critical, segment 5): The placement of “（即‘时间戳’）” can identify the proof or the public ledger itself as the timestamp. The disclosure is about whether the plan’s existence was timestamped on the public record before the run.  
  Proposed fix: 每项研究都会说明，是否也在执行检验之前将证明该计划已经存在的凭证记入比特币的公开账本，从而为计划加盖时间戳。
- **F3** (major, segment 6): “由别人” implies human reviewers even though the next sentence expressly says they are not people. “一并公布” also leaves out that the criticisms and responses are published with the study.  
  Proposed fix: <b>由其他审查者设法推翻研究。</b>这些审查者是 AI 模型，不是人；它们会设法推翻每项研究。我们会把它们的质疑和我们的回应随研究一并公布。
- **F4** (major, segment 8): The linked references give only “为什么我们在看结果之前先给检验加盖时间戳” and “在你自己的电脑上核查我们的结果”, dropping the English names used to identify the two guides.  
  Proposed fix: 想看一个例子？<a href="/methods/notes/why-we-timestamp-protocols/">Why we timestamp our tests before looking at the results</a>［为什么我们在查看结果之前给检验加盖时间戳］。想自己试试？<a href="/methods/notes/how-to-reproduce-a-study/">Check our results yourself, on your own computer</a>［在自己的电脑上核查我们的结果］。
- **F5** (major, segment 11): “把它驳倒” suggests disproving the question itself. The step is to challenge whether the question warrants investigation before proceeding.  
  Proposed fix: <b>选一个值得研究的问题，</b>并先试着论证为什么不必研究它。
- **F6** (major, segment 12): “计划的证明” can be read as proof that the plan is sound. What is recorded is evidence that the plan exists.  
  Proposed fix: <b>先写下检验，再运行，</b>并把证明该计划已经存在的凭证记录在比特币的公开账本上。
- **F7** (major, segment 17): “一项研究声称增加了什么” does not identify what is being added and can read as an increase in a quantity rather than a claimed research contribution.  
  Proposed fix: <a href="#adds">一项研究声称有何贡献</a>
- **F8** (major, segment 23): “把这个问题驳倒” makes this step sound like an attempt to falsify a claim. The bullet asks whether the question is worth pursuing at all.  
  Proposed fix: <b>质疑。</b>在着手之前，我们先试着论证为什么不必研究这个问题：问题是否问错了、是否缺乏研究价值，或是否已在别处得到回答？
- **F9** (critical, segment 26): “如果检验检测不到有意义的效应” can mean that the test did not find an effect. The reporting rule applies when the test lacks the sensitivity to detect an economically meaningful effect, not whenever it fails to find one.  
  Proposed fix: 如果检验的灵敏度不足以检测出在经济上有意义的最小效应，无效结果就报告为“无法确定”，绝不报告为“没有效应”。
- **F10** (critical, segment 26): “研究会事后补写” can imply that the locked plan is amended after the fact. The English says that the study reports the missing effect sizes afterwards and discloses that timing.  
  Proposed fix: 如果计划未列明这两个效应大小，研究会在事后报告这两个数值，并明确说明它们是事后给出的。
- **F11** (critical, segment 26): “它的结果只是……检验” conflates a result with the procedure that produced it and omits the fixed term for a check specified in advance on already explored data. “全新数据” also obscures the relevant distinction: whether the data had already been explored.  
  Proposed fix: 在这种情况下，结果来自对已探索过的数据所做的预先设定检验，而不是用此前未探索过的数据做的确认。
- **F12** (major, segment 28): “重新运行每项发现” treats the finding itself as something executable. The procedure is to recheck each finding by rerunning the analysis with other reasonable choices.  
  Proposed fix: 对于每项发现，我们都会采用原本也可以采用的其他合理方案重新分析数据，例如换用不同的时间窗口、样本、测量方法、数据汇总方式或缺失数据处理方式。
- **F13** (major, segment 30): “另一家开发者” uses a company classifier with “开发者”, making the disclosure unclear and implying that the developer must be a company.  
  Proposed fix: 每项研究都由来自另一开发方的一个 AI 模型审查。该模型会检查我们所发布版本的数据、代码和推理。
- **F14** (major, segment 33): “把对研究增加了什么的说法，削减到……” obscures what is being narrowed: the statement about the study’s contribution, not the research or its results.  
  Proposed fix: <b>贡献检查。</b>我们把完整的研究结果与既有研究进行比较，并将对本研究贡献的表述限定在结果和来源能够支持的范围内。
- **F15** (critical, segment 35): “成立” makes the label “supported” sound as though the claim has been established. The English label says that it has support.  
  Proposed fix: 将“成立”改为“得到支持”。
- **F16** (major, segment 36): “另一家开发者” again implies a company rather than simply a separate developer, making the source of the reviewing model less clear.  
  Proposed fix: 一个来自另一开发方的 AI 模型对我们的数据、代码和推理提出质疑。
- **F17** (critical, segment 39): “以美元为整数”“以比特币为整数” and “以美元为整数的金额” restrict round amounts to whole dollars or whole bitcoins. A round amount can be fractional in the named unit.  
  Proposed fix: 考察比特币网络上记录的小额金额，按美元还是按比特币表示时呈现为整额。按美元表示时呈现为整额的金额只是一条线索，并不证明商家定了这个价格，也可能有别的解释。
- **F18** (major, segment 40): “一个人在移动” suggests a person physically moving, while “人与人之间的易手” leaves unclear what changes hands. The distinction is between coin movement and a change of owner. The heading also omits Bitcoin and does not gloss the first use of “币”.  
  Proposed fix: <b>比特币的币（每枚是单独的一份比特币）发生转移，不一定意味着换了所有者。</b> … 同一所有者也可能在自己的钱包之间转移一枚币，所以这项研究报告的是币的转移情况，而不是所有者是否发生了变化。
- **F19** (major, segment 40): “统计币被花费的频率” omits the first-use gloss for “花费”, so readers can mistake the count for a measure of payments or purchases.  
  Proposed fix: 统计币被花费（即被转移，不一定用于支付）的频率。
- **F20** (critical, segment 41): “区块变慢” can suggest that individual blocks take longer to process or propagate. “两者同向变动” also asserts a direction of co-movement without defining whether the block variable is arrival frequency or time between arrivals. The English refers to blocks arriving less often and reports a historical association.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">When bitcoin blocks come slower, fees rise</a>［比特币区块到来的频率降低时，手续费上升］报告说，2016年至2024年间，区块到来的频率与手续费的变化存在关联。
- **F21** (major, segment 43): “脚本” replaces the fixed protocol term “script”. In this definition, the English term identifies the specific locking mechanism rather than a generic script.  
  Proposed fix: 比特币的公开账本记录的是<b>输出</b>：在某一时刻记录在比特币网络上的金额，每个输出都由一个条件（script）锁定。
- **F22** (major, segment 44): “每项研究还会用三种标签之一” can read as choosing one label for the entire study. The English assigns one of the three labels to each material claim.  
  Proposed fix: 每项研究还会逐一说明各项重要论断的依据，为每项论断标注以下三种标签之一：
- **F23** (critical, segment 46): “以美元为整数的金额” redefines the proxy as whole-dollar amounts rather than amounts that are round when expressed in dollars.  
  Proposed fix: <b>代理指标：</b>用来推断某种经济行为的间接测量，例如把按美元表示时呈现为整额的金额视为以美元定价的迹象。
- **F24** (major, segment 49): “外部数据明确推进了一个……问题” does not clearly state the condition for using outside data: it must help the research address a question about Bitcoin’s economy.  
  Proposed fix: 只有当外部数据明确有助于研究某个关于比特币经济的问题，并且其许可允许使用时，我们才会使用；我们绝不会用外部数据取代比特币作为研究对象。
- **F25** (critical, segment 49): “私营公司” distinguishes private-sector from state-owned companies, not privately held from publicly traded companies. It therefore changes which companies the non-identification rule protects. “被提及” also does not convey that eligible public companies can be named.  
  Proposed fix: 我们可以依据上市公司自行公开披露的信息指名提及这些公司。我们绝不指明非公众人士或非上市公司的身份，也绝不把任何人与其本人未公开的地址联系起来。
- **F26** (major, segment 50): “一项研究声称增加了什么” can read as asking what quantity the study increased, not what it claims to contribute.  
  Proposed fix: 一项研究声称有何贡献
- **F27** (major, segment 51): “这对既有工作增加了什么” suggests that the earlier work itself is being changed. The heading identifies what the current study contributes in relation to earlier work.  
  Proposed fix: 在方法部分的“本研究在既有工作基础上有何贡献”小节中，每项研究都会说明自己的贡献：
- **F28** (critical, segment 59): “新的文献影响到解释” can imply that the interpretation must actually change. The English requires a new version when new literature bears on the interpretation, even if the interpretation does not change.  
  Proposed fix: 每当一项发现、一个已发布的数字、一张图表或解释发生变化，或出现与该解释有关的新文献时，研究就会有一个<b>新版本</b>。
- **F29** (major, segment 60): “在其 Zenodo……存放处获得” makes the deposit sound like a storage location. The identifiers come from the study’s deposit in Zenodo, which is the open archive.  
  Proposed fix: 每项已发布的研究还会通过在开放研究档案库 <a href="https://zenodo.org/">Zenodo</a> 存档获得永久标识符（DOI）。这些标识符会显示在该研究的页面和引用文件中。
- **F30** (major, segment 62): After the two ways to participate, “它们也都列在……” naturally points to those two activities. The methods-notes register link indicates that the referenced items are the guides and methods notes.  
  Proposed fix: 这些指南和方法说明也都列在<a href="/research/#methods-notes">研究登记册</a>中。

## Could not verify

- The linked pages were not supplied, so I could not verify whether the guide link text in segment 8 is the canonical page title or check the exact localized headings and glossary labels referenced in segments 35 and 51.
- In segment 35, the English leaves it unclear whether “or its research outcome” means an additional kind of locked-plan label or an alternative to carrying such a label.

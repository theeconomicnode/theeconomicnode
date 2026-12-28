# Translation review: /zh/work-with-us/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-27; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `61077cd02847f2e9480314798c537cafd7819ef817e859ae4be8f95b303284a9`; 17576 tokens in, 8500 out; about $0.06.

## Verdict

Only after the fixes below. The translation blurs several research questions and measurements, and it changes or obscures commitments about deliverables, confidentiality and what clients can influence.

## Findings

- **F1** (major, segment 4): “链上发生着什么活动” introduces unexplained shorthand where the English refers directly to activity on Bitcoin. This is the first use of “链上” on the page.  
  Proposed fix: 比特币区块链（简称“链”）上有哪些活动
- **F2** (major, segment 5): “经范围说明约定” makes it unclear that using the client's confidential data requires agreement in the scope; the wording makes the scope document sound like the party granting permission.  
  Proposed fix: 我们依据链上证据研究这个问题。如果适合使用你自己的保密数据，且双方在工作范围中约定使用这些数据，我们也会使用这些数据。
- **F3** (major, segment 6): “按已发表的样子评估其结果” can sound like evaluating the way the results were presented. The English offers to assess the published result itself as an alternative to rebuilding or replicating.  
  Proposed fix: 如果无法获得作为分析依据的数据或方法，书面范围说明会明确我们是进行重建、进行复现，还是直接评估已发表的结果。
- **F4** (major, segment 7): “适合哪些人” points only to individuals, although the heading also introduces organizations as intended clients.  
  Proposed fix: 适合哪些个人和机构
- **F5** (major, segment 12): The first use of “花费” is unglossed. In a list alongside “手续费”, it reads as expenditure or purchases, not movement of bitcoin on the blockchain.  
  Proposed fix: 例如手续费、花费（指比特币在链上被转移，不一定是支付）、供应量或市场结构
- **F6** (major, segment 14): “看看我们如何与它们配合” does not clearly tell the reader that the link explains how the team can work with their existing data or metrics.  
  Proposed fix: <a href="/work-with-us/your-metrics/">了解我们如何利用这些数据或指标开展研究</a>
- **F7** (major, segment 19): “这些是一项原创调查的起始范围” reads as several aspects of one investigation's scope rather than alternative starting scopes for commissioned work.  
  Proposed fix: 以下是原创调查的几档起始工作范围。
- **F8** (major, segment 22): “支持的代码和数据” is ambiguous between materials that support the result and code or data that the service supports. The English promises the former as deliverables.  
  Proposed fix: 我们交付结果、对结果的解读、结果的局限，以及支撑结果的代码和数据。
- **F9** (major, segment 25): “矿工……会放慢吗” lacks the activity being slowed. Unlike the idiomatic English question, it does not clearly read on its own as a question about the pace of mining.  
  Proposed fix: <span class="who">研究人员</span>“矿工在挖矿难度重置前会放慢挖矿速度吗？”
- **F10** (critical, segment 26): “工作日” can mean official working days, which for mainland readers can exclude weekday holidays and include make-up working days on weekends. The English compares Monday through Friday with weekends.  
  Proposed fix: <span class="who">公司</span>“过去两年中，比特币手续费在周一至周五是否比周末更高？”
- **F11** (major, segment 30): “跨群体比较” suggests comparisons between groups of people. The English leaves the groups unspecified; they can be groups of observations.  
  Proposed fix: 一个需要多个分析步骤、对不同时期或不同分组进行比较，并开展敏感性检验的问题。
- **F12** (major, segment 33): “较大的比特币币” is an awkward double use of “币” and does not clearly say that a coin is larger because it contains more bitcoin.  
  Proposed fix: <span class="who">公司</span>“比特币中，金额较大的币（即一份独立的比特币）是否更可能由多密钥锁保护？这一情况是如何变化的？”
- **F13** (major, segment 34): “区块……到达得更慢” can be read as individual blocks taking longer to propagate. The question is about blocks arriving less frequently.  
  Proposed fix: <span class="who">分析师</span>“当比特币区块（一批批支付）之间的间隔变长时，无论是繁忙时期还是清淡时期，手续费都会上升吗？”
- **F14** (critical, segment 41): “整数美元数值” and “其他货币整数数值” substitute all whole-number values for round values, changing what the proposed study would compare. The glossary also specifies “金额” for “amount”.  
  Proposed fix: <span class="who">研究人员</span>“比特币金额换算成美元时，是否比换算成其他货币时更接近整额？”
- **F15** (critical, segment 42): “本可以覆盖下一次削减” suggests a missed opportunity. The English asks a counterfactual calculation: in how many past years would fees have offset the loss from the next subsidy cut?  
  Proposed fix: 如果按下一次削减的补贴量来算，过去有多少个年份的手续费会足以弥补这部分减少的补贴？
- **F16** (major, segment 43): “填满了” suggests that the blocks were full, rather than asking which transaction types occupied space in them. “付出的最多” also leaves unclear that the cost being compared is the fee for inclusion.  
  Proposed fix: <span class="who">开发者</span>“自 2017 年以来，哪些类型的交易占用了比特币的区块空间？哪些类型的交易为被收录到区块中支付的手续费最多？”
- **F17** (major, segment 46): In this standalone question, “较大的比特币币” does not clearly identify the comparison as the amount of bitcoin in each coin, and “密钥安排” is an unclear rendering of the locking configuration.  
  Proposed fix: <strong>“比特币中，金额较大的币是否更可能采用更复杂的密钥配置来锁定？这一情况如何随时间变化？”</strong>
- **F18** (critical, segment 47): “如何保管他们的资产” turns a limitation about directly measuring how people or institutions secure their bitcoin holdings into one about how they keep or manage assets generally.  
  Proposed fix: 因此，这项研究考察的是单枚币所含的比特币金额与锁定方式之间可观察到的关系，而不是直接衡量个人或机构如何保护所持比特币的安全。
- **F19** (critical, segment 49): “按比特币大小看” does not identify the size measure as the amount in each coin. “不足 0.01 比特币的币为 4.1%” can be read as saying that 4.1% of all coins fall below that size, rather than that 4.1% of coins in that size group had a multi-key lock.  
  Proposed fix: 按每枚币所含的比特币金额来看，使用多密钥锁的币所占的比例随金额上升，到约 1 比特币时趋于平稳。2020–22 年，金额为 0.1 至 1 比特币的币中，有 23.7% 使用了多密钥锁；金额不足 0.01 比特币的币中，这一比例为 4.1%。按美元计价，10,000–100,000 美元这一组的比例最高（2020–22 年为 28.9%）。
- **F20** (critical, segment 51): “较新的币类型” can mean newer categories of coins or newer cryptocurrencies. The limitation is about newer formats that can prevent some multisig locks from being visible in the blockchain record.  
  Proposed fix: 2023–25 年差距缩小，但较新的币格式可能使部分多重签名锁无法从链上识别，因此不能把这一变化解读为实测的多重签名使用率下降。
- **F21** (major, segment 54): “支持的代码” can mean supported code, rather than the code that supports the analysis and its results. This obscures a promised deliverable.  
  Proposed fix: 一份书面报告、支撑分析结果的代码，以及在工作范围中约定的数据摘录和来源。
- **F22** (critical, segment 55): “通话不会改变结论” says the call will not change the conclusion. The English states a constraint: the call cannot change it.  
  Proposed fix: 通话不能改变结论。
- **F23** (critical, segment 60): “创始人，会在这些条款中告知你姓名” makes the founder the person giving notice and leaves whose name is disclosed implicit. The terms identify the responsible founder to the client. “你的名字” also reads as a personal name, whereas the report does not name the client whether it is a person or an organization.  
  Proposed fix: 书面条款会写明负责与你合作的创始人的姓名。该姓名仅供你知晓，不对外公布。报告绝不会列出客户的姓名或名称，任何人（包括你）都不能改变我们的结论。
- **F24** (critical, segment 63): “公开说明自己委托了这项工作或引用了它” can make public disclosure the condition for both cases, as if publicly saying that one cited the work were required. Publicly citing it is itself enough for the confidentiality caveat to apply.  
  Proposed fix: 如果你公开说明这项工作是你委托的，或公开引用这项工作，我们就无法隐瞒你的参与。
- **F25** (major, segment 64): “客户私有数据” and “私有数据的工作” suggest ownership or proprietary status. The distinction here is whether the client data is non-public and confidential, regardless of ownership.  
  Proposed fix: Use “<strong>使用客户非公开数据的研究。</strong>” for the heading and “使用客户非公开数据的工作会单独界定范围并定价。” for the final sentence.
- **F26** (critical, segment 64): “适用哪种情形” and “不能更改这一情形” obscure the decision that is fixed before any data is accepted: which publication or confidentiality route applies, not the circumstances of the investigation.  
  Proposed fix: 我们会在接收任何数据之前确定适用哪种发表或保密安排，并将其写入书面范围说明。客户在看到研究发现后不能更改这一安排。
- **F27** (major, segment 67): “咨询服务不公开” can mean that the service is not publicly offered. The English says that individual advisory engagements are private.  
  Proposed fix: 每项咨询合作均以非公开方式进行，单独界定范围，并适用各自的条款。
- **F28** (major, segment 69): “是把比特币作为一个经济系统来做的独立研究” can read as making Bitcoin into an economic system rather than studying it as one.  
  Proposed fix: <strong>我们是谁。</strong>The Economic Node 独立研究比特币，将其作为一个经济系统来考察。
- **F29** (major, segment 97): “跨群体的比较” again suggests groups of people instead of leaving the analytical groups unspecified.  
  Proposed fix: 多个分析步骤、对不同时期或不同分组的比较，以及敏感性检验
- **F30** (critical, segment 104): “不为他人出具可供依赖的意见” replaces the specific disclaimer about signing an opinion with a broader statement about issuing one. It also shifts “for others” toward who the opinion is issued for, rather than who may rely on it.  
  Proposed fix: 我们不签署可供他人作为依据的意见，也不声称能够确定区块链未显示的链下活动。

## Could not verify

- Segment 6 does not specify exactly what “it” refers to in “rebuild it, replicate it”. The proposed wording leaves the object implicit rather than choosing one.

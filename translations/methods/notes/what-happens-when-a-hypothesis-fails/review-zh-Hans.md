# Translation review: /zh/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `ae8035851980616604e4020fd3e5ca564065ccdb0f794f1cad14117d93c54829`; 6208 tokens in, 6864 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish what the data show from broader claims, identify the quantities being compared, and preserve the distinctions between original tests, follow-up tests, and corrections.

## Findings

- **F1** (major, segment 2): “失败或范围更窄的预测” can describe predictions that were already narrower when made. The English describes predictions that turned out to hold only within a narrower scope.  
  Proposed fix: 我们的比特币研究如何处理未成立的预测或只在更窄范围内成立的预测：事先固定的判定规则、公布的无效结果和范围更窄的结论，以及这些做法为何重要。
- **F2** (critical, segment 5): “许多规律其实并不存在” asserts that the patterns do not exist. The English limits the statement to what is or is not present in Bitcoin’s data.  
  Proposed fix: 我们预期在比特币数据中看到的模式，有许多没有在数据中出现，或是出现的形式与预期不同。
- **F3** (major, segment 16): The citation gives only “大额比特币流动更快，但差距已经缩小”. The glossary requires the English title of an internal citation followed by the translation in square brackets.  
  Proposed fix: 研究 #9 <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [大额比特币流动更快，但差距已经缩小]</a>
- **F4** (major, segment 16): “第一个冻结检验” can be read as a test that was put on hold. Here “frozen” means that the test’s rules were fixed in advance.  
  Proposed fix: 这项研究的首项检验事先冻结了规则，并对比特币作出了同样的预测
- **F5** (critical, segment 16): “较小面额的币” carries the banknote analogy over as a claim about fixed denominations. The Bitcoin prediction compares coins by the amount of bitcoin they contain.  
  Proposed fix: 即金额较小的币会比金额较大的币更常被花费。
- **F6** (critical, segment 17): “两个假设都被报告为未得到支持，且方向相反” can read as saying the two hypotheses point in opposite directions. The observed direction was opposite to what each hypothesis predicted.  
  Proposed fix: 两个假设均被报告为未得到支持，观测到的方向都与各自预测的方向相反。
- **F7** (critical, segment 18): “大小差距” reads as a difference in the sizes of the coins themselves. The follow-up tests ask whether the observed gap between amount groups persists and whether that gap has changed over time.  
  Proposed fix: 在交易类型的构成保持不变时，按金额分档后观察到的差距是否依然存在（依然存在，但有所缩小）？这一差距是否随时间变化（自 2023 年以来已大幅缩小）？
- **F8** (major, segment 20): The citation gives only “有人用比特币定价吗？”. The glossary requires the English title of an internal citation followed by the translation in square brackets.  
  Proposed fix: 研究 #1 <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin? [有人用比特币定价吗？]</a>
- **F9** (critical, segment 20): “按美元计为整额” and “按比特币计为整额” can suggest that the amounts are rounded or assigned a round value. The study compares how often the observed amounts are already round when expressed in each currency, and the two thresholds are criteria for bitcoin roundness.  
  Proposed fix: 问的是：如今链上的小额金额，以美元表示时为整额的情况，是否比以比特币表示时为整额的情况更常见。答案取决于如何界定“以比特币表示时为整额”。如果只把 10,000 sats 的精确倍数算作比特币整额，那么在 2025 年的小额输出中，以美元表示时为整额的情况更常见。如果采用更细的比特币标准，把 1,000 sats 的倍数算作整额，那么以比特币表示时为整额的情况仍更常见。
- **F10** (critical, segment 23): “100+ BTC 币” does not clearly identify the measured group as coins with an amount of at least 100 BTC each.  
  Proposed fix: 在研究 #9 中，剔除金额最大的那些币后，金额为 100 BTC 及以上的币在 2020–22 年的周转率最多下降了 47.2%，而事先设定的门槛为 50%。
- **F11** (major, segment 23): “不是向上取整” suggests that the issue is ordinary rounding to an integer. The point is that the observed reduction was not rounded up to meet the pre-stated threshold.  
  Proposed fix: 该检验的结果被报告为“未得到支持”，并未把降幅向上凑到预设门槛。
- **F12** (major, segment 24): “而且它不是重新运行” leaves the referent of “它” unclear. The English distinguishes the correction file from output produced by rerunning the analysis.  
  Proposed fix: 原始输出原样公布，并另附一份更正文件说明这个错误；该文件并非重新运行分析所得的输出。
- **F13** (major, segment 25): “切分数据直到有结果” says the search stops when it yields any result. The English says it stops when a test passes.  
  Proposed fix: <b>反复切分数据，直到有检验通过。</b>
- **F14** (major, segment 25): “后续研究” can mean a separate study. The English says the new test is reported as a follow-up to the original test, not as the original test itself.  
  Proposed fix: 针对新问题另订方案，在开始检验前冻结，并写明探索阶段已经看到的情况；报告时将这项检验列为后续检验，而不是原来的检验。
- **F15** (critical, segment 28): “只展示了唯一一次尝试” can imply that only one attempt was made. The English says only one attempt was shown, leaving readers unable to tell whether there were others.  
  Proposed fix: 读者无法分辨，一项发现究竟经受住了多次尝试，还是只展示了一次尝试。

## Could not verify

Nothing listed.

# Translation review: /zh/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `7ca4eb304461fa1d94cadbc9d1300e29262042189491ae97c62da66b3b47d3c5`; 10068 tokens in, 4982 out; about $0.03.

## Verdict

Only after the fixes below. The translation changes how readers may understand the studies’ independence, what some measurements mean, and what the evidence can rule out.

## Findings

- **F1** (major, segment 19): “每项研究都可以单独阅读” says each study can be read separately. The English says each study stands on its own, so a later study does not depend on an earlier one as a proven step.  
  Proposed fix: <b>如何阅读一条路径。</b>编号只表示建议的阅读顺序，并不代表一系列环环相扣、已经证实的步骤。每项研究都独立成立。
- **F2** (major, segment 22): “面额有多大” suggests that the coins have face values or denominations. The English refers simply to the amount each coin contains.  
  Proposed fix: 我们看不到人，只能看到币：这些币移动得有多频繁，每个币所含的比特币金额有多大。
- **F3** (major, segment 36): “像 50 美元这样的整数” makes being a whole number the defining feature. Not every whole number is round, and the next example, 0.001 BTC, shows that a round amount need not be a whole number.  
  Proposed fix: 像 50 美元这样数值整齐的金额，换成比特币就显得别扭；0.001 BTC 换成美元也显得别扭。
- **F4** (major, segment 43): “小额用户” suggests users who transact in small amounts. The English does not define small users by transaction amount, and the heading uses the broader “使用规模较小的用户”.  
  Proposed fix: 使用规模较小的用户最终是否承担了超过其合理份额的手续费？
- **F5** (critical, segment 45): “手续费率涨幅最大” is more specific than “moved most”: it states an increase and, next to the 36% figure, can be read as a comparison of percentage increases. The English clause does not specify that comparison.  
  Proposed fix: 2016 年至 2024 年间，区块出得慢 10% 时，典型手续费率约高 36%，而最便宜的交易的手续费率变化最大。
- **F6** (critical, segment 47): “故意让部分区块空间空着” narrows “hold back space” to deliberately leaving space empty. The English states the limitation without specifying how pools withhold space.  
  Proposed fix: <b>它没有说明的：</b>它无法证明矿池从不故意限制所提供的区块空间；即使单个矿池这样做，也不一定能从这些汇总数据中看出来。
- **F7** (critical, segment 56): “矿工联手” makes the finding about deliberate coordination. In this sentence, “miners together” describes what miners did collectively, without itself asserting coordination.  
  Proposed fix: 在所考察的 2009 年以来的 235 个两周周期中，我们没有发现矿工的行为合在一起使下一周期的挖矿变得更容易的迹象：区块生成没有实质性放缓，记录的时间也几乎没有被推移。
- **F8** (critical, segment 60): “手续费率涨幅最大” is more specific than “moved most”: it states an increase and, next to the 36% figure, can be read as a comparison of percentage increases. The English clause does not specify that comparison.  
  Proposed fix: 2016 年至 2024 年间，区块出得慢 10% 时，典型手续费率约高 36%，而最便宜的交易的手续费率变化最大。
- **F9** (critical, segment 61): “区块出得越慢时，手续费率越高” implies that fee rates rise with every further slowdown. The English reports higher fee rates when blocks came more slowly, without claiming that the relationship is monotonic.  
  Proposed fix: <b>为什么列入此路径：</b>它从用户的角度考察出块时间：区块出得较慢时，手续费率较高。
- **F10** (critical, segment 62): “故意让部分区块空间空着” narrows “hold back space” to deliberately leaving space empty. The English states the limitation without specifying how pools withhold space.  
  Proposed fix: <b>它没有说明的：</b>它无法证明矿池从不故意限制所提供的区块空间；即使单个矿池这样做，也不一定能从这些汇总数据中看出来。

## Could not verify

- The supplied segments do not define which units count as “bitcoin’s main round units” or whether “moved most” compares absolute or relative fee-rate changes.

# Translation review: /zh/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `01bec47726a97b1a521e77bd6e8a8c4dfe4e8b080cadeb2313f3b7db8f47d4ab`; 13852 tokens in, 6227 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish an excess over chance from amounts individually identified as non-random, preserve the limits of what round amounts can show, and keep the fee findings tied to the periods studied.

## Findings

- **F1** (major, segment 17): “一条已被证明的推理链” introduces a chain of reasoning, while “都可以单独阅读” makes independence sound like a reading convenience. The English says that the order is not a sequence of established steps and that each study stands on its own.  
  Proposed fix: <b>如何按路径阅读：</b>编号只是建议的阅读顺序，并不代表一连串已经证实的步骤。每项研究都独立于其他研究。
- **F2** (major, segment 20): “面额” suggests a fixed denomination. The study observes how much bitcoin each coin contains.  
  Proposed fix: 我们看不到人，只能看到一份份比特币：它们移动得有多频繁，以及每份包含多少比特币。
- **F3** (major, segment 26): “其中有多少只是因为币龄增加” leaves it unclear which finding is being explained and can sound as though the study attributes the change to individual coins aging. The unresolved question is how much of the overall decline reflects the coins as a group being older.  
  Proposed fix: 如今，比特币小额币被花费的频率高于过去同币龄的币，而比特币整体被花费的频率下降了。至于整体频率的下降有多少仅仅是因为现有的币整体上更老了，目前仍无定论。
- **F4** (major, segment 30): “以比特币的主要整额单位计为整额” is hard to parse on its own and makes the comparison sound like a test of whether amounts are whole numbers in a separate unit. The comparison is with the main round values on the bitcoin side.  
  Proposed fix: 如今，比特币网络记录的小额金额更常在换算成美元后恰好是整额，而不是落在比特币主要的整额档位上，主要是因为按比特币计的整额已少见得多。
- **F5** (critical, segment 34): “自己计价的货币” turns the currency people count in into the currency they price in. “整数” substitutes a mathematical category for roundness, which can also apply to 0.001 BTC. “只是线索，说明” can read as saying the unit has been established rather than merely suggested.  
  Proposed fix: 人们用自己习惯的货币算账时，往往会选整额。像 50 美元这样的整额，用比特币表示就显得别扭；0.001 BTC 用美元表示也一样。整额只能提示某个金额可能是用哪种单位定下的，既不能证明任何人在想什么，也不能证明任何东西实际要花多少钱。
- **F6** (major, segment 38): “取整到哪些货币” suggests an operation that rounds the amounts. The title asks in which currencies the amounts already come out round when converted.  
  Proposed fix: <span class="badge b-study">研究</span> <span class="muted">2026年12月19日</span>
<a class="pt" href="/research/which-currencies-do-bitcoin-amounts-round-to/">Which currencies do Bitcoin amounts round to?</a>［比特币金额换算成哪些货币时恰好是整额？］
- **F7** (critical, segment 39): “约有 2.7 笔在排除偶然因素后仍是以美元计的整额” implies that specific amounts were identified after ruling out chance. The 2.7 per 100 is the excess over the count expected by chance, not a set of individually classified amounts.  
  Proposed fix: 每 100 个低于 10,000 美元的比特币金额中，换算成美元后恰好是整额的数量比随机情况下预期的多约 2.7 个。这一超出预期的现象主要集中在 3,000 美元以下；按欧元、人民币、日元或英镑计算时，则几乎看不到或完全看不到这种现象。
- **F8** (critical, segment 41): “只是线索，说明某个金额是以哪种单位设定的” can be read as saying that the amounts reveal the unit, despite the following disclaimer. The English says they only provide a clue.  
  Proposed fix: 以美元计的整额只能提示某个金额可能是用哪种单位定下的，不能证明这一点。
- **F9** (major, segment 44): “小额用户” narrows “small users” to users associated with small amounts, whereas the question leaves their scale of use broad. “超过其份额” can also sound like a fixed quota rather than more than their fair share.  
  Proposed fix: 使用规模较小的用户最终承担的手续费，会不会超出他们应分担的份额？
- **F10** (critical, segment 45): Read on its own, “比特币区块出得更慢时，手续费更高” reads as a general rule. The English title reports a past association.  
  Proposed fix: ［研究期间，比特币区块生成较慢时，手续费较高］
- **F11** (critical, segment 59): The repeated title “比特币区块出得更慢时，手续费更高” again leaves a past association sounding like a general rule when read on its own.  
  Proposed fix: ［研究期间，比特币区块生成较慢时，手续费较高］
- **F12** (critical, segment 60): “区块出得越慢时，手续费率越高” adds a graded relationship: the slower the blocks, the higher the fee rate. The English says only that fee rates were higher when blocks came more slowly.  
  Proposed fix: <b>为什么列入此路径：</b>它从用户的角度考察区块生成的节奏：研究期间，区块生成较慢时，手续费率较高。

## Could not verify

- Whether the translated tooltip strings in segments 9–11 replace the English title attribute values in segment 8 on the rendered page.

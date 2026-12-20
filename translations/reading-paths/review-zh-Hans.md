# Translation review: /zh/reading-paths/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `dbf7218f655f42dec0e0de0006460ccfa2f7b8eccba2af858bfb70767fc4a92d`; 13870 tokens in, 7683 out; about $0.05.

## Verdict

Only after the fixes below. The translation needs to distinguish round amounts from whole-unit amounts, preserve the strength and scope of several claims, and make the affected titles and labels clear when read on their own.

## Findings

- **F1** (major, segment 8): “链上数据显示了什么” uses the specialist term “链上数据” without naming Bitcoin. A reader seeing this topic label on its own may not know which record it refers to.  
  Proposed fix: Replace “链上数据显示了什么” with “比特币的公开记录显示了什么”.
- **F2** (major, segment 17): “每项研究都独立于其他研究” can be read as a claim about independence of data or methods. The English says that each study stands on its own, not that the studies are independent in those respects.  
  Proposed fix: 每项研究都自成一体，可以单独阅读。
- **F3** (major, segment 21): “比特币的大额币” sounds like the name of a category of coin. On its own, the title should make clear that the comparison is by the amount of bitcoin in each coin.  
  Proposed fix: Replace the bracketed translation with “［比特币中，金额较大的币转移得更快，但差距已经缩小］”.
- **F4** (major, segment 25): “比特币的小额币” sounds like a category of coin rather than coins containing smaller amounts of bitcoin. The standalone title should make the distinction clear.  
  Proposed fix: Replace the bracketed translation with “［比特币中，金额较小的币转移得更频繁；比特币整体转移得更少］”.
- **F5** (major, segment 26): “过去同币龄的币” introduces an unexplained technical shorthand into the finding. The comparison is with coins in the past that had already existed for the same length of time.  
  Proposed fix: 如今，金额较小的比特币比过去已存在同样长时间的币更常被花掉，而比特币整体被花掉的频率反而下降了。这一下降有多少只是因为币整体变老了，仍无定论。
- **F6** (major, segment 27): “这是否只是因为” makes the preceding examination of spending frequency sound like something to be causally explained. The English separately asks whether the coins simply got older.  
  Proposed fix: <b>为什么列入此路径：</b>它考察现有比特币整体被花掉的频率，并问这些币是不是只是整体变老了。
- **F7** (major, segment 30): “整额” can be read as a whole-unit amount, while “主要整额档位” sounds like a set of amount bands. The finding compares round values in dollars with the main round values in bitcoin.  
  Proposed fix: 如今，比特币网络上记录的较小金额中，用美元表示时数值规整的，比用比特币表示时落在主要整档数值上的更常见。这主要是因为用比特币表示时数值规整的金额已少见得多。
- **F8** (major, segment 31): “以美元计为整额，还是以比特币计为整额” can be read as a comparison of whether amounts are expressed in whole currency units, rather than whether the values are round.  
  Proposed fix: <b>为什么列入此路径：</b>它考察金额是怎样表示的：用美元表示时数值规整，还是用比特币表示时数值规整。
- **F9** (major, segment 34): “整额” can imply that the amount has no fractional part, which obscures why 0.001 BTC is a round amount in bitcoin.  
  Proposed fix: 人们倾向于用自己算账时采用的货币选取数值规整的金额。50 美元是个规整的数，换成比特币就显得别扭；0.001 BTC 换成美元也显得别扭。数值规整只是判断金额以什么单位设定的线索，不能证明任何人当时在想什么，也不能证明任何东西的价格。
- **F10** (major, segment 36): “以美元计为整额的频率” and “以比特币计为整额的频率” can be mistaken for counts of whole-unit amounts. The study counts how often the values are round in each currency.  
  Proposed fix: <b>为什么列入此路径：</b>它衡量金额用美元表示时有多常是规整的数，以及用比特币表示时有多常是规整的数。
- **F11** (major, segment 38): “以哪些货币计为整额” can make the standalone title sound as though the study looks for whole currency units rather than round values.  
  Proposed fix: Replace the bracketed translation with “［比特币金额用哪些货币表示时是规整的数？］”.
- **F12** (major, segment 39): “以美元计为整额” can make the excess of about 2.7 per 100 look like an excess of whole-dollar amounts. The finding is about amounts whose dollar values are round.  
  Proposed fix: Replace “以美元计为整额的数量” with “用美元表示时数值规整的金额数量”.
- **F13** (major, segment 41): “以美元计的整额” can make the limitation apply specifically to whole-dollar amounts rather than to round dollar values.  
  Proposed fix: Replace “以美元计的整额” with “用美元表示时数值规整的金额”.
- **F14** (critical, segment 44): “支付手续费才能进入区块” makes a fee an explicit prerequisite for inclusion. The English describes what the fee is paid for; it does not state that inclusion without a fee is impossible.  
  Proposed fix: 每笔比特币交易都会支付手续费，以便被纳入区块，而每个区块的空间有限。
- **F15** (major, segment 49): “比特币的小额币” sounds like a category of coin rather than coins containing smaller amounts of bitcoin. This is the same standalone title as in segment 25.  
  Proposed fix: Replace the bracketed translation with “［比特币中，金额较小的币转移得更频繁；比特币整体转移得更少］”.
- **F16** (major, segment 55): “难度重置” leaves a reader of the standalone title to guess what difficulty is being reset. The English title identifies the reset as part of mining.  
  Proposed fix: Replace the bracketed translation with “［比特币调整挖矿难度时，矿工有钻空子的诱因，但没有迹象表明他们这么做了］”.
- **F17** (major, segment 56): “记录的时间也几乎没有被推移” is unclear in Chinese: “时间推移” usually describes time passing. The finding instead concerns how little the times recorded for the blocks shifted.  
  Proposed fix: Replace “记录的时间也几乎没有被推移” with “区块记录的时间也几乎没有偏移”.
- **F18** (critical, segment 57): “每两周一次” makes the adjustment sound as though it occurs on a fixed two-week calendar schedule. “Two-week” describes the nominal duration of the Bitcoin difficulty cycle.  
  Proposed fix: <b>为什么列入此路径：</b>它检验矿工是否联手操纵比特币约两周一轮的挖矿难度调整。
- **F19** (major, segment 68): “一次一项发现” is a literal calque that does not clearly convey that understanding builds one finding at a time.  
  Proposed fix: 通过比特币理解货币，从一项项研究发现入手。

## Could not verify

- Whether the localized attributes in segments 9–11 replace the English button titles shown in segment 8 on the rendered page.

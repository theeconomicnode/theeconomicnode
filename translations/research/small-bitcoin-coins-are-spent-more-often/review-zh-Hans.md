# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f6f9ea7216ea007fc3e1719a528433f23332dc846b642a698fb55fe63fb27085`; 23739 tokens in, 13418 out; about $0.18.

Segments reviewed this round: [1, 2, 4, 5, 6, 13, 14, 22, 23, 24, 25, 30, 47, 48, 49, 54, 66, 78, 83, 94, 98, 101, 105, 118, 120, 121, 122, 124, 125, 132, 133, 134, 135, 138, 140, 157, 161, 162, 164, 165, 167, 171, 172, 184, 185, 187, 188, 194, 197, 198, 206, 214, 235, 236, 237, 239, 240, 241, 247, 268, 270, 278, 285, 296, 299, 300, 310, 333, 348, 350] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The supplied segments need clearer distinctions between the amount of bitcoin moved and the frequency of coin movements, more precise descriptions of the quarter-start correction and validation limits, and several revisions to chart text that must make sense on its own.

## Findings

- **F1** (major, segment 1): The standalone title “比特币被花费得比以前更多还是更少” reads like a question about purchases. The awkward “被花费得” does not help the reader identify what is being compared.  
  Proposed fix: 比特币的花费（即转移）比过去多了，还是少了？
- **F2** (major, segment 2): The standalone description leaves “比特币的小额币” and “同龄的币” unexplained. Readers may take “币” to mean a whole bitcoin or a currency, and may read “花费” as payment rather than movement.  
  Proposed fix: 近来，小额币（所含比特币数额较小的独立份额）比2013–16年币龄相同的币更常被花费，也就是被转移，不一定用于支付。被花费的比特币总量有所减少；币自创建以来经过的时间能解释多少降幅，尚未弄清。
- **F3** (major, segment 5): “用比特币可以查证” suggests that using the currency is how the claim is checked, rather than consulting the public record. “你可能见过这样的说法” also loses the sense of probably having seen some version of the claim, and “付款” departs from the fixed term “支付”.  
  Proposed fix: 你大概见过类似的说法：没人再花比特币了，它只是放在那里。比特币的公开记录可以用来查证这一说法的一部分，因为每一枚币（比特币中独立的一份）每次被花费，也就是被移动，都有公开记录，不过花费不一定是支付。
- **F4** (major, segment 22): “花钱包里现金的方式和以前完全一样” can mean using the same method to spend cash while still changing how much or how often one spends. The example holds wallet spending itself unchanged. “越来越多地变成” also suggests an ongoing trend rather than a hypothetical increase in the share of old savings.  
  Proposed fix: 如果你的钱有更大一部分变成了多年未动的积蓄，即使你还是完全照以前那样花用钱包里的现金，你的钱整体流动也会变慢。
- **F5** (major, segment 23): The standalone chart title “两年币龄的比特币小额币” stacks technical labels without making clear that size means the amount of bitcoin in each separate piece and age means time since creation.  
  Proposed fix: 所含比特币数额较小的币，在创建已有两年时，如今比2013–16年更常被花费（转移）
- **F6** (major, segment 25): “所含比特币低于 0.01 的币自2018年起高于零” puts the coins rather than the difference in annual spending frequency above zero. Standalone alt text needs to identify what zero and +0.18 measure.  
  Proposed fix: 折线图显示2014至2026年，按每枚币所含的比特币数额分组，每枚币每年被花费（转移）的次数比2013–16年同龄的币多多少。所含数额不足 0.01 比特币的一组，差值自2018年起为正，2023–25年约为每枚币每年 +0.18 次；所含数额较大的各组，差值保持在零附近或低于零。
- **F7** (major, segment 30): “所含比特币低于 0.01 的币自2018年起高于零” puts the coins rather than the difference in annual spending frequency above zero. Standalone alt text needs to identify what zero and +0.18 measure.  
  Proposed fix: 折线图显示2014至2026年，按每枚币所含的比特币数额分组，每枚币每年被花费（转移）的次数比2013–16年同龄的币多多少。所含数额不足 0.01 比特币的一组，差值自2018年起为正，2023–25年约为每枚币每年 +0.18 次；所含数额较大的各组，差值保持在零附近或低于零。
- **F8** (major, segment 49): “仅统计币” can be read as saying that the chart counts pieces of bitcoin rather than measuring amounts of bitcoin. The qualification is that the records concern coins, not people.  
  Proposed fix: 较老的币解释了部分降幅。图中统计的是币的花费，不是人的行为。
- **F9** (major, segment 54): “仅统计币” can be read as saying that the chart counts pieces of bitcoin rather than measuring amounts of bitcoin. The qualification is that the records concern coins, not people.  
  Proposed fix: 较老的币解释了部分降幅。图中统计的是币的花费，不是人的行为。
- **F10** (major, segment 83): “手续费状况是否有所不同” asks whether fee conditions differ, without saying from what. The English asks whether they change when the small coins move.  
  Proposed fix: 哪些类型的交易比以前更常花费小额币？小额币被移动时，手续费条件会不会变化？
- **F11** (major, segment 101): “每种大小的币移动了多少” can sound like a count of coins moved or even distance travelled. The grouping is by the bitcoin amount in each coin. The final clause also makes “比过去” an explicit comparator, although this English sentence only says “at the same age”.  
  Proposed fix: 该研究按每枚币所含的比特币数额分组，衡量各组的转移量；本研究把现有币的币龄与各币龄的花费情况分开考察，发现币龄相同时，小额币更常被花费。
- **F12** (major, segment 105): “最小几档币的移动量” leaves a standalone reader to guess what makes a coin small and can suggest that the comparison uses a raw aggregate volume.  
  Proposed fix: 2022年之后，所含比特币数额最小的几组币移动得更多；这和小额币被花费的频率高于按币龄推算的频率，是同一种变化吗？
- **F13** (critical, segment 118): “这一点与什么做过核对” appears to refer specifically to the quarter-start splits, suggesting that correct quarter-start assignment was checked. The stated validation limit is that the snapshot comparison could not test that assignment.  
  Proposed fix: （使季度开始后创建的输出不计入该季度的期初存量；本次扫描用什么做了核对、哪些方面未经核对，见“验证的局限”）
- **F14** (major, segment 118): “区段起点近似” does not say what was approximated, and “精确文件取代了它” does not make clear what changed in the inputs. The proxy used each creation bin's start to date its outputs; the replacement data determine quarter-start membership exactly.  
  Proposed fix: 首次运行用创建区段的起点近似输出的创建时间；一项外部审查的第 11 项发现表明，这种做法把季度开始后创建的输出计入了期初存量，因此改用精确确定季度期初存量的数据文件。
- **F15** (critical, segment 118): “但很勉强” adds an intensifier to the assessment of how narrowly H3 passed. The glossary rendering of “narrowly” is “勉强”.  
  Proposed fix: 勉强得到支持（两个条件均通过）：条件 (a) 的下限仅以 0.002 超过 0.05
- **F16** (major, segment 120): “两项价值结果” can be read as results about bitcoin's market value. These are the two results based on the amount of bitcoin, as distinct from the coin-count result. “币龄变老约占” also obscures that half is the estimated share of the decline explained by the age mix.  
  Proposed fix: 两项按比特币数额计算的结果均无定论（按估算，币龄构成变老解释了花费速度降幅的约一半，区间从远低于一半到远高于一半；固定币龄构成下的花费速度约低 18%，区间跨过 25% 的门槛）。
- **F17** (critical, segment 120): “H3 通过只说明” adds an exclusive limitation. The English says what passing shows and separately discloses that the threshold was not independent of the estimates; it does not say that passing shows only this.  
  Proposed fix: 因此，H3 通过表明，估计值仍高于在已知这些探索性估计的情况下选定的门槛；该门槛并不独立于这些估计。
- **F18** (major, segment 121): “实际值减去仅币龄变老的值” can be read as subtracting a quantity of age. The quantity subtracted is the spending rate predicted under the aging-only comparison.  
  Proposed fix: “残差”是实际花费速度减去仅根据币龄构成变化预测的花费速度。
- **F19** (major, segment 122): “27 种设定是点估计” conflates the analysis specifications with the estimates they produce. The distinction matters because the specifications are not additional tests.  
  Proposed fix: 这 27 种设定用于计算点估计，并不是 27 项检验。
- **F20** (major, segment 124): After introducing resampling blocks, the translation switches to “区块” and “区块长度”, which in this study refer to Bitcoin blocks. The H3 sensitivity is to the number of quarters in each resampling block, not to a blockchain parameter.  
  Proposed fix: 前期时间段每次重抽样只抽取四个各含两个季度的重抽样块，而且基期与前期时间段都包含 2016 年。这些区间显示的是对特定季度的依赖；数据是全部输出。H3 取决于每个重抽样块包含多少个季度：条件 (a) 的下限在每块含一个季度时为 0.063，按冻结规则每块含两个季度时为 0.052，每块含四个季度时为 0.042；若采用最后一种做法，结果会是无定论。条件 (b) 的下限保持在 0.135 到 0.140 之间。判定依据冻结规则（每块含两个季度），所以 H3 勉强得到支持；这一结果对重抽样块长度的选择并不稳健。
- **F21** (major, segment 125): “约 3.6 百万 BTC” uses an unnatural mixed numeral construction in Simplified Chinese for the amount excluded from validation. Use the glossary's digit grouping rather than a literal translation of “million”.  
  Proposed fix: （扫描总量中约 3,600,000 BTC 未纳入比较）
- **F22** (critical, segment 133): “标准……既未达到，也未被否定” can mean that the authors did not reject the standard itself. The finding is that the interval neither meets the threshold nor establishes the opposite result.  
  Proposed fix: 未达到门槛（区间下限至少为 0.5），但也无法判定该占比低于 0.5；在 27 种设定中有 12 种达到或超过一半。
- **F23** (major, segment 172): “精确的季度起点” sounds like a claim about the precision of the calendar dates. What was determined exactly was which outputs belonged in the stock at each quarter start.  
  Proposed fix: 各时段按比特币数额计算的花费速度（精确确定各季度的期初存量）
- **F24** (major, segment 184): “季度起点归属” does not identify the objects whose membership was in question. “验证结果与原扫描相同” also makes the more specific claim that the results matched, whereas the English only says the validation was identical.  
  Proposed fix: （17 项发现；第 11 项发现：哪些输出应计入季度期初存量）。一项初步检查剔除了跨越季度起点的区段，使 H1 变为 0.52。我们选择了精确重新扫描：每个区段都在每个季度起点处切分（验证与原扫描相同）。
- **F25** (critical, segment 187): In “这使放缓看起来更大，也更明显地源于币变老”, “看起来” can apply only to the size of the slowdown, leaving the attribution to older coins as a statement of fact. Both were appearances produced by the error. “约四分之三” is the share attributed to older coins, not the size of the slowdown.  
  Proposed fix: 这使放缓的幅度看起来更大，也使放缓看起来更明显地可归因于币龄增长：估算的解释比例约为四分之三。
- **F26** (major, segment 239): In the standalone title, “币变老” does not say what gets older in the measurement. It means that separate pieces of bitcoin have gone longer without being moved, not that bitcoin as a currency has aged.  
  Proposed fix: 比特币的独立份额更久未移动，可能解释花费量降幅的 37% 至 60%
- **F27** (major, segment 240): “27 种分组方式” does not say what is grouped or by what criterion, and “币变老” leaves the measured characteristic unclear. The nearby English alt text identifies the 27 ways as groupings of coins by age.  
  Proposed fix: 按币龄对比特币的独立份额作 27 种分组，估算未移动时间变长可能解释的花费降幅比例
- **F28** (major, segment 268): “新近的比特币” is unclear on its own and can suggest newly issued bitcoin. The comparison is with bitcoin in pieces that have gone unspent for a shorter time.  
  Proposed fix: 多年未移动的比特币，如今被花费的比例比以前高，但仍低于未移动时间较短的比特币
- **F29** (major, segment 300): “较老的币会产生的结果” obscures what the first comparison calculates, and “币龄相同” sounds like a comparison of coins of equal age rather than one that keeps the whole age distribution fixed.  
  Proposed fix: 橙色线是实际观察到的花费速度。灰色虚线是第一种比较：假如各币龄的币仍像2013–16年那样频繁地被花费，就按实际币龄构成算出花费速度。浅灰色线是第二种比较：保持2013–16年的币龄构成不变，但允许各币龄的花费情况变化。
- **F30** (major, segment 333): “各自已公布的输出” can refer to transaction outputs in this study. Here “output” means the published result of running the code.  
  Proposed fix: 并将每次运行的结果与相应的已公布运行结果核对。
- **F31** (major, segment 348): “仅可采用范围更窄的版本” turns the review outcome into permission to use a different publication version. “Only in narrower form” does not say that another version is required or authorized.  
  Proposed fix: 已完成（2026年12月13日）：“仅限于范围更窄的表述”，17 项发现；回应已公布

## Could not verify

- The omitted segments and linked pages are not supplied, so the page-wide first-use glosses, the exact Chinese title of the linked study, and the destination heading quoted as “方法与完整结果” could not be checked.
- Segment 135: the English “instead of” appears to put the change in the opposite direction from the numerical sequence. Segments 118, 184 and 187 support the translation's reading: 0.74 with the proxy, then 0.54 with exact quarter-start membership. The intended wording of segment 135 itself could not be verified.
- Segments 270 and 278: without the chart, “jumps by ten” does not establish whether adjacent gridlines differ by a factor of ten, as the Chinese assumes, or by ten units.

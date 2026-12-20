# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `cec2c025758f3bc0c18b646bf635eaef00d0ca987c5bf2ded75170fbfa555297`; 37076 tokens in, 9978 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to make clear what several rates are measured against, distinguish the hypothetical change in the stock’s age mix from spending by older coins alone, and preserve the change in the test result after the data correction.

## Findings

- **F1** (critical, segment 12): “比特币整体花费减少” can read as a fall in the absolute amount spent. The comparison is a yearly rate: the bitcoin spent from existing coins relative to the bitcoin those coins contained. “全部价值” also leaves the unit of the denominator unclear.  
  Proposed fix: <b>比特币整体被花费的比例下降：</b>2016–17年，每年从现有币中花费的比特币约相当于这些币所含的比特币总量；2023–25年则约相当于这一总量的三分之二。
- **F2** (major, segment 26): “比基期币龄相同的币多或少多少” introduces an unexplained “基期” into the standalone alt text. It does not tell readers which period provides the comparison or clearly say that the coins in that period are matched by age.  
  Proposed fix: 2014 至 2026 年比特币花费频率折线图，按币的金额分组。各线显示，与 2013–16 年币龄相同的币相比，每枚币每年多或少被花费多少次（零表示频率相同）。低于 0.01 BTC 的一组自 2018 年起高于零，2023–25 年约为每枚币每年 +0.18 次；金额较大的各组接近零或低于零。
- **F3** (major, segment 31): “比基期币龄相同的币多或少多少” leaves the comparison period unnamed and the age match unclear when the alt text is read on its own.  
  Proposed fix: 2014 至 2026 年比特币花费频率折线图，按币的金额分组。各线显示，与 2013–16 年币龄相同的币相比，每枚币每年多或少被花费多少次（零表示频率相同）。低于 0.01 BTC 的一组自 2018 年起高于零，2023–25 年约为每枚币每年 +0.18 次；金额较大的各组接近零或低于零。
- **F4** (critical, segment 64): “每年被花费的比特币占现有币所含比特币总量” restricts the denominator to existing coins but leaves the numerator open to all bitcoin spent. The actual line uses only spending from coins already in the starting stock.  
  Proposed fix: 2012 至 2026 年比特币花费速度折线图，共三条线。实际值是每年从期初已有的币中花费的比特币占这些币所含比特币总量的比例，从约 0.99（2016–17年）降至 0.63（2023–25年）；仅按币龄构成变化推算的比例从 0.79 降至 0.60；币龄构成保持不变时，比例降幅较小。
- **F5** (critical, segment 69): “每年被花费的比特币占现有币所含比特币总量” does not say that the bitcoin in the numerator was spent from those same existing coins.  
  Proposed fix: 2012 至 2026 年比特币花费速度折线图，共三条线。实际值是每年从期初已有的币中花费的比特币占这些币所含比特币总量的比例，从约 0.99（2016–17年）降至 0.63（2023–25年）；仅按币龄构成变化推算的比例从 0.79 降至 0.60；币龄构成保持不变时，比例降幅较小。
- **F6** (major, segment 74): “较老的币会带来什么结果” makes the blue line sound like a result for a subset of older coins. It is a prediction for the entire existing stock when the age mix changes but the spending rates at each age are held fixed.  
  Proposed fix: 蓝色虚线是第一种比较：假设各币龄组的花费频率与2013–16年相同，推算只有币龄构成变化时的花费速度。
- **F7** (major, segment 77): “较老的币能否解释至少一半的放缓” can be read as asking about the contribution of an older-coin subgroup. The test asks whether the shift in the entire stock’s age mix, on its own, explains at least half.  
  Proposed fix: 第一：现有币的币龄构成变老，这一变化本身能否解释至少一半的放缓？
- **F8** (critical, segment 99): “但究竟占多少已无法确定” replaces the change in test status with a statement about not knowing the exact share. The corrected run no longer settled whether aging accounted for at least half of the slowdown.  
  Proposed fix: 当我们精确核定每个期间开始时已存在的币后，这一占比降至约一半，而币龄变老能否解释至少一半的放缓，也变得尚无定论。
- **F9** (critical, segment 182): “没有在每个季度起点对存量总额与发行量进行核对” can mean that the check was not performed at the start of each quarter. The disclosed limitation is that the stock and issuance figures for each quarter start had not been checked against one another.  
  Proposed fix: 此前未将各季度的期初存量总额与截至相应期初的发行量核对；这项核对在发布后进行，发现加载程序漏扣了 2009 年发生的花费。
- **F10** (critical, segment 189): “币龄四年及以上的输出……持有其价值的 21%” leaves “其” ambiguous in Chinese. The 21% and 39% are shares of all bitcoin in the existing stock, not shares of the older outputs’ own value.  
  Proposed fix: 币龄四年及以上的输出所含比特币占现有存量所含比特币总量的比例，在 2016 年为 21%，在 2025 年为 39%。
- **F11** (critical, segment 153): “但具体占多少仍无定论” says that the exact share remained uncertain. The English says the correction changed the test result to unresolved, not that an existing uncertainty merely persisted.  
  Proposed fix: 精确核定每个期间开始时已存在的币后，由币龄变老解释的占比从约四分之三降至约一半；检验也不再能判定这一占比是否至少为一半。
- **F12** (major, segment 244): “仅限于范围更窄的表述” specifies that only the wording needed to change. The quoted verdict, “only in narrower form,” does not say the narrowing was merely a matter of wording.  
  Proposed fix: 已完成（2026年12月13日）：“仅限范围更窄的版本”，17 项发现；回应已公布。

## Could not verify

- The segments do not identify which charts are marked page_only, so I could not verify which chart texts are exempt from the standalone requirement.
- The full review quoted in segment 244 was not supplied. The excerpt does not establish what specifically had to be narrower.

# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `de43566d5aaab0c9609e3cdbbc647bddcf05ba9afa22f7b83d77584e673f11ac`; 37955 tokens in, 8579 out; about $0.08.

## Verdict

Only after the fixes below. The headline and summary introduce an absolute-volume claim where the study reports lower spending relative to the existing stock. Several passages also need to distinguish an unresolved threshold test from uncertainty about the exact estimate.

## Findings

- **F1** (critical, segment 1): “转移量更少” makes “bitcoin overall moves less” a claim about absolute transfer volume. The study measures spending relative to the existing stock, not total transfer volume.  
  Proposed fix: 比特币的小额币更常被转移，而比特币整体流转有所减少
- **F2** (critical, segment 2): “比特币整体的花费量减少” says the absolute amount spent fell. The overall result is a decrease in the spending rate.  
  Proposed fix: 比特币整体的花费率下降；其中有多少仅由币龄构成变老解释，尚无定论。
- **F3** (critical, segment 4): “转移量更少” makes “bitcoin overall moves less” a claim about absolute transfer volume rather than leaving the measure unstated in the headline.  
  Proposed fix: 比特币的小额币更常被转移，而比特币整体流转有所减少
- **F4** (critical, segment 8): “比特币整体的花费量减少” presents the overall result as a drop in absolute spending volume rather than a drop in the spending rate.  
  Proposed fix: <b>比特币的小额币比过去同币龄的币更常被花费，而比特币整体的花费率下降；其中有多少仅由币龄构成变老解释，尚无定论。</b>
- **F5** (critical, segment 99): “但究竟占多少已无法确定” makes “the result became unresolved” sound like uncertainty only about the exact percentage. The correction changed the test verdict: it was no longer established that aging explained at least half.  
  Proposed fix: 当我们精确统计每个期间开始时存在哪些币之后，这一占比的估计值降至约一半，币龄变老是否能解释至少一半的放缓也变得没有定论。
- **F6** (critical, segment 105): “2022–25年每年约 22%” adds an explicit approximation to 22%. In this alt text, the English places “about” before 2% only.  
  Proposed fix: 币龄四至八年的币：2013–16年每年约为 2%，2022–25年每年为 22%。
- **F7** (critical, segment 113): “2022–25年每年约 22%” adds an explicit approximation to 22%. In this alt text, the English places “about” before 2% only.  
  Proposed fix: 币龄四至八年的币：2013–16年每年约为 2%，2022–25年每年为 22%。
- **F8** (critical, segment 136): “但具体占多少仍无定论” shifts the stated uncertainty to the exact percentage. “An unresolved half” means that the estimate was about half but that the test did not settle whether the share reached half.  
  Proposed fix: 精确统计每个期初存在哪些币之后，由币龄变老解释的占比估计降至约一半，但是否达到一半尚无定论。
- **F9** (critical, segment 152): “但具体占多少仍无定论” does not convey that the correction changed the classification of the result. The unresolved question was whether aging explained at least half, not just what the exact share was.  
  Proposed fix: 精确统计每个期初存在哪些币之后，由币龄变老解释的占比估计从约四分之三降至约一半，是否达到一半也变得没有定论。
- **F10** (critical, segment 193): “把输出的创建时间记为……区段的起点……会使……从 0.74……变为 0.54” presents the shift as a hypothetical effect of adopting the proxy. The reported change was observed when the proxy, which gave 0.74, was replaced by exact quarter-start data, which gave 0.54.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">发现 5</a> · 解读 · <b>得到支持</b></span><br>以输出所在的 1,000 个区块区段的起点近似其创建时间时，币龄变老所解释的占比为 0.74（得到支持）；改用精确的季度起点数据后，占比降至 0.54（尚无定论）。因此，对价值结果的经济学解读取决于这一测量选择。
- **F11** (critical, segment 317): “每个年龄段的币是否被花费得更少” can mean that a smaller amount was spent. “Spent less often” explicitly asks about spending frequency within each coin-age group.  
  Proposed fix: 读者问题现在问的是，各币龄段的币被花费的频率是否降低，而不是人们是否持有比特币更久：币龄不等于一个人持有比特币的时间。
- **F12** (major, segment 322): “每项输出都逐字节重新生成且完全一致” reads as a report that every output was already regenerated, and can make “逐字节” describe the generation process. The English says the outputs can be rebuilt with byte-for-byte identical results.  
  Proposed fix: 否。仅修改图表的标题、副标题、注释和替代文字；没有任何数字、标记或发现改变，所有生成结果均可重建，且与原结果逐字节一致。

## Could not verify

- In segment 100, the English sentence alone does not unambiguously identify whether “more than all the bitcoin ever created” refers to 352,633 BTC or to each inflated starting total. The translation takes it to refer to the totals, consistent with segments 178, 228 and 289.

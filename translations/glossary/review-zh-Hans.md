# Translation review: /zh/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `84bd59cc23b7226e337c02ab66262c5ca0f5cd21bde0ec6ec1d12ff7ba580f9b`; 22835 tokens in, 8187 out; about $0.06.

## Verdict

Only after the fixes below. The translation needs to clarify what two measurements use as inputs, what the eight categories refer to, and what the cited study found no evidence of.

## Findings

- **F1** (critical, segment 46): “2,015 个间隔，除以” can be read as dividing the time intervals themselves. The numerator is the count of intervals, not their duration.  
  Proposed fix: 对于一个完整的、包含 2,016 个区块的难度周期，用相邻区块之间的间隔数（2,015）除以首尾区块的时间戳相差的天数。
- **F2** (critical, segment 50): “最多约两小时的错乱” reads as disorder that can last for about two hours. The English gives the maximum approximate time difference when timestamps are out of order.  
  Proposed fix: 时间戳由矿工设定。后出区块的时间戳可能早于先出区块的时间戳，最多相差约两小时；与两周相比，这个差距很小。该指标衡量的是出块速度，而不是区块有多满。
- **F3** (major, segment 73): “一块独立的比特币” can sound like one bitcoin as a denomination. A coin here is a separate portion of bitcoin and need not be worth 1 BTC.  
  Proposed fix: 一份独立的比特币。
- **F4** (major, segment 114): “矿工写入区块的时间” can mean the time when miners write the blocks. The reset uses the time values that miners record inside the blocks.  
  Proposed fix: 重设难度时，使用的是矿工在区块中记录的时间戳。
- **F5** (major, segment 120): “他们真的这样做” can refer to miners carrying out the reset itself. The title says there is no sign that miners acted on the incentive created by the reset.  
  Proposed fix: [比特币的挖矿难度重设给了矿工动手脚的诱因，但没有迹象表明他们付诸行动]
- **F6** (major, segment 133): “他们真的这样做” can refer to miners carrying out the reset itself rather than acting on the incentive.  
  Proposed fix: [比特币的挖矿难度重设给了矿工动手脚的诱因，但没有迹象表明他们付诸行动]
- **F7** (major, segment 148): “他们真的这样做” can refer to miners carrying out the reset itself rather than acting on the incentive.  
  Proposed fix: [比特币的挖矿难度重设给了矿工动手脚的诱因，但没有迹象表明他们付诸行动]
- **F8** (major, segment 154): “与不推时本应所在的位置相比” can be read as a comparison with the block’s expected position in the sequence. The comparison is between the recorded time and the time that would otherwise have been recorded.  
  Proposed fix: 最后一个区块记录的时间，比未发生偏移时本应记录的时间晚了多少。
- **F9** (major, segment 162): “他们真的这样做” can refer to miners carrying out the reset itself rather than acting on the incentive.  
  Proposed fix: [比特币的挖矿难度重设给了矿工动手脚的诱因，但没有迹象表明他们付诸行动]
- **F10** (critical, segment 249): After “一组大小相近的币”, the bare “八个” can be read as eight coins. It refers to eight size bands, and the stated amounts describe the lowest and highest bands.  
  Proposed fix: 由金额相近的币组成的一组。我们共划分八个规模段，最低一段为 1,000–10,000 sats，最高一段为 100 BTC 或以上。
- **F11** (major, segment 267): “他们真的这样做” can refer to miners carrying out the reset itself rather than acting on the incentive.  
  Proposed fix: [比特币的挖矿难度重设给了矿工动手脚的诱因，但没有迹象表明他们付诸行动]
- **F12** (major, segment 314): “最便宜……最贵的……交易” and “支付的价格” can be read as ranking transactions by the total fee paid. The entry describes the fee rate per unit of block space.  
  Proposed fix: 在一个为期两周的周期内，按手续费率从低到高排列交易，看处于最低十分之一、中间或最高十分之一的交易为每单位区块空间支付了多少手续费。

## Could not verify

- The segment pairs do not show whether the separately translated accessibility labels are inserted into the final page’s aria-label attributes.

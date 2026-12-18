# Translation review: /ja/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `545c63a397ac418f231e4476b9953ab641ef29a6c20af801e4dac3507d3b1660`; 44186 tokens in, 9549 out; about $0.09.

## Verdict

Only after the fixes below. The translation should distinguish the amounts transactions output from payments, keep evidence about the unit people use separate from claims about how they think, and make clear where the dollar-side correction applies and which bitcoin benchmark supports the reported lead.

## Findings

- **F1** (major, segment 5): 「トランザクションが支払ったすべての金額」 frames all outgoing amounts as payments, although the English expressly includes change and self-transfers. 「財布」 also replaces the glossary term 「ウォレット」.  
  Proposed fix: ビットコインの公開記録には、トランザクションから送り出されたすべての金額が残ります。それが支払いでも、おつりでも、同じ人が自分のウォレット間で資金を移したものでも、記録に残ります。
- **F2** (critical, segment 31): 「どの通貨を基準に金額を考えているか」 makes the chain evidence about people's mental frame. The English says it is evidence about which unit they count in; segment 58 expressly says the study cannot identify the currency anyone thinks in.  
  Proposed fix: チェーンには、人々がどの通貨を単位にして金額を扱っているかを示す証拠があります。ただし、その証拠は定義の違いに左右されやすく、見出しの数値が一つだけでは、答えが定義にどれほど依存するかが見えなくなることがあります。
- **F3** (major, segment 53): 「ドルで切りのいい額（偶然による分を差し引いたもの）」 makes it sound as if the dollar amounts themselves are adjusted. The chart subtracts the expected chance contribution from the share of outputs.  
  Proposed fix: 青は、ドルで切りのいい金額の出力の割合から、偶然の一致として見込まれる分を差し引いた値です。オレンジは、金額が 10,000 sats の整数倍である出力の割合です。
- **F4** (major, segment 62): 「sats を基準に金額を考える人々」 describes how people think about amounts rather than the unit they use to count them. The hypothesis concerns the latter group's small payments moving off-chain.  
  Proposed fix: sats を単位に金額を扱う人々は、手数料が上がるにつれて小口の支払いをそちらに移したかもしれず、そうであれば、オンチェーンでビットコインで切りのいい金額が見られる割合は下がります。
- **F5** (critical, segment 83): 「誰もビットコインを基準に金額を考えていない」 turns the claim being rebutted into a claim about people's thoughts. The 1,000-sat comparison concerns the unit used to express amounts, not a mental state.  
  Proposed fix: ビットコインを単位に金額を扱う人は一人もいない、という話を聞いたなら、それも言い過ぎです。
- **F6** (major, segment 119): 「10,000 sats との比較」 reads as a comparison with an amount of 10,000 sats. The finding compares two shares, using exact multiples of 10,000 sats as the bitcoin-side criterion.  
  Proposed fix: ドルの優位についての主張は、ビットコイン側で 10,000 sats の整数倍を基準にした比較に限られます。1,000 sats を基準にした結果は、どこでも併記しています。
- **F7** (major, segment 123): 「ドルで切りのいい額（偶然による分を差し引いた値）」 attaches the chance correction to the amounts rather than to the reported 3.9% share.  
  Proposed fix: 2025 年のシンプルなトランザクションの小口出力（100 ドル未満）では、ドルで切りのいい金額の出力の割合は、偶然の一致として見込まれる分を差し引くと 3.9% でした。金額が 10,000 sats の整数倍である出力の割合は 2.0% でした。
- **F8** (critical, segment 142): The trailing 「0.50 ドル以上」 can be read solely as a condition on output amounts. In the English, 「from $0.50」 specifies where the series of round-dollar reference figures starts; the separate rule for outputs below $0.50 follows later.  
  Proposed fix: 切りのいいドル額の基準は、1、2、2.5、5 のいずれかに 10ⁿ を掛けた金額のうち、0.50 ドル以上のものです。判定範囲は、各基準額から ±1% 以内（対数尺度で対称）です。
- **F9** (major, segment 151): 「sats を基準に金額を考えるユーザー」 changes the group in this hypothesis from users who handle amounts in sats to users who think about amounts in sats.  
  Proposed fix: 手数料の負担とライトニングによって、sats を単位に金額を扱うユーザーがチェーンの外に移った可能性があります。
- **F10** (major, segment 153): 「どの通貨を基準に金額を考えるか」 narrows the disclaimer to users' thinking. The English also cautions against treating the measured pattern as a settled fact about which unit people actually use to count amounts.  
  Proposed fix: だからこそ 1,000 sats の結果を見出しの数値の横に置き、ドルの優位を、人々がどの通貨を単位に金額を扱っているかについての確定した事実ではなく、測定されたパターンとして記述しています。
- **F11** (major, segment 192): 「10,000 sats 以上の刻みの整数倍」 introduces an exact-multiple rule for unspecified larger increments. The English refers to the level at which bitcoin rounding is counted; it does not define a family of larger grids.  
  Proposed fix: ドルの優位が成り立つのは、ビットコイン側の判定に 10,000 sats 以上の水準を用いる場合に限られます。1,000 sats の結果は見出しの数値の横に示しており、減少は成り立ちます。
- **F12** (major, segment 267): 「価格の変動については平穏日に限ったチェックを行いました」 can read as checking price volatility itself on calm days. The check repeated the rounding comparison on calm days to assess the role of price swings.  
  Proposed fix: また、価格変動の影響を検討するため、平穏日に限って切りのよさの比較を繰り返しました。

## Could not verify

- Segment 192 does not specify which levels above 10,000 sats, if any, the English phrase “or above” refers to.

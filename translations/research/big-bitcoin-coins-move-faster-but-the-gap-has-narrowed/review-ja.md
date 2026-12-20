# Translation review: /ja/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `24485b985c5ef84c42a17ac48c9542969b7a8f33caade098de3bd1939fb2d723`; 42128 tokens in, 12561 out; about $0.10.

## Verdict

Only after the fixes below. The translation misstates how a coin’s amount is determined, makes a planned timestamp sound like a completed step, and uses wording in several standalone texts that can confuse on-chain coin movement with payments or with repeated use of the same coin.

## Findings

- **F1** (major, segment 1): In the standalone title, 「回転が速い」 names an unexplained measure where the English describes how often coins move. It can also be read as transaction speed.  
  Proposed fix: ビットコインでは、金額の大きいコインのほうが頻繁に動きますが、その差は縮まりました
- **F2** (major, segment 2): The description asks about 「動く頻度」 but switches to 「回転がはるかに速かった」 for the finding. A reader seeing the description alone may take the answer to concern speed rather than frequency.  
  Proposed fix: ビットコインでは、コインの金額から動く頻度を予測できるのでしょうか。2014–2025年には、金額の大きいコインのほうがはるかに頻繁に動きましたが、その差は約54倍から、2023–25年には6.5倍に縮まりました。
- **F3** (major, segment 4): 「回転が速い」 replaces the headline’s plain description of coin movement with an unexplained measure.  
  Proposed fix: ビットコインでは、金額の大きいコインのほうが頻繁に動きますが、その差は縮まりました
- **F4** (major, segment 5): 「小口のお釣りのようなコイン」 can suggest a subgroup resembling change outputs. Here, “small change” is a cash analogy for small-value coins generally, not a claim about how those coins were created.  
  Proposed fix: 非常に大きなコインは動かず、少額のコインのほうがよく動くと思うかもしれません。
- **F5** (major, segment 23): After 「年ごとに見る」, 「中間は減速」 can be read as a slowdown in the middle of the period instead of a slowdown among coins in the middle size bands.  
  Proposed fix: ビットコインの年別推移：中くらいの金額のコインは動く頻度が下がり、金額による差は縮まりました
- **F6** (major, segment 24): 「コインが…年に何回使われたか」 can read as a count of uses per coin, and 「色が濃いセルほど速い」 can suggest transaction speed. The chart compares annual amounts used with holdings within each size band.  
  Proposed fix: ビットコインのコインを金額別に分け、年間に使われた量が各区分の保有量の何倍にあたるかを示しています。対象は2014年から2025年までと、2026年の12月8日までです。色が濃いほど、その倍率が高くなります。
- **F7** (major, segment 25): 「サイズ別の支出」「年間回転」「色が濃いセルほど速い」 leave a standalone reader to guess whether the heatmap shows payments, transaction speed, or use relative to holdings.  
  Proposed fix: Replace the opening through 「色が濃いセルほど速い。」 with: ビットコインのコインを金額で八つに分け、年間に使われた量が各区分の保有量の何倍にあたるかを色の濃淡で示した図です。対象は2014年から2025年までと、2026年の12月8日までです。2026年の値は年換算しており、色が濃いほど倍率が高くなります。
- **F8** (major, segment 37): The repeated alt text uses 「サイズ別の支出」「年間回転」「速い」 without making clear what the heatmap measures.  
  Proposed fix: Replace the opening through 「色が濃いセルほど速い。」 with: ビットコインのコインを金額で八つに分け、年間に使われた量が各区分の保有量の何倍にあたるかを色の濃淡で示した図です。対象は2014年から2025年までと、2026年の12月8日までです。2026年の値は年換算しており、色が濃いほど倍率が高くなります。
- **F9** (major, segment 55): 「各大きさのコインが…年に何回使われたか」 can be read as the number of times individual coins were used. The caption refers to amounts used relative to holdings for each size group.  
  Proposed fix: ビットコインのコインを金額別に分け、年間に使われた量が各区分の保有量の何倍にあたるかを、三つの期間について示しています。
- **F10** (major, segment 56): 「サイズ別の支出」「年間回転のドットプロット」 do not tell a standalone reader what the dots measure or distinguish coin use from payments.  
  Proposed fix: ビットコインのコインを金額別に分け、年間に使われた量が各区分の保有量の何倍にあたるかを、三つの期間について点で示した図です。2023–25年は、すべての金額区分の点が以前よりずっと近くに集まっています。
- **F11** (major, segment 65): The repeated alt text uses 「支出」 and 「年間回転のドットプロット」 without explaining what the dots represent.  
  Proposed fix: ビットコインのコインを金額別に分け、年間に使われた量が各区分の保有量の何倍にあたるかを、三つの期間について点で示した図です。2023–25年は、すべての金額区分の点が以前よりずっと近くに集まっています。
- **F12** (major, segment 81): The opening 「ビットコインのコインのサイズ別の支出」 can label the chart as economic spending. The bars show the share of bitcoin used from a particular group of coins, irrespective of whether the movement was a payment.  
  Proposed fix: Replace the opening through 「割合。」 with: ビットコインのコインの動きを金額別に示した図です。縦棒は、100+ BTCのコインから使われたビットコインの総量のうち、10,000 BTC以上のコインから使われた分の割合を示しています。
- **F13** (major, segment 86): The repeated alt text opens with 「サイズ別の支出」, which can be understood as payments rather than the use of coins on-chain.  
  Proposed fix: Replace the opening through 「割合。」 with: ビットコインのコインの動きを金額別に示した図です。縦棒は、100+ BTCのコインから使われたビットコインの総量のうち、10,000 BTC以上のコインから使われた分の割合を示しています。
- **F14** (major, segment 93): 「数時間以内に再び使われるコイン」 suggests that the same coin is used more than once, contrary to the study’s definition. The timing relevant to the holdings bound is from creation to use.  
  Proposed fix: 作成から数時間以内に使われるコインは、週単位や月単位の日付の記録からでは、その保有量を正確に把握しにくいからです。
- **F15** (major, segment 96): The chart title introduces 「回転」 without explaining it. The English uses plain language to describe the convergence.  
  Proposed fix: ビットコインでは、金額の大きいコインと小さいコインで、動く頻度の差が縮まりました
- **F16** (major, segment 97): 「各大きさのコインが…年に何回使われたか」 can suggest repeated use of individual coins rather than a ratio calculated for each size group.  
  Proposed fix: ビットコインのコインを金額別に分け、年間に使われた量が各区分の保有量の何倍にあたるかを、三つの期間について示しています。
- **F17** (major, segment 98): 「サイズ別の支出」「大きさ別回転のスロープチャート」 leave the standalone reader without a clear referent for 43.7 and the other values. They are ratios to holdings, not payment amounts.  
  Proposed fix: ビットコインのコインを金額別に分け、年間に使われた量が各区分の保有量の何倍にあたるかを、三つの時期にわたって線で示した図です（対数目盛り）。100 BTC以上のコインでは順に43.7倍、74.4倍、16.8倍、金額が最も小さいコインでは0.66倍、0.65倍、1.95倍でした。2023-25年には線どうしが近づきました。全区分に当てはめた直線から求めた最大区分と最小区分の比は、順に54倍、38倍、6.5倍でした。
- **F18** (major, segment 108): The repeated alt text uses 「支出」 and 「大きさ別回転」 without making clear what the reported values represent.  
  Proposed fix: ビットコインのコインを金額別に分け、年間に使われた量が各区分の保有量の何倍にあたるかを、三つの時期にわたって線で示した図です（対数目盛り）。100 BTC以上のコインでは順に43.7倍、74.4倍、16.8倍、金額が最も小さいコインでは0.66倍、0.65倍、1.95倍でした。2023-25年には線どうしが近づきました。全区分に当てはめた直線から求めた最大区分と最小区分の比は、順に54倍、38倍、6.5倍でした。
- **F19** (major, segment 124): 「100 BTC以上のコインが…年に何回使われたか」 can read as a count of uses per coin. The figures measure the amount used relative to the holdings of that group.  
  Proposed fix: 100 BTC以上のビットコインのコインについて、年間に使われた量がこの区分の保有量の何倍にあたるかを示しています。
- **F20** (major, segment 125): 「サイズ別の支出」「年間回転のロリポップチャート」 do not establish what the standalone figures measure and can lead readers to take them for payment figures.  
  Proposed fix: 100 BTC以上のビットコインのコインについて、年間に使われた量が保有量の何倍にあたるかを、線の先端の点で示した図です。2014-19年は43.7倍、2020-22年は74.4倍、2023-25年は16.8倍、2026年は12月8日までで18.0倍でした。2026年のデータは検定まで取っておいたものです。
- **F21** (major, segment 128): The repeated alt text leaves 「年間回転」 unexplained and can be read as a chart about payments.  
  Proposed fix: 100 BTC以上のビットコインのコインについて、年間に使われた量が保有量の何倍にあたるかを、線の先端の点で示した図です。2014-19年は43.7倍、2020-22年は74.4倍、2023-25年は16.8倍、2026年は12月8日までで18.0倍でした。2026年のデータは検定まで取っておいたものです。
- **F22** (critical, segment 153): 「送られた金額にお釣りを加えたもの」 explicitly says that a single coin’s amount is the sum of the sent amount and the change. Segment 18 clarifies the English shorthand “plus change”: change is a separate coin.  
  Proposed fix: コインは紙幣ではありません。コインの金額は、送金分なら送られた金額、お釣り分なら返された金額で決まります。コインが動いても、持ち主が自分のウォレット間で移しただけの場合があります。
- **F23** (major, segment 195): 「100 BTC 以上のコインより 4.78 倍古かった」 attaches the multiplier to “older” rather than expressly to the ratio of ages. The reported figure is the ratio of the two groups’ mean ages at spending, not a multiple of the difference between them.  
  Proposed fix: トランザクションの種類の構成を固定すると、1,000–9,999 satsのコインが使われるまでの平均日数は、100 BTC以上のコインの4.78倍でした（95%区間 3.91–5.99、未調整では13.9倍）。単純な一入力の送金に限ると4.40倍でした（2.89–7.16）。対象期間は2014–2025年です。
- **F24** (major, segment 240): 「一日以内に再び使われるコイン」 can imply a second use of the same output. The bound concerns coins used within a day of creation.  
  Proposed fix: Replace 「一日以内に再び使われるコインについて」 with 「作成から一日以内に使われるコインについて」.
- **F25** (major, segment 243): 「区間内で作られて再び使われたコイン」 suggests repeated use of a coin. The timing artifact arises when its creation and its one use fall in the same block interval.  
  Proposed fix: Replace 「区間内で作られて再び使われたコイン」 with 「同じ区間内で作られ、使われたコイン」.
- **F26** (critical, segment 313): 「ビットコインのタイムスタンプ付与はその後」 reads as a statement of when timestamping took place. “Bitcoin timestamp to follow” says it was still to come; it does not record a completed timestamp.  
  Proposed fix: 期間の検定 P009c を実行前にコミットで凍結（ビットコイン上でのタイムスタンプ付けはこの後に行う予定）。一回実行

## Could not verify

- Segment 241: “outside review” can mean an external review or a check performed outside the review process. 「外部レビュー」 selects the first reading; the supplied text does not establish which was intended.

# Translation review: /ja/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a1cd7d80f25ba146ba166ce3ea3e0083057dff5aad48ab10adea1c63eb22073f`; 39103 tokens in, 10074 out; about $0.09.

## Verdict

Only after the fixes below. The title omits Bitcoin, and several passages blur which size bands a result describes, which rate is being compared, or how a statistic is calculated.

## Findings

- **F1** (major, segment 1): 「金額の大きいコイン」 omits Bitcoin, so the standalone title no longer identifies the asset studied.  
  Proposed fix: ビットコインでは、金額の大きいコインのほうが回転が速いものの、その差は縮まりました
- **F2** (major, segment 4): The page heading also omits Bitcoin from 「金額の大きいコイン」.  
  Proposed fix: ビットコインでは、金額の大きいコインのほうが回転が速いものの、その差は縮まりました
- **F3** (major, segment 24): 「小さいほうの複数の帯」 can mean several bands on the smaller side generally. The English locates the slight darkening at the very bottom of the size range.  
  Proposed fix: 2020 年以降、中間の大きさ（0.01 から 1 BTC）の帯のセルは薄くなり、金額が最も小さい側の帯のセルはわずかに濃くなります。
- **F4** (major, segment 36): The repeated heatmap description also broadens “the smallest sizes” to 「小さいほうの複数の帯」.  
  Proposed fix: 2020 年以降、中間の大きさ（0.01 から 1 BTC）の帯のセルは薄くなり、金額が最も小さい側の帯のセルはわずかに濃くなります。
- **F5** (major, segment 50): 「金額の大きいほうの複数の帯に集まっています」 says the darkest cells are concentrated in several larger bands. The English locates those cells in the largest size bands.  
  Proposed fix: 2022 年までは、最も濃いセル、つまり回転が最も高かった年のセルは、金額が最も大きい側の帯にあります。
- **F6** (major, segment 77): 「ウォレット内での資金の移動」 can suggest movement within a single wallet. “Internal shuffling” refers to movement internal to the exchange or custodian and does not impose that restriction.  
  Proposed fix: 「取引所やカストディアンのウォレット内での資金の移動」を「取引所やカストディアンが自らのウォレットで行う内部の資金移動」に置き換えます。
- **F7** (critical, segment 92): The last sentence switches from the defined turnover measure 「回転」 to 「支出率」. Next to 「支出額」, this can make the two halves sound like shares of spending, when the point is that more than half of spent value does not establish at least half of turnover.  
  Proposed fix: つまり、これらのコインは使われたビットコインの総量の半分超を占めていましたが、その期間の回転の少なくとも半分をこれらのコインで説明できるとは、データからは言えません。
- **F8** (major, segment 121): 「支出率」 introduces an undefined rate in the pre-set check. The quantity compared with the 2020–22 level is the same annual turnover measure used elsewhere.  
  Proposed fix: 2026 年（12月8日まで）の 100 BTC 以上のコインの回転は、2020–22 年の水準の半分以下だったか、というものです。
- **F9** (major, segment 134): 「異なる人の間でお金が持ち主を変えることではありません」 can read as a denial that any of the counted movements change ownership. The English distinguishes what the measure tracks from transfers between different people.  
  Proposed fix: 測っているのはコインの移動であって、異なる人の間でお金が移ったかどうかではありません。
- **F10** (major, segment 136): 「価格変動によって異なる金額のコインが作られ」 adds a specific coin-creation mechanism. The English only proposes that price changes may shift amounts across the fixed BTC bands.  
  Proposed fix: 「価格変動によって異なる金額のコインが作られ、ビットコイン建ての固定区分のうち別の帯に入ること」を「価格変動により、ビットコイン建ての固定区分で金額がどの帯に入るかが変わること」に置き換えます。
- **F11** (critical, segment 177): 「作られた出力の累計から使われた出力の累計を差し引いたもの」 can be read as defining stock only by output count, even though the value-turnover denominator is stock measured in sats.  
  Proposed fix: 各帯のストックは、件数と金額のそれぞれについて、ジェネシス以降に作られた出力の累計から使われた出力の累計を差し引いたものです。
- **F12** (critical, segment 177): 「ln 回転の傾きの 7 倍の exp」 does not clearly put the factor of 7 inside the exponential. The tested statistic is exp of seven times the slope, not seven times the exponential of the slope.  
  Proposed fix: （b1–b8 にわたる回転の自然対数の傾きを 7 倍し、その値を exp の引数としたもの）
- **F13** (major, segment 177): 「回転はコインの移動を数える」 suggests that turnover tallies individual movements. Here “counts” means that the calculation includes those movements, including internal transfers and change.  
  Proposed fix: 回転の計算には、内部の送金やお釣りを含むコインの移動が反映されます。
- **F14** (major, segment 179): 「極端なコインへの感度」 leaves the reader guessing what is extreme about the coins. The outcome label refers to coins at the extreme upper end of the amount range, not coins with unusual behavior.  
  Proposed fix: 「極端なコインへの感度は不支持」を「最大級のコインへの感度は不支持」に置き換えます。
- **F15** (major, segment 228): The H3 label 「極端なコインへの感度」 likewise fails to identify amount as the relevant dimension, although the test definition makes the threshold explicit.  
  Proposed fix: H3 最大級のコインへの感度：
- **F16** (major, segment 238): 「各コインの作成を…区間の初めに日付付ける」 obscures the key methodological assumption: the records treat creation as occurring at the start of the bin, not on the actual day.  
  Proposed fix: これらの記録では、各コインの作成時点を、そのコインが属する 1,000 ブロック区間の開始時点として扱います。
- **F17** (critical, segment 239): After 「それらのコインを除くと」, the new sentence starting 「一方」 makes 49.4–57.0 sound like an unadjusted 2014–19 figure. The English compares the two periods with the largest coins excluded from both.  
  Proposed fix: それらのコインを除いた場合、2014–19 年の回転は 49.4–57.0 で、2020–22 年の回転は少なくとも 39.3 ですが、後者には有限の上限がありません。
- **F18** (critical, segment 242): 「累積で作られたコインと sats から使われたものを引いたもの」 makes only creation explicitly cumulative and does not clearly pair coin counts with counts and sats with sats. Stock subtracts cumulative spending from cumulative creation in both units.  
  Proposed fix: <b>ストック：</b>各帯の各 UTC 日までに作られたコインの累計件数と累計 sats から、その日までに使われたコインの累計件数と累計 sats をそれぞれ差し引いたものです。
- **F19** (major, segment 242): The broken construction 「それをその帯の日次ストックを年ごとに平均し」 obscures the order of operations. The denominator is the average of the twelve yearly mean daily stocks, not an average of yearly turnover ratios.  
  Proposed fix: <b>価値回転 V：</b>分子は、2014–2025 年にその帯から使われた sats の合計を 12 で割った値です。分母は、その帯の日次ストックを年ごとに平均し、その十二年分の年平均をさらに平均した値です。V は分子を分母で割った値です（平均の比なので、下の表の年ごとの比の単純平均とは一致しません。b8 は 44.70 対 44.57、b1 は 1.14 対 1.03）。

## Could not verify

- The rendered charts and tables were not supplied, so I could compare their labels and descriptions only with the English text provided, not with the visuals themselves.

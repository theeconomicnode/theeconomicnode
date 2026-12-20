# Translation review: /ja/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `a2e21c1c9df841153393e1823c40bf0f7b8762bc6e30c0e9f6f8cd5dbfd842e9`; 41535 tokens in, 11602 out; about $0.10.

## Verdict

Only after the fixes below. The translation needs to distinguish the overcounted stock from the amount of the overcount, describe the quarter-start correction accurately, and make clear when a figure measures the amount of bitcoin spent rather than the number of coins spent or bitcoin’s market value.

## Findings

- **F1** (major, segment 2): 「コインの高齢化だけによる分は未解決です」 leaves unclear what is unresolved. The English says the size of that contribution is unresolved, not that the study could not identify any contribution.  
  Proposed fix: ビットコイン全体では以前ほど使われていませんが、その減少のうち、コインが古くなったことだけでどれほど説明できるかは、まだ分かっていません。
- **F2** (major, segment 15): 「この研究の層」 is a literal rendering that does not tell a Japanese reader that this label introduces the study’s three parts.  
  Proposed fix: この研究の構成
- **F3** (major, segment 26): 「出力一つ当たりの年間使用回数の残差」 introduces the unexplained protocol term 「出力」 into standalone alt text and does not tell the reader what zero means.  
  Proposed fix: 2014 年から 2026 年までのビットコインのコインの使用頻度を、金額帯別に示す折れ線グラフです。コイン一つ当たりの年間使用回数を、過去の同じ年齢のコインと比べています。0.01 BTC 未満のコインは 2018 年以降、差がゼロを上回り、2023–25 年には年約 +0.18 回でした。より大きなコインはゼロ付近か、それ以下でした。
- **F4** (major, segment 31): The duplicate alt text also adds 「出力」 without explaining it and leaves 「残差」 without a readable comparison.  
  Proposed fix: 2014 年から 2026 年までのビットコインのコインの使用頻度を、金額帯別に示す折れ線グラフです。コイン一つ当たりの年間使用回数を、過去の同じ年齢のコインと比べています。0.01 BTC 未満のコインは 2018 年以降、差がゼロを上回り、2023–25 年には年約 +0.18 回でした。より大きなコインはゼロ付近か、それ以下でした。
- **F5** (major, segment 42): 「各年齢のコインが保有する」 makes the coins the holders. The chart shows how the amount of bitcoin contained in coins was distributed across coin age groups.  
  Proposed fix: コインに含まれるビットコイン総量の年齢別内訳、2012 年から 2026 年
- **F6** (critical, segment 50): 「価値の 21%」 can be read as a share of market value when the caption is reused on its own. The denominator is the amount of bitcoin in existing coins.  
  Proposed fix: 作成から 4 年以上のコインが、既存のコインに含まれるビットコイン総量に占めた割合は、2016 年に 21%、2025 年に 39% でした。ラベルは 2026 年の値です。
- **F7** (major, segment 58): 「4 年以上」 drops the age reference explicit in “years old”; on its own it can be read as a period over which the percentages were measured.  
  Proposed fix: 作成から 4 年以上のコインが、既存のコインに含まれるビットコイン総量に占めた割合：21%（2016 年）、39%（2025 年）。
- **F8** (major, segment 64): 「実測の支出速度（ビットコインの量ベース）」 leaves the unitless values unexplained in standalone alt text. This is the annual amount spent from existing coins relative to the amount of bitcoin in those coins, not a count of moves.  
  Proposed fix: 2012 年から 2026 年までのデータを三本の線で示します。既存のコインに含まれるビットコインの総量に対し、年間に使われた量の比率は、実測で約 0.99（2016–17 年）から 0.63（2023–25 年）に下がりました。コインの年齢構成の変化だけを反映した推計では 0.79 から 0.60 に下がり、年齢構成を固定した場合の低下幅はそれより小さくなりました。
- **F9** (major, segment 69): The duplicate alt text also gives 「支出速度」 values without saying what is divided by what.  
  Proposed fix: 2012 年から 2026 年までのデータを三本の線で示します。既存のコインに含まれるビットコインの総量に対し、年間に使われた量の比率は、実測で約 0.99（2016–17 年）から 0.63（2023–25 年）に下がりました。コインの年齢構成の変化だけを反映した推計では 0.79 から 0.60 に下がり、年齢構成を固定した場合の低下幅はそれより小さくなりました。
- **F10** (critical, segment 100): In 「352,633 BTC が含まれていて、これまでに作られたビットコインの総量を上回っていました」 the last clause can be read as referring to the 352,633 BTC. The English attachment is ambiguous, but segments 177 and 227 identify each inflated stock total, not the overcount itself, as exceeding issuance.  
  Proposed fix: そのため、2010 年以降の各期初の集計には、すでに使われて存在しなくなったコインの 352,633 BTC が含まれていました。期初の集計値はいずれも、その時点までに作られたビットコインの総量を上回っていました。
- **F11** (critical, segment 112): 「価値の 2%」 can be read as a percentage of market value. Both 2% and 22% refer to the share of the bitcoin in the age group that was spent annually.  
  Proposed fix: 作成から 4–8 年のコインに含まれるビットコインのうち、年間に使われた割合は、2013–16 年に 2%、2022–25 年に 22% でした。
- **F12** (major, segment 120): 「4–8 年」 omits “old.” Without the chart it can be mistaken for a measurement period rather than the age of the coins.  
  Proposed fix: 作成から 4–8 年のコインに含まれるビットコインのうち、年間に使われた割合：2%（2013–16 年）、22%（2022–25 年）。
- **F13** (major, segment 131): 「作られる小口のコインの種類が変わったため」 narrows the alternative explanation to a change in the types themselves. The English leaves open whether the result reflects what kinds of small coins are being created, including a different mix of existing types.  
  Proposed fix: 小口のコインに関する結果は、同じようなコインが以前より早く使われるようになったためではなく、現在どのような小口のコインが作られているかによるものかもしれません（たとえば、ウォレットがお釣りを返す方法の変化や、データを含むコインです）。
- **F14** (major, segment 140): 「その後の数か月」 can mean the few months immediately following the first weeks. “Its later months” refers more generally to later months within the coin’s first year.  
  Proposed fix: コインが作られてから最初の一年のうち、コインが使われる時期は、最初の数週間から、同じ一年のもっと後の時期へと移ったのでしょうか？
- **F15** (major, segment 177): 「四半期開始後の出力」 does not say that the outputs were created after the quarter began. That creation-time condition is what made their inclusion in the starting stock an error.  
  Proposed fix: 外部レビュー（指摘事項 11）で、この近似によって四半期の開始後に作られた出力が期初ストックに含まれていたことが分かり、近似データを正確なファイルに置き換えました。
- **F16** (major, segment 179): 「価値流通速度」 makes the result sound like a measure of value circulating generally. This is the study’s existing-stock spending measure by amount of bitcoin, not the broader circulation measure distinguished in segments 18 and 149.  
  Proposed fix: 「価値流通速度の低下」を「ビットコイン量ベースの支出速度の低下」に、「構成固定の速度」を「年齢構成を固定した場合の支出速度」に変更してください。
- **F17** (critical, segment 189): 「価値加重の支出速度」 and 「その価値の 21%」 can suggest market-value weighting. The weights and the denominator for both age shares are amounts of bitcoin in the existing stock.  
  Proposed fix: <span class="fmeta"><a href="#finding-F2">知見 2</a> · 観察 · <b>支持</b></span><br>既存ストックの支出速度（ビットコイン量ベース）は、2016–17 年に平均で年約 0.99、2023–25 年に 0.63 でした。作成から四年以上経った出力に含まれるビットコインは、既存ストックのビットコイン総量のうち、2016 年には 21%、2025 年には 39% を占めました。
- **F18** (major, segment 190): 「価値流通速度」 obscures which rate fell: the existing-stock spending rate measured by amount of bitcoin.  
  Proposed fix: 「2016–17 年から 2023–25 年への価値流通速度の低下」を「2016–17 年から 2023–25 年にかけての、既存ストックの支出速度（ビットコイン量ベース）の低下」に変更してください。
- **F19** (major, segment 191): 「2013–16 年の年齢構成では、2023–25 年の価値流通速度は」 does not make clear that this is the later spending rate calculated with the earlier age mix held fixed, and uses the ambiguous measure label 「価値流通速度」.  
  Proposed fix: 年齢構成を 2013–16 年のままに固定すると、2023–25 年の支出速度（ビットコイン量ベース）は 2016–17 年の水準の 0.82（0.68–0.99）です。
- **F20** (major, segment 192): 「出力の日付を各四半期の初めちょうど」 makes the exact method sound as if it assigned outputs a creation date at the quarter boundary. The exact method determined which outputs already existed at that boundary.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">知見 5</a> · 解釈 · <b>支持</b></span><br>出力の作成時点を 1,000 ブロック区間の開始点で近似する方法と、各四半期の初めに存在していた出力を正確に特定する方法とでは、コインの高齢化で説明される割合が 0.74（支持）と 0.54（未解決）で異なりました。ビットコイン量ベースの結果を経済的にどう解釈するかは、この測定方法の選択に左右されます。
- **F21** (major, segment 197): 「価値流通速度」 makes H1 sound as if it tests a general circulation rate rather than the spending rate for existing stock measured by amount of bitcoin.  
  Proposed fix: 「価値流通速度の低下」を「既存ストックの支出速度（ビットコイン量ベース）の低下」に変更してください。
- **F22** (major, segment 200): 「構成固定の価値流通速度」 does not identify the fixed composition as the coin age mix or the measure as the bitcoin-amount spending rate.  
  Proposed fix: H2：年齢構成を固定した場合の支出速度（ビットコイン量ベース）、2023–25 年 ÷ 2016–17 年。
- **F23** (major, segment 206): The table heading 「期間別の価値流通速度」 does not identify the metric as the existing-stock spending rate by amount of bitcoin.  
  Proposed fix: 期間別の既存ストックの支出速度（ビットコイン量ベース、四半期の開始時点で区間を分割した版）
- **F24** (major, segment 229): 「年齢帯別の使われた価値」 can be read as market value spent by age group. The cited source publishes the amount of bitcoin spent in each coin age band.  
  Proposed fix: <a href="https://arxiv.org/abs/2607.03124">Open Bitcoin Metrics</a> は、使われたビットコインの量をコインの年齢帯別に公開しています。
- **F25** (major, segment 237): 「件数と価値」 could mean transaction counts and market value. “Count vs value” here is the comparison of results by number of outputs and by amount of bitcoin.  
  Proposed fix: 創設者との探索セッション（1% のサンプル、次にチェーン全体。出力数ベースとビットコイン量ベースの比較。残存）

## Could not verify

- Only the supplied strings were available; the rendered charts and their accessibility presentation could not be checked.
- The direction implied by the English wording in segment 192 could not be reconciled with segments 195–199 and 226, which assign 0.74 to the proxy run and 0.54 to the exact quarter-start run. The proposed wording preserves that documented pairing.

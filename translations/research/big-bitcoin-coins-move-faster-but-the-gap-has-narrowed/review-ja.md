# Translation review: /ja/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `33710d0bc43cc2ab1ac0b8b6249a8f2e8e0728d345558e2d952b60cf3a9391b4`; 42259 tokens in, 10464 out; about $0.09.

## Verdict

Only after the fixes below. The titles overstate the size relationship, several standalone chart descriptions obscure what is being compared, and some wording risks confusing on-chain coin movement with economic spending. The authors should also clarify what “outside review” means in segment 241 before publication.

## Findings

- **F1** (critical, segment 1): 「金額の大きいコインほどよく動く」 implies that movement increases with each step up in coin size. The English title says that large coins move more often than small coins; it does not claim a size-by-size ordering.  
  Proposed fix: ビットコインでは、金額の大きいコインは小さいコインより頻繁に動きますが、その差は縮まりました
- **F2** (major, segment 2): 「ビットコインのコインは、金額の大きさで動く頻度を予測できるか」 leaves it unclear what is being predicted about the coin. In the standalone description, 「差は約 54 倍から」 also leaves the reader to infer that the figures are ratios of movement frequency.  
  Proposed fix: ビットコインのコインが動く頻度は、そのコインの金額から予測できるのでしょうか。2014–2025 年には、金額の大きいコインのほうが小さいコインよりはるかに頻繁に動きましたが、その頻度の比は約 54 倍から 2023–25 年には 6.5 倍に縮まりました。
- **F3** (critical, segment 4): 「金額の大きいコインほど頻繁に動く」 turns a comparison of large and small coins into a claim that frequency increases at each successive size.  
  Proposed fix: ビットコインでは、金額の大きいコインは小さいコインより頻繁に動きますが、その差は縮まりました
- **F4** (major, segment 15): 「この研究の層」 is a literal accessibility label that can be read as layers of the research data or method rather than navigation among the three parts of the publication.  
  Proposed fix: この研究の構成
- **F5** (major, segment 25): The standalone alt text switches from 「区分」 to the unexplained label 「帯」, uses 「12 の通年」 for the years with full coverage, and ends with 「100+ BTC は…106.8」 without identifying 106.8 as annual turnover relative to holdings.  
  Proposed fix: ビットコインのコインを金額で八つに分け、年間に使われた量が各区分の保有量の何倍だったかを色の濃淡で示した図です。2014 年から 2025 年までと、2026 年の12月8日まで（2026 年は年率換算）を示します。色が濃いほど倍率が高くなります。100 BTC 以上の区分は、通年のデータがある 12 年のうち 8 年で倍率が最も高く、どの年も三位以内でした。2020 年以降、中間の区分（0.01 から 1 BTC）は色が薄くなり、最も金額の小さい側の区分はわずかに濃くなりました。100 BTC 以上の区分の倍率は 2022 年に 106.8 倍で最も高く、2023 年以降は 12.7～19.1 倍でした。
- **F6** (major, segment 37): The duplicate alt text switches from 「区分」 to 「帯」 without explanation. 「12 の通年」 obscures the coverage, and 「100+ BTC は…106.8」 does not state that the final numbers are annual turnover multiples.  
  Proposed fix: ビットコインのコインを金額で八つに分け、年間に使われた量が各区分の保有量の何倍だったかを色の濃淡で示した図です。2014 年から 2025 年までと、2026 年の12月8日まで（2026 年は年率換算）を示します。色が濃いほど倍率が高くなります。100 BTC 以上の区分は、通年のデータがある 12 年のうち 8 年で倍率が最も高く、どの年も三位以内でした。2020 年以降、中間の区分（0.01 から 1 BTC）は色が薄くなり、最も金額の小さい側の区分はわずかに濃くなりました。100 BTC 以上の区分の倍率は 2022 年に 106.8 倍で最も高く、2023 年以降は 12.7～19.1 倍でした。
- **F7** (major, segment 56): 「すべての大きさの点」 can refer to dots of different physical sizes. The English compares the positions of dots representing different coin amounts.  
  Proposed fix: ビットコインのコインを金額別に分け、年間に使われた量が各区分の保有量の何倍だったかを、三つの期間について点で示した図です。2023–25 年は、各金額区分を示す点どうしが、ほかの期間よりずっと近くに集まっています。
- **F8** (major, segment 65): 「すべての大きさの点」 can be read as dots of different physical sizes, not as the dots for all coin-amount groups.  
  Proposed fix: ビットコインのコインを金額別に分け、年間に使われた量が各区分の保有量の何倍だったかを、三つの期間について点で示した図です。2023–25 年は、各金額区分を示す点どうしが、ほかの期間よりずっと近くに集まっています。
- **F9** (major, segment 98): 「当てはめから求めた最大サイズ帯と最小サイズ帯の回転の比」 introduces 「サイズ帯」 and 「回転」 after defining the measure in plain language. In standalone alt text, it is hard to tell that these are fitted ratios of the same annual measure, not ratios calculated directly from the listed endpoint values.  
  Proposed fix: 金額別のデータに線を当てはめて推定すると、最も金額の大きい区分の年間の倍率は、最も小さい区分の順に 54 倍、38 倍、6.5 倍でした。
- **F10** (major, segment 107): 「最大サイズ帯と最小サイズ帯の回転の比」 relies on the article's defined term 「回転」 in a chart annotation. It should identify the plotted measure and retain the distinction between a fitted and a directly observed ratio.  
  Proposed fix: 金額別のデータに線を当てはめて推定した、最大と最小の金額区分の年間使用量（保有量に対する倍率）の比：2014–19 年 54×、2020–22 年 38×、2023–25 年 6.5×。
- **F11** (major, segment 108): 「当てはめから求めた最大サイズ帯と最小サイズ帯の回転の比」 uses unexplained terms in standalone alt text. It does not clearly connect the fitted ratios to the annual measure described at the start.  
  Proposed fix: 金額別のデータに線を当てはめて推定すると、最も金額の大きい区分の年間の倍率は、最も小さい区分の順に 54 倍、38 倍、6.5 倍でした。
- **F12** (major, segment 117): 「最大サイズ帯と最小サイズ帯の回転の比」 leaves the chart reader to look up 「回転」 in the article rather than identifying what the fitted ratios compare.  
  Proposed fix: 金額別のデータに線を当てはめて推定した、最大と最小の金額区分の年間使用量（保有量に対する倍率）の比：54×、38×、6.5×。
- **F13** (major, segment 120): 「単純な会計」 suggests bookkeeping rather than an arithmetic breakdown between two selected years. In the same paragraph, 「支出」 can be read as economic expenditure, although the quantity is the bitcoin in coins used up on-chain.  
  Proposed fix: 「これは選んだ二つの年の数値を使った単純な内訳計算であり、私たちの検定の一つでも、変化の理由を説明するものでもありません。」この段落の「支出」は「使われたビットコインの量」としてください。
- **F14** (major, segment 125): 「ロリポップチャート」 is unexplained jargon in standalone alt text. 「検定まで取っておいた 2026 年」 also makes the year, rather than its data, the thing held out.  
  Proposed fix: 100 BTC 以上のビットコインのコインについて、年間に使われた量が保有量の何倍だったかを、先端に点の付いた線で示した図です。2014-19 年は 43.7 倍、2020-22 年は 74.4 倍、2023-25 年は 16.8 倍でした。検定まで取っておいた 2026 年のデータ（12月8日まで）では 18.0 倍でした。
- **F15** (major, segment 128): 「ロリポップチャート」 is unexplained jargon in standalone alt text, and 「検定まで取っておいた 2026 年」 does not clearly say that the 2026 data were held out.  
  Proposed fix: 100 BTC 以上のビットコインのコインについて、年間に使われた量が保有量の何倍だったかを、先端に点の付いた線で示した図です。2014-19 年は 43.7 倍、2020-22 年は 74.4 倍、2023-25 年は 16.8 倍でした。検定まで取っておいた 2026 年のデータ（12月8日まで）では 18.0 倍でした。
- **F16** (major, segment 141): 「ウォレットのコイン選択とお釣りの既定設定」 can mean coin selection in general and defaults only for change. The English identifies the wallet defaults for both as possible mechanisms.  
  Proposed fix: ウォレットの既定設定（コインの選び方やお釣りの扱い）
- **F17** (major, segment 142): 「上位の大きさは主に支出が減ったため」 can be read as a finding that economic expenditure fell. The breakdown shows that less bitcoin was used from coins in the largest size groups; it does not show whether holders spent less money.  
  Proposed fix: 中間の金額区分で回転が鈍ったのは主に保有量が増えたためで、金額の大きい区分では主に使われたビットコインの量が減ったためです。
- **F18** (major, segment 153): 「お金の一片の大きさ」 suggests physical dimensions rather than monetary amount, and 「貯めこまれている」 suggests hoarding rather than ordinary saving. Both alter the economic question for general readers.  
  Proposed fix: ビットコインを使っていない方にとっての、より広い問いは、紙幣一枚やコイン一つの金額から、それが貯蓄として保有されているのか、使われているのかがわかるのか、ということです。
- **F19** (major, segment 169): 「より多く動き」「より動きが少ない」 can refer to the amount of bitcoin moved rather than how often it moves. That distinction matters in the translated title of the related study.  
  Proposed fix: <b>この研究が背景を補う関連研究：</b> <a href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins move more; bitcoin overall moves less [少額のビットコインのコインはより頻繁に動く一方、ビットコイン全体では動く頻度が低い]</a>。
- **F20** (major, segment 241): 「外部レビュー」 commits to the reading that this check was an external review. The English “outside review” could instead mean that the check was done separately from the review. Those readings give the check different provenance.  
  Proposed fix: 別途行ったチェックなら「<b>実行後の上下限のチェック（レビューとは別に実施）：</b>」、外部のレビュアーが行ったチェックなら「<b>実行後の上下限のチェック（外部レビュアーが実施）：</b>」としてください。
- **F21** (major, segment 295): 「これは支出側だけ」 can suggest that the check covers economic expenditures. The stated limitation is that it examines only coins that were used up, without recomputing turnover relative to holdings.  
  Proposed fix: ここで分析したのは使われたコインだけです。この研究の主要な尺度である回転（フロー ÷ ストック）は、ここでは再計算していません。

## Could not verify

- Segment 241: whether “outside review” means the check was performed outside the review process or by an external reviewer.

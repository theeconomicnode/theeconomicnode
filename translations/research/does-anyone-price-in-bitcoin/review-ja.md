# Translation review: /ja/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `40a9f8b616453253cb9eb1eb840eae8c80239b4f23406dfc870d9160e2a829a8`; translation sha256 `6f6287460737596532a1881c388cb399880c50ef58cdf43d9414ea6c1fe1138b`; 39021 tokens in, 11753 out; about $0.10.

## Verdict

Only after the fixes below. The Japanese needs to distinguish period averages from pooled shares, daily-group comparisons from claims about every individual day, and what the study measures from what it infers. The labels for the crossover check should also identify the start of a sustained lead.

## Findings

- **F1** (critical, segment 13): 「2015–19 年の平均 21.5% から 2022–26 年には 6.7%」 explicitly identifies only the first figure as an average. The 6.7% is also a mean of annual shares, not a share calculated by pooling the period’s outputs.  
  Proposed fix: 1,000 sats の整数倍である出力の割合は、年ごとの値を平均すると、2015–19 年の 21.5% から 2022–26 年の 6.7% に低下しました。
- **F2** (critical, segment 19): 「2015–19 年の平均が 21.5%、2022–26 年が 6.7%」 leaves the second figure open to being read as a pooled share. The English applies “averaged” to both periods.  
  Proposed fix: 1,000 sats の整数倍である出力の割合は、年ごとの値を平均すると、2015–19 年は 21.5%、2022–26 年は 6.7% でした。
- **F3** (major, segment 44): 「最も多く現れます」 can suggest the largest number of outputs. The chart compares shares, not counts, across groups with different numbers of days.  
  Proposed fix: ドルで切りのいい金額の割合は、平穏な日に最も高くなります
- **F4** (critical, segment 58): 「行われている取引の中身も異なります」 says that the contents of transactions differ. The English says the days differ in activity as well as in detection; it does not identify what the transactions contain or represent.  
  Proposed fix: オレンジの棒はわずかに伸びるので、平穏な日と変動の大きい日とでは、検出のされ方だけでなく、見られる活動にも違いがあります。
- **F5** (critical, segment 71): 「すべての日でも平穏な日でもドルが上回っています」 can be read as a lead on every individual day. The finding compares annual results for two groups: all days pooled and calm days only.  
  Proposed fix: 2025年以降、全日を対象に集計しても、平穏な日だけを対象に集計しても、ドルが上回っています
- **F6** (major, segment 83): 「価格を表すのか、購入額を表すのか」 leaves the two possibilities hard to distinguish: a purchase amount can simply be a price paid. In context, the second possibility is a purchase of bitcoin for a specified dollar amount.  
  Proposed fix: ドルで切りのいい金額が何かの価格を表すのか、それともビットコインを購入する際に指定したドル額を表すのか
- **F7** (major, segment 93): 「その件数から…差し引いて、ドルで切りがいいものとします」 makes the chance correction sound like a way to classify individual outputs. It adjusts the aggregate count; it does not identify which outputs landed in the band by chance.  
  Proposed fix: その日の終値で換算した金額が、切りのいいドル額（1、2、2.5、5 のいずれかに 10ⁿ を掛けた額）の 1% 以内に入る出力を数えます。ドルで切りのいい出力の推定件数は、この件数から、偶然その範囲に入ると見込まれる件数を差し引いたものです。
- **F8** (major, segment 99): 「10,000 sats の基準で判定できる下限」 suggests that outputs below the threshold cannot be evaluated. They can be evaluated: they cannot qualify as round under that criterion, but they are not thereby excluded from the comparison.  
  Proposed fix: 小口出力には、10,000 sats 未満で、この基準では切りがいいと数えられないものもありますが、大口出力がこの下限を下回ることはありません。
- **F9** (major, segment 122): 「はるかに多くなっています」 can imply that bitcoin rounding among large outputs has increased over time, especially after the preceding sentences on declines. The English makes only a comparison with dollar rounding.  
  Proposed fix: 大口出力では、ビットコインで切りのいい金額の割合は、ドルで切りのいい金額の割合を大きく上回ります。
- **F10** (major, segment 123): 「ビットコインの切りのよさが上回っています」 sounds like a comparison of how round the amounts are. The finding compares the shares of outputs that meet each criterion.  
  Proposed fix: この水準では、ビットコインで切りのいい金額の割合が、今もドルで切りのいい金額の割合を上回っています。
- **F11** (critical, segment 127): 「その適用範囲を限定した場合」 restricts “qualifies” to a narrowing of scope. Later evidence can also warrant a qualification without narrowing where the finding applies.  
  Proposed fix: ステータスが変わるのは、後から得られた証拠によって知見が再現された場合、その知見に留保や条件を付ける必要が生じた場合、またはその知見と矛盾する証拠が得られた場合に限られます。
- **F12** (major, segment 157): 「どちらにも働く点」 suggests that the listed effects work in both directions. “Either way” introduces points relevant to the comparison without assigning them a direction.  
  Proposed fix: <b>比較の際に共通して注意すべき点：</b>
- **F13** (major, segment 160): 「どの検定結果も順序も変わりません」 can be read as saying that none of the numerical test results changes, although the sentence gives an example of a changed value. What stays the same is the decision under each test and the ordering.  
  Proposed fix: 正確な比を使うと各年のドルの割合が約 0.1 パーセントポイント下がります（2025 年：3.94% から 3.82%）が、どの検定の判定も、数値の大小関係も変わりません。
- **F14** (major, segment 195): 「交差年は変わらない」 can be read as referring to any crossing of the two series. A2 checks whether restricting the sample to calm days changes the year in which the sustained dollar lead begins.  
  Proposed fix: 平穏日（一日の値幅がおよそ 3% 以内）に限っても、ドルが継続して上回り始める年は変わらない
- **F15** (major, segment 198): 「ボラティリティで交差は説明できるか？」 does not say what crosses and can refer to any of the chart’s crossings, rather than the shift to a sustained dollar lead.  
  Proposed fix: ドルが継続して上回るようになったことは、ボラティリティで説明できますか？
- **F16** (major, segment 261): The construction 「出力の数を…水準…を上限として設定し」 obscures what is set. The 2022 count is a ceiling applied to the later counts, not a replacement count assigned to each year.  
  Proposed fix: 2022–26 年のシンプルなトランザクションの小口出力の件数には、2022 年の水準（年 60.0 百万件、2026 年は 343 日分に按分）を上限として設け、それを超える出力はすべてビットコインで切りがよくないものとして扱います。
- **F17** (major, segment 263): 「出力が大幅に減った可能性」 recasts “emptied the simple group” as a decline in total output count. The stated concern is that exchanges moving to batches may have hollowed out the simple group, which is why the check pools shapes.  
  Proposed fix: 取引所がバッチ型のトランザクションに移行して、シンプルなトランザクションのグループが空洞化した可能性を考慮し、統合を除くすべての形状をまとめたもの
- **F18** (major, segment 284): 「交差年の平穏日チェック」 leaves the audit label open to being read as a check of any crossing year. The check concerns when the sustained dollar lead began.  
  Proposed fix: ドルが継続して上回り始めた年の平穏日チェック

## Could not verify

- Segment 197: The English does not explicitly say what “or above” modifies. The Japanese takes it to mean coarser rounding increments, but the supplied results establish the comparison at 10,000 sats and 1,000 sats only.

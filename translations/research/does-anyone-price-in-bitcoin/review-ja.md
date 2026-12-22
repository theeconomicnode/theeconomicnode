# Translation review: /ja/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `7a1f62273e8105f66fec9a57b395a7e7389b3017d5a5abe6dc8ccb43fa0d6e16`; 43077 tokens in, 9400 out; about $0.09.

## Verdict

Only after the fixes below. The translation can be published as a labelled translation once it distinguishes transaction outputs from payments in the opening, clarifies the dollar-rounding threshold, and fixes the wording that can mislead readers when descriptions, chart text, and questions appear on their own.

## Findings

- **F1** (major, segment 2): In the standalone description, 「凍結した予測を検定しました」 can sound as though the predictions were put on hold. The English says the predictions were finalized before the data was opened and then tested.  
  Proposed fix: ビットコインの少額の金額は今、ドルとビットコインのどちらで切りがいいのでしょうか。データを開く前に予測を確定し、2010年以降のすべてのブロックを対象に、その予測が成り立つかを調べました。
- **F2** (major, segment 5): 「トランザクションが支払ったすべての金額」 describes all the recorded amounts as amounts paid. The English refers to what transactions output, which can include change and transfers between a person's own wallets. 「財布」 also departs from the glossary for the Bitcoin term.  
  Proposed fix: ビットコインの公開記録には、トランザクションの出力（アウトプット）に記されたすべての金額が残ります。支払いの金額も、おつりの金額も、同じ人のウォレット間で移した金額も含まれます。
- **F3** (major, segment 14): 「この研究の層」 does not identify the three-part navigation for a reader who encounters the label on its own. It can be read as referring to strata within the research rather than parts of the publication.  
  Proposed fix: この研究の構成
- **F4** (major, segment 21): 「本実行」 is opaque in a chart source line read on its own. It does not plainly identify the source as the study's main analysis run.  
  Proposed fix: 出典：The Economic Nodeが2026年12月10日に行った主分析。2026年のデータは通年ではありません（1月1日から12月9日まで）。
- **F5** (major, segment 29): 「本実行」 is not a clear standalone source label for the study's main analysis run.  
  Proposed fix: 出典：The Economic Nodeの主分析。2025年（暦年）。シンプルなトランザクションの出力154.5百万件。
- **F6** (major, segment 39): On its own, 「平穏な日」 does not tell a Japanese reader that the chart groups days by how much Bitcoin's price moved. 「最も高くなります」 also reads like a general rule rather than a description of what the chart showed.  
  Proposed fix: ビットコインの価格変動が最も小さい日には、ドルで切りのいい金額の割合が最も高くなっていました
- **F7** (major, segment 66): The standalone title leaves 「平穏な日」 unexplained and says only 「ドルが上回っています」, which can be read as a claim about currencies rather than the relative frequency of round amounts.  
  Proposed fix: 2025年以降、すべての日で集計しても、ビットコインの価格変動が小さい日だけで集計しても、ドルで切りのいい金額の割合が上回っています
- **F8** (major, segment 72): 「本実行と平穏日チェック」 leaves both chart sources in shorthand. Read apart from the article, it does not make clear that the sources are the main analysis and the check restricted to days with little price movement.  
  Proposed fix: 出典：The Economic Nodeが2026年12月10日に行った主分析と、価格変動の小さい日に限ったチェック。*2026年のデータは通年ではありません（1月1日から12月9日まで）。
- **F9** (major, segment 83): 「端数の測定」 means measuring fractional or leftover amounts. The study measures how often recorded amounts are round, not the size or presence of a remainder.  
  Proposed fix: 価格が今ではビットコインで決められているという話を聞いても、記録された金額がどの通貨で切りがいいかを調べたこの結果は、その話をほとんど裏付けません。
- **F10** (major, segment 85): In a standalone question for general readers, 「計算単位」 can be understood as a unit used for arithmetic rather than a monetary unit in which values are expressed.  
  Proposed fix: ビットコインは、物やサービスの価値を表す単位として使われていますか？
- **F11** (major, segment 99): The link replaces the cited study's English title with 「ビットコインの金額はどの通貨で切りのよい数字になっているか？」. The glossary requires the English title of a cited house page followed by the translation in square brackets.  
  Proposed fix: <b>この研究を基にした研究：</b><a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Which currencies do Bitcoin amounts round to? [ビットコインの金額はどの通貨で切りのよい数字になっていますか？]</a>。
- **F12** (major, segment 132): In the finding, 「カストディ、取引所、トレジャリーの資金移動」 leaves two of the possible explanations in untranslated financial jargon. A general reader may not recognize that they refer to safekeeping and treasury management.  
  Proposed fix: 大口出力にビットコインで切りのいい金額が見られることは、資産の保管、取引所での資金移動、組織の資金管理に伴う資金移動と整合しますが、価格付けの証拠ではありません。このデータでは、これらを見分けられません。
- **F13** (critical, segment 143): The detached 「0.50 ドル以上」 leaves it unclear what the threshold applies to. The English starts the set of round-dollar reference figures at $0.50 and separately says that outputs below $0.50 are never tagged but remain in the denominator.  
  Proposed fix: 冒頭の定義を次のように置き換えます：基準とする切りのいいドル額は、1、2、2.5、5 のいずれかに 10ⁿ を掛けた額のうち、0.50 ドル以上のものです。出力のドル換算額が基準額の ±1% 以内（対数尺度で対称）に入るかどうかを判定します。

## Could not verify

- Segment 129 says dollars «first lead in 2025» but also says they led on calm days in 2020–22. The translation reads «first» as the start of the lasting lead, consistent with the rule described in segments 65 and 243; the English sentence alone does not make that distinction explicit.

## Minimal-diff review, 2026-12-20

Segments [2, 5, 11, 14, 21, 29, 39, 66, 72, 83, 84, 86, 100, 106, 108, 133, 144] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The changed segments need corrections to the description of the test, the transaction sample, the calm-day result, and the distinction between recorded amounts and how people use bitcoin as a unit of account.

- **F14** (major, segment 2): 「予測を検定しました」 introduces a formal statistical-test claim. The English says the blocks were examined against predictions that had been fixed before the data was opened.  
  Proposed fix: 2010 年以降の全ブロックを対象に、データを開く前に固定した予測に照らして調べました。
- **F15** (critical, segment 11): 「支払われる金額が一つか二つ」 can be read as a count of payments. The sample is defined by the number of outputs, which can include change or transfers between the same person's wallets.  
  Proposed fix: シンプルなトランザクション（出力が一つか二つのもの）
- **F16** (critical, segment 39): 「価格変動が最も小さい日」 narrows the result to the days with the very smallest price swings. The English says calm days; “most” describes how apparent dollar rounding was, not how calm the days were.  
  Proposed fix: ビットコインの価格変動が小さかった日には、記録された金額の中でドルで切りのいいものが最も目立ちました
- **F17** (major, segment 66): 「ドルで切りのいい金額の割合が上回っています」 leaves the comparison unstated. On its own, the chart title does not tell the reader that the dollar-round share led the bitcoin-round share.  
  Proposed fix: 2025年以降、全日をまとめた集計でも、ビットコインの価格変動が小さい日に限った集計でも、ドルで切りのいい金額の割合がビットコインで切りのいい金額の割合を上回っています
- **F18** (critical, segment 72): In 「2026年12月10日の主分析と、価格変動の小さい日に限ったチェック」, the date reads as modifying only the main run. The English dates the calm-day check as well.  
  Proposed fix: 出典：The Economic Node、主分析と価格変動の小さい日に限ったチェック（いずれも2026年12月10日）。*2026年のデータは通年ではありません（1月1日から12月9日まで）。
- **F19** (critical, segment 83): 「ビットコインを基準に金額を考えていない」 changes counting in bitcoin into thinking in bitcoin, making the rounding evidence sound as though it rebuts a claim about people's mental habits.  
  Proposed fix: ビットコインを単位に金額を数える人は誰もいないという話を聞いたなら、それも言い過ぎです。
- **F20** (critical, segment 84): 「ビットコインで切りのいい金額はこの十年で少なくなりました」 can mean that the number of such amounts fell. The finding is that they became less common as a share of small on-chain amounts.  
  Proposed fix: どちらの指標で見ても、オンチェーンの少額のうちビットコインで切りのいい金額が占める割合は、この十年で低下しました。
- **F21** (major, segment 86): 「物やサービスの価値を表す単位」 narrows the standalone question to goods and services. The English asks about bitcoin's use as a unit of account generally, including for amounts such as balances and debts.  
  Proposed fix: ビットコインは、金額を表す基準となる単位として使われていますか？

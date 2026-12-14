# Translation review: /ja/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `74059ec10aa269e2ba523c2f403b0c028d49f338fc398b738fb2ea0ba20fc9e9`; 7146 tokens in, 6076 out; about $0.04.

## Verdict

Only after the fixes below. The translation reverses the second test’s threshold, obscures what several ratios measure, and changes some of the distinctions the note makes between statistical detection and economic importance.

## Findings

- **F1** (major, segment 2): 「統計的に本物」 suggests authenticity rather than statistical detectability. 「検定で検出できる大きさ」 also narrows “what the test can detect” to a single effect size, although the note explains that detection capability can be expressed in several ways.  
  Proposed fix: 統計的に検出できるというだけでは、なぜ不十分なのでしょうか。私たちの研究では、意味のある最小の効果と、検定で何を検出できるかを、データを見る前に定めます。
- **F2** (critical, segment 5): 「誰かの理解を変える」 asks whether someone’s understanding would in fact change. The English asks whether the difference is large enough that it should change how Bitcoin is understood.  
  Proposed fix: その差が、ビットコインをどう理解すべきかを見直すほど大きいかどうかは示しません。
- **F3** (major, segment 8): 「本物であること」 sets up a contrast between authenticity and importance, rather than between statistical detectability and importance.  
  Proposed fix: 統計的に検出できることと、重要であることは別です
- **F4** (critical, segment 9): 「そこから抽出されたより大きな母集団」 makes the larger population sound like what was drawn. The English says there is no wider population from which the counted coins were sampled.  
  Proposed fix: 研究でブロックチェーン上のすべてのコインを数える場合、それらのコインは、より大きな母集団から抽出した標本ではありません。
- **F5** (major, segment 10): 「統計的に本物」 makes the condition sound like proof that a result is genuine, rather than the ability to detect it statistically.  
  Proposed fix: 結果は、統計的に検出できるだけでは不十分です。
- **F6** (major, segment 13): 「その行動をどう説明すべきか」 can be read as asking how readers should explain why someone acted. The criterion is whether the result changes how readers should describe the behaviour under study.  
  Proposed fix: 効果がこの大きさを下回ると、統計的な強さにかかわらず、対象の挙動を読者がどう記述すべきかは変わりません。
- **F7** (major, segment 14): 「検定する結果」 and 「設計と結果によって」 make it sound as though detection capability depends on the result obtained, rather than on the outcome being tested. 「上下限」 also suggests that both limits are given where the English allows a single bound.  
  Proposed fix: <b>検定の検出能力。</b>検定対象となる項目ごとに、この設計で何を明らかにできるかを示します。検出能力は設計と検定対象の項目によって異なるため、研究間で比較できる一つの閾値としてではなく、検定ごとに適した形（区間、上限または下限、すでに観察された効果の大きさ）で示します。
- **F8** (major, segment 16): 「コインの大きさと回転」 can suggest physical rotation. “Turnover” here is the rate at which the coins are spent.  
  Proposed fix: 具体例：コインの大きさと回転率
- **F9** (major, segment 17): The citation replaces “Big bitcoin coins move faster, but the gap has narrowed” with a Japanese-only title. The glossary requires the English title followed by the Japanese translation in square brackets.  
  Proposed fix: 研究 #9「<a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [金額の大きいビットコインのコインほど早く使われるが、その差は縮まっている]」
- **F10** (major, segment 17): 「その期間の検定」 sounds like a test for one particular period rather than the test comparing periods. 「コインの大きさによる行動をどう説明すべきか」 can suggest explaining people’s actions, rather than describing the observed spending patterns of coins of different sizes.  
  Proposed fix: 期間を比較する検定では、コインの大きさによる差と期間間の変化のいずれについても、意味のある効果を<b>2倍</b>と定めました。プロトコルはその理由を一行で述べています。それより小さな差では、大きさに応じたコインの使われ方を読者がどう記述すべきかは変わらない、というものです。
- **F11** (critical, segment 19): 「最も大きいコインと最も小さいコインの間の当てはめた比」 can be read as a ratio of coin amounts, rather than of fitted turnover rates for the largest and smallest size groups. 「最も高い期間と最も低い期間」 does not say what is highest or lowest, and 「差は 8.3」 can read as subtraction rather than a factor.  
  Proposed fix: <b>基準を明らかに上回る。</b>モデルで推定した、最大のサイズ区分と最小のサイズ区分のコインの回転率の比は、2014–19年に約54、2020–22年に38、2023–25年に6.5でした。検定では、この比が最も高かった期間と最も低かった期間の間に少なくとも2倍の開きがあるかどうかを、区間の下限で判定しました。その開きは8.3倍で、区間は5.9倍から11.3倍でした。下限でも2倍を大きく上回っているので、「差は縮まっている」は、単に検出できただけでなく、意味のある結果です。
- **F12** (critical, segment 20): 「少なくとも半分になる」 means the remaining turnover is at least half, whereas “cut … by at least half” means it is half or less. 「10,000 BTC 以上で作られた」 can also read as the amount used to create the coins, rather than their amount at creation.  
  Proposed fix: 二つ目の検定では、特に大きいコイン（作成時の金額が10,000 BTC以上のもの）を除くと、2020–22年の100 BTC以上のコインの回転率が少なくとも半減するかを調べました。回転率の減少幅は最大で47.2%でした。
- **F13** (critical, segment 24): 「大きさの比」 can be read as a ratio of coin amounts rather than the turnover effect across size groups. 「仮に外れていても」 does not identify what would have failed; the point is that failure to detect a meaningful effect would have been informative for this design.  
  Proposed fix: プロトコルでは、探索で観察された効果（コインの大きさによる回転率の比は約8から100超まで）が2倍をはるかに上回っていたため、仮に検定で意味のある効果を検出できなかったとしても、そのこと自体が判断材料になったはずだと述べています。
- **F14** (major, segment 25): 「ストックは正確ではなく」 suggests an inaccurate quantity rather than an unknown exact value. The outcome label 「上下限により未解決」 also makes the bounds sound like the cause of the problem, rather than saying they are insufficient to decide the result.  
  Proposed fix: 研究 #9では、最も大きいコインのストックの正確な値は分からず、上下限だけが分かっています。そのため、検定の判定にはこの上下限を用い、「上下限では判定できない」ことを、ありうる結果の一つとして事前にプロトコルに明記しました。上下限の間に入る結果は「判定できない」と報告し、無理に結論を出すことはしません。
- **F15** (major, segment 27): 「既知のことを変える」 can imply overturning established facts; the question is whether the result changes what is known, including by adding knowledge. 「公開するほどの情報がない」 can suggest a shortage of information or data, rather than a result that does not tell readers enough to warrant publication.  
  Proposed fix: 結果は統計的に信頼できるか、経済的に意味を持つほど大きいか、そして分かっていることに変化をもたらすか、です。／「結果から分かることが、公表に値するほど多くない」という判断も妥当です。

## Could not verify

Nothing listed.

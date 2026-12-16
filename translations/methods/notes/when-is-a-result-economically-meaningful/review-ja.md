# Translation review: /ja/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `2177a021776b7a02740725c4a973ab88a531cfc775b3245a9e021c956487ab29`; 7310 tokens in, 4732 out; about $0.03.

## Verdict

Only after the fixes below. The translation repeatedly blurs the distinction between a result with statistical support and an effect a test is capable of detecting. It also needs to distinguish an unsupported prediction from an inadequate test, and an editorial decision from a research result.

## Findings

- **F1** (critical, segment 2): 「統計的に検出できるというだけでは」 describes what a test can detect, whereas “a statistically real result” is a result that already has statistical support.  
  Proposed fix: 結果に統計的な裏づけがあるだけでは、なぜ不十分なのでしょうか。
- **F2** (critical, segment 8): 「統計的に検出できること」 makes the heading about detectability. “Real” here refers to what the evidence supports, not what the test could detect.  
  Proposed fix: 統計的な裏づけがあることと、重要であることは別です
- **F3** (critical, segment 9): 「標本ではないことも少なくありません」 weakens “Often” to “not uncommon.”  
  Proposed fix: 私たちが扱うデータは、そもそも標本に当たらないことがよくあります。
- **F4** (critical, segment 9): 「より大きな母集団から抽出した標本ではありません」 says the coins were not sampled from a wider population, leaving open whether one exists. The English says there is no wider population from which the count was drawn.  
  Proposed fix: 研究でブロックチェーン上のすべてのコインを数える場合、その集計の抽出元となる、より広い母集団は存在しません。
- **F5** (critical, segment 10): 「統計的に検出できるだけでは」 substitutes the test’s detection capability for the statistical support of an observed result.  
  Proposed fix: 結果に統計的な裏づけがあるだけでは不十分です。
- **F6** (major, segment 10): 「私たちが理解していないことを実質的に明らかに」 can mean explaining something previously not understood. The English instead says the result can establish what remains unknown.  
  Proposed fix: 私たちの理解を実質的に深めるか、何がまだ分かっていないのかを実質的に明らかにしなければなりません（<a href="/methods/">私たちの方法の仕組み</a>）。
- **F7** (major, segment 14): 「検定対象となる項目」 is broad enough to include any item in the test design. “Outcome” is the measured result for which detection capability is assessed.  
  Proposed fix: 検定する結果指標ごとに、この設計で何を明らかにできるかを示します。検出能力は設計と結果指標によって異なるため、研究間で比較できる一つの閾値としてではなく、検定ごとに適した形（区間、上限または下限、すでに観察された効果の大きさ）で示します。
- **F8** (critical, segment 20): 「この検定は不支持」 can be read as saying that the test itself was not supported. The reported outcome is that the result did not support the prediction that turnover would fall by at least half.  
  Proposed fix: 大きな効果で、基準にも近いものの、基準は50%だったため、回転率が少なくとも半減するという予測は、この検定では支持されなかったと報告しています。
- **F9** (major, segment 22): 「ヌルの結果」 leaves the technical term unexplained at the point where the distinction matters: finding no effect in the test does not justify reporting the result as “no effect.”  
  Proposed fix: 私たちのルールでは、検定が意味のある効果を検出できない場合、効果が見つからなかったという結果は必ず「判断できない」と報告し、「ヌル（効果なし）」とは報告しません。
- **F10** (major, segment 24): 「母集団の全数」 reads as the size of the population. “Population counts” refers to counting every member of the population.  
  Proposed fix: <b>母集団の全数集計。</b>
- **F11** (critical, segment 24): 「検定で意味のある効果を検出できなかったとしても」 can mean that the test lacked the capability to detect a meaningful effect. The English says that a negative test outcome would have been informative, not that inadequate detection capability would have been informative.  
  Proposed fix: プロトコルでは、探索で観察された効果（コインの大きさによる回転率の比は約8から100超まで）が2倍をはるかに上回っていたため、仮に検定で予測を支持する結果が得られなかったとしても、その結果は判断材料になったはずだと述べています。
- **F12** (major, segment 27): 「既知のことを変えるか」 can mean changing the known facts themselves. The editorial question is whether the result changes what is known.  
  Proposed fix: 結果は統計的に信頼できるか、経済的に意味を持つほど大きいか、そしてこれまでの知識を更新するものか、という三つです。
- **F13** (major, segment 27): 「公開するほどの情報がない」 can imply that there is too little information in quantity, and 「正当な結果」 can be read as a research result. The English recognizes a legitimate editorial decision not to publish because the result does not tell readers enough.  
  Proposed fix: 「公開するほど新たに分かることがない」と判断することも妥当です。

## Could not verify

- In segment 24, “a failure” does not specify whether the test would have found no effect or found an effect that did not satisfy the pre-set criterion. The proposed wording does not choose between those cases.

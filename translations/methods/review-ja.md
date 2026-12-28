# Translation review: /ja/methods/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-26; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a001c4289da96be62c3cef7a1acaee0b9676d4e69b756f4eb63c3ddec78976c3`; 19137 tokens in, 10084 out; about $0.07.

## Verdict

Only after the fixes below. The translation misstates who challenges the research, blurs the distinction between an undetectable effect and no effect, and obscures the difference between a coin moving and its owner changing. Several other passages need clarification to preserve the English scope or method.

## Findings

- **F1** (major, segment 2): In the standalone description, 「AI レビュアーが崩しにかかり」 leaves readers to guess what the reviewers try to break and can sound like sabotage rather than a search for flaws in the tests.  
  Proposed fix: ビットコインに関する知見をどう検証するか：各テストの内容を書き留めてタイムスタンプを付け、AI レビュアーがテストの弱点を探します。データ、コード、批判、訂正は公開します。
- **F2** (major, segment 5): 「計画の証明」 can be read as proof that the plan was sound, and 「（『タイムスタンプ』）」 is attached to the question of whether a record exists rather than to the record itself. The proof concerns when the plan already existed.  
  Proposed fix: 各研究では、計画が実行前に存在していたことを示す記録（「タイムスタンプ」）を、実行前にビットコインの公開記録にも残したかどうかを明示します。
- **F3** (critical, segment 6): 「ほかの人が」 says that other people challenge the study, contradicting the disclosure that the reviewers are AI models, not people.  
  Proposed fix: <b>別のレビュアーが研究の弱点を探します。</b>私たちとは別のレビュアーが、各研究の弱点を探します。レビュアーは人ではなく AI モデルです。レビュアーからの批判と私たちの回答を、研究とあわせて公開します。
- **F4** (major, segment 8): The first link is presented as the name of an example from TEN, but 「なぜ結果を見る前にテストへタイムスタンプを付けるのか」 replaces the English name instead of retaining it with a bracketed translation.  
  Proposed fix: <a href="/methods/notes/why-we-timestamp-protocols/">Why we timestamp our tests before looking at the results</a>［なぜ結果を見る前にテストにタイムスタンプを付けるのか］
- **F5** (major, segment 12): 「計画の証明をビットコインに記録します」 can suggest that the project records a proof that the plan is valid. It records evidence that the plan existed.  
  Proposed fix: <b>実行する前にテストの内容を書き留め、</b>その時点で計画が存在していたことを示す記録をビットコインの公開記録に残します。
- **F6** (major, segment 14): 「異議を受け、作り直します」 can imply that the study is revised in response to objections. The English describes two separate checks: reviewers challenge the study, and every chart is rebuilt from the released data.  
  Proposed fix: <b>研究を批判的に検討してもらい、図を再現します。</b>AI レビュアーが研究の弱点を探します。私たちはレビュアーからの批判と私たちの回答を公開し、公開データからすべての図を再作成します。
- **F7** (major, segment 15): 「証拠が支えることを判断します」 can mean judging that the evidence offers support. The decision is about which conclusions the evidence supports and how far they can go.  
  Proposed fix: <b>証拠からどこまで言えるかを判断します。</b>
- **F8** (major, segment 17): 「ルールの実際」 does not clearly identify how the rules are applied, and 「研究が付け加えると主張すること」 can read as what a study claims it will append, rather than its claimed contribution to existing research.  
  Proposed fix: <a href="#examples">ルールの適用例</a> · <a href="#measurements">私たちの測定が何であり、何でないか</a> · <a href="#adds">先行研究に何を加えると主張するか</a>
- **F9** (critical, segment 20): 「一件あたり」 omits what is being counted. The example concerns a difference per transaction, not per payment, output or unspecified event.  
  Proposed fix: たとえば、トランザクション一件あたりのごく小さな差は、研究対象の活動をすべて合計しても、無視できる程度にとどまるかもしれません。
- **F10** (critical, segment 22): 「以前の基準で完了したものがあります」 asserts that some earlier studies were completed under earlier standards. The English says this may have happened.  
  Proposed fix: 過去の研究の中には、当時の基準に従って完了したものもあるかもしれません。
- **F11** (major, segment 24): 「違いを出すのかを決める材料になります」 makes prior work an input into a decision and suggests deliberately making the study different. The English says the comparison determines how the study relates to the earlier work.  
  Proposed fix: 先行研究を拡張するのか、更新するのか、掘り下げるのか、それとも先行研究とは異なる研究になるのかは、見つかった研究との比較で決まります。
- **F12** (critical, segment 26): 「ヌル（効果なし）の結果」 glosses a result without a detected effect as showing no effect, precisely the conclusion this rule forbids when the test cannot detect an effect that would matter.  
  Proposed fix: 意味を持つ効果をテストで検出できない場合、効果が検出されなかった結果（ヌル）は「判断できなかった」と報告し、「効果なし」とは決して報告しません。
- **F13** (critical, segment 26): 「スタンプが実行後に付けられた場合」 omits “only.” The disclosure concerns cases where the timestamp was first made after the run, not every case in which a timestamp was made after it.  
  Proposed fix: タイムスタンプが実行後になって初めて付けられた場合は、その旨を研究に明記します。
- **F14** (critical, segment 26): 「事前に固定した確認」 calls the check a confirmation. The English expressly distinguishes a pre-specified check on previously explored data from confirmation on fresh data.  
  Proposed fix: その場合の結果は、すでに探索したデータに対して事前に定めたチェックの結果であり、新しいデータでの確認ではありません。
- **F15** (major, segment 28): 「各知見をもう一度実行します」 says the findings themselves are rerun. The underlying analyses are rerun to see what happens to each finding under alternative choices.  
  Proposed fix: 知見ごとに、当初採用し得たほかの妥当な選択肢のそれぞれで分析をやり直します。
- **F16** (major, segment 33): In 「結果を先行研究とすべて照らし合わせ」, 「すべて」 can be read as referring to all prior research. The English says the full set of results is compared with the earlier work.  
  Proposed fix: 結果の全体を先行研究と照らし合わせ、研究が何を加えるかについての記述を、結果と出典が支える範囲まで絞ります。
- **F17** (major, segment 34): 「公開するほど有益ではない」 can mean the result is not beneficial or useful enough. The criterion is whether the result tells readers enough to warrant publication.  
  Proposed fix: 「結果から分かることが少なく、公開に値するだけの情報が得られていない」という判断も正当です。
- **F18** (critical, segment 35): 「除外された」 can mean that something was excluded from the analysis. The outcome label “ruled out” says that a possibility was ruled out, not that it was omitted.  
  Proposed fix: 「可能性が排除された」
- **F19** (major, segment 37): 「ルールの実際」 can mean what the rules really are. This heading introduces examples of how the rules are applied.  
  Proposed fix: ルールの適用例
- **F20** (critical, segment 40): 「動いた人」 refers to a person physically moving, and 「人の手に渡ること」 does not distinguish a new owner from the same owner moving a coin. The paragraph distinguishes recorded coin movements from changes of ownership.  
  Proposed fix: <b>ビットコインのコイン（個別に記録されたビットコインのひとまとまり）が動いても、所有者が変わったとは限りません。</b>／コインは同じ所有者のウォレット間でも移動することがあるため、この研究が報告するのはコインの移動であって、所有者が変わったことではありません。
- **F21** (major, segment 40): 「大きなコイン」 can suggest physical size, and the first use of 「使われる」 is not glossed. The study groups separate pieces of bitcoin by amount and counts recorded movements, not necessarily payments.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">On Bitcoin, big coins move faster, but the gap has narrowed</a>［ビットコインでは金額の大きいコインほど速く動くが、その差は縮まった］は、コインが使われる（ビットコインの記録上で移動するという意味で、必ずしも支払いではありません）頻度を数えます。
- **F22** (critical, segment 41): 「ブロックが遅くなる」 does not say that blocks arrive farther apart, and 「両者が一緒に動いた」 leaves the measured variables unclear. The reported association is between longer intervals between block arrivals and higher fees.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">When bitcoin blocks come slower, fees rise</a>［ビットコインのブロックが届く間隔が長くなると手数料が上がる］は、2016年から2024年にかけて、ブロックが届く間隔が長いときに手数料が高いという関連が見られたと報告します。
- **F23** (major, segment 43): 「ある時点にあります」 makes the time sound like a separate property or location of the output, rather than saying that the amount was recorded at a particular time. The translation also changes the fixed term `script` to 「スクリプト」.  
  Proposed fix: ビットコインの公開台帳に記録されるのは<b>出力（アウトプット）</b>です。出力とは、ビットコインのネットワークにある時点で記録された金額で、それぞれが条件（script）によってロックされています。
- **F24** (critical, segment 49): 「上場企業」 limits the rule to exchange-listed companies, and 「本人が公開していないアドレスと誰かを」 can read as protecting only individuals. The English permits naming public companies from their own disclosures, and the address-linking restriction applies to companies as well as individuals.  
  Proposed fix: 株式を公開している企業については、その企業自身が公表した情報に基づいて社名を挙げることがあります。私たちは、個人や非公開企業を特定しません。また、個人であれ企業であれ、自ら公表していないアドレスと結び付けることはありません。
- **F25** (major, segment 50): 「研究が付け加えると主張すること」 can read as what a study claims it will append. The heading is about what the study claims to contribute to existing research.  
  Proposed fix: 先行研究に何を加えると主張するか
- **F26** (major, segment 54): 「出典を、自分のデータ、期間、方法、知見と比較します」 reads as comparing a source itself with the study's data, period, method and findings. Those are the dimensions on which the study and its sources are compared.  
  Proposed fix: 各研究では、根拠として用いるすべての資料を対象に、データ、対象期間、方法、知見の各点で、私たちの研究との比較を行います。
- **F27** (major, segment 57): 「その研究が取り組んだ研究」 can mean studies that the authors themselves undertook. The list contains earlier work they engaged with.  
  Proposed fix: 各研究の出典リストは、その研究で検討した文献を示すものであり、その分野全体を網羅したレビューではありません。
- **F28** (major, segment 62): 「いずれも」 most readily refers to the two ways of taking part in the preceding sentence. What the research register lists here is all the guides and methods notes.  
  Proposed fix: ガイドと方法ノートはすべて、<a href="/research/#methods-notes">研究登録簿</a>にも掲載しています。

## Could not verify

- The linked pages were not supplied, so their exact published titles could not be checked against the link text, including whether the second link in segment 8 is a page title or an invitation to the reader.
- The exact Japanese wording of the heading quoted in segment 51 and the revision label quoted in segment 59 could not be checked against the study pages.

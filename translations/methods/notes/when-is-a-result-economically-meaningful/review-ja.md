# Translation review: /ja/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `40a9b3e7c7b9ff43bd7a2bad6148e96fad08b083a260fd0b2a3a06a6f3a9eeeb`; 16147 tokens in, 7349 out; about $0.11.

## Verdict

Only after the fixes below. The translation can be published as a labelled translation once it makes clear what the tests establish, what the reported ratios compare, and what it means for a bitcoin coin to be spent.

## Findings

- **F1** (major, segment 1): 「知見はどれだけ大きければ」 makes the knowledge itself sound large and leaves a reader seeing the title on its own unsure what is being measured.  
  Proposed fix: どれほど大きな差が見つかれば、意味のある知見と言えるのでしょうか (Use the same Japanese title in the bracketed citation in segment 47.)
- **F2** (major, segment 2): 「検定で何を検出できるかを、データを見る前に定めます」 can read as deciding what the test is capable of detecting, rather than stating that capability in advance.  
  Proposed fix: 結果に統計的な裏づけがあるだけでは、なぜ不十分なのでしょうか。私たちの研究では、データを見る前に、意味のある最小の効果を定め、検定で何を検出できるかを明記します。
- **F3** (major, segment 4): 「知見はどれだけ大きければ」 obscures that the question is about the size of the difference found, not the size of the knowledge itself.  
  Proposed fix: どれほど大きな差が見つかれば、意味のある知見と言えるのでしょうか
- **F4** (major, segment 5): 「結果は本物でも」 suggests a contrast with fabricated results, while 「どれだけ大きければ数えるのか」 suggests literal counting. The passage distinguishes a statistically detectable difference from one large enough to matter.  
  Proposed fix: 統計的に検出できる差でも、意味を持つには小さすぎることがあります。トランザクションが何百万もあると、ごくわずかな差でも検定で検出できます。そこで、どれほど大きな差なら意味があるとみなすかを、検定の前に決めておきます。
- **F5** (major, segment 6): 「二倍変化」 can be read as requiring an increase, rather than a factor-of-two difference between the gap before and after. 「数えない」「数えられました」 imply literal counting, and 「満たされなかった」 does not say that it was the criterion that was not met.  
  Proposed fix: <b>たとえば：</b>ある研究では、変化前と変化後で差の大きさに少なくとも二倍の開きがなければ、意味のある変化とはみなさないと、あらかじめ決めていました。測定したところ、その開きは約八倍だったため、意味のある変化と判断しました。別の検定では、基準は少なくとも50%の減少でしたが、測定された減少幅は最大で47.2%でした。この結果は基準にわずかに届かず、基準を満たさなかったと報告されました。
- **F6** (critical, segment 9): 「差があることを確かめる」 makes the test sound as though it confirms that a difference exists. The English limits the conclusion to the data being hard to reconcile with no difference.  
  Proposed fix: 何億ものトランザクションがあると、通常の統計的検定では、二つのグループ間のほとんどどんな差でも検出できます。
- **F7** (major, segment 11): 「ブロックチェーン上のすべてのコイン」 omits the required first-use glosses for both 「チェーン」 and 「コイン」. In a sentence about a full count, readers need to know that the units counted are separate pieces of bitcoin of any size, not whole bitcoins.  
  Proposed fix: 研究でチェーン（ビットコインの移動などを記録するブロックチェーン）上のすべてのコイン（金額を問わず、ビットコインの一つ一つのまとまり）を数える場合、それらは、より広い母集団から抽出されたものではありません。
- **F8** (major, segment 18): 「コインの大きさと回転率」 does not identify the coins as bitcoin and can be read as referring to the physical size of coins. A heading using 「コイン」 must name bitcoin.  
  Proposed fix: 具体例：ビットコインにおけるコインの金額と回転率
- **F9** (major, segment 19): 「コインで保有されている」 suggests a person's act of holding, where the English refers to bitcoin contained in the coins. At first use, 「使われる」 also needs the gloss that this means movement on the chain, not necessarily a payment.  
  Proposed fix: Replace 「大きさの異なるコインで保有されているビットコインがどれだけ速く使われるか」 with 「金額の異なるコインに含まれるビットコインがどれほど速く使われるか（ここで「使われる」とはチェーン上で移動することで、支払いとは限りません）」.
- **F10** (critical, segment 21): 「最大のコインサイズと最小のコインサイズの間の比」 makes 54, 38 and 6.5 sound like ratios of coin sizes. In context, the fitted ratio compares how fast bitcoin was spent in the largest and smallest coin-size groups.  
  Proposed fix: 金額が最大のコインの区分と最小の区分とで、ビットコインが使われる速さの比をモデルで推定したところ、2014–19年に約54、2020–22年に38、2023–25年に6.5でした。
- **F11** (critical, segment 22): 「100+ BTC のコイン」 leaves it unclear in Japanese whether coins of exactly 100 BTC are included. The English includes them.  
  Proposed fix: Replace 「100+ BTC のコイン」 with 「金額が100 BTC以上のコイン」.
- **F12** (critical, segment 26): 「大きさの比がおよそ8から100超」 makes the numbers sound like ratios of the coin amounts themselves. In context, the English shorthand refers to ratios of how fast bitcoin was spent across coin-size groups; it is those effects that are compared with the twofold threshold.  
  Proposed fix: Replace 「探索で見られた効果（大きさの比がおよそ8から100超）」 with 「探索で見られた効果（コインの金額区分間で比べた、ビットコインが使われる速さの比はおよそ8から100超）」.

## Could not verify

- The linked pages and underlying protocol were not supplied, so I could not verify the canonical titles of the linked pages or the exact names of the ratio measures in segments 21 and 26. The proposed wording for those ratios follows the surrounding explanation in the supplied note.

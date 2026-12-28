# Translation review: /ja/questions/multisig-by-coin-size/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `78986ffb64867a332bda180e49cedc8d588138fe30c97594d4266a0e559d3ea5`; 12071 tokens in, 5222 out; about $0.04.

## Verdict

Only after the fixes below. The titles need to make the comparison understandable on their own, the body needs to distinguish an apparently single-key spend from a genuinely single-key lock, and the description cannot be approved until the English after “This counts” is supplied and translated.

## Findings

- **F1** (major, segment 1): “大きなコイン” can suggest physical size, and “マルチシグが多く” leaves standalone readers to guess both what multisig means and whether the comparison is about a count or a proportion.  
  Proposed fix: ビットコインのコイン（一つひとつに分かれたまとまり）は、含まれるビットコインの量が多いほうが、ロックに複数の鍵を指定する仕組み（マルチシグ）が使われている割合が高いですか。
- **F2** (major, segment 2): “中程度の大きさのコイン” does not make clear on its own that size means the amount of bitcoin in a coin. “新しい種類” also loses the relative wording of “a newer kind.”  
  Proposed fix: 2017年から2025年まで、ビットコインのコイン（一つひとつに分かれたまとまり）のうち、中くらいの金額のコインで、ロックに複数の鍵が同時に指定されていた割合は、ごく少額のコインの四倍を超えていました。より新しい種類のコインでは、こうしたロックが見えないことがあります。
- **F3** (major, segment 2): The translation ends at “見えなくなることがあります。” and silently drops “This counts.” The English ends mid-sentence, so the scope of what is counted cannot be recovered from this segment.  
  Proposed fix: Obtain the rest of the authoritative English and translate the whole sentence. Do not publish an unfinished “ここで数えているのは” or guess its continuation.
- **F4** (major, segment 5): The repeated heading has the same ambiguity as the title: “大きなコイン” does not specify an amount of bitcoin, and “マルチシグが多く” leaves the term and the frequency comparison unclear.  
  Proposed fix: ビットコインのコイン（一つひとつに分かれたまとまり）は、含まれるビットコインの量が多いほうが、ロックに複数の鍵を指定する仕組み（マルチシグ）が使われている割合が高いですか。
- **F5** (major, segment 6): “使われるのを待っている” does not give the required first-use gloss for “spent.” A reader can take “使われる” to mean paid to someone, which would misstate what the study counts.  
  Proposed fix: コインとは、まだ使われていないビットコインの一つひとつのまとまりです。ここで「使われる」とは、ブロックチェーン上で移動することを指し、必ずしも支払いを意味しません。
- **F6** (critical, segment 8): “一鍵の使用のすべてにこれを一つずつ隠していた” can read as though the spends genuinely needed just one key. The hypothetical concerns spends that appear to show one key, with one hidden multi-key lock in each. “これ” also leaves the hidden item unclear.  
  Proposed fix: より新しい種類のコインで、鍵が一つしか見えない使用のすべてに、複数の鍵を指定するロックが一つずつ隠れていたとすれば、2023年から2025年の差は、点推定では逆転することになります。
- **F7** (major, segment 9): “確立できていないこと” reads as what has not yet been established generally, rather than what this study's evidence does not establish.  
  Proposed fix: この研究からは言えないこと
- **F8** (critical, segment 10): “誰かの資産ではなく” can sound like a denial that the coin is anyone's asset. The limitation is that a coin's amount does not tell us how wealthy anyone is. “安全性の尺度” also drops the reference to how safe that particular coin was.  
  Proposed fix: コインに含まれるビットコインの量は、誰かがどれほどの資産を持っているかを示すものではありません。また、コインのロックは、そのコインが当時どれほど安全だったかを測る尺度でもありません。
- **F9** (major, segment 12): “ビットコインの大きさでまとめる” does not identify the grouping variable as the amount of bitcoin in each coin. The English contrasts that amount with the dollar value of the same coin.  
  Proposed fix: この傾向は、各コインに含まれるビットコインの量で分類するか、ドル換算の金額で分類するかによって変わります。
- **F10** (major, segment 13): “[和訳]” is a placeholder, not the required Japanese translation of the cited study's title.  
  Proposed fix: このページは、2026年12月22日付の研究 <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys?</a> [ビットコインのコインは、金額が大きいほうが、ロックに指定される鍵の数が多いですか。] に基づいています。

## Could not verify

- The continuation of segment 2 after “This counts,” including what is counted and whether the missing text adds a scope condition or limitation.

## Minimal-diff review, 2026-12-28

Segments [2, 9, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description must identify Bitcoin and make clear that the fourfold comparison concerns how often the locks appeared, not how many locks there were. The other fixes preserve the scope of the limitation, the meaning of the commissioned-analysis offer, and what the cited study title says about keys.

- **F11** (critical, segment 2): 「ロックが、ごく少額のコインの四倍超でした」 leaves the comparison unit unstated and can be read as a comparison of counts. The English compares the proportions of coins in each size group that showed such a lock.  
  Proposed fix: Replace 「複数の鍵を指定するロックが、ごく少額のコインの四倍超でした」 with 「複数の鍵を指定するロックが見られた割合は、ごく少額のコインの四倍を超えていました」.
- **F12** (major, segment 2): 「中程度の大きさのコイン」 does not identify Bitcoin and can suggest the physical size of coins when the description appears on its own. The groups are defined by the amount of bitcoin in each coin.  
  Proposed fix: Replace 「2017年から2025年、中程度の大きさのコインでは、」 with 「2017年から2025年にかけて、ビットコインでは、中くらいの金額のコインに」.
- **F13** (critical, segment 9): 「確立できない」 states an inability to establish something. The English heading identifies what this study did not establish, without claiming that it was impossible for the study to establish it.  
  Proposed fix: この研究で結論が出なかったこと
- **F14** (major, segment 13): 「確かめたいですか」 can ask whether readers want to do the checking themselves. The English asks whether they want the question tested for them.  
  Proposed fix: この問いについて、対象期間やデータの切り口を変えた検証をご希望ですか？
- **F15** (major, segment 14): 「公開ブロックチェーンについて」 makes the blockchain the topic of every analysis rather than the data source. 「方法メモ」 also replaces the specified deliverable label 「方法ノート」 with an informal memo.  
  Proposed fix: ビットコインの公開ブロックチェーンのデータを使い、一つの問いに絞った分析を行っています。「フォーカス分析」では、一つの問いを、明示した一つの方法で分析し、結果を短い方法ノート、データ、コードとともにお届けします。
- **F16** (major, segment 16): 「より多くの鍵を使うロックをかけている」 makes the coins sound as if they apply locks and suggests that the keys are actually used. The English title asks how many keys the coins' locks specify, not how many are used. 「研究…から書いています」 also obscures the intended attribution.  
  Proposed fix: この回答は、2026年12月22日付の研究 <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys?</a> [ビットコインのコインは、金額が大きいほどロックに指定されている鍵の数も多いのでしょうか] に基づいています。

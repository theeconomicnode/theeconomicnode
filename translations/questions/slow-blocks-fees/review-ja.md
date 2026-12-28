# Translation review: /ja/questions/slow-blocks-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ec4273e22dede3a2eee38bf93f4db8ab81e9d6b0bd5c413dd7794cd982317fc6`; 12057 tokens in, 4082 out; about $0.03.

## Verdict

Only after the fixes below. The translation obscures the unit behind the main finding, can make an observed association sound like a graded increase, and changes a limitation about what the study adjusted for.

## Findings

- **F1** (major, segment 1): 「ブロックが遅い」 does not say what is slow. In a standalone title, a reader could take it to mean that existing blocks take longer to propagate rather than that new blocks are produced less often.  
  Proposed fix: ビットコインでは、新しいブロックができる間隔が長くなると、手数料は上がりますか。
- **F2** (critical, segment 2): 「単位あたりの領域に対する一般的な手数料」 obscures the denominator: the finding concerns the typical fee per unit of block space. 「少ないときほど、高くなっていました」 also suggests a graded increase where the English says fees were higher when fewer blocks were made.  
  Proposed fix: 2016年から2024年にかけて、ビットコインで作られるブロック（トランザクションのまとまり）が少ないときのほうが、ブロック内のスペース一単位あたりの典型的な手数料は高かったです。理由は確定できませんでした。
- **F3** (major, segment 5): 「ブロックが遅い」 leaves the heading open to a reading about block propagation rather than the pace at which new blocks are produced.  
  Proposed fix: ビットコインでは、新しいブロックができる間隔が長くなると、手数料は上がりますか。
- **F4** (major, segment 6): 「使われるのを待っている」 lacks the required first-use gloss. A reader can take 「使われる」 to mean paying someone, although a coin can move without a payment.  
  Proposed fix: 以下で使う二つの言葉です。ブロックは、約十分ごとに加えられるビットコインのトランザクションのまとまりです。コインは、まだ使われていない、ひとまとまりのビットコインです。ここで「使われる」とは、ビットコインの取引記録上で移動することを指し、必ずしも支払いを意味しません。
- **F5** (critical, segment 8): 「単位あたりの領域に対する一般的な手数料」 leaves it unclear that the roughly one-third difference applies to the typical fee per unit of block space, not to the amount paid. 「少ないときほど、手数料は高くなっていました」 suggests a graded increase rather than the stated comparison.  
  Proposed fix: 2016年から2024年にかけて、ビットコインで作られるブロック（トランザクションのまとまり）が少ないときのほうが、手数料は高かったです。二週間単位で比べると、一日あたりのブロック数が10%少ない場合、ブロック内のスペース一単位あたりの典型的な手数料が約三分の一高いという関係が見られました。パーセントで比べると、最も安い手数料の上昇が最も大きかったです。ここで比べたのはスペース一単位あたりの手数料で、利用者が実際に支払った額ではありません。理由は確定できませんでした。
- **F6** (major, segment 10): 「領域を出し渋った」 suggests that miners were reluctant to make space available. The English leaves open whether some miners held back space without assigning a motive.  
  Proposed fix: 一部のマイナーがブロック内のスペースの一部を使わずに残していた可能性は否定できません。
- **F7** (critical, segment 10): 「調整したのはビットコイン価格の変化だけ」 reads as if the price change itself was adjusted. The limitation is that the analysis adjusted only for changes in the bitcoin price.  
  Proposed fix: 分析で調整に用いたのはビットコイン価格の変動だけなので、需要の変化がこの傾向の一部を説明するかもしれません。
- **F8** (major, segment 13): 「[和訳]」 is a placeholder, not the required Japanese rendering of the cited study title.  
  Proposed fix: 2026年12月15日付の研究 <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did?</a> [ビットコインのブロックができるペースが落ちることがありました。そのとき、手数料は上がりましたか。] をもとに書きました。

## Could not verify

- The linked study’s published Japanese title was not supplied. The bracketed title in the segment 13 fix is a proposed rendering.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 10, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The description and main finding need to state clearly that the comparison is about the fee per unit of block space, not the total fee. The remaining fixes clarify the study’s limitations, the commissioned-analysis offer, and the source attribution.

- **F9** (critical, segment 2): 「単位あたりの領域に対する一般的な手数料」does not clearly make block space the denominator. 「一般的な手数料」can also read as an ordinary fee rather than a representative value of the measured rate.  
  Proposed fix: ブロック内のスペース一単位あたりの手数料の代表値は、ブロックが少ないときのほうが高い水準にありました。
- **F10** (major, segment 2): In the standalone description, 「トランザクションのまとまり」defines one technical term using another without explaining what the records are.  
  Proposed fix: ブロック（資金の移動などを記録するトランザクションのまとまり）
- **F11** (critical, segment 8): 「単位あたりの領域に対する一般的な手数料が約三分の一高い」obscures what was about a third higher: the representative fee per unit of block space, not the fee as a whole.  
  Proposed fix: 二週間単位で比べると、一日あたりのブロック数が10%少ない期間では、ブロック内のスペース一単位あたりの手数料の代表値が約三分の一高いという関係が見られました。
- **F12** (critical, segment 8): 「割合で見ると、最も安い手数料の上がり方が最も大きくなりました」does not clearly identify the percentage increase as the basis of comparison and can read as saying that the size of the increase itself grew.  
  Proposed fix: 上昇率をパーセントで比べると、最も安い手数料の上昇率が最大でした。
- **F13** (critical, segment 10): 「使わずに残した」can describe space that simply went unused. The limitation concerns whether some miners held space back, without asserting that they did or why.  
  Proposed fix: 一部のマイナーが、ブロック内で使えるスペースの一部を空けておいた可能性は排除できません。
- **F14** (critical, segment 10): 「調整したのはビットコイン価格の変化だけ」can read as saying that the researchers adjusted the price change itself. The English says that price change was the only factor the analysis adjusted for.  
  Proposed fix: 分析で調整に用いた要因はビットコイン価格の変化だけなので、需要の変化がこのパターンの一部を説明するかもしれません。
- **F15** (major, segment 13): 「データの別の切り口」can suggest a different interpretation of the same data rather than a different slice of the data. 「確かめたいですか」also reads as asking whether readers want to check for themselves rather than whether they want the analysis done.  
  Proposed fix: 別の期間を対象にしたり、データの区分を変えたりして、この関係を検証することをご希望ですか。
- **F16** (major, segment 14): 「公開ブロックチェーンについて」makes the blockchain the topic of the analyses. The English identifies the public blockchain as the data source.  
  Proposed fix: ビットコインの公開ブロックチェーンのデータを使い、一つの問いに絞った分析を行っています。
- **F17** (major, segment 14): 「短い方法メモ」makes the promised deliverable sound like an informal memo and replaces the fixed term 「方法ノート」.  
  Proposed fix: 「フォーカス分析」では、一つの問いを明示した一つの方法で分析し、その結果を短い方法ノート、データ、コードとともにお届けします。
- **F18** (major, segment 16): 「研究 … から書いています」does not clearly attribute the page to the study. With the date immediately before 「から」, it can also be read as saying that writing began on that date.  
  Proposed fix: この記事は、2026年12月15日付の研究 <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did?</a> [ビットコインは、ときどき遅くなりました。そのとき、手数料は上がったのでしょうか] に基づいています。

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

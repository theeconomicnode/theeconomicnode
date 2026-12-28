# Translation review: /ja/questions/big-coins-move-faster/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c0f6c9866f62c25b8d929a293a8f45f668ae483c62aaf90c5ad909e129134ab5`; 11898 tokens in, 4893 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to make clear that 100 refers to the bitcoin in each coin and that the comparison is about how often bitcoin moved, not how fast a transfer took place. The English description also ends mid-sentence; its missing ending must be supplied and translated before publication.

## Findings

- **F1** (major, segment 1): In the standalone title, 「大きなコイン」 can suggest physical size, and 「速く動きますか」 can be read as a question about transfer speed rather than frequency.  
  Proposed fix: ビットコインでは、高額のコインのほうが少額のコインより頻繁に移動しますか。
- **F2** (critical, segment 2): 「100以上のコイン」 can mean 100 or more coins. The threshold is 100 bitcoin or more in each coin. The standalone description also leaves 「使われました」 open to being read as payment rather than movement on the blockchain.  
  Proposed fix: 十二年間で、一つにつき100ビットコイン以上を含むコインの中のビットコインは、最も少額のコインの中のビットコインの約39倍の頻度で使われました（ここで「使われる」とは、ブロックチェーン上で移動することで、支払いとは限りません）。この差は最近縮まりました。
- **F3** (major, segment 2): The Japanese ends at 「この差は最近縮まりました。」 and omits the start of the final English sentence, “Big coins still”. The supplied English cuts off before saying what continued.  
  Proposed fix: Obtain the complete sentence beginning “Big coins still” and translate it after 「この差は最近縮まりました。」. Do not infer the missing words from segment 8.
- **F4** (major, segment 5): 「大きなコイン」 does not clearly mean a coin containing a larger amount of bitcoin, and 「速く動きますか」 can suggest shorter transfer times.  
  Proposed fix: ビットコインでは、高額のコインのほうが少額のコインより頻繁に移動しますか。
- **F5** (major, segment 6): 「ビットコインの一つの断片」 can suggest a broken-off fragment rather than a separate piece of bitcoin of any size. The first body use of 「使われる」 also lacks the required distinction between movement and payment.  
  Proposed fix: 以下で使う二つの言葉です。ブロックは、約十分ごとに加えられるビットコインのトランザクションのまとまりです。コインは、まだ使われていないビットコインのひとまとまりです。ここで「使われる」とは、ブロックチェーン上で移動することで、支払いとは限りません。
- **F6** (major, segment 8): 「一つの断片」 makes the coin definition misleading, and 「同じ量のビットコインあたりで」 obscures that the two groups are compared for equal amounts of bitcoin. The closing 「速く動きました」 can again be read as transfer speed rather than frequency.  
  Proposed fix: ここでのコインは、まだ使われていないビットコインのひとまとまりです。十二年間のデータを、ビットコインの量をそろえて比べると、高額のコイン（一つにつき100ビットコイン以上を含むもの）は、最も少額のコインの約39倍の頻度で使われました。最近の期間では、この差ははるかに小さくなっていました。それでも、高額のコインのほうが頻繁に移動しました。
- **F7** (major, segment 9): 「確立できていないこと」 can read as what has not yet been established generally, rather than what this particular study does not establish.  
  Proposed fix: この研究からは結論づけられないこと
- **F8** (critical, segment 10): 「この研究では言えません」 says that the study cannot say why the gap narrowed. The English says that the study does not give a reason, without making the stronger claim about what it can say.  
  Proposed fix: この研究では、差が縮まった理由は示していません。
- **F9** (major, segment 12): 「大口の保有者が使う」 leaves the object unstated, so it can sound as though the holders are using the particular large coins just mentioned. The English distinguishes movement of high-value coins from spending by large holders.  
  Proposed fix: 高額のコインが移動することと、大口の保有者がビットコインを使うことは、同じではありません。また、ある期間に見られたパターンが次の期間にも成り立つとは限りません。
- **F10** (major, segment 13): 「[和訳]」 is a placeholder, not the required Japanese translation of the cited study title. 「から書いています」 can also sound as though the answer is still being written, rather than identifying the study it is based on.  
  Proposed fix: この回答は、2026年12月14日付の研究 <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25年のビットコインでは、高額のコインのほうが頻繁に使われたが、最近はその差が縮まった] に基づいています。

## Could not verify

- The English description in segment 2 is truncated after “Big coins still”, so its full meaning and the exact Japanese ending cannot be verified.
- The linked study's Japanese page was not supplied, so the proposed bracketed title in segment 13 could not be checked against any existing Japanese title.

## Minimal-diff review, 2026-12-28

Segments [2, 9, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description changes the basis of the 39-fold comparison, the limitations heading overstates what the study cannot establish, and the translated citation title loses the study period.

- **F11** (critical, segment 2): 「最小のコインの約39倍」 compares the bitcoin in large coins with the smallest coins themselves. The English compares how often the bitcoin contained in each group was spent, not how often the coins themselves were spent.  
  Proposed fix: 十二年間で、100ビットコイン以上のコインに含まれるビットコインは、最小のコインに含まれるビットコインの約39倍の頻度で使われました。
- **F12** (critical, segment 9): 「確立できない」 says the study cannot establish these points. The English says only that the study does not establish them.  
  Proposed fix: この研究で明らかにしていないこと
- **F13** (major, segment 14): 「ビットコインの公開ブロックチェーンについて」 makes the blockchain the topic of every analysis. The English identifies it as the source of the data used to answer each question.  
  Proposed fix: ビットコインの公開ブロックチェーンのデータを使い、一つの問いに絞った分析を行っています。
- **F14** (major, segment 14): 「短い方法メモ」 makes the deliverable sound like an informal memo rather than using the fixed label 「方法ノート」 for the document describing the method.  
  Proposed fix: 短い方法ノート、データ、コードを添えてお届けします。
- **F15** (critical, segment 16): 「この期間」 replaces the explicit 2014–25 study period with an unexplained reference in the Japanese title. 「より多く使われた」 can also be read as a larger amount spent rather than more frequent spending, and 「小さくなっている」 can suggest that the gap is still shrinking rather than describing the later part of the study period.  
  Proposed fix: 研究 <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25年には、ビットコインの大きなコインのほうが頻繁に使われましたが、最近はその差が小さくなりました]（2026年12月14日）に基づいて書いています。

## Minimal-diff review, 2026-12-28

Segments [2, 8, 9, 14, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description needs to make clear what was counted and how the comparison was made. The body should distinguish a smaller gap observed in 2023–25 from a narrowing that occurred during those years, and the translated citation title must restore the study period.

- **F16** (major, segment 2): In this standalone description, 「コイン」 can be read as a whole bitcoin and 「使われました」 as use for payment. The result counts movements of separate pieces of bitcoin, not necessarily payments.  
  Proposed fix: Use 「100ビットコイン以上のコイン（ビットコインのひとまとまり）」 and 「使われました（ここでいう『使う』は移動を指し、支払いとは限りません）」.
- **F17** (major, segment 2): 「同じ量のビットコインあたりで」 does not clearly say that the two groups are compared at the same total amount of bitcoin, not at the same amount per coin.  
  Proposed fix: Replace 「十二年間で、100ビットコイン以上のコインは、同じ量のビットコインあたりで、」 with 「十二年間の記録を、ビットコインの総量をそろえて比べると、100ビットコイン以上のコインは、」 and retain the coin gloss from the preceding fix.
- **F18** (major, segment 8): 「使われるのを待っているビットコインの一つの断片」 reads like a fragment broken off something. The definition is of a separate piece of bitcoin that has not yet been spent.  
  Proposed fix: ここでいうコインは、まだ使われていないビットコインのひとまとまりです。
- **F19** (major, segment 8): 「同じ量のビットコインあたりで」 leaves it unclear that the amount is the total bitcoin in each group, not the amount per coin.  
  Proposed fix: 十二年間の記録を、ビットコインの総量をそろえて比べると、大きなコイン（100ビットコイン以上）は、調べた中で最も少額のコインの約39倍の頻度で使われました。
- **F20** (critical, segment 8): 「2023〜25年にはずっと小さくなりました」 says the gap became smaller in those years. The English says that the gap observed in those years was much smaller, without dating the narrowing itself.  
  Proposed fix: 2023–25年の差はずっと小さいものでした。
- **F21** (critical, segment 9): 「明らかにしていないこと」 can mean things the study did not explain or disclose. The heading is about conclusions the evidence does not establish.  
  Proposed fix: この研究からは結論づけられないこと
- **F22** (critical, segment 16): The bracketed Japanese title omits 「2014–25」, the period covered by the finding. The dates appear in the English link text but must also appear in the translation.  
  Proposed fix: Replace only the bracketed title with [2014–25年には、ビットコインの大きなコインのほうが頻繁に使われましたが、最近はその差が小さくなりました].

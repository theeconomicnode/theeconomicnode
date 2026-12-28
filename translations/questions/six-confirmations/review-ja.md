# Translation review: /ja/questions/six-confirmations/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6cb964498aec04846fffe01e479f2e2fee03f446153d831bc5559af374111ffd`; 11944 tokens in, 4669 out; about $0.04.

## Verdict

Only after the fixes below. The title and heading leave the six-confirmation threshold unexplained, the first uses of 「使われる」 do not distinguish movement on the blockchain from payment, and two passages change the timing or scope of the study’s claims.

## Findings

- **F1** (major, segment 1): 「六承認」 is unexplained Bitcoin shorthand. A reader seeing the title on its own may read it as six separate approvals rather than six blocks counted from the block that records the transaction.  
  Proposed fix: ビットコインでは、取引を記録したブロックから数えて、ブロックが六つ連なるまで待つ人はいますか。
- **F2** (major, segment 2): In the standalone description, 「使われたコイン」 leaves both terms unexplained. A reader could take this as bitcoin used to make purchases rather than a count of separate pieces of bitcoin moved on the blockchain.  
  Proposed fix: Replace 「使われたコインが」 with 「使われた（ブロックチェーン上で移動したという意味で、支払いとは限りません）コイン（ひとまとまりのビットコイン）の数が」.
- **F3** (major, segment 5): The heading uses 「六承認」 without saying what is counted or when the count starts.  
  Proposed fix: ビットコインでは、取引を記録したブロックから数えて、ブロックが六つ連なるまで待つ人はいますか。
- **F4** (major, segment 6): 「使われるのを待っている」 makes the coin sound as though it is waiting and leaves 「使われる」 unexplained. The definition needs to distinguish coins that have not yet moved from purchases or payments.  
  Proposed fix: コインは、まだ使われていない、ひとまとまりのビットコインです。ここで「使われる」とは、ブロックチェーン上で移動することを指し、支払いとは限りません。
- **F5** (critical, segment 8): 「2022年から2025年には、その盛り上がりはほとんど薄れました」 can place the fading within 2022–2025. The English describes the state of the measured difference by that later period: most of it had already faded.  
  Proposed fix: 2022年から2025年には、約一時間後に使われたコインの数と、その直前や直後に使われたコインの数との差は、すでに大部分がなくなっていました。
- **F6** (major, segment 9): 「確立できていないこと」 reads as something not yet established, rather than a heading about what cannot be concluded from this study’s evidence.  
  Proposed fix: この研究からは結論づけられないこと
- **F7** (critical, segment 10): 「誰がどれだけ待ったか」 adds the question of who waited to the stated limitation about how long anyone waited. 「この研究では言えません」 also changes the referent of “it” from the blockchain to the study, making that limitation sound specific to this analysis.  
  Proposed fix: そのため、当時も今も、人がどれだけ待ったかはブロックチェーンからは分かりません。取引を記録したブロックから数えて六つのブロックで十分かどうかも、ブロックチェーンからは分かりません。
- **F8** (major, segment 13): 「[和訳]」 is a placeholder, not the required Japanese translation of the cited study title.  
  Proposed fix: 2026年12月21日付の研究 <a href="/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/">After an hour, was bitcoin spent more often than usual?</a> [ビットコインは一時間後に通常よりも頻繁に使われましたか。] に基づいています。

## Could not verify

- The English description in segment 2 is cut off after “than just before o”. Segment 8 supports the translation’s 「その直前や直後」, but the exact ending of the English description was not supplied.
- The Japanese title used on the linked study page was not supplied, so the proposed title in segment 13 could not be checked against that page.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 9, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The standalone description needs to make clear what was counted, and the answer needs to preserve the timing comparison and the limits of the evidence.

- **F9** (major, segment 2): Read on its own, 「使われたビットコインのコイン」 leaves the counting unit unclear and can sound as though the study counted coins used for purchases. It counted separate pieces of bitcoin that moved on the blockchain.  
  Proposed fix: 2015年から2018年には、ビットコインのコイン（ビットコインの個々の断片）のうち、届いてから約一時間後（六〜七ブロック後）に使われた（ブロックチェーン上で移動した）ものは、その直前や直後に使われたものより数が多く、その傾向はおおむね薄れました。
- **F10** (major, segment 8): 「その直前や直後より多くなっていました」 can suggest that the count had risen over time. The English compares counts at different intervals after arrival within the same study period.  
  Proposed fix: 2015年から2018年には、届いてから約一時間後（六〜七ブロック後）に使われたコインの数は、その直前や直後に使われたコインの数を上回っていました。
- **F11** (critical, segment 8): 「ほとんど薄れていました」 can imply that the excess had nearly disappeared. “Mostly faded” says it had diminished for the most part, without that stronger implication.  
  Proposed fix: 2022年から2025年には、約一時間後に使われたコインがその前後より多いという傾向は、おおむね薄れていました。
- **F12** (critical, segment 9): 「確立できない」 says the study cannot establish something. The English says what this study does not establish, without claiming that it could not.  
  Proposed fix: この研究で明らかになっていないこと
- **F13** (major, segment 13): 「確かめたいですか」 reads as asking whether readers want to check for themselves. “Want this tested” asks whether they want the same question tested for them.  
  Proposed fix: 別の期間や、データの別の切り口でも、同じ問いの検証をご希望ですか？
- **F14** (major, segment 14): 「公開ブロックチェーンについて」 presents the blockchain as the subject of every analysis. The English identifies the public Bitcoin blockchain as the data source for the analyses.  
  Proposed fix: ビットコインの公開ブロックチェーンのデータを使い、一つの問いに絞った分析を行っています。
- **F15** (major, segment 14): 「方法メモ」 suggests an informal memo rather than the methods note supplied with the analysis. The glossary term is 「方法ノート」.  
  Proposed fix: 短い方法ノート、データ、コードを添えてお届けします。
- **F16** (major, segment 16): 「研究…から書いています」 reads as an ongoing act of writing rather than a source credit for the finished page.  
  Proposed fix: このページは、研究 <a href="/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/">After an hour, was bitcoin spent more often than usual?</a> [一時間後、ビットコインは通常より頻繁に使われたのでしょうか]（2026年12月21日）に基づいて作成しました。

## Minimal-diff review, 2026-12-28

Segments [2, 8, 9, 13, 14, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description and answer should distinguish recorded coin movements from receipts or payments and make clear what diminished in the later period. The source credit also needs repair.

- **F17** (major, segment 2): In this standalone description, 「届いてから…使われたコイン」 can be read as money someone received and spent on a purchase. Naming Bitcoin earlier in the sentence does not explain that the study counts separate pieces of bitcoin whose movement is recorded.  
  Proposed fix: 2015年から2018年には、ビットコインの個別の断片（コイン）のうち、ブロックチェーンに新たに記録されてから約一時間後（六〜七ブロック後）に使われた（ブロックチェーン上で移動した）ものの数は、その直前や直後に使われたものの数を上回っていました。
- **F18** (major, segment 2): 「その余分の大部分がなくなっていました」 leaves it unclear whether coins disappeared or the difference between the counts shrank. The English refers to the difference.  
  Proposed fix: 数年後には、その数の差の大部分がなくなっていました。
- **F19** (major, segment 8): 「届いてから…使われた」 can suggest receipt followed by a purchase. The finding measures time between events recorded on the blockchain, not whether anyone received a payment or bought something.  
  Proposed fix: 2015年から2018年には、ブロックチェーンに新たに記録されてから約一時間後（六〜七ブロック後）に使われた（ブロックチェーン上で移動した）コインの数は、その直前や直後に使われたコインの数を上回っていました。
- **F20** (major, segment 8): 「その余分の大部分がなくなっていました」 does not clearly identify what diminished in 2022–2025: the difference between the coin counts, not the coins themselves.  
  Proposed fix: 2022年から2025年には、その数の差の大部分がなくなっていました。
- **F21** (major, segment 16): 「作成しましたから書いています」 adds a broken causal phrase rather than simply stating that the page was written from the cited study.  
  Proposed fix: このページは、研究 <a href="/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/">After an hour, was bitcoin spent more often than usual?</a> [一時間後、ビットコインは通常より頻繁に使われたのでしょうか]（2026年12月21日）に基づいて作成しました。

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

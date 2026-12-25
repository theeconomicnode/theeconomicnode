# Translation review: /ja/questions/small-coins-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `de438a98ae3ca5b3e892f6f3168e3a3443cfdb5762b8f37a3ef5492183421318`; 12131 tokens in, 4021 out; about $0.03.

## Verdict

Only after the fixes below. The Japanese changes how the five years were selected or tested and misstates a key limitation by confusing holders with small balances with holders of small coins. The description also needs to be checked against the complete English source before publication.

## Findings

- **F1** (major, segment 6): In 「約十分ごとに加えられるビットコインのトランザクションのまとまり」, the timing can be read as applying to individual transactions. The English says a block is added about every ten minutes.  
  Proposed fix: ブロックは、ビットコインのトランザクションをまとめたもので、約十分ごとに追加されます。
- **F2** (major, segment 6): 「使われるのを待っているビットコインの一つの断片」 omits the required first-use gloss for 「使われる」. A reader can take it to mean that the coin was used for a payment, rather than moved.  
  Proposed fix: コインとは、まだ使われていないひとまとまりのビットコインのことです。ここで「使われる」とは、移されることを指し、必ずしも誰かへの支払いを意味しません。
- **F3** (critical, segment 8): 「事前に定めた五つの年」 says the five years were selected in advance. The supplied English says they were tested in advance; it does not say they were selected in advance.  
  Proposed fix: 事前に検証した五つの年のそれぞれについて
- **F4** (major, segment 9): 「確立できていないこと」 frames the limitation as something the researchers have not yet succeeded in establishing. The English heading marks what the study itself does not establish.  
  Proposed fix: この研究からは言えないこと
- **F5** (major, segment 10): 「誰のお金が手数料を払ったのか」 makes money the payer and leaves the scope of “any fee” implicit. The study cannot identify whose funds covered any individual fee.  
  Proposed fix: どの手数料についても、誰の資金から支払われたのかは、この研究からは言えません。
- **F6** (critical, segment 12): 「コインの大きさ別に手数料がどこにかかるか」 can be read as describing where fees were actually charged. The English refers to how the study assigned fees by the value of each coin.  
  Proposed fix: これは、コインの金額別に手数料がどう割り当てられたかを示すものとして読んでください。
- **F7** (critical, segment 12): 「少額のコインの保有者」 means holders of low-value coins. “Small holders” means holders with small total bitcoin holdings. The distinction is central to what the study does not establish.  
  Proposed fix: ビットコインの保有量が少ない保有者のほうが手数料を多く支払った、という意味ではありません。
- **F8** (major, segment 13): 「[和訳]」 is a placeholder, not the required bracketed Japanese translation of the cited study title.  
  Proposed fix: この記事は、2026年12月24日付の研究 <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [ビットコインでは、少額のコインに割り当てられた手数料の割合が、それらのコインがビットコイン全体に占めた割合を大きく上回りました] に基づいています。

## Could not verify

- Segment 2: The English description cuts off at “That shows where”. The Japanese stops before that fragment. The complete English sentence is needed to verify and translate the missing text.

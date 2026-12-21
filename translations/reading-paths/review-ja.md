# Translation review: /ja/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b42af10ac40c91707ba0b97534f7dec32b93ed4bd3c0c9bdc178839ccf1485fa`; 16969 tokens in, 6851 out; about $0.05.

## Verdict

Only after the fixes below. In particular, the translation needs to distinguish movement from payment, keep coin counts and bitcoin amounts conceptually separate, and describe the measured movement rates without implying transfer speed or an absolute volume.

## Findings

- **F1** (major, segment 2): In this standalone description, 「使われる」 is not glossed. A reader can take the question to be about payments rather than movement, which may or may not be a payment.  
  Proposed fix: 初めての方へ。「ビットコインは使われるのか、それとも貯められるのか」といった、お金についての素朴な問いから始めましょう。ここで「使われる」とは、支払いに限らず移動することです。私たちの研究で何が分かり、何を示せないのかをご覧ください。
- **F2** (major, segment 8): 「使われている」 is the first visible use of the term on the page, but the navigation gives no indication that it means moved, not necessarily paid to someone.  
  Proposed fix: <a href="#spent">ビットコインは使われているのか、貯められているのか？</a>（ここで「使われる」とは、支払いに限らず移動することです。）
- **F3** (major, segment 11): 「読み方のガイド（リーディングパス）」 sounds like instructions on how to read the site or its studies, not a suggested sequence of studies to read on a question.  
  Proposed fix: 問いに沿って読む研究を探す
- **F4** (major, segment 16): 「パスの読み方」 does not tell the reader what a path is, and 「それぞれの研究は単独で読めます」 narrows the point to ease of reading. The English also says the studies stand independently rather than forming a chain of proof.  
  Proposed fix: <b>問いに沿って研究を読む順序。</b>番号は読む順序の目安です。前の研究で証明したことを前提に、次の研究へ進むわけではありません。それぞれの研究は独立しています。
- **F5** (major, segment 19): The first use of 「コイン」 does not say that a coin is one separately recorded piece of bitcoin. Readers may take it to mean a whole bitcoin or a kind of currency rather than the unit whose size and movement are observed.  
  Proposed fix: 私たちが観察できるのは、人ではなくコイン（個別に記録されたビットコインのまとまり）だけです。コインがどのくらいの頻度で動き、それぞれにどれだけのビットコインが含まれているかが分かります。
- **F6** (major, segment 24): In the standalone title, 「大きなコインのほうが速く動く」 can mean that transfers of large coins take less time. The comparison is about how often bitcoin in coins of different amounts moves, not how quickly a transfer goes through.  
  Proposed fix: Replace the bracketed translation with: ［ビットコインでは、少額のコインより高額のコインのほうがよく移動するが、その差は縮まった］
- **F7** (major, segment 25): 「保有額当たり」 leaves the denominator open to being read as the amount held by a person. The comparison is relative to the amount of bitcoin in each size group.  
  Proposed fix: 各グループに含まれるビットコインの量に対して、使われるビットコインの割合は、少額のコインより高額のコインのほうがはるかに高くなっています。ただし、その差は2014–19年の水準から大幅に縮まっています。
- **F8** (major, segment 28): 「小さなコインはより多く動き」 can suggest more coins or a larger amount moving, rather than more frequent movement of low-value coins. 「全体の動き」 also leaves it unclear that the second result concerns bitcoin overall, not the coins as a count.  
  Proposed fix: Replace the bracketed translation with: ［ビットコイン：少額のコインは以前より頻繁に移動し、ビットコイン全体では移動する割合が低下］
- **F9** (critical, segment 29): 「使われる量が減っています」 states that the absolute amount moved fell, not that bitcoin overall moved less often. 「古いコインによるだけの分」 also obscures the unresolved question: how much of the decline can be explained simply by older coins.  
  Proposed fix: ビットコインでは、少額のコインは、作られてからの経過期間が同じ過去のコインよりも頻繁に使われています。一方、ビットコイン全体では、使われる割合が低下しています。その低下のうち、コインが古くなったことだけで説明できる部分がどれほどあるかは、未解決です。
- **F10** (major, segment 33): 「自分が数える通貨」 reads as the currency someone literally counts, rather than the currency they use as a basis for reckoning amounts.  
  Proposed fix: 人は、金額を考えるときに基準にする通貨で、切りのよい金額を選ぶ傾向があります。
- **F11** (major, segment 47): The bare loanword 「プール」 does not identify a mining pool. In this limitation, a reader needs to know which group could leave space unused and go undetected in the totals.  
  Proposed fix: Replace 「プールが」 with 「マイニングプール（共同でマイニングを行うグループ）が」 and 「単一のプールが」 with 「一つのマイニングプールが」.
- **F12** (major, segment 48): The repeated title again uses 「より多く動き」, which can describe how much moved rather than how often, and 「全体の動き」, which does not distinguish bitcoin overall from the number of coins.  
  Proposed fix: Replace the bracketed translation with: ［ビットコイン：少額のコインは以前より頻繁に移動し、ビットコイン全体では移動する割合が低下］
- **F13** (major, segment 49): 「使うたびに」 in this reading-path blurb can mean each time someone uses bitcoin to pay. The fee statement is about each on-network movement, not each purchase.  
  Proposed fix: コインが移動するたびに手数料がかかりますが、この研究では手数料を測っていません。
- **F14** (major, segment 59): 「手数料率が高くなっていました」 can imply that fee rates rose on those occasions. The English compares the observed levels: fee rates were higher when blocks came more slowly.  
  Proposed fix: ブロックがよりゆっくり生成されたときは、手数料率がより高い水準にありました。

## Could not verify

- The three button title attributes in segment 12 are still in English in the supplied markup. Their Japanese strings are supplied separately in segments 13–15, but the rendered page was not provided to verify that those strings replace the English attributes.
- Segment 45 does not specify whether the 10% is defined as a longer interval between blocks or a lower block-arrival rate. The English phrase “came 10% slower” does not resolve that distinction.

# Translation review: /ja/questions/bitcoin-spent-less/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4576d1f14316d71996284f7f971af2035e7ece55043f37d593adb837b41d47ee`; 11974 tokens in, 6154 out; about $0.04.

## Verdict

Only after the fixes below. The search description omits the second finding, and both the description and the main results obscure the comparison between coins of the same age. Confirm the complete English description before publishing its Japanese version.

## Findings

- **F1** (major, segment 1): 「ビットコインは以前より使われなくなっていますか」 can be read on its own as a question about declining adoption. Here “spent” means moved on the blockchain, whether or not a payment was made.  
  Proposed fix: ビットコインの使用（記録上の移動）は以前より減りましたか。
- **F2** (critical, segment 2): The translation ends at 「最近は少しだけ頻繁に使われました」 and drops the contrasting finding beginning “But each year a smaller share of all existing bitcoin was”. This leaves the standalone description with only the finding about small coins.  
  Proposed fix: Restore the contrasting sentence after checking the complete English. If the missing predicate is “spent,” the visible portion can be rendered as 「一方、各年とも、既存のビットコイン全体のうち使われた割合は、比較対象より低い水準でした。」 Replace 「比較対象」 with the actual comparison if the complete source specifies one, and preserve any further qualification.
- **F3** (critical, segment 2): 「同じ年数」 suggests a matching number of years, not that the coins being compared were the same age. The standalone description also leaves 「使われました」 open to being read as payment or ordinary use.  
  Proposed fix: できてからの経過時間が同じ少額のコイン（個別に記録されたビットコインのひとまとまり）同士を比べると、最近のほうが2013年から2016年よりわずかに頻繁に使われました（記録上で移動しました）。
- **F4** (major, segment 5): 「ビットコインは以前より使われなくなっていますか」 does not distinguish less movement on the blockchain from fewer people using Bitcoin.  
  Proposed fix: ビットコインの使用（記録上の移動）は以前より減りましたか。
- **F5** (major, segment 6): 「使われるのを待っているビットコインの一つの断片」 can sound like a fragment of one whole bitcoin waiting to be used. The definition needs to identify a separately recorded piece of bitcoin and explain that being spent means being moved, not necessarily paid to anyone.  
  Proposed fix: コインとは、個別に記録された、まだ使われていないビットコインのひとまとまりです。ここで「使われる」とは記録上で移動することで、誰かへの支払いとは限りません。
- **F6** (critical, segment 8): 「同じ年数の少額のコイン」 makes the comparison sound as if it matches a number of years. The finding compares small coins at the same age across the two periods.  
  Proposed fix: できてからの経過時間が同じ少額のコイン同士を比べると、2023年から2025年のほうが、2013年から2016年よりわずかに頻繁に使われました。
- **F7** (major, segment 8): 「これは限られた結果です」 can suggest weak or incomplete evidence. “A narrow result” limits the scope of the finding.  
  Proposed fix: この結果が当てはまる範囲は限られています。
- **F8** (major, segment 10): 「三か月ごとの期間」 can describe periods that recur every three months without saying that each period lasts three months. The duration defines which coins the study follows.  
  Proposed fix: この研究が追跡するのは、三か月を一区切りとした各期間の初めに存在していたコインだけです。
- **F9** (critical, segment 12): 「年齢が大部分を説明する」 can suggest that age accounts for nearly all of the decline. The English leaves open whether age accounts for more than half of the decline.  
  Proposed fix: 低下の半分を超える部分を、コインができてからの経過時間で説明できるかどうかは、確定していません。
- **F10** (major, segment 13): 「[和訳]」 is a placeholder, not the required Japanese translation of the cited study title.  
  Proposed fix: 2026年12月13日付の研究 <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [ビットコインの使用は以前より増えましたか、それとも減りましたか。] をもとに作成しました。

## Could not verify

- Segment 2: The English ends after “was,” so the missing predicate, the intended comparison period, and any further qualification could not be verified.
- Segment 13: No approved Japanese title for the cited study was supplied, so the proposed wording could not be checked against an existing title.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The standalone description can be read as a claim about payments, and the body can be read as reporting a year-by-year decline rather than a comparison with 2016 to 2017. The service offer and source attribution also need clarification.

- **F11** (major, segment 2): On its own, 「少額のコイン」 does not tell a new reader that each coin is a separate piece of bitcoin, and 「使われました」 can be read as use in a payment rather than movement recorded on the blockchain. 「同じ年齢」 also leaves the basis of the comparison unclear.  
  Proposed fix: ビットコインの少額のコイン（個別に記録されるビットコインのひとかたまり）は、作られてから同じだけ時間がたったもの同士で比べると、2013年から2016年より最近のほうが、使われる頻度がわずかに高い水準でした。ここで「使われる」とは、ブロックチェーン上で移動することで、支払いとは限りません。
- **F12** (major, segment 8): 「これは限られた結果です」 can sound as if the study produced little evidence. The English qualifies the scope of the preceding small-coin comparison, not the amount of evidence.  
  Proposed fix: これは、同じ経過時間の少額のコイン同士を比べた場合に限った結果です。
- **F13** (critical, segment 8): 「毎年」 combined with 「小さくなっていました」 can imply that the share fell year after year. The English says each year's share was lower than in 2016 to 2017, not that it kept falling.  
  Proposed fix: 各四半期の初めに存在していたビットコインのうち使われた割合は、比較した各年で、2016年から2017年の水準を下回っていました。
- **F14** (major, segment 13): 「確かめたいですか」 asks whether the reader wants to check for themselves. The English asks whether the reader wants the question tested, introducing a service the authors offer.  
  Proposed fix: この問いについて、別の期間を対象にした検証や、データの区分を変えた検証をご希望ですか？
- **F15** (major, segment 14): 「公開ブロックチェーンについて」 makes the blockchain the subject of the analyses rather than their data source. 「一つの問いと、明示した一つの方法で行い」 also makes the question sound like part of the method, and 「方法メモ」 presents the named deliverable as an informal memo rather than a 「方法ノート」.  
  Proposed fix: ビットコインの公開ブロックチェーンのデータを使い、一つの問いに絞った分析を行っています。「フォーカス分析」では、一つの問いを、明示した一つの方法で分析し、短い方法ノート、データ、コードを添えて結果をお届けします。
- **F16** (major, segment 16): 「研究 … から書いています」 reads like a statement about ongoing writing rather than a source attribution for the finished answer. In the translated title, 「それとも少なくなっている」 can also refer to bitcoin itself becoming less plentiful rather than to its use decreasing.  
  Proposed fix: この回答は、2026年12月13日付の研究 <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [ビットコインの使用は、以前より増えたのでしょうか、それとも減ったのでしょうか] に基づいています。

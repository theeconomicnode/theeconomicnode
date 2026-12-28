# Translation review: /ja/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `813379b1c164877c621fa7b14913616776ae6aa53d1a7081d8e8e8d49dcd59db`; 8970 tokens in, 3282 out; about $0.03.

## Verdict

Only after the fix below. The translation otherwise preserves the distinction between what the node records, what must be inferred, and what requires outside evidence.

## Findings

- **F1** (critical, segment 16): 「ただし、その時刻は正確ではありません」 states categorically that the timestamp is inaccurate. The English says that Bitcoin's rules constrain the timestamp without ensuring that it is exact.  
  Proposed fix: ただし、これらのルールはタイムスタンプが正確な時刻を示すことまでは保証しません。

## Could not verify

- Segment 35: The English does not make clear whether “it” in “the machine it runs on” refers to the full node or the data extraction process. 「それ」 in the translation can be read as referring to the latter.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 16, 24, 27, 35, 38, 44, 45, 53] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation needs to distinguish the amount of a fee from its type, preserve what the study checked, and make clear which amounts and groupings the published data describe.

- **F2** (major, segment 5): 「どんな手数料が支払われたか」 suggests that the public record identifies the type of fee. The English refers to how much was paid.  
  Proposed fix: Replace 「どんな手数料が支払われたか」 with 「支払われた手数料はいくらだったか」.
- **F3** (major, segment 8): 「研究ではなく」 says the page is not research at all. The English makes the narrower publication-type distinction that this page is not one of The Economic Node’s studies.  
  Proposed fix: このページは私たちの研究の一つではなく、新しい知見も報告していません。
- **F4** (critical, segment 16): 「一致するかを確認しました」 says the study checked whether the amounts matched, without saying the check found agreement. The English says it checked that they matched and then gives the degree of agreement, 99.9996%, rather than claiming exact equality.  
  Proposed fix: 検定を一つも実行する前に、再構成したストックに含まれるビットコインの量が、プロトコルによるビットコインの発行量と整合していることを確認しました。
- **F5** (major, segment 24): In 「コインは、誰も売らないまま自分のウォレット間で動かされ」, 「自分の」 has no clear human referent. The example is specifically about a person moving a coin between that person’s own wallets, without a sale. The move resets the coin’s age.  
  Proposed fix: 売却がなくても、同じ人が自分のウォレット間でコインを動かすことはできます。その場合、コインの経過期間はリセットされます。
- **F6** (major, segment 35): 「ドル規模の区分」 does not clearly mean bands based on amounts denominated in dollars. In 「UTC の日、トランザクションの形、ドル規模の区分ごとに一行」, the row is for each combination of the three attributes, not for each attribute separately.  
  Proposed fix: Replace 「UTC の日、トランザクションの形、ドル規模の区分ごとに一行あり」 with 「UTC での日付、トランザクションの形、ドル建ての金額区分の組み合わせごとに一行あり」.
- **F7** (critical, segment 38): 「未使用のビットコインの量をすべて再構成」 can be read as reconstructing the total amount of unspent bitcoin. The English says the study reconstructed each individual unspent amount.  
  Proposed fix: Replace the sentence after the linked study title and its bracketed translation with 「この研究では、ビットコインの公開記録から、未使用のビットコインの個々の金額をすべて再構成しました。また、その記録からは何がわからなかったのかも述べています。」

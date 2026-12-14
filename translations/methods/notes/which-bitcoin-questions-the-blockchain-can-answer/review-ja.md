# Translation review: /ja/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `c3f2d2260454c9543e567c92ca87b939e32407c437e0ea26a50738691bbbdf3b`; 9367 tokens in, 6506 out; about $0.04.

## Verdict

Only after the fixes below. The translation obscures a transaction output’s spending restriction and several limits on what the data can establish. It also makes the claim about finer-grained price data more certain than the English does.

## Findings

- **F1** (major, segment 1): 「ビットコインの問いはブロックチェーンで答えられるか」 turns the instruction to check whether a given question is answerable into a general question about whether the blockchain can answer Bitcoin questions.  
  Proposed fix: ビットコインに関する問いにブロックチェーンから答えられるかを確かめる
- **F2** (major, segment 2): 「研究設計前の使い方、オンチェーンの主張への当てはめ方」 does not distinguish how the authors use the map before designing a study from how readers can apply it. It also drops 「any」, and 「オンチェーンの主張」 can read as a claim made on the chain rather than one based on on-chain data.  
  Proposed fix: ビットコインの公開記録で何に答えられ、何に答えられないかを四つに分けて整理します。私たちが研究を設計する前にこの分類をどう使うか、また、オンチェーンデータを根拠とするどんな主張にもどう当てはめられるかを説明します。
- **F3** (major, segment 9): 「支出の条件に結び付けられた」 describes an association with a condition, not the restriction conveyed by 「locked to a spending condition」. The following clause says a later transaction can spend the output without making that restriction clear.  
  Proposed fix: 出力とは、後続のトランザクションが所定の支出条件を満たした場合にのみ使えるビットコインの金額です。
- **F4** (major, segment 15): 「チェーンからは変わりません」 does not clearly say that blockchain data alone cannot overcome this limit.  
  Proposed fix: チェーンのデータだけでは、この限界は解消できません。
- **F5** (major, segment 27): 「何が取引されたのか」 suggests a trade, whereas 「what changed hands」 also covers transfers without a trade.  
  Proposed fix: 何が受け渡されたのか
- **F6** (critical, segment 28): 「人については何も述べていない」 reads as a statement about what the study does not discuss. The English states a limit on inference: the measurement tells us nothing about people.  
  Proposed fix: この測定からは人について何もわからないと明記しています
- **F7** (major, segment 33): In 「金額の大きさに応じて調整するビットコインでの切りのよい金額の検定」, it is unclear whether the test or the amounts are being adjusted. In the English, it is the test that scales with the size of the amount.  
  Proposed fix: ビットコイン建ての金額が切りのよい値かどうかを、金額の大きさに応じた検定で調べるには、その研究の抽出データに含まれていないデータが必要です。そのため、問いのその部分は後のスキャンまで未検定のままです。
- **F8** (critical, segment 40): 「切り分けられるでしょう」 presents separation as an expected outcome. 「Could」 says only that hourly or per-block prices might make it possible.  
  Proposed fix: 1時間ごと、あるいはブロックごとの価格があれば、この二つを切り分けられる可能性があります。
- **F9** (major, segment 42): 「疑われているだけか」 can mean that an identified limit is being doubted. The heading asks whether a limit has been demonstrated or is only suspected to exist.  
  Proposed fix: 限界は実証されたのか、それとも推測にとどまるのか
- **F10** (major, segment 43): 「論じられる」 can mean merely discussing a limit, rather than making a reasoned case for it. 「疑われている限界」 can be read as a limit whose validity is in doubt, rather than one whose existence is suspected from how the data is made.  
  Proposed fix: 限界の存在について論拠を示すことと、実証することは別です。私たちは両者を区別します。データで示せる限界もあります。たとえば、真の答えがわかっている合成データに指標を適用したり、サンプルをチェーン全体と比較したりして示します。一方、データの作られ方から、存在が推測されるにとどまる限界もあります。そのような推測は、指標を信頼する前に検証する理由にはなりますが、問いを取り下げる理由にはなりません。私たちは、直面した限界とその種類、実証されたのか推測にとどまるのかを内部記録に随時記し、新しい研究を設計する前に必ずその記録を読みます。

## Could not verify

Nothing listed.

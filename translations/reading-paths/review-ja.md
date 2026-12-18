# Translation review: /ja/reading-paths/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `44c44e3cd582bfc95694816b70132578941647dca7446fc8d98af2c798a8f475`; 9885 tokens in, 7930 out; about $0.05.

## Verdict

Only after the fixes below. The translation needs to distinguish coin amounts from coin size, preserve the comparison between dollar-round and bitcoin-round amounts, and avoid implying more about fee-rate changes or miner behavior than the English states.

## Findings

- **F1** (major, segment 13): 「金額を計算している」 narrows the question to doing arithmetic. The English asks which unit people use to reckon amounts.  
  Proposed fix: Replace the link text with 「人々は金額を考えるとき、ビットコインとドルのどちらを単位にしているのか？」.
- **F2** (major, segment 16): 「どのくらいの大きさか」 can be read as referring to physical or data size. Here, coin size means the amount of bitcoin.  
  Proposed fix: Replace the last sentence with 「それでも、コインが動く頻度と、それぞれのコインの金額から、多くのことが分かります。」.
- **F3** (major, segment 17): 「小さなビットコインのコイン」 does not identify the coins as low in amount and can be read as referring to their size.  
  Proposed fix: Replace the bracketed translation with ［少額のコインは以前より頻繁に動くが、ビットコイン全体では動きが減っている］.
- **F4** (major, segment 18): 「小さなビットコインのコイン」 obscures which coins the finding concerns: those holding small amounts of bitcoin.  
  Proposed fix: Replace 「小さなビットコインのコインは」 with 「少額のコインは」.
- **F5** (major, segment 21): 「大きなビットコインのコイン」 can suggest size rather than the amount held in each coin.  
  Proposed fix: Replace the bracketed translation with ［ビットコインでは高額のコインのほうが頻繁に動くが、その差は縮まった］.
- **F6** (major, segment 22): 「大きなコイン」 and 「小さなコイン」 leave the comparison groups open to a reading based on size rather than amount.  
  Proposed fix: 高額のコインに含まれるビットコインは、保有額当たりで見ると、少額のコインに含まれるビットコインよりもはるかに頻繁に使われていますが、その差は2014–19年以降、大幅に縮まりました。
- **F7** (major, segment 23): 「大きさの異なるコイン」 does not make clear that the study compares coins of different monetary amounts.  
  Proposed fix: Replace 「大きさの異なるコイン」 with 「金額の異なるコイン」.
- **F8** (critical, segment 26): 「ドルで区切りのよい金額のほうが…多くなっています」 can be read as saying that dollar-round amounts themselves have increased. The finding is that they are now more common than amounts matching the main bitcoin round units, mainly because bitcoin-round amounts have become rarer.  
  Proposed fix: ビットコインのネットワークに記録された少額の金額を見ると、現在では、ビットコインの主な切りのよい単位に当てはまるものより、ドルに換算すると切りのよいもののほうがよく見られます。主な理由は、ビットコインで切りのよい金額が以前よりはるかにまれになったことです。
- **F9** (major, segment 29): 「金額を計算している」 makes this a question about arithmetic rather than the unit people use to reckon amounts.  
  Proposed fix: 人々は金額を考えるとき、ビットコインとドルのどちらを単位にしているのか？
- **F10** (major, segment 30): 「ドルで考えている」 does not clearly convey that dollars may be the unit people use to think about amounts, even when they pay in bitcoin.  
  Proposed fix: Replace the first sentence with 「ビットコインで支払う人でも、金額を考えるときはドルを基準にしているかもしれません。」.
- **F11** (critical, segment 32): 「ドルで区切りのよい金額のほうが…多くなっています」 can imply that dollar-round amounts increased in their own right, rather than stating which pattern is now more common.  
  Proposed fix: ビットコインのネットワークに記録された少額の金額を見ると、現在では、ビットコインの主な切りのよい単位に当てはまるものより、ドルに換算すると切りのよいもののほうがよく見られます。主な理由は、ビットコインで切りのよい金額が以前よりはるかにまれになったことです。
- **F12** (critical, segment 39): 「手数料率の上昇が最も大きかった」 specifies the largest increase. This sentence says the cheapest transactions “moved most,” without specifying the direction in that clause.  
  Proposed fix: Replace the final clause with 「手数料率の変化が最も大きかったのは、手数料面で最も安いトランザクションでした」.
- **F13** (major, segment 42): 「小さなビットコインのコイン」 does not identify the coins as low in amount and can be read as referring to their size.  
  Proposed fix: Replace the bracketed translation with ［少額のコインは以前より頻繁に動くが、ビットコイン全体では動きが減っている］.
- **F14** (major, segment 43): 「小さなビットコインのコイン」 obscures which coins the finding concerns: those holding small amounts of bitcoin.  
  Proposed fix: Replace 「小さなビットコインのコインは」 with 「少額のコインは」.
- **F15** (major, segment 44): 「小さなコイン」 leaves unclear what connects the study to this path: the coins hold small amounts, rather than being small in size.  
  Proposed fix: <b>このパスに入っている理由：</b>少額のコインを扱っており、少額のビットコインを別の角度から見た研究です。手数料は研究していません。
- **F16** (major, segment 48): 「ルールを曲げると得をする場合」 leaves the source of the benefit open. The English says the rules themselves reward bending them.  
  Proposed fix: Replace the second sentence with 「ルールを曲げると得をする仕組みになっているとき、マイナーはルールを曲げるのでしょうか。」.
- **F17** (critical, segment 49): 「実際にそうした兆候はない」 leaves it unclear whether the study found no sign of an incentive or no sign that miners acted on it. The title says the latter.  
  Proposed fix: Replace the bracketed translation with ［マイナーにはビットコインのマイニング難易度のリセットを操作する誘因があるが、実際に操作した兆候はない］.
- **F18** (critical, segment 50): 「記録された時刻もごくわずかしかずらされていませんでした」 can be read as affirming that someone shifted the recorded times. The English reports a negligible shift without establishing who caused it or whether it was deliberate.  
  Proposed fix: Replace the final clause with 「記録された時刻のずれもごくわずかでした」.
- **F19** (critical, segment 52): 「一人のマイナー」 narrows the limitation to an individual person. “One miner” can also be a single mining operator that is not an individual.  
  Proposed fix: <b>示していないこと：</b>マイナーまたはプールが単独で操作した可能性や、影響が事前に定めた基準を下回った可能性は、排除できません。
- **F20** (critical, segment 54): 「手数料率の上昇が最も大きかった」 specifies the largest increase. This sentence says the cheapest transactions “moved most,” without specifying the direction in that clause.  
  Proposed fix: Replace the final clause with 「手数料率の変化が最も大きかったのは、手数料面で最も安いトランザクションでした」.
- **F21** (major, segment 55): 「独自の方法を持つ」 can imply that the method is original. The English says this is a separate study with its own method, not that the method is novel.  
  Proposed fix: Replace the second sentence with 「先の研究の続きではなく、方法も含めて独立した研究です。」.

## Could not verify

- Segments 39 and 54 do not define whether “10% slower” refers to a lower block production rate or a longer interval between blocks. 「生成ペース」 leaves that distinction open.

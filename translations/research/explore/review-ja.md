# Translation review: /ja/research/explore/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-31; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `79437ff06307150503e4d1364443060105a2640c7df50b7522db3f08b257a62b`; 16733 tokens in, 8960 out; about $0.06.

## Verdict

Only after the fixes below. The Japanese changes what was compared or measured in several findings, blurs the distinction between what miners could do and what they did, and leaves some key terms unclear for general readers.

## Findings

- **F1** (major, segment 26): 「相手の研究より」 suggests research by another party. The English points to the particular study just mentioned, not to a different researcher or organization.  
  Proposed fix: その研究より：
- **F2** (critical, segment 37): 「ビットコインのある刻み幅では」 assigns the step size specifically to bitcoin. The English reports the dollar-versus-bitcoin comparison at one step size and then at a finer one, without that restriction.  
  Proposed fix: 2025年には、ある刻み幅では、ドル建てで切りのいい金額のほうがビットコイン建てで切りのいい金額より多く見られましたが、より細かい刻み幅では、その関係が逆でした。
- **F3** (major, segment 39): 「使われている」 is the first use of “spent” on the page. Without the required gloss, readers may take the question to be about purchases or payments rather than movements recorded on the blockchain.  
  Proposed fix: ビットコインは、以前より多く使われているのでしょうか、それとも以前ほど使われていないのでしょうか。ここで「使われる」とは、ブロックチェーン上で移動することで、支払いとは限りません。
- **F4** (major, segment 40): 「少額のコイン」 is the first use of “coin” but does not explain that a coin is a separate piece of bitcoin, not a whole bitcoin or a currency. 「同じ年齢」 also leaves it unclear what age means for these pieces.  
  Proposed fix: 少額のコイン（ビットコインの個々のまとまり）は2013–16年の、作られてからの経過時間が同じコインより頻繁に使われました
- **F5** (critical, segment 40): 「使われた量は減りました」 can be read as a decline within 2023–25. The English compares how much of the already-existing bitcoin was spent across the two periods; it does not report a trend within the later period.  
  Proposed fix: 一方、すでに存在していたビットコインのうち、使われた分は前の期間より少なく、その理由は確定していません。
- **F6** (critical, segment 47): 「協調してペースを落とせました」 can imply that the miners successfully slowed Bitcoin down. The English states that they had the ability to do so, then asks whether they did.  
  Proposed fix: ビットコインのマイナーが協調すれば、ビットコインのペースを落とすことは可能でした。実際にそうしたのでしょうか？
- **F7** (major, segment 50): 「すぐ前後の額から見込まれる件数」 introduces an expected count. The English compares the frequency at round figures with the frequency at nearby amounts and says that the excess was much smaller for the other currencies.  
  Proposed fix: 切りのいい額に当てはまる頻度がすぐ前後の額を上回る度合いは、ユーロ、円、ポンド、人民元ではドルよりはるかに小さいものでした。
- **F8** (major, segment 55): 「金額の大きいコインほど」 turns a comparison between larger and smaller coins into a question about whether key counts rise progressively with coin value.  
  Proposed fix: ビットコインでは、金額の大きいコインのほうが、ロックに指定される鍵の本数が多いのでしょうか？
- **F9** (major, segment 56): 「中規模のコイン」 does not clearly identify a middle range of coin values, and 「ごく小さなコインの四倍を超える頻度で」 leaves the comparison implicit. The fourfold comparison is between how often a lock naming several keys was observed in each group, not between coin counts or spending frequencies.  
  Proposed fix: ビットコインでは、2017–25年に単独で使われたコインのうち、複数の鍵を指定するロックが見られた割合は、中くらいの金額のコインで、ごく少額のコインの四倍を超えました。一部は隠れている可能性があります。
- **F10** (major, segment 57): 「手数料を負っていた」 makes the bitcoin itself sound liable for the fees. The question is about the share of fees attributed to small pieces, not an obligation incurred by those pieces.  
  Proposed fix: 少額に分かれたビットコインに割り当てられた手数料は、手数料全体のうち不釣り合いに大きな割合を占めていたのでしょうか？
- **F11** (critical, segment 67): 「コインの年齢」 switches the referent of the age adjustment from the outputs being tested to coins. 「アウトプット」 alone also omits the required first-use form for “output.”  
  Proposed fix: 出力（アウトプット）が作られてからの経過時間を考慮すると、0.01 BTC未満の出力は、手数料率が最も低かった二週間の期間に、より頻繁に使われているのでしょうか？
- **F12** (critical, segment 69): 「通常より多くの使用」 does not make clear that the excess is a count of spends, not an amount of bitcoin. 「つまり六ブロック後」 also reads as equating six blocks with an hour, although the question hinges on the two coming apart.  
  Proposed fix: ビットコインではかつて、コインが記録に現れてから約一時間後、ブロック数で見ると六ブロック後に、使われたコインの数が予想を上回りました。六ブロックが追加されるまでに一時間を超える場合でも、使われるコインの数は予想を上回るのでしょうか。上回るとすれば、六ブロック後でしょうか、一時間後でしょうか、それともどちらでもないのでしょうか？
- **F13** (major, segment 72): 「コインの半数近く」 drops the population named in “nearly half of Bitcoin’s coins.” The model result concerns pieces of bitcoin, not coins in general or half of the total bitcoin by value.  
  Proposed fix: 手数料の単価を一つに固定したモデルで、新しい署名のうち最もデータ量が少ないものを使うと仮定すると、ビットコインのコインの半数近く（すべてごく少額）で、使う費用がそのコインに含まれるビットコインの金額を上回ることになります。
- **F14** (critical, segment 72): 「それらのコインが占めるビットコインの割合」 omits “held” from the denominator. The comparison is with those coins’ share of bitcoin held, not an unqualified share of bitcoin.  
  Proposed fix: それらのコインが保有ビットコイン全体に占める割合よりはるかに大きいものでした。
- **F15** (major, segment 73): 「かつての同じ年齢のコイン」 does not tell a general reader that the two sets of coins are matched by elapsed time since creation.  
  Proposed fix: 新しい署名を使うと仮定した場合、トランザクションに追加する費用が、そのコインに含まれるビットコインの金額を上回ることになるコインは、過去の、作られてからの経過時間が同じコインよりも頻繁に使われた少額のコインに含まれるのでしょうか？
- **F16** (major, segment 74): 「一つのアドレスへの繰り返しの金額」 obscures what repeats: amounts are sent repeatedly to one address. It can instead be read as saying that the numerical amount itself already repeats unchanged, which the study is testing.  
  Proposed fix: 一つのアドレスに繰り返し送られた金額を追い、価格が変動したときに、ドルでの価値が保たれるのか、それともビットコインの量が保たれるのかを調べます。
- **F17** (major, segment 75): 「一つのアドレスへの繰り返しの金額」 makes it unclear that the test concerns amounts sent repeatedly to one address, rather than an amount already known to recur unchanged.  
  Proposed fix: 一つのアドレスに繰り返し送られた金額について、価格が変動した後もドルでの価値が保たれるかどうかです。
- **F18** (major, segment 76): 「同じアドレスへの繰り返しの金額」 does not clearly name what was observed. The distinction matters here: the study examines amounts sent repeatedly to the same address, without establishing that they were payments.  
  Proposed fix: この研究は、同じアドレスに繰り返し送られた金額を検証することで、その問いを間接的に取り上げています。それらが支払いだったと確定するものではありません。
- **F19** (major, segment 80): 「オンチェーンの活動」 leaves the first use of this term unexplained in a reader question that can be shown on its own. A reader unfamiliar with Bitcoin may not know that the question is limited to activity recorded on the blockchain.  
  Proposed fix: ブロックの追加に時間がかかり、手数料が高いとき、ドル換算で少額のオンチェーン（ブロックチェーン上の）活動は、その時点と比べて一年後には少なくなっているのでしょうか？

## Could not verify

Nothing listed.

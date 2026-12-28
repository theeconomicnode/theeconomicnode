# Translation review: /ja/questions/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `43cf4711820bc418d83b0b7a42cbe412785b208993c181c1c9c4f4a7a7b152f0`; 14534 tokens in, 10573 out; about $0.07.

## Verdict

Only after the fixes below. The Japanese changes several comparisons and limitations, leaves a key threshold open to being read as a coin count, and makes some of the standalone questions harder to interpret accurately.

## Findings

- **F1** (critical, segment 2): 「分かっていないこと」 says what is unknown in general. The English limits this to what the study itself does not establish.  
  Proposed fix: お金としてのビットコインについての素朴な質問に、当サイトが公開したテストだけに基づいて答えます。研究で分かったことと、その研究からは結論づけられないことを示します。
- **F2** (major, segment 5): 「ブロックチェーンについて」 can attach to 「答えます」, making the blockchain the subject of the answers rather than what was tested. 「独自のテスト」 can also imply a distinctive test design, whereas “our own” identifies who ran the tests.  
  Proposed fix: 当サイトがビットコインのブロックチェーンを対象に自ら行い、公開したテストだけに基づいて答えます。各回答では、研究で分かったこと、その研究からは結論づけられないこと、結果の読み取り方を示します。
- **F3** (critical, segment 9): 「小さな刻みでは見られませんでした」 can say that round figures were not observed at small steps. The English says that the dollar figures did not outnumber the round bitcoin figures at small steps.  
  Proposed fix: ビットコインの刻みが小さい場合には、ドルで見てきりのよい金額のほうが多いという結果にはなりませんでした。
- **F4** (major, segment 12): 「使われなくなっていますか」 can suggest that use is dying out. It also leaves 「使われる」 open to ordinary use or payments, without the required first-use gloss for on-chain movement.  
  Proposed fix: <a href="/questions/bitcoin-spent-less/">ビットコインは以前より使われることが少なくなりましたか（ここで「使われる」とは、ブロックチェーン上で移されることで、必ずしも支払いを意味しません）。</a>
- **F5** (critical, segment 13): 「同じ年数」 suggests an age measured in whole years, rather than matching coins by elapsed time since creation. 「小さくなっています」 can imply a continuing decline rather than a comparison of each year's share with the 2016–2017 level. The first use of 「コイン」 also lacks the required gloss.  
  Proposed fix: 少額のコイン（個別に記録されたビットコインのひとかたまり）は、作られてからの経過時間をそろえて比べると、最近のほうが2013年から2016年よりわずかに高い頻度で使われました。しかし、各年に存在していたビットコイン全体のうち、使われた割合は、2016年から2017年の水準を下回りました。
- **F6** (major, segment 16): In the standalone question, 「大きなコイン」 leaves the kind of size unclear. The comparison is by the amount of bitcoin in each coin, not by physical or data size.  
  Proposed fix: <a href="/questions/big-coins-move-faster/">ビットコインでは、高額のコインのほうが、少額のコインより早く移されますか。</a>
- **F7** (critical, segment 17): 「100以上のコイン」 reads as 100 or more coins. The cutoff refers to the amount of bitcoin in each coin, and the 39-fold comparison is between the bitcoin in the two groups.  
  Proposed fix: 十二年間で、一つあたり100 BTC以上のコインに含まれるビットコインが使われた頻度は、最も少額のコインに含まれるビットコインの約39倍でした。この差は最近縮まりましたが、それでも高額のコインのほうが早く移されていました。
- **F8** (major, segment 20): 「ブロックが遅い」 can be read as slow processing of individual blocks. The question is about blocks being produced farther apart.  
  Proposed fix: <a href="/questions/slow-blocks-fees/">ビットコインのブロックが作られる間隔が長いと、手数料は上がりますか。</a>
- **F9** (critical, segment 21): 「少ないときほど」 asserts a graded relationship: the fewer the blocks, the higher the fee. The English reports higher typical fees when there were fewer blocks. 「単位あたりの領域に対する一般的な手数料」 also obscures that the fee was measured per unit of space and that “typical” describes the observed fee level.  
  Proposed fix: 2016年から2024年には、ビットコインのブロック（トランザクションのまとまり）が少なかったとき、ブロック内のスペース一単位あたりの手数料の典型的な値は、より高い水準にありました。理由は確定できませんでした。
- **F10** (major, segment 24): 「難易度調整を操作していますか」 can ask whether miners operate or control the adjustment. “Game” asks whether they exploit how the adjustment works to their advantage.  
  Proposed fix: <a href="/questions/miners-difficulty-clock/">ビットコインのマイナーは、難易度調整の仕組みを逆手に取っていますか。</a>
- **F11** (critical, segment 25): 「一つのマイナーが単独で行う操作」 narrows the caveat to an act of manipulation. The English says the result cannot rule out a miner acting alone; it does not specify an act.  
  Proposed fix: ただし、単発の減速や、マイナーが単独で行動した可能性は排除できません。
- **F12** (major, segment 28): 「六承認」 is opaque in a standalone Japanese question and can be mistaken for six separate approvals. It refers to a transaction's block and the blocks built after it.  
  Proposed fix: <a href="/questions/six-confirmations/">ビットコインでは、トランザクションが記録されたブロックを含めて六つのブロックが積み重なるまで待つ人がいますか。</a>
- **F13** (major, segment 29): 「その直前や直後より多くなっていましたが、それはほとんど薄れました」 does not clearly distinguish the comparison of coin counts at nearby ages from the later fading of the excess. In particular, 「それ」 does not clearly identify what mostly faded.  
  Proposed fix: 2015年から2018年には、ブロックチェーンに記録されてから約一時間後（六〜七ブロック後）に使われたコインの数は、その少し前や少し後に使われたコインの数より多く、その差の大部分はその後なくなりました。
- **F14** (major, segment 36): 「マルチシグが多く使われていますか」 can ask about a larger total count rather than a higher share of coins, and leaves 「マルチシグ」 unexplained for a standalone reader. 「大きな」 also does not identify the comparison as one of monetary size.  
  Proposed fix: <a href="/questions/multisig-by-coin-size/">ビットコインでは、金額の大きいコインほど、複数の鍵を使う署名方式（マルチシグ）が使われている割合は高いですか。</a>
- **F15** (major, segment 37): 「中程度の大きさ」 does not identify the group by the amount of bitcoin, and 「複数の鍵に同時にロック」 does not clearly convey a spending condition involving several keys.  
  Proposed fix: 2017年から2025年には、複数の鍵を組み合わせた条件でロックされていたコインの割合は、中程度の金額のコインでは、ごく少額のコインの四倍を超えていました。比較的新しい種類のコインでは、こうした条件が見えないことがあります。数えているのはコインであり、人ではありません。安全性を示すものではありません。
- **F16** (critical, segment 41): 「そのコインが同じ年にビットコイン全体に占めた割合」 leaves room for a share by coin count. The under-half-percent figure refers to the amount of bitcoin contained in those coins as a share of all bitcoin.  
  Proposed fix: 一方、それらのコインに含まれるビットコインの量は、同じ年のビットコイン全体の半パーセント未満でした。
- **F17** (major, segment 44): 「当サイトはまだテストを公開していません」 can be read as saying the site has not published any tests. “Of them” limits the statement to these questions.  
  Proposed fix: よく出る質問ですが、当サイトはこれらの質問についてのテストをまだ公開していません。
- **F18** (major, segment 45): 「時間帯」 narrows “when” to a time of day. The English does not specify that the comparison is within a day.  
  Proposed fix: <span>ビットコインを送る費用が最も安いのはいつですか。</span><span class="qst qst-in-progress">テスト実施中</span>
- **F19** (major, segment 47): 「ウォレットが動いたら」 can sound as if the wallet software started running. The question is about bitcoin associated with the old wallet being moved.  
  Proposed fix: <span>古いビットコインのウォレットにある資金が移されたら、誰かが売っているということですか。</span><span class="qst qst-in-progress">テスト実施中</span>
- **F20** (major, segment 48): 「半減期の後」 can sound like the end of a period rather than a cut in the newly issued mining reward. 「安全性をまかなう」 also obscures that the question is about covering the cost of keeping Bitcoin secure.  
  Proposed fix: <span>採掘報酬のうち新規発行分が半減した後、手数料でビットコインの安全性を維持する費用をまかなえますか。</span><span class="qst qst-planned">予定</span>
- **F21** (major, segment 50): 「当サイトは扱いません」 says the site does not cover the topic. The English specifically says that the project does not study it.  
  Proposed fix: <span>ビットコインの価格は上がりますか。あるいは、ビットコインは良い投資先ですか。</span><span class="qst qst-out-of-scope">研究対象外です</span>

## Could not verify

- Segment 17 leaves the denomination after “100” implicit. The context points to 100 BTC per coin, but the linked study's definition was not supplied for verification.

## Minimal-diff review, 2026-12-28

Segments [17, 37, 44, 45, 55, 56] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The fee-model summary needs to distinguish the fee rate from the total fee and the bitcoin contained in each coin from its market value. The questions and scope labels also need clarification.

- **F22** (major, segment 37): 「中程度の大きさのコイン」 can be read as referring to the coin’s data size. The English compares coins by the amount of bitcoin they contain, as the translation already makes clear for the other group with 「ごく少額のコイン」.  
  Proposed fix: 中程度の金額のコイン
- **F23** (major, segment 44): 「高すぎて使えなくなりますか」 does not say what would cost too much and can suggest that the coins would become technically unusable. The question is whether the fees to spend them would be too high.  
  Proposed fix: <a href="/questions/new-signatures-small-coins/">量子コンピューターに備えてビットコインをアップグレードすると、少額のコインを使うための手数料が高くなりすぎますか。</a>
- **F24** (major, segment 45): 「より大きな署名が検討されています」 says larger signatures are being considered. The English says drafts are already being prepared.  
  Proposed fix: データ量がより大きい署名の案が作成されています。
- **F25** (critical, segment 45): 「手数料の価格を固定した」 can be read as fixing the total fee. The model fixes the fee rate; the fee can still vary with signature size.  
  Proposed fix: 手数料率（データ量当たりの手数料）を固定したモデルでは
- **F26** (critical, segment 45): 「手数料がそのコインの持つ価値を上回ります」 can make the comparison sound like one against market value. The English compares the fee needed to spend each coin with the amount of bitcoin it contains. Nearly half refers to the number of coins.  
  Proposed fix: データ量が最も小さい署名を使うと、ビットコインのコインの半数近く（いずれもごく少額）で、使うための手数料がそのコインに含まれるビットコインの量を上回ります。
- **F27** (major, segment 55): 「FRBの利下げでビットコインは上がりますか」 leaves a standalone reader to identify the institution from an unexplained acronym and infer that 「上がる」 refers to the price.  
  Proposed fix: <span>米国の中央銀行による利下げで、ビットコインの価格は上がりますか。</span>
- **F28** (major, segment 55): 「当サイトは扱いません」 says the site does not cover the topic. The English says the question is outside the project’s research scope.  
  Proposed fix: <span class="qst qst-out-of-scope">この問いは研究対象外です</span>
- **F29** (major, segment 56): 「当サイトは扱いません」 says the site does not cover the topic. The English says the question is outside the project’s research scope.  
  Proposed fix: <span class="qst qst-out-of-scope">この問いは研究対象外です</span>

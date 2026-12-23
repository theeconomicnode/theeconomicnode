# Translation review: /ja/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `759ef69cef3a6917d183b10ce11b9142f134537e356105966ce9d2eca8a0b1c0`; 17081 tokens in, 7609 out; about $0.06.

## Verdict

Only after the fixes below. The Japanese leaves out part of the page’s scope and needs corrections to the basis of the coin-size comparison, the comparison of fee rates, and what the mining studies cannot rule out.

## Findings

- **F1** (major, segment 2): 「素朴な問い」 omits “about money.” The example survives, but the standalone description no longer tells readers what connects the questions on the page.  
  Proposed fix: 初めての方へ。「ビットコインは使われる（移動する）のか、貯められるのか」といった、お金についての素朴な問いから始めましょう。私たちの研究で分かったことと、その研究では示せないことをご覧ください。
- **F2** (major, segment 7): 「少額の利用者」 describes the users themselves as a small monetary amount. The question is about fairness to people whose use is on a small scale.  
  Proposed fix: <a href="#fees">手数料は、利用規模の小さい人にとって公平ですか？</a>
- **F3** (major, segment 16): 「それぞれの研究は独立しています」 can be read as a claim that the studies were conducted independently. “Each study stands on its own” says that the studies do not form a chain in which one depends on the preceding one.  
  Proposed fix: どの研究も、それだけで完結しています。
- **F4** (major, segment 24): 「大きなコインのほうが速く動く」 reads as a claim about size and movement speed. The accompanying finding makes clear that size is the amount in a coin and that “move faster” refers to how often coins move.  
  Proposed fix: ［ビットコインでは、高額のコインのほうが少額のコインより頻繁に移動しますが、その差は縮まりました］
- **F5** (critical, segment 25): 「その量に対して」 points back to the bitcoin in large coins, leaving it unclear that each group’s frequency is relative to the amount of bitcoin in that group. 「2014–19年以降」 can also be read as starting only after the period, rather than using 2014–19 as the reference period.  
  Proposed fix: 高額・少額それぞれのコインに含まれるビットコインの総量を基準に比べると、高額のコインに含まれるビットコインのほうがはるかに頻繁に使われています。ただし、その差は2014–19年の水準から大幅に縮まりました。
- **F6** (major, segment 29): 「同じ年齢のコイン」 uses a term normally applied to people for the time since a coin was created. The second clause’s 「使われる頻度が下がっています」 also makes it sound as though the same per-coin comparison is being made again, when the English switches to bitcoin overall.  
  Proposed fix: ビットコインでは、少額のコインは、作られてから同じ期間が経過していた過去のコインよりも頻繁に使われています。一方、ビットコイン全体で見ると、以前ほど使われていません。この減少のうち、コインが以前より古いことだけで説明できる分がどれだけかは、確定していません。
- **F7** (major, segment 42): 「少額の利用者」 attaches a monetary amount to the people rather than describing the scale of their use.  
  Proposed fix: 手数料は、利用規模の小さい人にとって公平ですか？
- **F8** (major, segment 43): 「少額の利用者」 leaves it unclear what is small. The question is whether people whose use is on a small scale bear a disproportionate share of fees.  
  Proposed fix: 利用規模の小さい人は、手数料を不相応に多く負担することになっていないでしょうか。
- **F9** (major, segment 45): 「手数料市場の安い側が最も大きく上昇しました」 leaves it unclear what rose. The English says that fee rates rose most at the low end of the fee market.  
  Proposed fix: 2016年から2024年にかけて、ビットコインが一日あたりに生成するブロックの数が少なかった期間には、手数料率が高く、なかでも手数料率の低い層で上昇幅が最も大きくなりました。
- **F10** (critical, segment 47): 「ブロックの容量を絞る」 can mean reducing the block’s capacity or changing its limit. The limitation is about miners deliberately leaving some available space unused.  
  Proposed fix: <b>示していないこと：</b>マイナーのグループがブロックに空きを意図的に残すことは決してない、とは示せません。一つのグループがそうしていても、これらの集計値には表れないかもしれません。
- **F11** (major, segment 54): 「ルールをごまかして」 makes the rules the object of concealment or deception. The headline asks whether anyone is using Bitcoin’s rules dishonestly to earn more.  
  Proposed fix: ［ビットコインのルールを不正に利用して、より多く稼いでいる人はいるのでしょうか。調べました］
- **F12** (critical, segment 57): 「事前に定めた基準を下回る影響は、除外できません」 can be read as saying that those effects cannot be excluded from the analysis. The English says the study cannot rule out that such effects occurred.  
  Proposed fix: <b>示していないこと：</b>マイナー一人または一つのマイニングプール（複数のマイナーが共同で作業するグループ）が単独で操作した可能性や、事前に定めた基準を下回る影響があった可能性は、否定できません。
- **F13** (critical, segment 59): 「生成が遅かったときは、手数料率が高い水準にありました」 turns the relative finding into an absolute claim that fee rates were high. The English says that they were higher when blocks came more slowly.  
  Proposed fix: ブロックの生成ペースが遅かった時期のほうが、速かった時期より手数料率は高くなっていました。
- **F14** (major, segment 60): 「少額の利用者」 misstates the group and repeats the misleading wording of the destination heading in segment 42.  
  Proposed fix: <a href="#fees">手数料は、利用規模の小さい人にとって公平ですか？</a>

## Could not verify

- The linked research pages were not supplied, so their canonical publication titles and any quoted section labels could not be checked against the destination pages. The English link labels supplied here were checked.

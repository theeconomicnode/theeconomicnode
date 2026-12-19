# Translation review: /ja/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `684306c20aef3f520571307d1321091b4358e2be17f0dab0715f628e63abdda8`; 11085 tokens in, 6072 out; about $0.04.

## Verdict

Only after the fixes below. The translation blurs a limit on what the research can show, adds an unspecified historical comparison to two copies of a study title, and turns a comparison about block timing and fee rates into a graded claim.

## Findings

- **F1** (critical, segment 2): 「分からないこと」can mean what is not currently known. “What they can't show” specifically concerns what the studies cannot establish.  
  Proposed fix: 私たちの研究で分かったことと、その研究では示せないことを見てみましょう。
- **F2** (major, segment 19): 「それぞれの研究は単独で読めます」says that each study can be read separately. “Each study stands on its own” says that the studies do not depend on one another to support their findings.  
  Proposed fix: 各研究はそれぞれ独立して成り立っています。
- **F3** (major, segment 22): 「どのくらいの大きさか」can be read as the physical size of a coin. Here “what size they are” refers to how much bitcoin each coin contains.  
  Proposed fix: 私たちに見えるのは人ではなくコインだけです。分かるのは、コインがどのくらいの頻度で動くかと、それぞれにいくらのビットコインが含まれているかです。
- **F4** (critical, segment 23): 「以前より頻繁に」makes the headline sound like a direct comparison between small coins now and small coins in the past. The English title leaves the baseline unstated; the following summary specifies a comparison with historical coins of the same age.  
  Proposed fix: ［少額のコインはより頻繁に動くが、ビットコイン全体では動く頻度が下がっている］
- **F5** (major, segment 43): 「自分の取り分以上」suggests paying more than an allocation one is entitled to receive. “More than their share” means bearing more than a fair share of the fee burden.  
  Proposed fix: 小口の利用者は、公平といえる負担分を超えて手数料を支払うことになっていないでしょうか。
- **F6** (critical, segment 48): 「以前より頻繁に」adds a general past-versus-present comparison for small coins that the English title does not specify. The study summary gives the more specific comparison with historical coins of the same age.  
  Proposed fix: ［少額のコインはより頻繁に動くが、ビットコイン全体では動く頻度が下がっている］
- **F7** (major, segment 50): 「小さなコイン」does not make clear that “small coins” are defined by their bitcoin amount. In a section about block space and fees, readers could take “small” to refer to data size instead.  
  Proposed fix: 少額のコインがどのくらいの頻度で使われるかを示しています。
- **F8** (critical, segment 56): 「記録された時刻のずれ」reports small discrepancies in recorded times. “Recorded times were barely pushed” reports that there was very little shifting of the recorded times, not simply that the timestamps differed little from actual times.  
  Proposed fix: 記録された時刻がずらされた程度もごくわずかでした。
- **F9** (critical, segment 61): 「遅いときほど」implies that fee rates rose progressively as blocks came more slowly. The English only reports that fee rates were higher when blocks came more slowly.  
  Proposed fix: ブロックの生成ペースがより遅かったときには、手数料率はより高い水準にありました。

## Could not verify

- Segments 45 and 60 do not specify whether “10% slower” is calculated from the block arrival rate or the interval between blocks. Segments 45, 46 and 60 also do not specify whether “cheapest” is ranked by total fee or fee rate.

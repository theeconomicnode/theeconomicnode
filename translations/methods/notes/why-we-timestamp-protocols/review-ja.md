# Translation review: /ja/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `eb71bbd28442e9a127e47ac58f947bd724e954b98df75aa74fbc9ced24f1188e`; 7580 tokens in, 6453 out; about $0.04.

## Verdict

Only after the fixes below. The translation should preserve the distinction between sequence and causation in the pre-registration example, state the correction rule without narrowing it, and make clear that the first study’s tests were specified in advance rather than implying that a result failed them.

## Findings

- **F1** (minor, segment 1): 「結果を見る前に検定にタイムスタンプを付ける理由」 leaves out “our,” so the standalone title can read as a general explanation rather than an account of the project’s own tests.  
  Proposed fix: 結果を見る前に、私たちの検定にタイムスタンプを付ける理由
- **F2** (minor, segment 4): The heading drops “our” from “our tests,” as in segment 1.  
  Proposed fix: 結果を見る前に、私たちの検定にタイムスタンプを付ける理由
- **F3** (minor, segment 5): 「どのような手順と基準で判定するのかを明確に定めて」 explicitly adds “procedures and criteria” and shifts the emphasis from recording exactly how the result will be judged to setting out the method clearly.  
  Proposed fix: その結果をどう判定するかを細部まで書き留め
- **F4** (major, segment 9): 「正当化できても」 can read as “even if each choice can be justified.” The English directly states that each choice is defensible on its own.  
  Proposed fix: 一つひとつの選択は、単独では正当化できます。しかし、それらが積み重なると、雑音を「知見」に変えてしまうことがあります。
- **F5** (minor, segment 10): 「公的登録システム … 公開され」 describes an official registry being made public. The English describes the opening of a public registry.  
  Proposed fix: 米国の公開登録システム ClinicalTrials.gov は2000年に開設され [1]
- **F6** (critical, segment 10): 「再現できなかったことを受けて」 says that psychology adopted pre-registration in response to the replication failures. “After” states the sequence without explicitly attributing causation.  
  Proposed fix: 心理学では、公表された結果が数多く再現されなかった後、事前登録が広く採用されました。
- **F7** (minor, segment 10): 「一流誌」 rates the journals as first-rate. “Leading journals” identifies them as leading publications, as 「主要な医学誌」 does earlier in the same segment.  
  Proposed fix: 主要誌に掲載された100件の研究を追試したところ
- **F8** (major, segment 31): 「技術レビューと独立した異議申し立て」 can be parsed as a challenge that is separate from the technical review, rather than as two safeguards, one of which is a challenge brought from an independent position.  
  Proposed fix: 技術レビューと、独立した立場からの異議申し立ては、そのためにあります。
- **F9** (minor, segment 33): 「後になって明らかになる」 conveys the later timing but leaves the emphasis of “only … later” implicit.  
  Proposed fix: プロトコルの欠陥が後になって初めて明らかになることもあります。
- **F10** (critical, segment 33): 「訂正が必要な場合は」 applies the procedure when a correction is necessary. The English defines how a correction is made without limiting the rule to corrections deemed necessary.  
  Proposed fix: 訂正する際は、確認データに基づく結果を調べる前に、日付を記した新たな修正を作成し、その修正自体にタイムスタンプを付けます。
- **F11** (major, segment 36): 「その結果が合格すべきだった検定」 can sound like a retrospective judgment that the result should have passed but did not. “The tests it was meant to pass” refers to the tests designated in advance, without saying whether the result passed.  
  Proposed fix: 公開された結果を、その結果が通過すべきものとして事前に定められていた検定と比較したりすること
- **F12** (minor, segment 40): 「2000年一月～2月」 refers to the correct period, but mixes kanji and Arabic numerals for the months, contrary to the glossary’s Japanese date convention.  
  Proposed fix: 2000年1月～2月
- **F13** (minor, segment 56): The bracketed Japanese title omits “our,” as in segments 1 and 4. The English title should remain unchanged.  
  Proposed fix: Why we timestamp our tests before looking at the results [結果を見る前に、私たちの検定にタイムスタンプを付ける理由].

## Could not verify

- The two OpenTimestamps commands introduced in segment 24 and described in segment 25 were not supplied, so their text and formatting could not be checked.
- Segment 9 does not specify whether “output size” means the amount of an output or its serialized size. The Japanese retains that ambiguity.

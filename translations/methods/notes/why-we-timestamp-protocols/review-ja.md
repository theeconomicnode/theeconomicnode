# Translation review: /ja/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `d5a64435c10cb2c37c45a6fc3a53dd3ed404516edef80024e69f41f5d2dc2dfc`; 8524 tokens in, 3337 out; about $0.03.

## Verdict

Only after the fix below. The Japanese title of the second study should distinguish on-chain spending from general use.

## Findings

- **F1** (major, segment 39): 「頻繁に使われる」 can mean that the coins are used more often in general. In the English study title, “spent” refers to the specific on-chain event of a coin being used as a transaction input.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins are spent more often</a> [ビットコインでは、少額のコインのほうがトランザクションの入力として使われる頻度が高い]

## Could not verify

- Segment 9: The English does not specify whether “output size” means the output’s monetary value or its serialized size. The Japanese leaves that distinction open as well.
- Segments 24–25: The two OpenTimestamps commands are referenced but are not included in the supplied segments.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 12, 19, 24, 38, 39, 42, 45, 51, 52, 55, 60] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation needs to make the opening question clear on its own and preserve the distinctions between the first study and the first several studies, and between what was timestamped and what that timestamp establishes.

- **F2** (major, segment 1): 「検定を固定する」 is specialist shorthand in a standalone title. 「検定」 can also mean a qualifying exam, and the title drops the English cue that the question is about how the authors conduct their own tests.  
  Proposed fix: 私たちはなぜ、結果を見る前に何をどう確かめるかを決めておくのでしょうか？
- **F3** (major, segment 4): The repeated opening question 「結果を見る前に検定を固定するのはなぜか？」 leaves the same ambiguity about what is being fixed and whose tests are at issue.  
  Proposed fix: 私たちはなぜ、結果を見る前に何をどう確かめるかを決めておくのでしょうか？
- **F4** (critical, segment 5): 「その証明」 can be read as proof that the authors did not change the rules after seeing the results. The English says that what they save is proof of the plan; showing that the rules were not changed is the purpose of doing so.  
  Proposed fix: 結果を見たあとでルールを変えなかったことを示すため、私たちはまず計画を書き留め、その計画が存在していたことの証明をビットコインの公開記録に残します。この証明は、だれにも書き換えられません。
- **F5** (major, segment 6): 「日付の消印」 specifies a postal cancellation mark. The analogy calls for an independent person to stamp the date, not for the envelope to go through the mail.  
  Proposed fix: どちらの側からも独立した人に日付印を押してもらう
- **F6** (major, segment 6): 「私たちの最初の研究の計画」 reads as the plan for the first study, especially because 「最初の研究」 names a single study in segment 38. The English refers to the plans for several early studies.  
  Proposed fix: 私たちの最初の研究群では、各研究の計画を2026年12月に、それぞれの最終検定を行う前に、この方法で記録しました。
- **F7** (major, segment 8): 「研究ではなく」 drops the scope of “not one of our studies.” The disclosure distinguishes this page from the authors’ studies, rather than making a blanket statement that it is not research.  
  Proposed fix: このページは私たちの研究の一つではなく、新しい知見も報告しません。
- **F8** (critical, segment 19): 「最初の研究では」 can limit the previously explored data disclosure to the first study. The English applies that evidentiary limitation to the authors’ first studies as a group.  
  Proposed fix: 私たちの最初の研究群では、すでに探索したデータを使ったため、まだ使っていないデータを取っておいて行う確認ではなく、事前に定めたチェックに当たります。
- **F9** (major, segment 24): 「そのブロックまでの経路で更新され」 does not make clear that the block path is added to the proof file; it can sound as though that path replaces the transaction path already recorded.  
  Proposed fix: トランザクションがブロックに入ると、そのブロックまでの経路が証明ファイルに加わり、証明が完成します。
- **F10** (major, segment 38): 「ビットコインと照らし合わせて」 leaves a general reader without a clear reference for the check and can sound like a comparison with the currency itself. The reference is Bitcoin’s public record.  
  Proposed fix: だれでもビットコインの公開記録と照らし合わせて確かめられます。
- **F11** (major, segment 39): In the cited title, 「それとも少なくなっている」 can mean that there is less bitcoin, rather than that less bitcoin is being spent. The first use of 「使われている」 shown here also lacks the required clarification that spending means movement, not necessarily payment.  
  Proposed fix: 私たちの二つ目の研究 <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [ビットコインは、以前より多く使われているのでしょうか、それとも少なく使われているのでしょうか？]（ここで「使われる」とは、ビットコインの公開記録上で移動することで、必ずしも支払いを意味しません）は、この基準を満たしていませんでした。
- **F12** (critical, segment 39): 「ビットコインのタイムスタンプ」 can sound like a timestamp belonging to Bitcoin itself, and 「そのあとの日付」 does not clearly identify the date by which the proof shows the protocol existed. The English refers to the protocol’s own timestamp on Bitcoin, made after the run, and limits the proof to existence by that timestamp date.  
  Proposed fix: そのプロトコルは、実行の十秒前に、内部記録の日付入りコミットによって凍結されましたが、その時点ではタイムスタンプを付けられなかったため、プロトコルにビットコイン上でタイムスタンプを付けたのは実行のあとでした。この証明が示すのは、そのタイムスタンプの日付までにプロトコルが存在していたことだけです。
- **F13** (major, segment 60): The citation repeats 「検定を固定するのはなぜか」, carrying over the ambiguous title wording in segment 1. The bracketed translation should match the corrected page title.  
  Proposed fix: The Economic Node (2026). Why do we fix our tests before we see the results? [私たちはなぜ、結果を見る前に何をどう確かめるかを決めておくのでしょうか？]. 方法ノート. https://theeconomicnode.com/methods/notes/why-we-timestamp-protocols/

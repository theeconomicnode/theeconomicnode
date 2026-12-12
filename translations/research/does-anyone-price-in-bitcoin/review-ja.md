# Translation review: /ja/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `40a9f8b616453253cb9eb1eb840eae8c80239b4f23406dfc870d9160e2a829a8`; translation sha256 `e0763f7a6b7c6433d215ce257daa578c7fe223e3813247032ee1134f339e47c2`; 36192 tokens in, 10075 out; about $0.09.

## Verdict

Only after the fixes below. The main results are generally preserved, but the translation blurs several measurement definitions, changes how readers may interpret the calm-day results, and understates what the protocol disclosed about the first scan.

## Findings

- **F1** (critical, segment 6): 「ビットコインで切りのいいものが増えている」 can mean that the number of such outputs is growing. The English is about whether small amounts are increasingly likely to be round in bitcoin, not whether the count is rising.  
  Proposed fix: <b>ブロックチェーン上では、小口の金額がビットコインで切りのいい額である割合が高まっている兆しはほとんどありません。</b>
- **F2** (major, segment 9): 「ビットコインの主要な単位」 suggests units of denomination such as BTC or sats. The English means the main increments used to judge whether an amount is round.  
  Proposed fix: 「ビットコインの主要な単位で切りがいい場合よりも」を「ビットコインで切りがいいかを判定する主要な刻みに当てはまる場合よりも」に置き換えます。
- **F3** (major, segment 19): 「1,000 sats で切りのいい割合」 does not clearly identify the numerator as outputs whose amounts are exact multiples of 1,000 sats.  
  Proposed fix: 「1,000 sats の整数倍である出力の割合」
- **F4** (critical, segment 30): 「ドルで切りがいいものが優勢です」 states a categorical advantage where the English heading says that small outputs 'lean to dollars'.  
  Proposed fix: 大口の出力はドルよりビットコインで切りがいい割合が高く、小口ではドルで切りがいい額のほうが多い傾向があります
- **F5** (major, segment 61): 「端数検定」 reads as a test of fractional amounts or remainders. The proposed test is about which amounts count as round in bitcoin.  
  Proposed fix: ビットコインで切りがいいかどうかを金額に応じた基準で判定しても、同じ傾向が見られますか？
- **F6** (major, segment 77): 「必要なら」 adds an unstated condition to the disclosure about the weekly check flagging the study for reassessment.  
  Proposed fix: 毎週のチェックでは、公開した数値をより新しいブロックと照合し、この研究に再評価の印を付けます。
- **F7** (critical, segment 90): 「更新の送信のためだけに、私たちに代わって」 attaches 'only' to the purpose of processing, but does not explicitly retain the assurance that Buttondown processes the addresses solely on the project's behalf.  
  Proposed fix: Buttondown は、更新情報を送るために、私たちの代理としてのみメールアドレスを処理します。
- **F8** (critical, segment 97): 「プロトコルにはそのことを開示しています」 says the protocol discloses that the exploratory results were already known. The English says it discloses the exploratory results themselves. Also, 「二回目のスキャンの結果」 does not distinguish opening the scan's output data from inspecting the later test results.  
  Proposed fix: 二回目のスキャンで生成されたデータを開く前に、予測を書き留めてビットコイン上でタイムスタンプを付け、その後、検定を一回だけ実行しました。一回目のスキャンの探索的な結果はすでに分かっており、その結果はプロトコルに開示しています。
- **F9** (critical, segment 100): 「より細かいビットコインの検定が成り立たない」 makes the finer test itself sound invalid. The test was run; what did not hold was the predicted dollar lead at the finer level.  
  Proposed fix: <b>「より限定的」である理由：</b>プロトコルの結果表では、主要な比較でドルが逆転して上回り、低下も認められる一方、より細かいビットコインの基準では予測どおりのドルの優位が認められない場合に、このラベルを付けます。
- **F10** (critical, segment 101): 「互角」 can mean the two shares were equal or evenly matched. Here 'tied' is a defined result: the interval includes zero, so neither side is classified as ahead.  
  Proposed fix: 平穏日に限ると、シンプルなトランザクションでは 2020–22 年にもドルが上回り、2023–24 年は優劣判定なしでした。
- **F11** (critical, segment 103): 「知見を…否定したとき」 can imply that later evidence must refute a finding. The English says that evidence contradicting the finding can change its status.  
  Proposed fix: ステータスが変わるのは、後の証拠が知見を再現した場合、その適用範囲を限定した場合、またはその知見と矛盾する場合に限られます。
- **F12** (major, segment 104): 「2.0% が 10,000 sats で切りのいい額」 leaves the numbered finding unclear about whether 10,000 sats is the amount or the increment.  
  Proposed fix: 「2.0% が 10,000 sats の整数倍でした」
- **F13** (critical, segment 105): 「1,000 sats まで数えると」 can be read as counting outputs up to 1,000 sats. The 5.6% is the share of the same outputs whose amounts are multiples of 1,000 sats, not the share below an amount cutoff.  
  Proposed fix: 1,000 sats の整数倍を基準にすると、同じ出力の 5.6% がビットコインで切りのいい額に当たり、このより細かい基準では今もその割合がドル側を上回っています。
- **F14** (major, segment 106): 「シンプルな小口出力」 applies the structural classification to the output rather than the transaction. 「1,000 sats で切りのいい」 also leaves the exact multiple criterion unclear.  
  Proposed fix: シンプルなトランザクションの小口出力のうち、金額が 1,000 sats の整数倍であるものの割合は、2015–19 年の平均が 21.5%、2022–26 年の平均が 6.7% でした。
- **F15** (major, segment 108): 「10.9% が 10,000 sats で切りのいい額」 leaves the numbered finding unclear about whether 10,000 sats is the amount or the increment.  
  Proposed fix: 「10.9% が 10,000 sats の整数倍で、ドルで切りのいい額は 0.4% でした」
- **F16** (critical, segment 109): 「初めて上回るのは 2025 年」 reads as the first lead ever, contradicting the earlier leads stated in the next sentence. The English 'first lead' is ambiguous in isolation; segments 53 and 223 establish that the rule dates the first sustained lead. 「互角」 also obscures the defined 'tied' status.  
  Proposed fix: ドルの優位がその後も毎年続く最初の年は、全日でも平穏日でも 2025 年です。平穏日に限ると 2020–22 年にもドルが上回り、2023–24 年は優劣判定なしでした。
- **F17** (critical, segment 111): 「金額がドルで選ばれたことと矛盾しません」 can read as taking the choice of dollars as given. The English presents dollar-based choice as an interpretation consistent with the observation, not as an observed fact.  
  Proposed fix: 「これは、金額がドルを基準に選ばれたという見方と整合します。」
- **F18** (major, segment 179): As a standalone column heading, 「10,000 sats で切りがいい」 does not clearly distinguish exact multiples from outputs of 10,000 sats.  
  Proposed fix: 10,000 sats の整数倍
- **F19** (major, segment 226): 「1,000 sats で切りのいい小口出力」 leaves the exact multiple criterion unclear in the explanation of what the sensitivity table compares.  
  Proposed fix: 各行は、小口出力のうち金額が 1,000 sats の整数倍であるものの割合を、初期の期間と 2022–26 年で比較したものです。
- **F20** (major, segment 239): 「グループが空になった」 reads as saying the simple group might have contained no outputs. In context, 'emptied' means that exchanges moving to batches may have substantially depleted that group, not that it literally became empty.  
  Proposed fix: 取引所がバッチトランザクションに移行したことで、シンプルなトランザクションのグループの出力が大幅に減った可能性を考慮し、統合を除くすべての形状をまとめたもの
- **F21** (major, segment 242): 「技術的な成果物のレビューで生成された出力結果」 can be parsed as output generated by the review. The review inspected the existing run outputs line by line.  
  Proposed fix: 技術的な成果物のレビューでは、実行時に生成された出力結果を一行ずつ確認しました。その後、別の AI レッドチームが、プロトコル、コード、出力結果に照らしてページの草稿をレビューしました。
- **F22** (major, segment 267): 「25 件の知見」 labels the red team's review findings as research findings. These are the points raised in the review and answered by the authors, as in segment 253.  
  Proposed fix: 完了（2026年12月10日）：25 件の指摘事項、すべてに回答（第 3 層）
- **F23** (major, segment 269): 「15 件の知見」 labels the first outside AI review's findings as research findings rather than points raised in the review.  
  Proposed fix: 完了（2026年12月10日）：15 件の指摘事項、すべてに回答（第 3 層）
- **F24** (major, segment 271): 「12 件の知見」 labels the second outside AI review's findings as research findings rather than points raised in the review.  
  Proposed fix: 完了（2026年12月10日）：12 件の指摘事項、すべてに回答（第 3 層）
- **F25** (major, segment 280): 「25 件の知見」 and 「すべての知見」 confuse review findings with research findings. 「編集を加えず、…回答を付けています」 also leaves unclear that it is the reviews themselves that are published unedited.  
  Proposed fix: <b>レビュー：</b><a href="/research/does-anyone-price-in-bitcoin/materials/#reviews">成果物のレビュー、AI レッドチーム（25 件の指摘事項）、二回の外部 AI レビュー</a>は、いずれも編集せずに掲載し、各指摘事項に対する私たちの回答を添えています。
- **F26** (major, segment 302): 「リンクの開放」 suggests the founder unlocked links or removed access restrictions. The English gives link accessibility as something the founder reviewed on the published page.  
  Proposed fix: <span class="muted">理由：読みやすさとリンク先へのアクセスの可否を確認するため、創設者が公開済みのページを見直しました。</span>

## Could not verify

- The contents of linked pages and files, the underlying code and data, and chart or table content not included in the supplied segments were not available for comparison.

# Translation review: /ja/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `f7ab2a536e8def99b5ca092fae8027ef2eb9c0788357b989d13105962d6b22f6`; 40778 tokens in, 12396 out; about $0.10.

## Verdict

Only after the fixes below. The Japanese needs to state the dollar-rounding rule unambiguously and preserve what the period comparison, audit date, and pending effect-size disclosure refer to.

## Findings

- **F1** (major, segment 30): 「2015–19 年から 2022–26 年にかけて」 can read as a change over one continuous span rather than a comparison of two periods. 「10,000 sats の割合」 also leaves unclear that the share counts all exact multiples, not just outputs of exactly 10,000 sats.  
  Proposed fix: 2015–19 年と 2022–26 年を比べると、10,000 sats の整数倍に当たる小口出力の割合は約 13 パーセントポイント低下した一方、ドルで切りのいい小口出力の割合の上昇は 1 パーセントポイント未満でした。
- **F2** (critical, segment 87): 「切りのいいドル額…の 1% 以内に入る」 can mean that the amount is at most 1% of the reference figure. The test instead counts amounts whose deviation from the reference figure is no more than 1% of that figure.  
  Proposed fix: その日の終値でドルに換算した金額と、切りのいいドル額（1、2、2.5、5 のいずれかに 10ⁿ を掛けた額）との差が、その切りのいいドル額の 1% 以内に収まる出力を数えます。
- **F3** (critical, segment 149): 「切りのいい額の 1% 以内」 can be read as an upper limit of 1% of the reference amount rather than a tolerance around it. This changes the test being compared with the fixed sat step.  
  Proposed fix: ドルの検定は相対的です。切りのいい額からのずれが、その額の 1% 以内かどうかを判定するため、金額の大小によらず同じ厳しさです。
- **F4** (major, segment 164): 「12月9日の意思決定ログと実行ログ」 attaches December 9 to the logs and can be read as dating both. The English dates the act of recording the hash in the decision log and separately says the hash is also in the run log.  
  Proposed fix: この値は12月9日に私たちの意思決定ログに記録し、実行ログにも記録しました。
- **F5** (major, segment 334): 「事後の効果の大きさの説明」 can make 「事後」 modify the effect size, as if the note concerned a post-event effect. In the English, it is the disclosure about effect sizes that is to be made after the fact.  
  Proposed fix: 方法ページで効果の大きさを事後に説明すると約束しており、その説明は今後追加する予定であること（バージョン 1.1）をページに記しました。

## Could not verify

- Segment 128: Read in isolation, “first lead” could mean the earliest lead of any kind. The translation takes it to mean the start of the lasting lead, consistent with segments 64 and 242.
- The linked pages were not supplied, so I could not verify whether any descriptive internal link text is also an official page title subject to the glossary’s citation rule.

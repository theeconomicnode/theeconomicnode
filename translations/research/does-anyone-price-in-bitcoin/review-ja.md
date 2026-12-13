# Translation review: /ja/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `c60b781a9cebafb99185cbbf29e664ced4bf2d23a6241970656794a7d4660608`; 40660 tokens in, 11079 out; about $0.10.

## Verdict

Only after the fixes below. The Japanese version needs to clarify how the fixed sats step affects small amounts, what the audit logs record, and which years the Kraken data caveat applies to. The opening summary and the methods link also need to preserve the English distinctions between amounts and outputs, and between results and findings.

## Findings

- **F1** (major, segment 11): 「1,000 sats の整数倍である出力（アウトプット）の割合」 introduces a technical unit where the English carries forward the preceding reference to small amounts sent. It also leaves implicit that the amount, not the output count, must be a multiple of 1,000 sats. With this correction, the glossary’s first-use form 「出力（アウトプット）」 belongs at the first mention in segment 15.  
  Proposed fix: 送られた少額のうち、金額が 1,000 sats の整数倍だったものの割合は、2015–19 年は平均 21.5%、2022–26 年は平均 6.7% でした。
- **F2** (major, segment 35): 「この刻みは小口の支払いに占める割合が大きくなりました」 can be read as saying that a larger share of small payments used this increment. The English says that the value of one increment grew relative to the amount of a small payment.  
  Proposed fix: ビットコインの価格が上がるにつれ、10,000 sats が小口の支払い金額に占める割合は大きくなりました。
- **F3** (major, segment 100): 「結果をどうレビューするか」 shifts the object of review from each finding to the results. The English link describes how the findings themselves are reviewed, not just how the underlying results are checked.  
  Proposed fix: <b>研究の進め方を見る。</b><a href="/methods/">私たちの研究方法：各知見をどう検定し、分析をどう再実行し、知見そのものをどうレビューするか。</a>
- **F4** (major, segment 163): 「同一のファイル（SHA-256 …）は…記録され」 makes the price file itself the thing recorded in the logs. The English gives the SHA-256 fingerprint as the audit record identifying the common file.  
  Proposed fix: 両方のスキャンで使った価格ファイルの SHA-256 は <code>95c8d6aaa9b31a8fa11bd9ed557407f8ae75935914de4918e64b7802a640ca75</code> で、この値は12月9日の意思決定ログと実行ログに記録されています。
- **F5** (critical, segment 242): 「交差が起こり得た 2014 年以降のどの年にも影響しません」 can be read as saying that the crossover could have occurred in 2014 and that the data issue affects no year from 2014 onward. The English limits the assurance to years from 2014 onward that could qualify as the crossover year.  
  Proposed fix: この点は、2014 年以降のうち、ドルが継続して上回り始めた年の候補となり得る年には影響しません。

## Could not verify

- In segment 191, “at 10,000 sats or above” does not unambiguously say whether “or above” refers to coarser rounding increments or to output amounts. The Japanese explicitly chooses coarser increments; the supplied text reports tests at 10,000 and 1,000 sats only.

# Translation review: /ko/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `baece724f32ba1a72c74d47f7ed254d71de8e661b565bd8f73fc72197d40ba78`; 8942 tokens in, 1848 out; about $0.02.

## Verdict

Only after the fixes below. Restore the cited study’s English title, make clear that the eligibility filter excludes outputs designed to carry data, and remove the added qualifier from the withdrawal hypothesis.

## Findings

- **F1** (major, segment 5): The citation uses only “비트코인으로 가격을 매기는 사람이 있는가?” The glossary requires citations of the project’s own pages to retain the English title followed by the Korean translation in square brackets.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin? [비트코인으로 가격을 매기는 사람이 있는가?]</a>
- **F2** (critical, segment 17): “데이터를 담는 출력이 아니며” can be read as excluding any output that contains data. The English excludes the specific class of outputs designed to carry data.  
  Proposed fix: 데이터 운반용 출력이 아니며
- **F3** (major, segment 24): “비트코인 출금” adds a qualifier to the alternative hypothesis. The English says only that more withdrawals of dollar amounts may have been batched.  
  Proposed fix: 단지 달러 기준 금액의 출금 중 일괄 처리된 건이 늘었다는 뜻일 수도 있습니다.

## Could not verify

- The table body and the Python script referenced in the note were not included, so their wording and consistency with the surrounding text could not be checked.

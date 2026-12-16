# Translation review: /ko/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `ab86c43184f639d68ffbcf62a90a224522c69c997d0336b70f6157c80730d6cc`; 6828 tokens in, 3049 out; about $0.02.

## Verdict

Only after the fixes below. Two passages could lead readers to misapply the instructions: one for importing data into a spreadsheet and one for changing query filters.

## Findings

- **F1** (major, segment 29): “스프레드시트용 한 줄 불러오기 방법” can read as instructions for importing a single row. “One-line imports” means the import instruction takes one line, not that the imported data is limited to one row.  
  Proposed fix: README에는 스프레드시트에서 한 줄로 데이터를 불러오는 방법도 나와 있습니다.
- **F2** (major, segment 31): “<code>size</code>를 <code>large</code>로 바꾸면” and “<code>shape</code>를 <code>batch</code>로 바꾸면” read as instructions to replace the column names. The English uses shorthand for changing the filter values while keeping the column names.  
  Proposed fix: <code>size</code> 필터의 값을 <code>large</code>로 바꾸면 대액 출력에서 반대 패턴을 볼 수 있습니다(발견 F4). <code>shape</code> 필터의 값을 <code>batch</code>로 바꾸면 일괄 처리된 트랜잭션이 어떻게 다른지 볼 수 있습니다(그것이 왜 중요한지는 <a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [트랜잭션이 지불이 아닐 때]에서 설명합니다).

## Could not verify

- The code examples and README contents were not supplied, so the exact query and spreadsheet import syntax could not be checked.

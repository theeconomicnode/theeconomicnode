# Translation review: /ko/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `a2ff433348590c9f783e6952eb8607d742564cc5a2d498f1bf799e1bf3234005`; 6513 tokens in, 2687 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to distinguish the data version from the date the code was written, describe the chance adjustment and treatment of change outputs precisely, and preserve the source’s non-directive wording on citation.

## Findings

- **F1** (major, segment 15): “작성 당시의 숫자” ties the figures to when the code was written. The English ties them to the version the code was written to use, even if a newer version already existed when the code was written.  
  Proposed fix: 버전 1을 가리키는 코드는 처음부터 대상으로 삼은 버전 1의 수치를 계속 반환합니다.
- **F2** (critical, segment 22): “우연 제외” can imply that individual chance matches were identified and excluded. The reported 3.9% is a net share obtained by subtracting an estimate of the share expected by chance.  
  Proposed fix: “2025년 단순 트랜잭션의 소액 출력(100달러 미만) 중 달러 기준으로 딱 떨어지는 출력의 비중은 우연히 일치할 것으로 예상되는 비중을 빼면 3.9%였고, 10,000 sats 단위로 딱 떨어지는 출력의 비중은 2.0%였다.”
- **F3** (critical, segment 34): “잔돈을 포함한 출력을 세고” can be read as counting outputs that contain spare change. The limitation is that change outputs are included in the output counts, regardless of their amount.  
  Proposed fix: 이 표는 거스름돈 출력도 포함해 출력 건수를 집계하고, 각 출력의 가치를 일별 종가로 환산하며, Lightning 지불이나 수탁 지불은 포착할 수 없습니다.
- **F4** (major, segment 36): “인용해 … 찾을 수 있게 해 주세요” turns an explanation of what citation enables into a request to cite. The English describes the benefit without asking the reader to do it.  
  Proposed fix: 데이터를 바탕으로 만든 것을 발표할 경우, 데이터 세트와 그 버전을 인용하면 독자가 어떤 데이터를 사용했는지 정확히 찾아볼 수 있습니다.

## Could not verify

Nothing listed.

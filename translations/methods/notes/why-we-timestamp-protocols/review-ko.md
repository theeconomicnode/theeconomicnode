# Translation review: /ko/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `3c6c8dc18f0f938240a0fb97967f865ad4a8ca86f74d9127778b5afa744670da`; 8028 tokens in, 3385 out; about $0.02.

## Verdict

Only after the fixes below. Segment 9 blurs the alternative ways of dividing the data and choosing test settings. Segment 39 needs to identify the exact date by which the proof establishes that the protocol existed.

## Findings

- **F1** (major, segment 9): The lists in “연도별, 출력 크기별, 하루 중 시간대별, script 유형별로” and “분석 구간, 임계값, 비교 집단을” can read as combined choices rather than alternatives. “하루 중 시간대별” also allows broader time bands, whereas the English specifies hour of the day.  
  Proposed fix: 연도별, 출력 크기별, 하루 중 시각별(한 시간 단위) 또는 script 유형별로 나누어 보면 무언가는 놀라워 보이기 마련입니다. 결과가 드러난 뒤에 검정을 고르면, 의도하지 않더라도 패턴이 가장 강해 보이게 하는 분석 구간이나 임계값 또는 비교 집단을 고르기 쉽습니다.
- **F2** (critical, segment 39): “늦어도 그 이후 날짜에는” reads as ‘by some date after that point.’ The English refers to a specific date: the date of the Bitcoin timestamp made after the run. That date is the limit of what the proof establishes.  
  Proposed fix: 그 증명은 프로토콜이 늦어도 실행 후 비트코인 타임스탬프를 찍은 날짜에는 이미 존재했다는 것만 보여 줍니다.

## Could not verify

- The two OpenTimestamps commands described in segments 24–25 are not included, so their preservation could not be checked.

# Translation review: /ko/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `a565bd0bbcd244a4710d373fe21cde1932522377e6ec741f2452d8d581f77dda`; 8014 tokens in, 3630 out; about $0.03.

## Verdict

Only after the fixes below. The translation changes what the late timestamp proves and makes the second study’s title imply a stronger finding than the English states.

## Findings

- **F1** (major, segment 2): “우리가 미치지 못한 점” is unclear about what was not reached and can read as referring to points the authors did not cover. “Where we have fallen short” discloses shortcomings in their own practice.  
  Proposed fix: 그리고 우리가 어떤 점에서 기준에 미치지 못했는지
- **F2** (critical, segment 39): “작은 비트코인 코인일수록 더 자주 쓰인다” uses “-일수록” to claim that spending frequency rises as coin size decreases. The English title says only that small coins are spent more often.  
  Proposed fix: [금액이 작은 비트코인 코인은 더 자주 쓰인다]
- **F3** (major, segment 39): “내부 기록의 날짜가 찍힌 커밋” can read as a commit bearing the internal record’s date. The English says the commit itself was dated and was kept in the internal record.  
  Proposed fix: 그 프로토콜은 실행 십 초 전에 내부 기록에 날짜가 명시된 커밋을 남겨 동결했지만
- **F4** (critical, segment 39): “그 이후 날짜에 존재했다” says the protocol existed on a later date. “Existed by that later date” sets an upper bound: it already existed no later than the date of the post-run timestamp. The proof does not establish when it first existed.  
  Proposed fix: 그 증명은 프로토콜이 늦어도 실행 후 타임스탬프가 찍힌 날에는 이미 존재했다는 것만 보여 줍니다.

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not supplied, so their verbatim preservation could not be checked.

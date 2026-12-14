# Translation review: /ko/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `4267d7ffcd5b09207f74e45af1ccf720003b461573a8a014013fcca9e165664d`; 6516 tokens in, 5003 out; about $0.03.

## Verdict

Only after the fixes below. The translation misstates the direction of two hypothesis results, blurs the distinction between a failed prediction and a null result, and omits the required English titles of two cited studies.

## Findings

- **F1** (major, segment 2): In “우리 비트코인 연구가 실패하거나,” the studies can be read as what failed, rather than the predictions. “영 결과” also drops the fixed null-result label and can read as a numerical zero.  
  Proposed fix: 우리의 비트코인 연구에서는 예측이 빗나가거나 더 좁은 범위에서만 성립할 때 어떻게 처리하는지 설명합니다. 고정된 판정 규칙, 영(null) 결과와 더 좁은 범위의 주장 공개, 그리고 이것이 중요한 이유를 다룹니다.
- **F2** (major, segment 5): “발행된 연구 두 편” omits “our,” leaving it unclear whether the examples come from The Economic Node’s own published studies.  
  Proposed fix: 우리가 발행한 연구 두 편을 예로 들어 설명합니다.
- **F3** (major, segment 11): “질문이 던진 것보다” leaves the basis of comparison unclear. The result holds only in a more limited form than the research question asked about.  
  Proposed fix: <b>확인됨, 더 좁은 범위:</b> 성립하지만, 연구 질문에서 물은 범위보다 더 제한된 형태로만 성립합니다.
- **F4** (major, segment 14): “첫 줄에서” makes this a first-line requirement. The English says “in its first lines,” meaning the opening lines rather than specifically line one.  
  Proposed fix: 주요 검정 결과가 더 좁은 범위에서만 성립한 연구는 첫머리에서 그 사실을 밝힙니다.
- **F5** (major, segment 16): The link text “큰 비트코인 코인일수록 빨리 움직이지만, 그 격차는 줄었다” replaces the cited study’s English title. The glossary requires the English title followed by the translation in square brackets.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [금액이 큰 비트코인 코인은 더 빨리 움직이지만, 그 격차는 줄었다]</a>
- **F6** (major, segment 16): “작은 지폐” and “큰 지폐” can be read as physical banknote sizes. The cash analogy is about denomination, and the corresponding bitcoin prediction is about coin amount.  
  Proposed fix: 소액권은 자주 다른 사람의 손으로 넘어가고, 고액권은 서랍 속에 머문다는 것입니다. 첫 번째 동결 검정에서는 비트코인에서도 마찬가지로 금액이 작은 코인이 금액이 큰 코인보다 더 자주 지출될 것으로 예측했습니다.
- **F7** (major, segment 17): “회전” does not clearly identify a turnover rate, and “약 45회” leaves the annual unit implicit for the largest band. Both figures are annual rates.  
  Proposed fix: 여덟 개 금액 구간 모두에서 코인 금액이 클수록 회전율이 높았습니다. 가장 작은 구간의 회전율은 연간 약 1.1회, 가장 큰 구간은 연간 약 45회였습니다.
- **F8** (critical, segment 17): “반대 방향으로 뒷받침되지 않음” can mean the hypotheses were not supported in the opposite direction. The English says both hypotheses were classified as not supported, and the observed results went in the opposite direction from their predictions.  
  Proposed fix: 두 가설 모두 ‘뒷받침되지 않음’으로 보고했으며, 관찰된 결과는 예측과 반대 방향이었습니다.
- **F9** (major, segment 20): The link text “비트코인으로 가격을 매기는 사람이 있는가?” replaces the cited study’s English title instead of retaining it and appending the translation.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin? [비트코인으로 가격을 매기는 사람이 있는가?]</a>
- **F10** (major, segment 21): “그 단서는 한 문장 발견 안에 들어 있습니다” can make the qualification sound like a clue rather than an explicit limit on the published finding.  
  Proposed fix: 그러나 결과 유형은 "확인됨, 더 좁은 범위"이며, 그 범위 제한은 한 문장으로 된 발견에 명시되어 있습니다.
- **F11** (major, segment 23): “회전” does not clearly identify the turnover rate as the measure that fell by at most 47.2%.  
  Proposed fix: 연구 #9에서 금액이 가장 큰 코인들을 제외했을 때 2020–22년 100+ BTC 코인의 회전율은 최대 47.2% 감소했으며, 미리 밝힌 기준은 50%였습니다.
- **F12** (major, segment 24): “이것은 재실행이 아닙니다” leaves it unclear what was not a rerun. The English specifically says the separate correction file explains the error and is not a rerun.  
  Proposed fix: 원래 출력은 변경하지 않고 공개하며, 그 옆에는 재실행 결과가 아니라 오류를 설명하는 별도의 정정 파일을 둡니다.
- **F13** (major, segment 25): “후속 연구로 보고합니다” makes the follow-up sound like a separate study. The English distinguishes the follow-up test from the original test without giving it a separate publication type.  
  Proposed fix: 원래 검정이 아니라 후속 검정으로 보고합니다.
- **F14** (major, segment 26): “영 결과” can read as a numerical zero rather than the defined result type “영(null) 결과.” This heading needs to preserve the distinction between a null result and a test too weak to tell.  
  Proposed fix: <b>약한 검정을 영(null) 결과라고 부르기.</b>
- **F15** (major, segment 27): “효과가 없었던 것” implies that there was no effect. “What didn't work” refers to predictions or tests that did not come out as expected, which need not be null results.  
  Proposed fix: 예상대로 나오지 않은 결과를 공개하는 이유
- **F16** (major, segment 28): “보여 준 유일한 시도였던 발견” makes the finding itself the only attempt shown. The English distinguishes a finding that survived many attempts from a finding for which only one attempt was shown.  
  Proposed fix: 독자는 여러 시도를 견뎌 낸 발견과 시도가 하나만 공개된 발견을 구분할 수 없습니다.

## Could not verify

Nothing listed.

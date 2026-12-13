# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `0f6c0e76d43814278d02d2c18724c73c8b7cb061de14131da3792816aefa6297`; 38378 tokens in, 9548 out; about $0.09.

## Verdict

Only after the fixes below. The Korean needs to distinguish a prediction that did not hold from one that merely went unconfirmed, preserve the scope of the predictions that did hold, and make clear where the study reports a rate rather than a count or interprets a pattern rather than establishing how amounts were chosen.

## Findings

- **F1** (major, segment 11): “출력의 비율” introduces an undefined technical unit into the summary. The English carries forward the small amounts sent in simple transactions from segment 10; the Korean can read as a share of outputs generally.  
  Proposed fix: 단순 트랜잭션으로 보낸 소액 가운데 1,000 sats의 정확한 배수인 금액의 비율은 2015–19년 평균 21.5%, 2022–26년 평균 6.7%였습니다.
- **F2** (critical, segment 82): “십 년 전보다 더 적습니다” can mean that there are fewer such amounts in absolute numbers. “Less often” compares how frequently small on-chain amounts are round in bitcoin, not how many there are.  
  Proposed fix: 온체인에서 소액이 비트코인으로 딱 떨어지는 경우는 드물며, 그 비율은 십 년 전보다 낮습니다.
- **F3** (major, segment 103): “받아 보십시오” turns a statement of availability into a subscription exhortation, and “다른 채널” drops the fact that the other channels are the publisher’s.  
  Proposed fix: 새로운 발견을 하나씩 살펴보며 비트코인 경제를 이해합니다. 새 연구는 이메일이나 <a href="/feed.xml">RSS</a> 및 <a href="/subscribe/">저희의 다른 채널</a>로 받아 볼 수 있습니다.
- **F4** (major, segment 112): “더 좁은 형태로 유지되었습니다” can mean the predictions were retained in an altered form. The English says they held within a narrower scope. “등급” also makes the protocol’s result category sound like a grade.  
  Proposed fix: <span class="label">연구 결과</span> <b>예측은 더 좁은 범위에서 유지되었습니다. 이미 탐색한 데이터에 대한 사전 지정 점검입니다.</b> 프로토콜의 결과표에서는 이 결과 유형을 "확인됨, 더 좁은 범위"라고 부릅니다.
- **F5** (critical, segment 118): “달러 우위가 확인되지 않을 때” means the dollar lead was not confirmed. The English says the prediction did not hold at the finer level: bitcoin still led there.  
  Proposed fix: 프로토콜의 결과표는 주요 기준에서의 역전과 비율 감소는 유지되지만, 더 세밀한 비트코인 기준에서는 달러가 앞선다는 예측이 유지되지 않을 때 이 결과를 "더 좁은 범위"로 분류합니다.
- **F6** (major, segment 128): “예측은 더 좁은 형태로 유지되었습니다” can suggest an amended prediction was retained, rather than that the predictions held within a narrower scope.  
  Proposed fix: 연구 결과: 예측은 더 좁은 범위에서 유지되었습니다(프로토콜의 결과 유형은 "확인됨, 더 좁은 범위"이며, 이미 탐색한 데이터에 대한 사전 지정 점검입니다).
- **F7** (major, segment 129): “금액을 달러로 정했다는 것과 부합합니다” can read as taking dollar-based choice as a fact. The observed pattern is compatible with that interpretation; it does not establish how the amounts were chosen.  
  Proposed fix: 이는 금액을 달러로 정했다는 해석과 부합합니다. 그러나 가격이 달러로 매겨졌다는 증거는 아닙니다.
- **F8** (major, segment 263): “약 1.28십억 개의 영이 아닌 출력” makes the sample size hard to parse and grammatically describes the outputs themselves, rather than their amounts, as nonzero.  
  Proposed fix: 블록 613,999까지 금액이 0이 아닌 출력 약 1,280,000,000개를 대상으로, 금액이 소수점 이하 몇 자리까지 표기됐는지 집계했습니다.
- **F9** (major, segment 265): “다섯 거래소의 몇 분 간격 호가” can read as quotes sampled at regular intervals at each exchange. The English compares quotes from five exchanges that were a few minutes apart.  
  Proposed fix: 다섯 거래소에서 몇 분 차이로 나온 호가는 서로 거의 7% 차이가 났으며
- **F10** (major, segment 278): “예측은 더 좁은 형태로 유지됨” can suggest that the predictions were kept in a modified form. The audit entry is reporting the narrower scope in which they held.  
  Proposed fix: 완료(2026년 12월 10일): 더 좁은 범위에서 예측이 유지됨(프로토콜의 결과 유형: "확인됨, 더 좁은 범위")
- **F11** (major, segment 329): The revision log leaves “small outputs” and “large outputs” untranslated, then gives replacement labels (“보낸 작은 금액” and “보낸 큰 금액”) that do not match the wording readers see in segments 10 and 12.  
  Proposed fix: 페이지 상단을 쉬운 표현으로 바꿨습니다. &quot;소액 출력&quot;과 &quot;대액 출력&quot;을 각각 &quot;보낸 소액&quot;과 &quot;보낸 고액&quot;으로 바꾸고, sat은 처음 나오는 곳에서 설명했으며, &quot;민감도 점검&quot;은 &quot;점검&quot;으로 바꿨습니다.
- **F12** (major, segment 330): “단서” can mean a clue or piece of evidence. “Qualification” here means a condition or caveat that limits how a finding may be stated.  
  Proposed fix: 아니요. 표현만 바뀌었으며, 수치, 발견, 주장에 붙은 한정 조건은 바뀌지 않았습니다.
- **F13** (major, segment 333): In “아직 나오지 않았다는 점(1.1 버전)”, the version number can read as the version of the page carrying the disclosure. Segment 341 clarifies that version 1.1 was the then-planned release for the outstanding effect-size statement.  
  Proposed fix: 방법 페이지에서 약속한 사후 효과 크기 설명은 아직 작성되지 않았으며 당시에는 1.1 버전에서 추가할 예정이라고 페이지에 밝혔습니다.
- **F14** (major, segment 337): “달러 정수 금액” means whole-dollar amounts. “Round-dollar” refers to amounts that are round in dollars, not all integer dollar amounts.  
  Proposed fix: 본문을 읽을 수 없었던, 달러로 딱 떨어지는 스테이블코인 금액을 다룬 논문(Applied Economics Letters, 2026)은 인용 출처에서 제외하고 그 논문과의 비교도 삭제했습니다.

## Could not verify

- Segment 127’s “first lead” is ambiguous in isolation because the same sentence reports an earlier lead on calm days. The Korean takes it to mean the start of the lasting lead, which is consistent with the rule described in segments 64 and 241.

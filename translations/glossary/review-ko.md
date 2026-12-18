# Translation review: /ko/glossary/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `1c6b4a557cb9ea5538c390764ea0aa89d79f17802eea4d2dc14e5743875a0b66`; 23593 tokens in, 5344 out; about $0.05.

## Verdict

Only after the fixes below. The translation obscures when a threshold must be recorded, narrows an aggregate finding to movement frequency, and changes the wording of two measurement limitations.

## Findings

- **F1** (major, segment 6): “그 자리에서 바뀌지 않습니다” can be read as saying the wording does not change on the spot. The English says that the wording of an existing version is never overwritten.  
  Proposed fix: 측정 지표의 기존 버전에 적힌 문구는 절대 바꾸지 않습니다.
- **F2** (critical, segment 37): “비트코인 전체는 덜 자주 움직인다” makes the aggregate finding specifically about frequency. “Bitcoin overall moves less” does not make that claim.  
  Proposed fix: Replace “비트코인 전체는 덜 자주 움직인다” with “비트코인 전체로 보면 덜 움직인다”.
- **F3** (critical, segment 79): “비트코인 전체는 덜 자주 움직인다” makes the aggregate finding specifically about frequency. “Bitcoin overall moves less” does not make that claim.  
  Proposed fix: Replace “비트코인 전체는 덜 자주 움직인다” with “비트코인 전체로 보면 덜 움직인다”.
- **F4** (critical, segment 91): “거래가 많은 날” makes high trading activity the condition for a possible change in classification. The English says “on a busy day” without specifying trading volume or transaction count.  
  Proposed fix: 일별 종가를 쓰기 때문에, 시장이 활발한 날에는 기준선에 가까운 코인의 분류가 바뀔 수 있습니다.
- **F5** (major, segment 105): “먼지(dust)” is a literal rendering that does not tell Korean readers that the limitation concerns waves of very small transaction outputs.  
  Proposed fix: 극소액 출력(dust)과 스팸이 한꺼번에 몰리면 이 값이 달라집니다.
- **F6** (critical, segment 218): “일부 놓칠 수 있습니다” says daily prices may miss some round amounts. The English states that they do miss some on days with large price swings.  
  Proposed fix: 가격 변동이 큰 날에는 일별 가격으로는 딱 떨어지는 금액을 일부 놓칩니다.
- **F7** (critical, segment 263): In “확인 실행 전에 동결된 프로토콜에 적어 둡니다,” the timing phrase can attach to “동결된,” specifying when the protocol was frozen without clearly requiring that the threshold itself be recorded before the confirming run.  
  Proposed fix: 동결된 프로토콜에 들어가는 이 기준은 확인 실행 전에 적어 둡니다.
- **F8** (critical, segment 281): “비트코인 전체는 덜 자주 움직인다” makes the aggregate finding specifically about frequency. “Bitcoin overall moves less” does not make that claim.  
  Proposed fix: Replace “비트코인 전체는 덜 자주 움직인다” with “비트코인 전체로 보면 덜 움직인다”.
- **F9** (critical, segment 295): “비트코인 전체는 덜 자주 움직인다” makes the aggregate finding specifically about frequency. “Bitcoin overall moves less” does not make that claim.  
  Proposed fix: Replace “비트코인 전체는 덜 자주 움직인다” with “비트코인 전체로 보면 덜 움직인다”.

## Could not verify

- Segment 91 does not specify whether “busy” refers to price movement, trading activity, or both.

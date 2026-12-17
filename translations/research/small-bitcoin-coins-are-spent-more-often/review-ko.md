# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `7b118f73f0ae3996b79cca1e7ba6a630d629fa751585d78fa12c651a8baf0b4d`; 39043 tokens in, 11942 out; about $0.10.

## Verdict

Only after the fixes below. The translation needs to preserve the change in coin age over time, the distinction between on-chain movement and economically meaningful transactions, and what the study did and did not test.

## Findings

- **F1** (major, segment 38): “코인은 오래되었다” can be read as saying that the coins were old. The heading reports a change over time: the coin stock got older as less bitcoin moved.  
  Proposed fix: 움직이는 비트코인의 양은 줄었고, 코인의 나이 구성은 더 오래된 쪽으로 바뀌었습니다.
- **F2** (major, segment 39): “같은 기간에 코인은 오래되었습니다” describes the coins as old without clearly conveying that the age profile shifted over the same years. The percentages that follow quantify that shift.  
  Proposed fix: 같은 기간에 기존 코인의 나이 구성도 더 오래된 쪽으로 바뀌었습니다.
- **F3** (major, segment 40): “코인은 오래되었다” can state a condition rather than the change over time shown in the chart.  
  Proposed fix: 코인의 나이 구성이 더 오래된 쪽으로 바뀌었습니다.
- **F4** (critical, segment 123): “약 90%가 경제적으로 의미 있는 이동이 아니라고” changes an estimate about volume not linked to economically meaningful transactions into a judgment that the movement itself was not economically meaningful. It also replaces “transactions” with “movement.”  
  Proposed fix: <a href="https://www.nber.org/papers/w29396">Makarov와 Schoar</a>(2021)는 비트코인 온체인 이동량의 약 90%가 경제적으로 의미 있는 트랜잭션과 연결되어 있지 않다고 추정했습니다.
- **F5** (major, segment 155): “해당 구간의 코인 보유량 대비 회전율” can read as an already calculated turnover rate divided by holdings. The English says that each size class's stock is the reference used to calculate turnover.  
  Proposed fix: 그 연구는 코인 크기 구간마다 해당 구간에 속하는 코인의 총량을 기준으로 회전율을 측정합니다.
- **F6** (major, segment 170): “위의 본문만으로도 읽을 수 있습니다” does not clearly say what can be read on its own. The English tells readers that they can understand the article without reading the specialist section.  
  Proposed fix: 전문가용입니다. 위 본문은 이 부분을 읽지 않아도 이해할 수 있습니다.
- **F7** (critical, segment 180): “대안 설정과 구간은 이번 실행에서 새로 나온 것이지만, 새로운 과거 데이터는 아닙니다” says that the specifications and intervals are not themselves historical data. The disclosure is that the rerun introduced new specifications and intervals, not a separate set of previously unseen historical data.  
  Proposed fix: 이번 실행에서 새로 나온 것은 대안 설정과 구간 추정 결과입니다. 탐색 때 보지 않은 별도의 과거 데이터를 사용한 것은 아닙니다.
- **F8** (major, segment 224): “외부 AI 검토와 별도의 레드팀 점검이 둘 다, 연구 방법을 점검하는 과정에서” makes the methods qualification a general description of both checks. The English identifies the outside AI review specifically as a methods review and records the red-team check separately.  
  Proposed fix: 2026년 12월 13일, 버전 2.1: 수정된 데이터, 스캔 코드, 재실행을 대상으로 연구 방법에 대한 외부 AI 검토와 별도의 레드팀 점검을 실시했습니다. 두 검토 모두 동결된 로더가 2009년에 이루어진 지출을 한 번도 차감하지 않았음을 발견했습니다.
- **F9** (major, segment 238): “창립자가 두 가지 설명을 붙여 승인했고” attributes the two clarifications to the founder. The English says the founder approved the protocol with two clarifications, without saying who supplied them.  
  Proposed fix: 두 가지 사항이 명확해진 상태에서 창립자가 프로토콜 P016c를 승인했고, 실행 전에 커밋으로 동결
- **F10** (major, segment 301): “한 번도 검정하지 않은 선택도 포함했습니다” resolves the ambiguous “ones never tested” as untested alternative specifications. Keep the distinction between comparisons that were run and cases marked as untested, without guessing what the untested cases were.  
  Proposed fix: 결과를 약화하는 경우뿐 아니라 검정하지 않은 경우도 표에 표시했습니다.

## Could not verify

- Segment 99: The English does not explicitly say what “more than all the bitcoin ever created” modifies or give its cutoff date. The translation takes it to mean that each starting total exceeded cumulative issuance as of that date, consistent with the technical account.
- Segment 189: The English wording “instead of” points one way, while the stated change from 0.74 to 0.54 points the other way. The translation assigns 0.74 to the proxy and 0.54 to the exact quarter-start count, consistent with the other supplied segments.
- Segment 301: The table itself was not supplied, so it is not possible to determine whether “the ones never tested” refers to alternatives or to particular finding–alternative comparisons.

# Translation review: /ko/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0d981ed0f96a5894427d04d2eafae9e04ee93605780af8e8e09ce4b83e250fbe`; 39144 tokens in, 7836 out; about $0.08.

## Verdict

Only after the fixes below. The Korean text needs to distinguish faster turnover from individual coins moving more often, preserve the difference between a narrowing gap and similar rates, and clarify several descriptions of transaction mechanics and measurement.

## Findings

- **F1** (major, segment 1): “더 자주 움직이지만” narrows “move faster” to frequency and can suggest that the same individual coins move repeatedly.  
  Proposed fix: 비트코인에서는 금액이 큰 코인이 더 빠르게 움직이지만, 격차는 줄었습니다
- **F2** (major, segment 4): “더 자주 움직이지만” narrows “move faster” to frequency and can suggest that the same individual coins move repeatedly.  
  Proposed fix: 비트코인에서는 금액이 큰 코인이 더 빠르게 움직이지만, 격차는 줄었습니다
- **F3** (major, segment 22): In “트랜잭션이 큰 금액을 보내고 큰 잔돈을 돌려받거나,” the transaction receives the change. The English says that it returns the change.  
  Proposed fix: 트랜잭션이 큰 금액을 보내고 큰 잔돈을 돌려주거나
- **F4** (major, segment 95): “서로 비슷해졌으며” can say that the turnover rates became similar. “Moved toward each other” says only that the rates drew closer.  
  Proposed fix: 2022년이 지난 뒤 코인 크기 구간별 회전 격차가 줄었으며, 이런 변화는 가장 큰 쪽 구간에만 국한되지 않았습니다.
- **F5** (major, segment 96): “서로 비슷해졌습니다” can imply that large and small coins ended up with similar turnover rates, rather than that the gap narrowed.  
  Proposed fix: 큰 코인과 작은 코인의 회전 격차가 줄었습니다
- **F6** (major, segment 98): “선들은 2023-25년에 모입니다” can make the chart description sound as if the lines meet. The English describes convergence, with a gap remaining.  
  Proposed fix: 선들은 2023-25년에 서로 가까워집니다.
- **F7** (major, segment 108): “선들은 2023-25년에 모입니다” can make the chart description sound as if the lines meet. The English describes convergence, with a gap remaining.  
  Proposed fix: 선들은 2023-25년에 서로 가까워집니다.
- **F8** (major, segment 141): “지갑의 코인 선택 및 잔돈 기본값” can be read as coin selection plus a preset change amount. The English refers to the wallet's default behavior for both coin selection and change.  
  Proposed fix: 지갑이 기본적으로 코인을 선택하고 잔돈을 처리하는 방식
- **F9** (major, segment 176): “비트코인 경제를 발견 하나씩 이해합니다” is grammatically unclear: “발견” can be read as part of “discover Bitcoin's economy” rather than as the individual research finding through which readers understand it.  
  Proposed fix: 연구에서 나온 발견을 하나씩 살펴보며 비트코인 경제를 이해합니다.
- **F10** (major, segment 242): “하루 미만의 보유 시간도” can be read as referring only to coins held for less than a day. “Fractional days” also includes the fractional part of a holding period longer than one day.  
  Proposed fix: 기존 상·하한을 계산할 때는 보유 기간 중 하루 미만에 해당하는 부분도 일 단위의 소수로 반영하지만
- **F11** (major, segment 248): “코인베이스를 포함한 모든 트랜잭션” can be read as explicitly including transactions from the Coinbase exchange. Here “coinbase” names a transaction type.  
  Proposed fix: <b>코인:</b> 코인베이스 트랜잭션을 포함한 모든 유형의 트랜잭션에서 생성된, 1,000 sats 이상의 지출 가능한 트랜잭션 출력.
- **F12** (major, segment 365): The revised wording in the log, “트랜잭션이 큰 금액을 보내고 큰 잔돈을 돌려받을 때,” says the transaction receives change instead of returning it.  
  Proposed fix: &quot;트랜잭션이 큰 금액을 보내고 큰 잔돈을 돌려줄 때&quot;

## Could not verify

- Text embedded in chart images or rendered table cells not included in the supplied segments.
- Whether the linked pages and files display the translated labels and descriptions as intended.

# Translation review: /ko/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `9753ec0caa60d560f14b507155801bd6787bf3df629d0c62c302da51ad7168a8`; 6780 tokens in, 5270 out; about $0.03.

## Verdict

Only after the fixes below. The Korean needs to make clear which blocks the node records, what the issuance percentage is measured against, and where the limits of direct observation lie. The linked citations also need to retain the English titles.

## Findings

- **F1** (major, segment 2): “각 증거를 표시하는 방법” suggests that the studies label each piece of evidence. The English says they label each kind of evidence.  
  Proposed fix: 우리 연구에서 증거의 각 유형을 어떻게 표시하는지
- **F2** (major, segment 5): In “이는 비트코인의 규칙에 따라 검증된 블록체인의 완전한 사본입니다,” “이는” can refer to the data read for the studies. The complete, rule-checked copy is what the full node holds, not necessarily what each study extracts.  
  Proposed fix: 우리의 모든 연구는 우리가 운영하는 비트코인 풀 노드에서 읽은 데이터로 시작합니다. 이 풀 노드는 비트코인의 규칙에 따라 검증된 블록체인의 완전한 사본을 보관합니다.
- **F3** (critical, segment 9): “2009년의 첫 블록 이후” can exclude the first block and can be read as referring to the first block of that calendar year. The English includes Bitcoin’s first-ever block, which dates to 2009.  
  Proposed fix: 풀 노드는 2009년에 생성된 비트코인의 첫 블록부터 모든 블록을 내려받고, 각 블록에 담긴 모든 트랜잭션을 프로토콜 규칙에 따라 검증합니다.
- **F4** (major, segment 11): “스크립트 유형” replaces the fixed technical term “script,” which the glossary requires to remain unchanged.  
  Proposed fix: 각 출력에 붙은 지출 조건의 유형(해당 출력의 script 유형), 따라서 어떤 출력이 비트코인 금액을 담는 대신 데이터를 담는지;
- **F5** (major, segment 12): “다른 모든 트랜잭션에 대한 순서” can be read as the ordering of the other transactions. The English specifies where this transaction falls relative to every other transaction.  
  Proposed fix: 해당 트랜잭션이 확인된 블록, 그리고 그 블록을 바탕으로 파악한 해당 트랜잭션과 다른 모든 트랜잭션의 상대적 순서;
- **F6** (critical, segment 14): “지금까지 만들어진 … 지금까지 지출된” anchors both sets of outputs to the present. To reconstruct the stock at any given block, both sets must be taken as of that block.  
  Proposed fix: 가장 분명한 것은 미지출 코인의 재고입니다. 어느 블록에서든 그 블록까지 생성된 모든 출력에서 그 블록까지 지출된 모든 출력을 빼면, 그 시점의 미지출 코인 전체와 각 코인의 나이와 금액을 알 수 있습니다.
- **F7** (major, segment 14): The citation gives only “큰 비트코인 코일수록 빨리 움직이지만, 그 격차는 줄었다” in Korean instead of retaining the cited study’s English title.  
  Proposed fix: 연구 #9 <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [금액이 큰 비트코인 코인은 더 빨리 움직이지만 그 격차는 줄었다]</a>가 바로 이 작업을 합니다.
- **F8** (critical, segment 14): “블록 979,414에서 발행된 비트코인의 99.9996%” can make the denominator the bitcoin issued in that single block. It is the total bitcoin issued through that block.  
  Proposed fix: 어떤 검정도 실행하기 전에, 재구성한 코인 재고가 프로토콜이 발행한 비트코인과 일치하는지 확인했습니다. 블록 979,414를 기준으로 재구성한 재고는 그때까지 발행된 비트코인의 99.9996%였습니다.
- **F9** (critical, segment 16): In “비트코인의 규칙은 … 정확하지는 않습니다,” the grammatical topic makes it sound as though the rules are imprecise. The limitation is that a timestamp can satisfy the rules without giving the exact time.  
  Proposed fix: 비트코인의 규칙은 타임스탬프를 일정한 범위로 제한합니다(직전 열한 블록의 타임스탬프 중앙값보다 늦고, 네트워크 시간보다 두 시간 넘게 앞서지 않음). 그렇다고 타임스탬프가 정확한 것은 아닙니다.
- **F10** (major, segment 17): “트랜잭션(멤풀)을 기다리는 동안” can read as the node waiting for transactions and treats the mempool as another name for the transactions. The English refers to the node’s own mempool and to how long the transactions remain there awaiting confirmation.  
  Proposed fix: 노드는 자신의 멤풀에 있는 트랜잭션을 그 트랜잭션이 확인을 기다리는 동안에만 볼 수 있으며, 그 대기 이력은 보관하지 않습니다.
- **F11** (major, segment 20): The linked citation replaces “when a transaction is not a payment” with a Korean-only title.  
  Proposed fix: (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment [트랜잭션이 지불이 아닐 때]</a>)
- **F12** (major, segment 25): The citation gives only “비트코인으로 가격을 매기는 사람이 있는가?” and drops the cited study’s English title.  
  Proposed fix: 연구 #1 <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin? [비트코인으로 가격을 매기는 사람이 있는가?]</a>
- **F13** (major, segment 28): “거래소 같은 수탁형 계정” makes an exchange itself sound like a type of account. The example is of payments within custodial accounts at services such as exchanges.  
  Proposed fix: 라이트닝을 통한 지불이나 거래소 등에서 제공하는 수탁형 계정 안에서 이루어지는 지불은, 그러한 지불에 자금을 대거나 이를 정산하는 트랜잭션을 통해서만 보입니다.
- **F14** (major, segment 32): “노드에서 공개하는 것” can make the node sound like the place of publication. The heading is about what the project publishes from data obtained from the node.  
  Proposed fix: 노드에서 얻은 데이터 중 우리가 공개하는 것
- **F15** (major, segment 33): “UTC 하루, 트랜잭션 형태, 달러 크기 구간마다 한 행” can suggest a row for each dimension separately. The table has one row per combination, and the last dimension is an amount band measured in dollars.  
  Proposed fix: 예를 들어 연구 #1의 일별 표에는 UTC 기준 날짜, 트랜잭션 형태, 달러 기준 금액 구간의 조합마다 한 행이 있으며, 해당 <a href="/data/does-anyone-price-in-bitcoin/v1/README.md">README</a>는 모든 열을 설명합니다.

## Could not verify

Nothing listed.

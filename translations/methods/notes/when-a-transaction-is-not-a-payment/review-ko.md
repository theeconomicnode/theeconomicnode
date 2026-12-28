# Translation review: /ko/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `15c5469dba8c96c2f92d1117bf13bb8d1cfee3f8fb66c2ad1b7e0c77e8da8322`; 16296 tokens in, 7642 out; about $0.11.

## Verdict

Only after the fixes below. Restore the conditional wording about the effects of change-detection rules, make clear that the study counts individual recorded amounts rather than summing money, and correct the terminology and missing explanations that affect how readers understand the note.

## Findings

- **F1** (major, segment 1): The standalone title uses «트랜잭션» without giving a general reader any way to place the term. The English «transaction» is an ordinary word as well as a technical term.  
  Proposed fix: 비트코인에서 금액 이동을 기록하는 트랜잭션 중에는 왜 지불이 아닌 것도 있을까요?
- **F2** (major, segment 2): The standalone description leaves both «트랜잭션» and «코인» unexplained. In particular, «자신의 코인» can be read as referring to a cryptocurrency rather than to separate pieces of the person's bitcoin.  
  Proposed fix: 비트코인의 공개 기록에 나오는 금액이 지불이 아닌 이유: 한 건의 트랜잭션(금액 이동을 기록하는 단위)으로 여러 사람에게 지불할 수도 있고, 보낸 사람에게 돈을 돌려보낼 수도 있으며, 자기 코인(기록에서 따로 구분되는 비트코인 조각)을 옮기기만 할 수도 있습니다.
- **F3** (major, segment 10): «체인» first appears here without the required explanation that it means Bitcoin's public record.  
  Proposed fix: 체인(비트코인의 공개 기록)에 실제로 남는 정보
- **F4** (major, segment 11): «사용하고» and «사용 조건» describe generic use rather than the technical act of spending an earlier output. The first use also lacks the explanation that spending an output need not be a payment.  
  Proposed fix: 비트코인 트랜잭션에서는 이전 출력(그 트랜잭션의 입력)이 지출되고 새 출력이 만들어집니다. 여기서 지출됐다는 것은 체인에서 옮겨졌다는 뜻이며, 반드시 누군가에게 지불했다는 뜻은 아닙니다. 각 출력은 지출 조건(보통 키)에 묶인 비트코인 금액입니다.
- **F5** (major, segment 13): «잔돈» can mean loose change or small denominations, rather than the remainder returned to the sender. «사용됩니다» again loses the technical meaning of «spent», and the first use of «sats» does not explain the unit.  
  Proposed fix: <b>거스름돈.</b> 입력은 통째로 지출됩니다. 100,000 sats짜리 코인으로 30,000 sats를 지불하는 경우를 예로 들어 봅시다. sat는 비트코인의 일억분의 일입니다. 이때 지갑은 두 개의 출력을 만듭니다. 하나는 수취인에게 가는 30,000 sats이고, 다른 하나는 수수료를 뺀 나머지 금액이 같은 지갑으로 돌아가는 출력입니다. 의도한 지불은 한 번일 수 있지만, 체인에는 두 개의 출력이 기록됩니다. 체인 기록만으로는 그중 지불을 나타내는 출력이 있는지, 있다면 어느 것인지 식별할 수 없습니다.
- **F6** (major, segment 14): «잔돈 출력» can be read as a small-value output. The English means an output that returns the remainder to the sender.  
  Proposed fix: 트랜잭션은 하나, 지불은 여러 건이며, 보통 거스름돈 출력도 하나 생깁니다.
- **F7** (major, segment 17): «Lightning» appears without the required first-use explanation, leaving readers unfamiliar with the name unable to tell why these payments are not recorded directly on the chain.  
  Proposed fix: Lightning(비트코인 체인 밖에서 지불할 수 있게 하는 네트워크)을 통한 지불이나 수탁 계정 내부의 지불은 그러한 지불에 자금을 대거나 그 지불을 정산하는 트랜잭션을 통해서만 보입니다.
- **F8** (major, segment 19): The gloss «채굴자가 새 비트코인을 받는 트랜잭션» describes only the newly issued bitcoin and leaves out transaction fees. The exclusion is for the coinbase transaction as a whole, not just for newly issued bitcoin.  
  Proposed fix: coinbase 트랜잭션(채굴자가 새로 발행되는 비트코인과 해당 블록의 트랜잭션 수수료를 받을 수 있게 하는 트랜잭션)에 속하지 않는 것
- **F9** (major, segment 21): «출력(백만)» leaves the counted unit implicit. Since outputs have been described as amounts, the label should distinguish millions of outputs from a total value in millions.  
  Proposed fix: 출력 수(백만 개)
- **F10** (major, segment 29): «잔돈» makes the heading sound as though it is about removing small amounts rather than removing outputs that return the remainder to the sender.  
  Proposed fix: 거스름돈을 그냥 제거하지 않는 이유
- **F11** (major, segment 30): Both uses of «잔돈» blur the distinction between a small or irregular amount and an output that returns the remainder to the sender. That distinction is what the heuristics try to infer.  
  Proposed fix: Replace both instances of «잔돈» with «거스름돈».
- **F12** (critical, segment 31): «그 자체로 하나의 추세를 끌어들이게 됩니다» and «그 규칙이 결과를 정해 버리기 때문입니다» present as definite consequences what the English says would happen if the study used the heuristics. «추측일 뿐입니다» also adds an emphatic «only» to «they are guesses».  
  Proposed fix: 첫째, 그런 경험칙은 추측에 기반합니다. 요즘 지갑은 이런 경험칙을 무력화하려 하며, 지갑 소프트웨어가 바뀌면서 경험칙의 오류율도 시간에 따라 변합니다. 따라서 그런 경험칙을 쓰면 지표에 별도의 추세가 생길 것입니다. 둘째, 그중 일부는 답을 전제합니다. 금액이 비트코인 기준으로 딱 떨어지는지 달러 기준으로 딱 떨어지는지를 묻는 연구는 금액이 딱 떨어지는지를 기준으로 지불에 해당하는 출력을 고르는 규칙을 쓸 수 없습니다. 그런 규칙을 쓰면 규칙 자체가 결과를 결정할 것입니다.
- **F13** (major, segment 31): «잔돈» can make the limitation sound as though it concerns small amounts generally. It concerns outputs that return the remainder, regardless of their size.  
  Proposed fix: 그래서 이 연구는 거스름돈을 포함한 모든 출력을 세고, 거스름돈이 달러 기준으로 딱 떨어지는 출력의 비중이나 비트코인 기준으로 딱 떨어지는 출력의 비중을 바꿀 수 있으며, 데이터로는 거스름돈에 해당하는 출력을 따로 구분할 수 없다고 분명히 밝힙니다.
- **F14** (major, segment 32): «지불과 잔돈과 이체» can make small amounts sound like one component of the measured mix. The component in English is change returned to the sender, not small amounts as such.  
  Proposed fix: 측정된 비중이 나타내는 것은 사람들이 지불하려던 금액이 아니라, 지불·거스름돈·이체가 섞여 있는 출력입니다.
- **F15** (major, segment 36): «잔돈» can make the limitation sound as though the chain cannot observe small amounts. The limitation is that it cannot identify amounts as change.  
  Proposed fix: 관련이 있을 때는 거스름돈과 오프체인 지불도 포함합니다.
- **F16** (major, segment 42): «출력 중 몇 개가 잔돈인지» can be read as a count of small-value outputs, which the data could provide. The note says it cannot determine which outputs return change. «추측하려 하지 않았습니다» can also read as unwillingness to guess rather than a statement that no attempt was made.  
  Proposed fix: 출력 중 몇 개가 거스름돈인지, 트랜잭션 중 몇 건이 지불인지는 추정하지 않습니다. 체인은 이를 알려 줄 수 없으며, 우리도 추측해 보지 않았습니다.
- **F17** (critical, segment 43): «금액을 셉니다» can be read as tallying the money itself. The English describes counting individual recorded amounts, not adding their values or counting payments.  
  Proposed fix: 이 연구의 수치가 이 페이지의 표에 쓰였으며, 이 연구는 지불 건수가 아니라 기록에 나타난 개별 금액의 개수를 셉니다.

## Could not verify

- Whether «보여 주지 않는 것» in segment 36 exactly matches the Korean section heading on the study pages; those headings were not supplied.

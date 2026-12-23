# Translation review: /ko/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `cdd2acfad52ef985847bb2aaa8fd54a004ae5c4b83990088bc76d098ee929f17`; 15234 tokens in, 5812 out; about $0.09.

## Verdict

Only after the fixes below. The Korean changes the opening question about whether the project sells bitcoin, blurs the distinction between what the blockchain records and what researchers observe, and uses proof language stronger than the English.

## Findings

- **F1** (major, segment 7): “비트코인을 사라고 권하는 것입니까?” asks whether the project recommends buying bitcoin. The English asks whether the project is itself trying to sell bitcoin to the reader. The following sentence addresses advice separately.  
  Proposed fix: <b>제게 비트코인을 팔려는 것입니까?</b>
- **F2** (major, segment 18): “온체인 연구” is the first use of the chain-based term on the page, but it lacks the required plain-language gloss. A general reader may not know what kind of research experience is being claimed.  
  Proposed fix: 블록체인 기록을 바탕으로 하는 온체인 연구 경력이 십 년이 넘고
- **F3** (major, segment 19): “비트코인 관련 기업에 투자하고 있습니다” can describe ongoing investment activity. The disclosure in the English is specifically that the founder holds investments in those companies.  
  Proposed fix: 비트코인 외에도 창립자는 비트코인 관련 기업에 대한 투자 자산을 보유하고 있습니다.
- **F4** (major, segment 34): “낯선 사람과 협력하는” suggests active cooperation, and “화폐 운용을 서로 조율” suggests coordinating the management of funds. The English describes money as a way to coordinate with strangers and Bitcoin as enabling coordination in the use of money without anyone in charge.  
  Proposed fix: 화폐는 사람들이 낯선 사람과 서로의 활동을 조율하는 가장 오래된 수단 가운데 하나이며, 보통 중앙 기관에 의존합니다. 중앙은행이 발행하고, 은행이 계좌를 관리하며, 경제학자들은 설문 조사, 표본, 공식 통계를 통해 이를 연구합니다. 2009년부터 비트코인은 전 세계 사람들이 누구의 총괄도 없이 화폐 사용을 서로 조율할 수 있게 해 왔습니다. 그 원장의 모든 트랜잭션은 공개되어 있고 타임스탬프가 찍혀 있으며 저희 자체 풀 노드에서 확인할 수 있습니다.
- **F5** (critical, segment 35): “이 기록은 자기 보고가 아닌 관찰에 근거합니다” makes observation sound like the basis on which the ledger was compiled. The English distinguishes transactions observable in the public record from transactions known through self-reporting.  
  Proposed fix: 트랜잭션은 당사자의 자기 보고에 의존하지 않고 이 기록에서 직접 관찰할 수 있습니다.
- **F6** (major, segment 35): “코인” lacks the required first-use gloss, so readers may take it to mean whole bitcoins. “그 거래를 한 사람” also narrows the English “people” to those who carried out a transaction and uses “거래” in place of the glossary term for a Bitcoin transaction.  
  Proposed fix: 이 기록에는 코인(비트코인의 개별 조각), 금액, 수수료, 시점이 나타나지만, 사람이나 그들의 행동 이유는 나타나지 않습니다.
- **F7** (critical, segment 39): “비트코인 증거가 입증하는 것” renders “establishes” as “proves,” raising the strength of the claim. “경제학 전반” also suggests economics as a whole rather than a wider economic context.  
  Proposed fix: 비트코인에서 얻은 증거로 확립되는 것, 그 증거가 더 넓은 경제학적 맥락에서 시사할 수 있는 것, 그리고 다른 통화 시스템의 증거가 있어야 말할 수 있는 것입니다.
- **F8** (major, segment 44): “그 검정에 이의를 제기합니다” reads as saying the reviewers raise objections to the tests. The English describes subjecting the tests to critical scrutiny, without saying that the reviewers necessarily found grounds to object.  
  Proposed fix: <b>확인 가능한 방법</b><span>검정은 확인을 위한 실행 전에 고정하고, 이후 별도의 AI 검토자들이 그 검정에 허점이 없는지 비판적으로 따져 봅니다.</span>
- **F9** (major, segment 46): “결과에는 이의를 제기하며” implies that objections are raised to the results. The English describes a step in the research process: putting results under critical scrutiny, whether or not an objection ultimately stands.  
  Proposed fix: 방법은 사전에 고정하고, 결과에 허점이 없는지 비판적으로 따져 보며, 한계는 공개하고, 모든 발행물은 발행 전에 사람 편집자가 승인합니다.
- **F10** (critical, segment 47): “입증된 것” means what has been proven. In the distinction between what has been designed, built and demonstrated, the English says what has been shown, not what has been proven.  
  Proposed fix: 저희는 설계된 것, 구축된 것, 실제로 보여 준 것 세 가지를 구분합니다.

## Could not verify

- Segment 18: “early-stage investor in Bitcoin and technology companies” can mean investments in bitcoin itself and in technology companies, or investments in Bitcoin companies and technology companies. The Korean takes the first reading; the supplied text does not settle the scope.
- Segment 24: The supplied text does not establish whether “verify one” refers to a timestamp, its proof, or a timestamped protocol. The Korean leaves the object of verification implicit.

# Translation review: /ko/work-with-us/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-27; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4eeeb73413aac25902d7e13fa0263195a5c5fbbd8c8f7ecb470bde487b972ac6`; 18223 tokens in, 8594 out; about $0.06.

## Verdict

Only after the fixes below. The translation needs corrections to the conditions for using client data, the trading and confidentiality disclosures, and the way the sample report describes what was measured.

## Findings

- **F1** (critical, segment 5): “적합하며 범위에 합의된 경우” can mean that confidential data may be used once the parties agree on the scope generally. The English requires the data to be suitable and its use specifically agreed in the scope. This is also the first use of “온체인,” which is left unexplained.  
  Proposed fix: 저희는 온체인 증거(비트코인 블록체인에 기록된 증거)를 바탕으로 그 질문을 조사합니다. 고객님의 기밀 데이터가 조사에 적합하고 그 데이터의 사용을 작업 범위에 포함하기로 합의한 경우에는 해당 데이터도 사용합니다.
- **F2** (critical, segment 8): “트랜잭션나 투자에 대한 권고” replaces trading recommendations with recommendations about blockchain transactions, changing the disclaimer.  
  Proposed fix: 매매나 투자에 관한 권고는 하지 않습니다.
- **F3** (major, segment 12): The bare “지출” can be read as purchases or payments. Here the research topic is the movement of bitcoin, whether or not anyone is paid.  
  Proposed fix: 수수료, 비트코인 지출(지불 여부와 관계없이 블록체인에서 옮겨지는 것), 공급, 시장 구조 등 비트코인 경제에 관한 질문을 독자적으로 연구합니다.
- **F4** (critical, segment 12): “범위에 합의된 경우에는 다른 데이터도 사용합니다” makes agreement on the scope generally sound sufficient. The scope must specifically authorize use of the other data.  
  Proposed fix: 온체인 증거를 사용하고, 다른 데이터의 사용을 작업 범위에 포함하기로 합의한 경우에는 해당 데이터도 사용합니다.
- **F5** (critical, segment 14): “범위에 합의된 경우 다른 데이터로” does not clearly require agreement to use the other data. “체인” also appears here for the first time as a standalone term without identifying it as the Bitcoin blockchain.  
  Proposed fix: 체인(비트코인 블록체인)을 저희가 직접 분석해 주장이나 가설을 검증하며, 다른 데이터의 사용을 작업 범위에 포함하기로 합의한 경우에는 해당 데이터도 활용합니다. 증거가 무엇을 뒷받침하는지, 무엇을 놓치는지, 무엇을 보여 줄 수 없는지 알려 드립니다.
- **F6** (major, segment 22): “방법은 짧은 방법론 노트에 설명합니다” limits the note to the method alone. The English places the note after the full description of the question, method and bounded measures; it does not single out the method as the only thing documented.  
  Proposed fix: 명확히 정의한 질문 하나에 명시된 방법 하나와 범위를 엄격히 한정한 측정치로 답하고, 이를 짧은 방법론 노트에 설명합니다.
- **F7** (major, segment 25): “채굴자들은 … 속도가 느려지나요?” leaves a standalone reader guessing what slows down. The question is about the pace of mining, not the miners’ own movements.  
  Proposed fix: <span class="who">연구자</span>“난이도가 재조정되기 전에 채굴자들의 블록 채굴 속도가 느려지나요?”
- **F8** (major, segment 33): “더 큰 비트코인 코인” leaves the first use of “코인” unexplained and does not say that size means the amount of bitcoin in each coin. “잠금을 쓸” also makes the coin sound like the agent using the lock.  
  Proposed fix: <span class="who">기업</span>“코인(비트코인의 개별 조각)에 담긴 비트코인 양이 많을수록 다중 키 잠금이 적용되어 있을 가능성이 높은가요? 그 경향은 어떻게 변했나요?”
- **F9** (major, segment 34): “바쁜 시기와 한산한 시기” can sound like a comparison of people’s busy and quiet periods. The standalone question compares periods of high and low activity on the Bitcoin network.  
  Proposed fix: <span class="who">애널리스트</span>“비트코인 블록(지불을 묶은 단위)이 더 느리게 도착할 때, 네트워크 활동이 많은 시기와 적은 시기 모두에서 수수료가 오르나요?”
- **F10** (major, segment 41): “더 가깝게 맞춰지나요” can imply that someone sets the amounts to fit round dollar values. The English asks whether the observed amounts are closer to round dollar values, without positing intent.  
  Proposed fix: <span class="who">연구자</span>“비트코인 금액을 각 통화로 환산하면, 다른 통화에서보다 달러에서 딱 떨어지는 금액에 더 가까운가요?”
- **F11** (critical, segment 42): “과거 몇 해에 걸쳐” asks about a span of years, potentially with fees accumulated over that span. The English asks for a count of individual past years in which that year’s fees would have covered the next cut.  
  Proposed fix: <span class="who">펀드</span>“비트코인은 약 네 해마다 채굴자에게 지급되는 블록 보조금(새로 발행되는 비트코인)을 줄입니다. 과거의 각 해를 따로 보면, 그해 수수료로 다음번 블록 보조금 감소분을 메울 수 있었을 해는 몇 해인가요?”
- **F12** (major, segment 44): “조사가 무엇을 전달하는지” sounds as if the investigation itself communicates something. This heading introduces an example of what the client receives.  
  Proposed fix: 조사를 의뢰하면 무엇을 받는지 보기
- **F13** (major, segment 46): “더 큰 비트코인 코인” does not make clear that the comparison is by bitcoin amount, and “키 구성을 쓸” makes the coin the agent choosing or using the key arrangement.  
  Proposed fix: <strong>“코인에 담긴 비트코인 양이 많을수록 더 복잡한 키 구성이 적용되어 있을 가능성이 높은가요? 그 경향은 시간이 지나며 어떻게 변하고 있나요?”</strong>
- **F14** (critical, segment 47): “지출될 때의 개별 코인” can be read as coins used for payment, which would narrow the study sample. “자산을 어떻게 보호하는지” can also imply that the excluded measurement concerns assets generally rather than the owners’ bitcoin holdings.  
  Proposed fix: 이 연구는 소유자나 총 보유량이 아니라 개별 코인을 지출 시점에 살펴봅니다. 여기서 ‘지출’은 코인이 옮겨졌다는 뜻이며, 반드시 지불을 뜻하지는 않습니다. 따라서 사람이나 기관이 보유한 비트코인을 어떻게 보호하는지를 직접 측정하는 것이 아니라, 코인에 담긴 비트코인 양과 잠금 방식 사이에서 관찰할 수 있는 관계를 조사합니다.
- **F15** (critical, segment 49): “다중 키 잠금은 … 늘다가” can describe a rise in the number of locks rather than the share of coins with an observed lock. “0.01비트코인 미만 코인은 4.1%였습니다” can give 4.1% as the share of all coins in the small-size group, rather than the share with a lock within that group.  
  Proposed fix: 코인에 담긴 비트코인 양을 기준으로 보면, 다중 키 잠금이 관찰된 코인의 비중은 코인당 약 1비트코인까지 높아지다가 그 이후에는 비슷한 수준을 유지했습니다. 2020–22년에는 0.1~1비트코인 규모의 코인 중 23.7%에서 다중 키 잠금이 관찰된 반면, 0.01비트코인 미만인 코인 중에서는 4.1%에서 관찰되었습니다.
- **F16** (major, segment 51): The unexplained “멀티시그” obscures what the newer formats can hide and makes it harder to connect the limitation to the preceding lock comparison.  
  Proposed fix: 2023–25년에는 격차가 줄었지만, 더 새로운 코인 형식에서는 일부 다중 서명 잠금이 드러나지 않을 수 있습니다. 따라서 이 변화를 다중 서명 사용이 줄었다는 측정 결과로 해석할 수는 없습니다.
- **F17** (major, segment 52): “왜 그런 잠금을 쓰는지” suggests a person’s reason for using the lock. The source more broadly says the evidence cannot tell why the coin has that lock.  
  Proposed fix: <strong>이 증거로 알 수 없는 것.</strong> 코인의 소유자가 누구인지, 코인에 왜 그런 잠금이 적용되어 있는지, 그 잠금이 얼마나 안전한지.
- **F18** (major, segment 62): “발견을 바꾸거나 거부할 수 없으며” can mean that the client is not allowed to disagree with the findings. The English says the client has no veto over the methods or findings.  
  Proposed fix: 아래 두 경우 모두 고객은 방법이나 발견을 바꿀 수 없고, 이에 대해 거부권을 행사할 수도 없으며, 고객이 미리 정해진 답을 원하는 작업은 맡지 않습니다.
- **F19** (critical, segment 63): “직접 해당 연구를 의뢰했다고 공개적으로 말하거나 인용하시는 경우” adds “personally” and does not clearly state that the second trigger is publicly citing the work. As written, it can sound as if any citation triggers the confidentiality exception.  
  Proposed fix: 고객님이 해당 연구를 의뢰했다고 공개적으로 밝히거나 그 연구를 공개적으로 인용하시면, 고객님의 관여 사실을 숨길 수 없습니다.
- **F20** (critical, segment 68): “트랜잭션 신호” means transaction signals, not trading signals. It changes the activity excluded by the disclaimer.  
  Proposed fix: 가격 예측이나 매매 신호를 제공하지 않습니다.
- **F21** (critical, segment 68): “주소 뒤에 누가 있는지도 밝히지 않습니다” can promise only not to disclose an identity. The English says the work does not identify who is behind an address in the first place.  
  Proposed fix: 주소 뒤에 누가 있는지 알아내는 일도 하지 않습니다.
- **F22** (major, segment 69): “The Economic Node는 … 독립 연구입니다” reads as if The Economic Node is a single piece of research. This introduction describes an independent research project.  
  Proposed fix: <strong>저희는 누구인가요?</strong> The Economic Node는 경제 시스템으로서의 비트코인을 독립적으로 연구하는 프로젝트입니다.
- **F23** (major, segment 91): “서면으로 정한 방법” says the method is set in writing. This row is about how the method is documented; the complex tier separately specifies that its method and tests are fixed in writing before analysis.  
  Proposed fix: 방법 문서화
- **F24** (critical, segment 104): “입증한다고 주장하지도 않습니다” uses a proof word and can be read as ruling out only claims of proof. The English disclaims claiming to establish off-chain activity that the blockchain does not show.  
  Proposed fix: 블록체인에 나타나지 않는 오프체인 활동을 사실로 확인했다고 주장하지도 않습니다.

## Could not verify

- Segment 22: The English does not specify exactly which parts of the analysis the short method note describes.
- Segment 45: The English does not establish whether the sample question came from an actual client commission or illustrates the kind of question a client could commission.

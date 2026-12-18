# Translation review: /ko/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `691e629fc08f2e7c44794d2e8d06325b469c5cce361cdda0f9d81b971f1cf8b4`; 9354 tokens in, 6443 out; about $0.04.

## Verdict

Only after the fixes below. Several passages obscure what was compared or measured, and others change the scope of a finding or limitation.

## Findings

- **F1** (major, segment 6): “각 연구는 그 자체로 성립하며” can read as a claim that each study's conclusions are valid on their own. The English says the studies stand independently of one another, not that their conclusions have been proven.  
  Proposed fix: 각 연구는 독립적이며, 어느 연구도 다른 연구에 의존하지 않습니다.
- **F2** (major, segment 19): “기존 비트코인 전체가 얼마나 자주 쓰이는지” can read as asking how often all existing bitcoin gets spent. “Overall” qualifies the spending measure, not the set of coins spent in any one event.  
  Proposed fix: <b>이 경로에 있는 이유:</b> 기존 비트코인이 전체적으로 얼마나 자주 쓰이는지 살펴보고, 코인이 그저 더 오래된 것인지를 묻습니다.
- **F3** (critical, segment 22): In “보유량 대비 작은 코인에 들어 있는 비트코인보다,” the placement of “보유량 대비” can make it modify “작은 코인.” The English compares spending frequency in both size groups relative to the amount held in each.  
  Proposed fix: 각 그룹의 보유량을 기준으로 비교하면, 큰 코인에 들어 있는 비트코인이 작은 코인에 들어 있는 비트코인보다 훨씬 더 자주 쓰입니다. 다만 그 격차는 2014–19년 이후 크게 좁아졌습니다.
- **F4** (critical, segment 26): “비트코인의 주요 단위” drops the restriction to Bitcoin's main round units. The comparison is not with roundness in Bitcoin's principal units generally.  
  Proposed fix: 비트코인 네트워크에 기록된 소액은 이제 비트코인에서 딱 떨어지는 금액의 기준이 되는 주요 단위에 맞는 경우보다 달러로 딱 떨어지는 경우가 더 많습니다. 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.
- **F5** (major, segment 27): “금액이 어떻게 쓰이는지” can mean how the money is spent. The English is about how amounts are written, not how they are used.  
  Proposed fix: <b>이 경로에 있는 이유:</b> 기록된 금액이 달러로 딱 떨어지는지, 비트코인으로 딱 떨어지는지 살펴봅니다.
- **F6** (critical, segment 30): “어떻게 반올림되어 있는지” suggests that the chain reveals an actual rounding operation. In context, what can be observed is which units the recorded amounts come out round in, not whether or how someone rounded them.  
  Proposed fix: 블록체인에는 기록된 금액이 어떤 단위로 딱 떨어지는지가 나타납니다.
- **F7** (critical, segment 32): “비트코인의 주요 단위” drops the restriction to Bitcoin's main round units. The comparison is not with roundness in Bitcoin's principal units generally.  
  Proposed fix: 비트코인 네트워크에 기록된 소액은 이제 비트코인에서 딱 떨어지는 금액의 기준이 되는 주요 단위에 맞는 경우보다 달러로 딱 떨어지는 경우가 더 많습니다. 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.
- **F8** (critical, segment 38): “블록이 느리게 나오면” drops the comparative in “blocks come slower,” making the title sound as though it refers to an absolute condition of slow block production.  
  Proposed fix: [비트코인 블록이 더 느리게 나오면 수수료가 오른다]
- **F9** (critical, segment 39): “가장 저렴한 트랜잭션이 가장 크게 움직였습니다” suggests that the transactions themselves moved. The quantity that rose most was their fee rate, as segment 40 makes clear.  
  Proposed fix: 2016년부터 2024년까지, 블록이 10% 더 느리게 나올 때 일반적인 수수료율은 약 36% 더 높았고, 가장 저렴한 트랜잭션의 수수료율이 가장 크게 올랐습니다.
- **F10** (critical, segment 41): “풀이 공간을 절대 보류하지 않는다” obscures what the study cannot rule out: mining pools deliberately leaving block space unused. “공간을 보류하다” does not convey that action clearly.  
  Proposed fix: <b>보여 주지 않는 것:</b> 채굴 풀이 블록 공간을 일부러 비워 두는 일이 전혀 없음을 이 연구로 보여 줄 수는 없습니다. 한 채굴 풀만 그렇게 하더라도 그 영향이 이 집계에 반드시 드러나는 것은 아닙니다.
- **F11** (major, segment 48): “규칙을 비틀면 보상이 있을 때” leaves out that the incentive comes from the rules themselves. “규칙을 비틀다” can also suggest changing the rules rather than bending them for advantage.  
  Proposed fix: 비트코인의 규칙은 서로 경쟁하는 익명의 채굴자들에게 규칙을 지키도록 요구합니다. 규칙 자체가 편법을 쓰는 채굴자에게 보상이 돌아가게 한다면, 채굴자들은 편법을 쓸까요?
- **F12** (major, segment 49): “채굴 재설정” can be read as a reset of mining itself, whereas the title refers to the mining difficulty reset identified in segment 51. “그렇게 한다” also lacks a clear antecedent for the action miners are tempted to take.  
  Proposed fix: [비트코인의 채굴 난이도 재설정은 채굴자에게 이를 악용할 유인을 준다. 채굴자들이 실제로 그렇게 했다는 징후는 없다]
- **F13** (critical, segment 50): “뚜렷하게 느려지지 않았고” describes whether a slowdown was apparent rather than whether it reached a meaningful size. “기록된 시간도 거의 밀리지 않았습니다” suggests that times barely ran late, rather than that recorded timestamps were barely shifted.  
  Proposed fix: 2009년 이후의 두 주 단위 기간 235개를 살펴본 결과, 채굴자들이 함께 그렇게 했다는 징후는 찾지 못했습니다. 재설정 전에 블록 생성 속도가 의미 있는 수준으로 느려지지 않았고, 기록된 타임스탬프의 조정 폭도 미미했습니다.
- **F14** (major, segment 51): “난이도 재설정을 비틀었는지” is an unclear calque that can suggest altering the reset rule itself. The study tests whether miners acted together to manipulate the reset.  
  Proposed fix: <b>이 경로에 있는 이유:</b> 채굴자들이 협력해 두 주마다 이루어지는 난이도 재설정을 조작했는지 검정합니다.
- **F15** (critical, segment 53): “블록이 느리게 나오면” drops the comparative in “blocks come slower,” making the title sound as though it refers to an absolute condition of slow block production.  
  Proposed fix: [비트코인 블록이 더 느리게 나오면 수수료가 오른다]
- **F16** (critical, segment 54): “가장 저렴한 트랜잭션이 가장 크게 움직였습니다” suggests that the transactions themselves moved. The quantity that rose most was their fee rate, as segment 40 makes clear.  
  Proposed fix: 2016년부터 2024년까지, 블록이 10% 더 느리게 나올 때 일반적인 수수료율은 약 36% 더 높았고, 가장 저렴한 트랜잭션의 수수료율이 가장 크게 올랐습니다.
- **F17** (critical, segment 56): “풀이 공간을 절대 보류하지 않는다” obscures what the study cannot rule out: mining pools deliberately leaving block space unused. “공간을 보류하다” does not convey that action clearly.  
  Proposed fix: <b>보여 주지 않는 것:</b> 채굴 풀이 블록 공간을 일부러 비워 두는 일이 전혀 없음을 이 연구로 보여 줄 수는 없습니다. 한 채굴 풀만 그렇게 하더라도 그 영향이 이 집계에 반드시 드러나는 것은 아닙니다.
- **F18** (major, segment 59): “경로가 늘어납니다” is likely to be read as an increase in the number of paths. The English says an existing path grows as studies are added to it.  
  Proposed fix: 새 연구가 발표되면 해당 경로에 그 연구가 추가됩니다.

## Could not verify

Nothing listed.

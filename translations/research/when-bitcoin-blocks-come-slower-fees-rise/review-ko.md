# Translation review: /ko/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `40c73a6749911b1b8e6bde30d80c6074b64ba3c106cc0c6ff92bbe11eaba2970`; 32652 tokens in, 8855 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to clarify what the chart values measure, distinguish miners leaving space unused from a claim about their intent, and make several standalone texts clear without the article around them.

## Findings

- **F1** (major, segment 2): “블록 포화와 풀 집중도의 영향은 미해결입니다” leaves standalone readers to guess what “풀” means and what question about block fullness remains open.  
  Proposed fix: 2016~2024년 비트코인 수수료율은 블록이 더 느리게 생성됐을 때 올랐고, 더 빠르게 생성됐을 때 내렸습니다. 수수료율이 낮은 트랜잭션에서 변화가 가장 컸습니다. 블록이 더 꽉 찼을 때나 소수의 마이닝 풀에 채굴이 집중됐을 때 이 반응이 더 강했는지는 결론이 나지 않았습니다.
- **F2** (critical, segment 14): “블록 공간을 일부러 덜 제공할” explicitly adds intent to the behavior the study cannot rule out, immediately after saying it cannot determine intent.  
  Proposed fix: <b>의도가 아니라 행동:</b> 이 연구로는 어떤 채굴자가 무슨 의도를 가졌는지 알 수 없으며, 개별 마이닝 풀이 사용 가능한 블록 공간의 일부를 내놓지 않을 가능성도 배제할 수 없습니다.
- **F3** (critical, segment 23): “기간별 범위” can be read as the range of daily counts within each period. The endpoints are for the daily block rates across periods. “목표 144” also leaves the target's unit implicit in the standalone alt text.  
  Proposed fix: 비트코인 블록 공급과 수수료율: 2016~2024년 각 2주 난이도 기간의 하루 평균 블록 수를 하루 144개라는 목표와 비교한 선 그래프입니다. 기간별 하루 평균 블록 수는 약 104~175개였습니다.
- **F4** (critical, segment 25): “기간별 범위” can be read as a range within each period rather than the range of daily block rates across periods. “목표 144” also leaves the target's unit implicit.  
  Proposed fix: 비트코인 블록 공급과 수수료율: 2016~2024년 각 2주 난이도 기간의 하루 평균 블록 수를 하루 144개라는 목표와 비교한 선 그래프입니다. 기간별 하루 평균 블록 수는 약 104~175개였습니다.
- **F5** (major, segment 32): “블록 생성이 느렸을 때” describes blocks as slow rather than slower. In the standalone chart title, this obscures the comparison between periods.  
  Proposed fix: 블록이 더 느리게 생성됐을 때 수수료가 더 높았습니다
- **F6** (major, segment 38): After “하루 블록 수의 변화,” the parenthesis “오른쪽일수록 적음” can mean the change is smaller, rather than that the block count is lower relative to the preceding period.  
  Proposed fix: 가로축: 하루 블록 수의 변화(오른쪽일수록 직전 기간보다 하루 블록 수가 더 적음). 세로축: 수수료율 중앙값의 변화.
- **F7** (major, segment 50): “수수료 시장은 하나의 가격이 아닙니다” reads as saying that a market is not itself a price. The English says that transactions in this market do not all face the same price.  
  Proposed fix: 수수료 시장에서는 트랜잭션마다 내는 수수료율이 다를 수 있습니다.
- **F8** (major, segment 64): “블록 공간 공급을 일부러 줄이는” recasts withholding available space as deliberately cutting supply. That can be confused with slowing block production, the separate source of supply changes measured in the study.  
  Proposed fix: 채굴자가 사용 가능한 블록 공간의 일부를 내놓지 않는 시장에서도 수수료율이 가장 낮은 트랜잭션이 먼저 영향을 받기 때문입니다.
- **F9** (major, segment 69): “블록 포화와 집중도” adds opaque wording to the standalone chart title and can be read as referring to two properties of blocks. The second question is about concentration of mining among pools.  
  Proposed fix: 블록이 얼마나 찼는지와 마이닝 풀 집중도: 두 질문 모두 결론이 나지 않았습니다
- **F10** (major, segment 71): “집중도를 낮게 또는 높게 잡은 경우” leaves standalone readers without the subject of the concentration measure and can suggest two observed concentration levels rather than two ways of assigning blocks to estimate pool concentration.  
  Proposed fix: 비트코인 블록 공급과 수수료율: 평소 수수료 반응에 대한 비율로 변화를 나타낸 점 그래프입니다. 블록이 더 꽉 찬 경우와 마이닝 풀 집중도를 두 가지 방식(하한·상한 시나리오)으로 추정한 경우를 보여 줍니다. 각 추정치의 95% 구간과 -25%에서 +25%까지의 음영 구간이 표시되어 있으며, 어느 구간으로도 해당 질문에 결론을 내릴 수 없었습니다.
- **F11** (major, segment 77): “집중도를 낮게 또는 높게 잡은 경우” leaves standalone readers without the subject of the concentration measure and can suggest two observed concentration levels rather than two ways of assigning blocks to estimate pool concentration.  
  Proposed fix: 비트코인 블록 공급과 수수료율: 평소 수수료 반응에 대한 비율로 변화를 나타낸 점 그래프입니다. 블록이 더 꽉 찬 경우와 마이닝 풀 집중도를 두 가지 방식(하한·상한 시나리오)으로 추정한 경우를 보여 줍니다. 각 추정치의 95% 구간과 -25%에서 +25%까지의 음영 구간이 표시되어 있으며, 어느 구간으로도 해당 질문에 결론을 내릴 수 없었습니다.
- **F12** (major, segment 83): “두 측정이 일치할 것을 요구했습니다” can imply that the two numerical estimates had to match. The rule required the two measures to support the same conclusion, not to give the same number.  
  Proposed fix: 집중도에 대해서는 두 측정 방식이 같은 결론을 뒷받침해야 한다는 규칙을 적용했습니다.
- **F13** (critical, segment 85): “블록 공간 공급을 일부러 줄이는 일이 전혀 없다고 할 수 없습니다” narrows the limitation to intentional supply cuts. The English says the aggregates cannot show that pools never withhold available space, without attributing intent.  
  Proposed fix: 이 결과로는 마이닝 풀이 사용 가능한 블록 공간의 일부를 내놓지 않는 일이 전혀 없다고 할 수 없습니다. 개별 마이닝 풀에서 그런 일이 있더라도 이 집계에 반드시 드러나는 것은 아닙니다.
- **F14** (major, segment 95): “블록 공간 공급을 일부러 줄이면” suggests a deliberate change to overall supply rather than withholding some of the space already available.  
  Proposed fix: 채굴자나 마이닝 풀이 사용 가능한 블록 공간의 일부를 내놓지 않아도 수수료가 오르고 수수료율이 가장 낮은 트랜잭션이 먼저 영향을 받을 수 있습니다.
- **F15** (major, segment 96): “트랜잭션이 대기하는데도 수수료가 오르는지” makes the fee rise sound contrary to the presence of waiting transactions. The English asks whether the fee rise, partly empty blocks and waiting transactions occur at the same time.  
  Proposed fix: 하나는 대기 중인 트랜잭션이 있는데도 블록에 빈 공간이 남아 있는 상황에서 수수료가 오르는지입니다. 이 연구에서는 이를 검정하지 않았습니다.
- **F16** (major, segment 103): “아직 아무도 보지 않은 2027년의 기간으로 검정해도” sounds as though the periods themselves have not been seen. The point is to test on data that have not been examined.  
  Proposed fix: 아직 아무도 살펴보지 않은 2027년의 기간별 데이터로 검정해도, 블록이 더 느리게 생성될 때 수수료가 여전히 오를까요?
- **F17** (major, segment 107): “가장 저렴한 트랜잭션” can be read as transactions with the lowest total fees. The finding concerns the low end of fee rates, not the lowest total transaction costs.  
  Proposed fix: 조사한 기간에는 블록 생성 속도가 느린 상태가 이어졌을 때 수수료율이 더 높았으며, 수수료율이 가장 낮은 트랜잭션에서 그 차이가 가장 컸습니다.
- **F18** (major, segment 114): “블록 공간 공급을 일부러 줄인다” asks whether miners intentionally reduce overall supply rather than whether they withhold some available space. That blurs the distinction between the behavior and intent in the answer.  
  Proposed fix: 이 연구는 채굴자가 사용 가능한 블록 공간의 일부를 내놓지 않는다는 것을 보여 주나요?
- **F19** (major, segment 137): “979,892까지의 블록” does not identify 979,892 as a block height. In this scope summary, a reader could take it to be the number of blocks analyzed.  
  Proposed fix: 모든 완전한 난이도 기간, 블록 높이 979,892까지(2026년 12월)
- **F20** (major, segment 194): “979,892까지의 모든 블록” leaves it unclear whether 979,892 is a block count or the final block height.  
  Proposed fix: 자체 노드에서 동결된 수집 코드로 모은 블록별 통계(블록 높이 979,892까지의 모든 블록)

## Could not verify

Nothing listed.

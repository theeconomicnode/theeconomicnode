# Translation review: /ko/questions/slow-blocks-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ad4b945769a24722f873b4c7decfc791bdcce46eda21381fe26c9886208b1ebb`; 12005 tokens in, 4519 out; about $0.03.

## Verdict

Only after the fixes below. The Korean title does not clearly say that blocks arrived less often, and the results should distinguish the observed 2016–2024 association from a general rule and the single later check from separate yearly checks.

## Findings

- **F1** (major, segment 1): In the standalone title, “블록이 느릴 때” can mean that individual blocks are slow to process rather than that new blocks are added less often.  
  Proposed fix: 비트코인 블록이 뜸하게 추가될 때 수수료가 오릅니까?
- **F2** (major, segment 2): The standalone description leaves “트랜잭션” unexplained and does not say what “공간” refers to. “일반적인 수수료” can also sound like a standard charge rather than the typical fee observed per unit of block space.  
  Proposed fix: 2016년부터 2024년까지 비트코인이 블록(비트코인 거래 기록인 트랜잭션을 묶은 단위)을 더 적게 만들었을 때, 블록 공간 한 단위당 통상적인 수수료가 더 높았습니다. 그 이유는 확정하지 못했습니다.
- **F3** (major, segment 5): The repeated heading “블록이 느릴 때” can refer to slow processing of individual blocks rather than less frequent block arrivals.  
  Proposed fix: 비트코인 블록이 뜸하게 추가될 때 수수료가 오릅니까?
- **F4** (major, segment 6): The first-use gloss “지출(다른 곳으로 옮겨짐)되지 않은” splits the verb and suggests a different destination. The distinction readers need is that a coin was moved, not necessarily used to pay someone.  
  Proposed fix: 코인은 아직 지출되지 않은 비트코인의 개별 조각입니다. 여기서 ‘지출되다’는 코인이 옮겨졌다는 뜻이며, 반드시 누군가에게 지불했다는 뜻은 아닙니다.
- **F5** (critical, segment 8): “하루 블록 수가 10% 적으면” reads as a general if–then rule. The English reports an association observed across two-week periods, not what happens whenever the daily block count is lower.  
  Proposed fix: 두 주 단위로 살펴보았을 때, 하루당 블록 수가 10% 적었던 기간에는 블록 공간 한 단위당 통상적인 수수료가 약 3분의 1 더 높았습니다.
- **F6** (critical, segment 12): “2025년과 2026년을 따로 점검했을 때” can mean that the two years were checked separately. The English describes one check covering both years, separate from the 2016–2024 analysis. The placement also makes “변화” easy to misread as a change from one year to the next rather than the fee difference associated with fewer blocks.  
  Proposed fix: 2025년과 2026년을 대상으로 한 별도의 점검에서는 수수료가 매우 낮았고, 블록이 더 적게 만들어졌을 때의 수수료 변화는 0에 가까웠으며 불확실했습니다.

## Could not verify

- Segment 13: The English does not make clear whether December 15, 2026 dates the cited study or the answer page. The cited study’s Korean title was not supplied for comparison with the bracketed translation.

## Minimal-diff review, 2026-12-28

Segments [8, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The Korean needs to make clear that the 10% comparison is based on daily block counts over two-week periods, and it needs to describe the testing offer and its deliverables accurately.

- **F7** (critical, segment 8): “두 주 기간에서 하루 블록 수가 10% 적었던 때에는” can be read as referring to individual days within a two-week period, rather than comparing daily block counts averaged over two-week periods. “더 높은 것과 함께 나타났습니다” also leaves the relationship between the two measurements unclear.  
  Proposed fix: 두 주 단위로 보면, 하루 평균 블록 수가 10% 적었던 기간에는 블록 공간 단위당 일반적인 수수료가 약 삼분의 일 더 높았습니다.
- **F8** (major, segment 13): “확인해 보고 싶으신가요?” asks whether readers want to check the result themselves, rather than whether they want it tested. “데이터를 다르게 나눈 방식” also limits a different cut of the data to a different way of partitioning it.  
  Proposed fix: 기간이나 데이터를 살펴보는 기준을 바꿔도 같은 관계가 나타나는지 점검해 드릴까요?
- **F9** (major, segment 14): “비트코인의 공개 블록체인에 대해” makes the blockchain the topic of the analysis. The English identifies the public blockchain as the source of the data used to answer each question.  
  Proposed fix: 비트코인의 공개 블록체인 데이터를 바탕으로 분석마다 질문 하나를 다룹니다.
- **F10** (major, segment 14): “짧은 방법 설명” promises a brief explanation but does not identify the methods note as a distinct deliverable. The glossary term is “방법론 노트”.  
  Proposed fix: 짧은 방법론 노트, 데이터, 코드를 함께 드립니다.

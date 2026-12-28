# Translation review: /ko/questions/multisig-by-coin-size/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d022d42b885eb3f1a050a51993f153a4afbe4ed8b658a89d959f61e5922a1e5d`; 12012 tokens in, 6294 out; about $0.04.

## Verdict

Only after the fixes below. The translation can make relative frequencies sound like raw counts, blurs what the hypothetical would hide, and turns a study period into a single point in time. The missing end of the description also needs to be recovered from the English before publication.

## Findings

- **F1** (major, segment 1): “멀티시그를 더 자주 쓰나요?” leaves an unexplained term in the standalone title and makes the coins sound like users of a feature. The question is about how often their locks name several keys, not whether several signatures are required.  
  Proposed fix: 금액이 큰 비트코인 코인은 여러 키를 지정하는 방식으로 잠긴 비율이 더 높습니까?
- **F2** (critical, segment 2): “경우가 네 배 넘게 많았습니다” can mean that there were over four times as many cases. The English compares the proportion within each coin-size group.  
  Proposed fix: 2017년부터 2025년까지 비트코인 코인이 여러 키에 동시에 연결되어 잠긴 비율을 비교한 결과, 중간 크기 코인의 비율은 아주 작은 코인에서 관찰된 비율의 네 배를 넘었습니다.
- **F3** (major, segment 2): The translation ends at “이를 가릴 수 있습니다” and omits “This counts,” the start of a sentence about what was counted.  
  Proposed fix: Recover the rest of the English sentence before publication, then add it after “이를 가릴 수 있습니다.” beginning with “이 집계에서는…”. Do not supply a population from context alone.
- **F4** (major, segment 5): “코인이 멀티시그를 더 자주 쓰나요?” makes coins sound like they use a feature and leaves the heading dependent on knowing the term “멀티시그.”  
  Proposed fix: 금액이 큰 비트코인 코인은 여러 키를 지정하는 방식으로 잠긴 비율이 더 높습니까?
- **F5** (critical, segment 8): “경우가 0.01 비트코인 미만 코인보다 네 배 넘게 많았습니다” can be read as a comparison of counts. The finding compares the rates at which the two groups showed locks naming several keys.  
  Proposed fix: 2017년부터 2025년까지 단독으로 지출된 코인 가운데, 금액이 0.1~1 비트코인인 코인에서 여러 키를 지정한 잠금이 나타난 비율은 0.01 비트코인 미만인 코인에서 나타난 비율의 네 배를 넘었습니다.
- **F6** (major, segment 8): “키 하나짜리 지출마다 하나씩 가린다면” can sound as if the newer coin type hides one extra key. The hypothetical is that it hides a lock naming several keys in each spend that shows one key.  
  Proposed fix: 더 새로운 코인 유형이 겉으로 키가 하나만 드러나는 지출마다 여러 키를 지정한 잠금을 하나씩 가린다면, 점 추정치로는 2023년부터 2025년까지의 격차 방향이 뒤집힐 것입니다.
- **F7** (critical, segment 10): “누군가의 재산이 아니며” can mean the coin is not anyone’s property. The limitation is that the amount in one coin does not measure anyone’s wealth. In the next clause, “그것” can also point to the lock rather than the coin.  
  Proposed fix: 코인 하나에 담긴 비트코인 양은 어느 누구의 재산 규모도 나타내지 않으며, 잠금 방식은 그 코인이 얼마나 안전했는지를 나타내는 척도가 아닙니다.
- **F8** (major, segment 12): “큰 보유자” does not say what makes the holders ‘big.’ The English means people with large bitcoin holdings, not people identified from the size of an individual coin.  
  Proposed fix: 비트코인을 많이 보유한 사람이 더 신중하다는 뜻으로 해석하지 마십시오.
- **F9** (critical, segment 12): “특정 시점의 그림” suggests a snapshot at one point in time. The English describes observations limited to the period studied.  
  Proposed fix: 이 발견은 조사 기간에 크기가 다른 코인이 지출될 때 어떤 방식으로 잠겨 있었는지를 보여 줍니다.
- **F10** (major, segment 12): “비트코인 크기로 묶는지” obscures the grouping variable. The comparison is between grouping each coin by the amount of bitcoin it contains and grouping it by its dollar value.  
  Proposed fix: 이 패턴은 각 코인을 그 안에 담긴 비트코인 양으로 분류하는지, 달러 가치로 분류하는지에 따라 달라집니다.
- **F11** (critical, segment 13): Separating the date as “작성했습니다. 2026년 12월 22일.” makes it read as the date the answer was written rather than the date attached to the cited study.  
  Proposed fix: 연구 <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys?</a> [더 큰 비트코인 코인은 키가 더 많은 잠금을 갖나요?](2026년 12월 22일)를 바탕으로 작성했습니다.

## Could not verify

- Segment 2: The English stops at “This counts,” so the population counted and any qualification in the rest of the sentence cannot be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The most consequential issue is in segment 8: the Korean does not make clear what would have to be hidden for the estimated gap to reverse.

- **F12** (major, segment 2): In this standalone description, “중간 크기 비트코인 코인” can suggest physical size rather than the amount of bitcoin, and “여러 키를 지정한 잠금” does not make clear that the keys are signing keys listed in a locking condition.  
  Proposed fix: 2017년부터 2025년까지, 금액이 중간 정도인 비트코인 코인에서는 금액이 아주 작은 코인에서보다 여러 서명 키가 명시된 잠금 조건이 네 배 넘게 자주 나타났습니다.
- **F13** (major, segment 8): “코인을 설명한 것이지 신중한 보유자를 설명한 것이 아닙니다” reads like a contrast between explaining coins and explaining holders. The source is drawing an evidence boundary: the observation describes the coins, not how careful their holders were.  
  Proposed fix: 이 결과가 보여 주는 것은 코인의 특성이지 보유자의 신중함이 아닙니다.
- **F14** (critical, segment 8): “키 하나짜리 지출마다 하나씩 가린다면” leaves “하나씩” without a clear referent and can read as hiding one key per spend. This obscures the assumption behind the reversal of the point estimate.  
  Proposed fix: 더 최근에 나온 유형의 코인에서 키가 하나만 보이는 지출마다 여러 키를 명시한 잠금 조건이 하나씩 숨겨져 있다고 가정하면, 2023년부터 2025년까지의 격차는 점 추정치상 반대 방향으로 나타날 것입니다.
- **F15** (major, segment 14): “비트코인의 공개 블록체인에 대해” makes the blockchain the topic of every analysis rather than the public record used for the analyses.  
  Proposed fix: 공개 비트코인 블록체인의 데이터를 바탕으로 질문 하나를 다루는 분석을 해 드립니다.
- **F16** (major, segment 14): “짧은 방법 설명” sounds like a brief explanation rather than the methods note listed as a deliverable, and it misses the glossary term “방법론 노트”.  
  Proposed fix: 집중 분석은 질문 하나를 명시된 방법 하나로 다루며, 짧은 방법론 노트와 데이터, 코드를 함께 제공합니다.

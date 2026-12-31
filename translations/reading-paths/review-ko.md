# Translation review: /ko/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `cb308fdf38f794eba4c6d5e539f8e927ea87cf24b314b9acea8c73d8a35f2916`; 16919 tokens in, 6885 out; about $0.10.

## Verdict

Only after the fixes below. The Korean text can lead readers to mistake recorded coin movements for payments, misstates the whole-dollar measure, and makes an observed fee association sound more systematic than the English does. Two translated study titles also lose information needed when read on their own.

## Findings

- **F1** (major, segment 2): In the standalone description, “비트코인은 지출될까” reads as a question about paying with bitcoin. The required first-use gloss is missing: a recorded movement need not be a payment.  
  Proposed fix: 처음이신가요? ‘비트코인은 지출되는가(지불 여부와 관계없이 옮겨지는가), 저축되는가?’처럼 돈에 관한 쉬운 질문으로 시작해, 우리 연구가 무엇을 발견했고 무엇을 보여 줄 수 없는지 살펴보세요.
- **F2** (major, segment 8): “비트코인은 지출되는가, 저축되는가?” is the first visible use of “지출” in the page body. Without a gloss, readers can take the question to be about payments rather than coin movements. The same wording appears in the heading at 18 and its cross-references at 36 and 50.  
  Proposed fix: <a href="#spent">비트코인은 지출되는가(지불 여부와 관계없이 옮겨지는가), 저축되는가?</a> Use the same question in the heading at 18 and in the existing links at 36 and 50.
- **F3** (critical, segment 21): “달러로 딱 떨어지는 금액” suggests round dollar figures such as $50. The English counts all whole-dollar amounts, including figures like $47, and compares their frequency with the frequency of round bitcoin amounts.  
  Proposed fix: 2025년에 100달러 미만의 작은 비트코인 코인은 달러로 환산했을 때 센트가 붙지 않는 금액인 경우가 많았지만, 비트코인 단위로 딱 떨어지는 금액인 경우도 그만큼 많았습니다.
- **F4** (critical, segment 24): In the Korean title, “그 기간 동안” removes the explicit 2014–25 scope, “더 많이 지출되었지만” can mean a larger quantity was spent rather than more frequent spending, and “그 정도가 줄었습니다” can mean spending itself fell rather than the gap narrowing.  
  Proposed fix: [2014–25년에는 금액이 큰 비트코인 코인이 작은 코인보다 더 자주 지출됐지만, 최근에는 그 차이가 줄었습니다]
- **F5** (major, segment 30): “그 빈도의 변화가 단지 코인이 오래되었기 때문인지” explicitly makes ageing the proposed cause of a change in spending frequency. The English asks whether the coins simply got older without stating that causal question outright.  
  Proposed fix: 기존 비트코인이 전체적으로 얼마나 자주 지출되는지 살펴보고, 코인이 그저 예전보다 오래된 것인지 묻습니다.
- **F6** (major, segment 37): The Korean title omits “like $50.” The example tells a reader encountering the title on its own what a round dollar figure means.  
  Proposed fix: [비트코인 금액은 50달러처럼 딱 떨어지는 달러 금액과 일치할까요?]
- **F7** (major, segment 38): “그 옆의 금액” does not clearly identify the benchmark as nearby dollar values, and “더 많이 맞아떨어집니다” does not make clear that the comparison is about how often amounts occur.  
  Proposed fix: 2020년 이후 10,000달러 미만의 비트코인 금액을 달러로 환산하면, 딱 떨어지는 금액이 그보다 조금 크거나 작은 금액보다 더 자주 나타납니다. 같은 범위에서 유로, 엔, 파운드, 위안으로 딱 떨어지는 금액은 훨씬 드뭅니다.
- **F8** (critical, segment 45): “블록이 느릴수록 수수료가 더 높았고” suggests that fees were progressively higher at each slower block pace. “Went with” reports an association, not that graded relationship. The measurement is also the interval between blocks, not the speed of an individual block.  
  Proposed fix: 2016년부터 2024년까지 비트코인 블록이 더 긴 간격을 두고 나왔을 때 수수료가 더 높았고, 가장 낮은 수수료가 가장 많이 올랐습니다.
- **F9** (major, segment 49): “지출할 때마다 수수료를 내지만” introduces an implied person spending and paying. The English attaches the fee to each recorded coin spend, whether or not it was a payment.  
  Proposed fix: <b>이 경로에 있는 이유:</b> 작은 코인이 얼마나 자주 지출되는지 보여 줍니다. 코인이 지출될 때마다 수수료가 들지만, 이 연구는 수수료를 측정하지 않습니다.
- **F10** (major, segment 54): “채굴자들이 함께 속도를 늦출 수 있었습니다” drops the referent of “it.” Read on its own, the Korean title can mean the miners could slow their own work rather than slow the Bitcoin network.  
  Proposed fix: [채굴자들이 함께 움직이면 비트코인 네트워크를 느리게 할 수 있습니다. 실제로 그랬을까요?]
- **F11** (major, segment 55): “블록 시간” can be read as the same thing as “블록에 적힌 시간.” The English distinguishes the intervals between blocks from the times recorded on the blocks.  
  Proposed fix: 비트코인의 두 주 단위 기간 235개를 대상으로 네트워크 전체 평균을 살펴본 결과, 블록이 나오는 간격과 블록에 기록된 시각 어느 쪽에서도 의미 있다고 볼 만큼 큰 패턴은 나타나지 않았습니다.

## Could not verify

- Whether the rendered page uses the Korean tooltip text from segments 13–15 in place of the English title attributes in segment 12.
- Whether the citations and any reused section labels exactly match the titles and headings on the linked study pages, which were not supplied.

## Minimal-diff review, 2026-12-28

Segments [12, 15, 21, 29, 32, 33, 34, 35, 42, 44, 49, 50, 51, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The translation needs to preserve the difference between coin counts and bitcoin amounts, between fees assigned to coins and fees borne by people, and between a modeled result and an observed one.

- **F12** (major, segment 15): “좌우하는가” asks whether rewards and rules determine what happens, rather than whether they influence it.  
  Proposed fix: 보상과 규칙은 비트코인에서 일어나는 일에 영향을 미칠까요?
- **F13** (major, segment 21): “한 간격 크기에서는” is an opaque calque in a standalone summary. It does not make clear that the intervals are the steps used to identify round amounts.  
  Proposed fix: 2025년에 딱 떨어지는 금액을 일정한 간격으로 정해 비교해 보니, 한 간격에서는 달러로 딱 떨어지는 금액이 비트코인으로 딱 떨어지는 금액보다 더 흔했고, 그보다 좁은 간격에서는 덜 흔했습니다.
- **F14** (critical, segment 29): “지출된 양은 더 적었습니다” commits to a smaller absolute amount, while the English leaves open whether “less of the bitcoin that already existed” refers to an amount or a share. In the standalone summary, “작은 코인” should also be identified as pieces of bitcoin, and “지출” should not be read as payment.  
  Proposed fix: 2023–25년에는 작은 비트코인 코인(비트코인의 개별 조각)이 2013–16년에 생성 후 같은 시간이 지난 코인보다 더 자주 지출되었습니다. 여기서 지출은 코인이 옮겨졌다는 뜻으로, 반드시 지불을 뜻하지는 않습니다. 반면 이미 존재하던 비트코인은 2013–16년보다 덜 지출되었습니다. 그 이유는 확정되지 않았습니다.
- **F15** (major, segment 32): “더 큰 비트코인 코인일수록 … 잠금을 쓸까요?” suggests a size-by-size progression and makes the coins users of locks. The title asks whether bigger coins have locks with more keys.  
  Proposed fix: [더 큰 비트코인 코인에는 더 많은 키가 명시된 잠금 조건이 붙어 있을까요?]
- **F16** (critical, segment 33): “단독으로 지출된 중간 크기 코인은 아주 작은 코인보다” can put the spent-alone restriction on the mid-sized group only, changing the denominator of the fourfold comparison. “일부는” can then read as referring to coins rather than to the locks that may be hidden.  
  Proposed fix: 2017–25년에 비트코인에서 단독으로 지출된 코인을 비교하면, 여러 개의 키를 명시한 잠금 조건이 관찰된 비율은 중간 크기 코인에서 아주 작은 코인의 네 배를 넘었습니다. 이런 잠금 조건 중 일부는 보이지 않을 수 있습니다.
- **F17** (major, segment 34): “더 큰 … 코인일수록 … 잠금을 더 자주 쓸까요?” turns the prevalence of a lock type into how often coins use a lock, and suggests a graded relationship across sizes.  
  Proposed fix: 더 큰 비트코인 코인에는 여러 개의 키를 명시한 잠금 조건이 더 흔할까요?
- **F18** (critical, segment 35): “코인의 크기는 누군가의 재산이 아니며” can read as a statement about whether a coin is someone’s property. The limitation is that the amount in one coin does not tell us how wealthy anyone is.  
  Proposed fix: <b>보여 주지 않는 것:</b> 코인 하나에 담긴 금액은 어느 누구의 재산 규모도 나타내지 않으며, 그 코인의 잠금 조건은 그 코인이 얼마나 안전했는지를 나타내는 지표가 아닙니다.
- **F19** (major, segment 42): “바로 옆의 값” is unclear on its own, and “초과분” can be read as surplus money. The comparison is between how often round figures and nearby amounts appeared, not between amounts of money above a threshold.  
  Proposed fix: 2020년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액은 달러로 환산했을 때 딱 떨어지는 금액에서 그에 가까운 금액보다 더 자주 나타났습니다. 유로, 엔, 파운드, 위안으로 딱 떨어지는 금액에서는 주변 금액과의 빈도 차이가 훨씬 작았습니다.
- **F20** (major, segment 49): “트랜잭션 묶음을 더 느리게 추가했을 때” can suggest that adding each batch took longer rather than that batches were added less often. “비율로 가장 크게” also leaves it unclear that the comparison is by percentage increase.  
  Proposed fix: 2016년부터 2024년까지 비트코인에 트랜잭션 묶음이 더 뜸하게 추가됐을 때는 수수료가 더 높은 경향이 있었고, 낮은 수수료의 상승률이 가장 컸습니다.
- **F21** (major, segment 50): “블록이 … 느리게 나온 두 주 기간” obscures that the comparison is between successive two-week periods. “비율로는 싼 쪽” does not clearly identify the low end of the fee-rate range or say that the increase is measured in percentage terms.  
  Proposed fix: <b>이 경로에 있는 이유:</b> 2016년부터 2024년까지 2주 단위로 비교했을 때, 블록이 직전 기간보다 더 뜸하게 나온 기간에는 수수료율이 더 높은 경향이 있었고, 수수료율이 낮은 쪽에서 상승률이 가장 컸음을 보여 줍니다.
- **F22** (critical, segment 51): “공간을 내놓지 않고 쥐고 있지 않다고는” makes the scope of the negation unclear and sounds like holding physical space. The limitation is that the study cannot rule out miners deliberately leaving block space unused.  
  Proposed fix: <b>보여 주지 않는 것:</b> 일부러 블록 공간을 비워 둔 채굴자가 한 명도 없다는 것을 보여 줄 수는 없습니다. 한 집단이 그렇게 했다면 이 합계에는 드러나지 않았을 수 있습니다.
- **F23** (critical, segment 56): “예상보다 많이 지출되었고” can mean that a larger amount of bitcoin was spent; the English counts coins. “아주 작은 부분” also strengthens “a small part.”  
  Proposed fix: 2015년부터 네 해 동안 비트코인에서 기록에 처음 나타난 지 약 한 시간 뒤에 지출된 코인의 수는 예상보다 많았습니다. 2025년에 이르러서는 당시 예상치를 웃돌던 폭이 조금만 남았습니다.
- **F24** (major, segment 57): “6번의 확인” can read as six separate checks by a person or service. The number refers to Bitcoin confirmations counted in blocks.  
  Proposed fix: <b>이 경로에 있는 이유:</b> 다음 질문을 검증합니다. 비트코인 트랜잭션이 확정되려면 지금도 그 트랜잭션이 포함된 블록부터 세어 블록 6개가 필요할까요?
- **F25** (critical, segment 58): “누군가가 한 시간을 기다렸는지” does not explicitly retain “anyone ever waited”: the finding cannot show that even one person ever waited an hour. “이 결과” also replaces the glossary term for “this finding.”  
  Proposed fix: <b>보여 주지 않는 것:</b> 비트코인의 기록에는 사람이 아니라 코인이 나타나므로, 이 발견은 누구라도 한 시간을 기다린 적이 있는지, 또는 지금은 사람들이 더 짧게 기다리는지를 보여 주지 못합니다.
- **F26** (critical, segment 59): “가치보다 훨씬 많은 수수료를 떠안는다” says the fees exceed the value of the coins and implies that coins bear those fees. The finding compares two shares: the share of fees assigned to small coins and their share of bitcoin. The link text also replaces the required English title.  
  Proposed fix: <span class="badge b-study">연구</span> <span class="muted">2026년 12월 24일</span>
<a class="pt" href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [비트코인에서 작은 코인에 배정된 수수료 비중은 그 코인이 전체 비트코인에서 차지하는 비중보다 훨씬 큽니다]
- **F27** (major, segment 60): “검증한 다섯 개 연도” makes the years sound like what was verified, rather than the five years selected for testing. “그 코인들이 보유한” makes coins holders of bitcoin instead of identifying the share of bitcoin contained in them.  
  Proposed fix: 2018–25년 중 분석 대상인 다섯 해를 보면, 비트코인에서 0.01비트코인 미만의 코인에 배정된 수수료 비중은 그 코인에 담긴 비트코인이 전체에서 차지하는 비중의 약 60배에서 140배였습니다.
- **F28** (critical, segment 61): “자기 비중보다 더 많은 수수료를 떠안을까요?” does not say what the comparison share is and asks who bears the fees rather than how much of the fee total is assigned to those coins.  
  Proposed fix: 비트코인에서 0.01비트코인 미만의 코인에 배정되는 수수료 비중은 그 코인에 담긴 비트코인이 전체에서 차지하는 비중보다 클까요?
- **F29** (major, segment 63): The link text replaces the required English title. The translated title also reduces “tiny” to “작은” and uses “코인이 가진 가치” rather than referring to the amount contained in the coins.  
  Proposed fix: <span class="badge b-study">연구</span> <span class="muted">2026년 12월 26일</span>
<a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [새 비트코인 서명을 쓰면 아주 작은 코인에 담긴 금액보다 비용이 더 클까요?]
- **F30** (critical, segment 64): “쓰면 … 듭니다” states the consequence as definite instead of presenting it as what would happen under the model’s assumptions. “수수료 가격” can also sound like a fixed total fee, and “가장 가벼운” leaves the basis for comparing signatures unclear.  
  Proposed fix: 수수료 단가를 하나로 고정한 모델에 따르면, 크기가 가장 작은 새 서명을 쓴다고 가정할 때 비트코인 코인 중 거의 절반은 그 안에 담긴 금액보다 더 많은 수수료가 들 것입니다. 여기에 해당하는 코인은 모두 아주 작습니다.
- **F31** (major, segment 65): “그 코인이 가진 가치” sounds like value owned by the coin or its market value. The comparison is with the bitcoin amount contained in that coin.  
  Proposed fix: 새 비트코인 서명을 쓴다면, 작은 코인을 트랜잭션에 추가하는 데 드는 비용이 그 코인에 담긴 금액보다 더 클까요?
- **F32** (critical, segment 66): “누가 무엇을 할지” shifts hypothetical behavior toward a forecast of who will do what, and “코인을 누가 가졌는지” can refer to past possession rather than ownership. The behavior and fee response are both conditional on using the new signatures.  
  Proposed fix: <b>보여 주지 않는 것:</b> 새 서명을 쓴다면 사람들이 어떻게 행동할지, 코인의 소유자가 누구인지, 또는 새 서명을 쓸 경우 수수료가 어떻게 달라질지는 보여 주지 않습니다.
- **F33** (major, segment 67): “좌우하는가” asks whether rewards and rules determine what happens, a stronger question than whether they influence it.  
  Proposed fix: 보상과 규칙은 비트코인에서 일어나는 일에 영향을 미칠까요?
- **F34** (major, segment 85): “주소” can mean a mailing address or a Bitcoin address. The newsletter’s disclosure concerns email addresses.  
  Proposed fix: 이메일 주소를 판매하는 일은 절대 없습니다.

## Minimal-diff review, 2026-12-28

Segments [15, 29, 33, 34, 35, 42, 49, 51, 56, 57, 58, 59, 60, 61, 64, 66, 67] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to clarify the comparison periods and the starting point for the one-hour measurement, preserve the direction of the currency comparison, and keep the limitations and research questions at the same strength as the English.

- **F35** (critical, segment 29): “2013~16년에 생성 후 같은 시간이 지난 코인” can read as coins created in 2013–16. That is the earlier comparison period for spending frequency, not a restriction on when the coins were created.  
  Proposed fix: 2023–25년에 작은 비트코인 코인(비트코인의 개별 조각)이 지출된 빈도는 2013–16년 당시 생성 후 경과 시간이 같았던 코인의 지출 빈도보다 높았습니다.
- **F36** (critical, segment 42): “주변 금액과의 빈도 차이가 훨씬 작았습니다” says the frequency difference was smaller without specifying its direction. The English compares how much more often round amounts appeared than nearby amounts.  
  Proposed fix: 유로, 엔, 파운드, 위안으로 환산했을 때는 딱 떨어지는 금액이 주변 금액보다 더 자주 나타나는 정도가 훨씬 작았습니다.
- **F37** (major, segment 51): “채굴자가 한 명도” uses a counter for individual people and can read as limiting the caveat to individual miners. The English does not rule out withholding by either individuals or groups.  
  Proposed fix: 채굴자가 블록 공간을 일부러 비워 두는 일이 전혀 없음을 보여 줄 수는 없습니다.
- **F38** (critical, segment 56): “기록에 처음 나타난 지” adds a first-ever appearance condition and can make the one-hour interval sound as if it starts at original issuance. The English times it from the coin’s arrival.  
  Proposed fix: 2015년부터 네 해 동안 비트코인 기록에 들어온 지 약 한 시간 뒤에 지출된 코인의 수는 예상보다 많았습니다.
- **F39** (major, segment 57): “비트코인은 도착하고” reads like a literal delivery to a recipient. The question concerns an arrival in the Bitcoin record, not whether somebody received a payment.  
  Proposed fix: <b>이 경로에 있는 이유:</b> 다음 질문을 검증합니다. 비트코인은 기록에 들어온 지 한 시간 뒤에 유난히 자주 지출되었을까요? 그리고 그 현상은 계속되었을까요?
- **F40** (critical, segment 58): “기다린 적이 있는지” and “더 짧게 기다리는지를” say the finding cannot determine whether either proposition is true. The English specifically says the finding cannot show that anyone did wait an hour or that anyone now waits less.  
  Proposed fix: <b>보여 주지 않는 것:</b> 비트코인의 기록에는 사람이 아니라 코인이 나타나므로, 이 발견으로는 누군가 한 시간을 기다린 적이 있다거나 사람들이 지금은 더 짧게 기다린다는 것을 보여 줄 수 없습니다.
- **F41** (critical, segment 66): “새 서명을 쓴다면” limits the behavior caveat to what people would do after assuming they use the new signature. The English does not make that assumption; the model cannot show what anyone would do, including whether they would use it.  
  Proposed fix: <b>보여 주지 않는 것:</b> 사람들이 어떻게 행동할지, 코인의 소유자가 누구인지, 또는 수수료가 어떻게 달라질지는 보여 주지 않습니다.
- **F42** (major, segment 67): “좌우하는가” asks whether rewards and rules determine what happens, which is stronger than asking whether they shape it. This is the same English question as in segment 15.  
  Proposed fix: 보상과 규칙은 비트코인에서 일어나는 일에 영향을 미칠까요?

## Minimal-diff review, 2026-12-29

Segments [36, 37, 38, 39, 64] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The comparison in segment 37 must describe how often the amounts kept their value, not how many cases there were. The other fixes clarify what recurred, what it means to think in dollars, and what the coin-size threshold measures.

- **F43** (critical, segment 37): “더 많았고 … 더 적었습니다” can be read as comparing absolute counts across the two periods. The English compares how often each kind of value was maintained. “반복 금액” also leaves it unclear what recurred.  
  Proposed fix: 같은 비트코인 주소로 여러 번 들어온 금액을 비교한 결과, 가격 변동을 거치고도 달러 가치가 유지된 경우는 2011–15년보다 2024–26년에 더 잦았고, 비트코인 양이 유지된 경우는 덜 잦았습니다.
- **F44** (major, segment 38): “반복되는 비트코인 금액” can imply that the same amount in bitcoin already recurred. Whether the bitcoin amount stayed the same is one of the things the study tests. “비트코인 수량” also departs from the glossary term “비트코인 양”.  
  Proposed fix: <b>이 경로에 있는 이유:</b> 다음 질문을 검증합니다. 비트코인 가격이 오르내릴 때, 여러 번 들어온 금액은 달러 가치를 유지할까요, 아니면 비트코인 양을 유지할까요?
- **F45** (major, segment 39): “달러로 생각한다” is a literal rendering that does not clearly convey thinking about value in dollar terms.  
  Proposed fix: <b>보여 주지 않는 것:</b> 달러 가치가 유지되었다는 사실만으로는 누군가가 가치를 달러 기준으로 생각한다는 점을 알 수 없습니다.
- **F46** (major, segment 64): Read on its own, “0.01비트코인 미만의 코인” can sound like a reference to other cryptocurrencies worth less than 0.01 bitcoin. The threshold applies to the amount of bitcoin contained in each coin.  
  Proposed fix: Replace “0.01비트코인 미만의 코인” with “하나에 담긴 비트코인 양이 0.01비트코인 미만인 코인”.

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

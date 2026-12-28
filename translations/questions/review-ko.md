# Translation review: /ko/questions/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ae8f120f0bf5c13f08648e331754e9c7b8a932ac4716010700091e4962e2648e`; 14350 tokens in, 7081 out; about $0.05.

## Verdict

Only after the fixes below. The Korean changes several comparisons and leaves some standalone questions open to a materially different reading.

## Findings

- **F1** (major, segment 2): “비트코인을 돈으로 보는 쉬운 질문들” suggests that the questions assume Bitcoin is money and are easy. The English describes plainly worded questions about Bitcoin in its role as money.  
  Proposed fix: 돈으로서의 비트코인에 관해 쉬운 말로 묻습니다. 각 질문에는 우리가 발표한 검증만을 근거로 답하며, 연구에서 무엇을 발견했는지와 그 결과만으로는 어떤 결론을 내릴 수 없는지를 함께 설명합니다.
- **F2** (major, segment 5): “직접 발표한 검증” says that the project published the tests itself, but not that it conducted them. The English limits the answers to tests the project both conducted and published.  
  Proposed fix: 우리는 비트코인 블록체인을 대상으로 직접 수행하고 발표한 검증만을 근거로 답합니다.
- **F3** (critical, segment 9): “큰 비트코인 단위” and “작은 단위” can be read as different denominations. The finding compares round dollar amounts with amounts that fall exactly on Bitcoin increments, and changes when those increments are smaller.  
  Proposed fix: 블록체인은 가격이 어떤 단위로 매겨졌는지 말해 주지 못합니다. 약한 단서만 있습니다. 2025년 100달러 미만 금액 가운데 달러로 딱 떨어지는 금액은 비트코인으로 표시했을 때 큰 간격의 배수에 딱 맞는 금액보다 더 흔했습니다. 비트코인 금액을 더 작은 간격으로 비교했을 때는 그렇지 않았습니다.
- **F4** (major, segment 12): “덜 지출되나요?” can be read as asking about purchases or payments. This is the first use of the term on the page, and the standalone question does not explain that it means movement on the blockchain.  
  Proposed fix: <a href="/questions/bitcoin-spent-less/">비트코인은 예전보다 덜 지출되나요? (여기서 ‘지출’은 블록체인에서 옮겨졌다는 뜻이며, 반드시 지급이나 결제를 뜻하지는 않습니다.)</a>
- **F5** (major, segment 13): The first use of “작은 코인” does not say that a coin is a separate piece of bitcoin, not a different currency or one whole bitcoin. The comparison “비율은 2016년부터 2017년보다” also leaves the earlier reference share implicit in a way that makes the Korean hard to parse.  
  Proposed fix: 작은 비트코인 코인(비트코인이 적게 담긴 개별 조각)은 최근에 2013년부터 2016년까지 같은 나이였던 작은 코인보다 조금 더 자주 지출되었습니다. 그러나 해마다 지출된 비트코인이 그해 존재하던 비트코인 전체에서 차지한 비율은 2016년부터 2017년까지의 지출 비율보다 낮았습니다.
- **F6** (major, segment 20): “블록이 느릴 때” can suggest that individual blocks take longer to process. The standalone question is about blocks being produced less frequently.  
  Proposed fix: <a href="/questions/slow-blocks-fees/">비트코인 블록이 뜸하게 생성될 때 수수료가 오르나요?</a>
- **F7** (major, segment 21): “공간 단위당 일반적인 수수료” leaves the denominator unclear in Korean. This is the typical fee per unit of space in a block, not the typical total fee.  
  Proposed fix: 2016년부터 2024년까지 비트코인 블록(트랜잭션 묶음)이 더 적게 생성됐을 때는 블록 공간 한 단위를 사용하는 데 드는 수수료의 일반적인 수준이 더 높았습니다. 그 이유는 확정하지 못했습니다.
- **F8** (major, segment 24): “난이도 조정을 이용하나요?” can mean ordinary use of the adjustment. “Game” asks whether miners try to turn it to their own advantage.  
  Proposed fix: <a href="/questions/miners-difficulty-clock/">비트코인 채굴자들은 난이도 조정 결과가 자신들에게 유리해지도록 편법을 쓰나요?</a>
- **F9** (major, segment 28): “여섯 번의 확인” can sound like six separate checks. A standalone reader needs to know that Bitcoin confirmations are counted in blocks, starting with the block that includes the transaction.  
  Proposed fix: <a href="/questions/six-confirmations/">사람들은 비트코인 트랜잭션이 담긴 블록부터 세어 블록이 여섯 개 쌓일 때까지 기다리나요?</a>
- **F10** (critical, segment 29): “도착하기 직전이나 직후보다” compares the one-hour mark with times around arrival. The English compares it with times just before and after the one-hour mark.  
  Proposed fix: 블록체인은 누군가가 기다렸는지 보여 주지 못합니다. 2015년부터 2018년까지는 비트코인 코인이 도착하고 약 한 시간(블록 여섯 개에서 일곱 개)이 지났을 때 지출된 코인이 그 시점보다 조금 일찍 또는 늦게 지출된 코인보다 더 많았습니다. 이후 이 차이는 대부분 사라졌습니다. 센 것은 사람이 아니라 코인입니다.
- **F11** (critical, segment 33): “유로, 엔, 파운드, 위안은 훨씬 적었습니다” can be read as saying those currencies had fewer round amounts outright or were used less. The finding is that their excess of round amounts over the nearby-amount comparison was much smaller.  
  Proposed fix: 유로, 엔, 파운드, 위안으로 따졌을 때는 딱 떨어지는 금액이 주변 금액을 기준으로 예상한 것보다 더 많이 나타난 정도가 훨씬 작았습니다. 이 비교는 통화별 사용 빈도의 순위를 보여 주지 않습니다.
- **F12** (major, segment 36): The standalone question leaves “멀티시그” unexplained, and “코인이 … 쓰나요?” can obscure that the question is about how the coins are locked.  
  Proposed fix: <a href="/questions/multisig-by-coin-size/">금액이 큰 비트코인 코인에는 여러 키를 쓰는 다중 서명 방식이 더 자주 적용되나요?</a>
- **F13** (critical, segment 37): “경우가 네 배 넘게 많았습니다” suggests a ratio of raw case counts. The English compares the proportions of coins locked to several keys within the two size groups.  
  Proposed fix: 2017년부터 2025년까지, 중간 크기 코인 중 여러 개의 키에 동시에 묶인 코인의 비율은 아주 작은 코인에서 나타난 비율의 네 배를 넘었습니다.
- **F14** (major, segment 47): “비트코인 지갑이 움직이면” leaves the standalone reader to guess what actually moved. The question concerns bitcoin moving from the old wallet, not the wallet itself being moved.  
  Proposed fix: <span>오래된 비트코인 지갑에 있던 비트코인이 옮겨지면 누군가 비트코인을 팔고 있다는 뜻인가요?</span><span class="qst qst-in-progress">검증 진행 중</span>
- **F15** (major, segment 48): “반감기” on its own can read as a half-life rather than an event, and the standalone question gives a general reader no way to tell what is halved.  
  Proposed fix: <span>새로 발행되는 비트코인으로 받는 채굴 보상이 절반으로 줄어드는 반감기 이후, 수수료로 비트코인의 보안 비용을 충당할 수 있나요?</span><span class="qst qst-planned">계획됨</span>

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [17, 37, 44, 45, 55, 56] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The comparison in segment 17 needs an unambiguous ratio, segment 45 needs to distinguish a fixed fee rate from a fixed total fee, and several questions and answers need clearer wording to preserve what the English asks or measures.

- **F16** (critical, segment 17): “100 비트코인 이상 코인” does not clearly attach the threshold to the amount in each coin. “약 39배 더 자주” also leaves room to read 39 as an increase rather than the ratio of the two frequencies.  
  Proposed fix: 열두 해 동안 100 비트코인 이상이 담긴 코인 속 비트코인의 지출 빈도는 가장 작은 코인 속 비트코인의 지출 빈도의 약 39배였습니다.
- **F17** (major, segment 37): “여러 개의 키를 지정한 잠금” can read as a locked state or a locking action. The study counted how often coins showed a locking condition that specified several keys.  
  Proposed fix: 2017년부터 2025년까지 중간 크기 코인에서 여러 개의 키를 지정하는 잠금 조건이 나타난 비율은 아주 작은 코인에서의 비율의 네 배를 넘었습니다.
- **F18** (major, segment 44): “양자 내성 업그레이드” is unexplained specialist shorthand in a standalone question, and “코인을 쓰기에” can suggest making purchases rather than moving coins.  
  Proposed fix: <a href="/questions/new-signatures-small-coins/">양자 컴퓨터에 대비해 비트코인을 업그레이드하면 작은 비트코인 코인을 지출하는 데(즉, 옮기는 데) 비용이 너무 많이 들까요?</a>
- **F19** (critical, segment 45): “고정된 수수료 가격” can be read as a fixed total fee rather than a fixed fee rate. That changes the model assumption behind the finding. “가장 가벼운 서명” also leaves unclear that the comparison is by signature size.  
  Proposed fix: 수수료율을 고정한 모델에서 크기가 가장 작은 서명을 적용하면, 비트코인 코인의 거의 절반에서 코인을 옮기는 데 드는 수수료가 그 코인에 담긴 금액보다 큽니다. 이 코인들은 모두 아주 작습니다.
- **F20** (major, segment 55): “비트코인을 끌어올릴까요?” leaves open what is supposed to rise. In the English, “push bitcoin up” means raise its price.  
  Proposed fix: <span>연준의 금리 인하가 비트코인 가격을 끌어올릴까요?</span><span class="qst qst-out-of-scope">우리는 이 주제를 연구하지 않음</span>
- **F21** (major, segment 56): “목표 가격” leaves out that the target is already set; the English asks whether bitcoin will reach a predetermined price, not just any price target.  
  Proposed fix: <span>비트코인이 올해 미리 정해 둔 목표 가격에 도달할까요?</span><span class="qst qst-out-of-scope">우리는 이 주제를 연구하지 않음</span>

# Translation review: /ko/media-kit/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ccfdd68da5f67e494ea018d9f7fc2c7e93d191b40b01ed5673af39425d45a9e0`; 37044 tokens in, 19220 out; about $0.13.

## Verdict

Only after the fixes below. Several findings and chart descriptions obscure what was measured, change the scope of a comparison, or make an observed association sound like a rule. The Korean also needs to preserve the stated limits on ownership, fee attribution and price commentary, and to translate the reuse links without adding unrelated study titles.

## Findings

- **F1** (critical, segment 2): “그 단서” reads as clues rather than qualifications on the findings. “언론 연락처” can mean contact details for the press, not the project's contact for media inquiries.  
  Proposed fix: 기자와 글을 쓰는 분을 위한 자료입니다. 비트코인 경제에 관한 주요 발견과 이를 해석할 때 유의할 점, 무료로 사용할 수 있는 차트, 출처 표시 및 인용 방법, 언론 문의 연락처를 제공합니다.
- **F2** (critical, segment 12): “가치보다 훨씬 많은 수수료를 담습니다” can say that the fees exceed the coins' value in absolute terms. The comparison is between the share of fees and the share of bitcoin. This is also the first use of “코인” on the page, without the required gloss.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [비트코인에서 작은 코인(비트코인의 개별 조각)에 배정된 수수료 비중은 이 코인들이 전체 비트코인에서 차지하는 비중보다 훨씬 높았습니다]
- **F3** (critical, segment 15): “검증한 다섯 해(2018~25) 동안” can make the full span sound like a continuous five-year observation period, and “검증한” suggests validation rather than identifying the years examined.  
  Proposed fix: 비트코인에서 2018–25년 중 분석한 다섯 해에, 0.01 비트코인 미만인 코인에 배정된 수수료 비중은 이 코인들이 전체 비트코인에서 차지한 비중의 약 60~140배였습니다.
- **F4** (critical, segment 16): “검증한 다섯 해(2018~25) 동안” blurs the distinction between the five years examined and the wider 2018–25 span, and suggests validation.  
  Proposed fix: <b>발견.</b> 비트코인에서 2018–25년 중 분석한 다섯 해에, 0.01 비트코인 미만인 코인에 배정된 수수료 비중은 이 코인들이 전체 비트코인에서 차지한 비중의 약 60~140배였습니다.
- **F5** (critical, segment 17): “작은 코인을 누가 가졌는지” shifts current ownership to past possession, and the ending “-지입니다” does not clearly state that the finding shows neither ownership nor who bore the fees.  
  Proposed fix: <b>보여 주지 않는 것.</b> 이 결과는 작은 코인의 소유자가 누구인지도, 수수료를 누가 부담했는지도 보여 주지 않습니다.
- **F6** (major, segment 18): The four navigation labels remain in English, and the added “[비트코인에서 작은 코인은 가치보다 훨씬 많은 수수료를 담습니다]” is not part of this segment.  
  Proposed fix: Keep the four anchors and their URLs unchanged. Use “연구 읽기”, “재사용 자료 모음”, “주요 사실 파일”, and “데이터” as the anchor labels, respectively. Delete the appended bracketed title.
- **F7** (critical, segment 19): In “코인이 차지한 비중은 … 수수료의 약 12%에서 57%를 담았습니다”, the grammatical subject of the fee clause is a share of bitcoin. The chart instead compares two separate shares for the same group of coins.  
  Proposed fix: 비트코인에서 2015년부터 2026년 12월 20일까지 매년, 0.01 비트코인 미만인 코인이 전체 비트코인에서 차지한 비중은 반 퍼센트 미만이었지만, 이 코인에 배정된 수수료는 전체 수수료의 약 12%에서 57%였습니다. 코인은 소유자가 아닙니다.
- **F8** (critical, segment 20): “코인이 차지한 비중은 … 수수료의 약 12%에서 57%를 담았습니다” makes the bitcoin share the subject of the fee clause, obscuring the two denominators.  
  Proposed fix: 비트코인에서 2015년부터 2026년 12월 20일까지 매년, 0.01 비트코인 미만인 코인이 전체 비트코인에서 차지한 비중은 반 퍼센트 미만이었지만, 이 코인에 배정된 수수료는 전체 수수료의 약 12%에서 57%였습니다. 코인은 소유자가 아닙니다.
- **F9** (critical, segment 22): “더 큰 코인이 … 더 큰 몫을 가져갑니다” sounds as though the coins collect fees. “코인이 담은 … 수수료 전체의 비중” also obscures that the chart shows a share of all fees attributed to the group.  
  Proposed fix: 2015년부터 2026년 12월 20일까지 해마다, 비트코인 전체 수수료 중 0.01 비트코인 미만인 코인에 배정된 비중과 전체 비트코인 중 이 코인들이 차지한 비중을 보여 줍니다. 코인의 금액이 클수록 각 수수료에서 그 코인에 배정되는 몫도 큽니다. 코인은 소유자가 아닙니다.
- **F10** (critical, segment 23): “더 큰 코인이 … 더 큰 몫을 가져갑니다” turns fee attribution into fee collection by coins. “코인이 담은 … 수수료 전체의 비중” obscures the denominator.  
  Proposed fix: 2015년부터 2026년 12월 20일까지 해마다, 비트코인 전체 수수료 중 0.01 비트코인 미만인 코인에 배정된 비중과 전체 비트코인 중 이 코인들이 차지한 비중을 보여 줍니다. 코인의 금액이 클수록 각 수수료에서 그 코인에 배정되는 몫도 큽니다. 코인은 소유자가 아닙니다.
- **F11** (major, segment 25): “지급한 전체, 즉 수수료와 새로 만들어진 코인의 합” does not clearly identify the denominator as the total amount paid to miners, rather than a sum involving a count of coins.  
  Proposed fix: 2015년부터 2025년까지는 해마다, 2026년은 12월 20일까지, 비트코인이 채굴자에게 지급한 전체 보상액에서 트랜잭션 수수료가 차지한 비중을 보여 줍니다. 전체 보상액은 수수료와 새로 생성된 코인에 담긴 비트코인 양을 합한 것입니다.
- **F12** (major, segment 26): “수수료와 새로 만들어진 코인의 합” leaves the denominator unclear: the chart compares the fee amount with the total amount paid, not with a coin count.  
  Proposed fix: 2015년부터 2025년까지는 해마다, 2026년은 12월 20일까지, 비트코인이 채굴자에게 지급한 전체 보상액에서 트랜잭션 수수료가 차지한 비중을 보여 줍니다. 전체 보상액은 수수료와 새로 생성된 코인에 담긴 비트코인 양을 합한 것입니다.
- **F13** (major, segment 32): “키가 더 많은 잠금을 갖나요?” is hard to parse as a standalone title and does not make clear that the lock is a condition on moving the coin.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys?</a> [금액이 더 큰 비트코인 코인은 옮길 때 적용되는 잠금 조건에 더 많은 키가 명시되어 있나요?]
- **F14** (major, segment 35): “단독으로 지출…된 중간 크기 코인” makes the restriction to coins spent alone sound as if it applies only to the mid-sized group. “잠금을 … 보였으며, 일부는” also leaves unclear what was observed and what may be hidden.  
  Proposed fix: 2017–25년에 비트코인에서 단독으로 지출된(다른 코인과 함께가 아니라 따로 옮겨진) 코인을 비교했습니다. 여러 키가 명시된 잠금 조건은 중간 크기 코인에서 아주 작은 코인보다 네 배 넘는 빈도로 나타났습니다. 일부 잠금 조건은 드러나지 않았을 수 있습니다.
- **F15** (major, segment 36): “단독으로 지출…된 중간 크기 코인” does not clearly put both size groups in the spent-alone sample, and “잠금을 … 보였으며, 일부는” obscures the observed condition and the possible visibility limit.  
  Proposed fix: <b>발견.</b> 2017–25년에 비트코인에서 단독으로 지출된(다른 코인과 함께가 아니라 따로 옮겨진) 코인을 비교했습니다. 여러 키가 명시된 잠금 조건은 중간 크기 코인에서 아주 작은 코인보다 네 배 넘는 빈도로 나타났습니다. 일부 잠금 조건은 드러나지 않았을 수 있습니다.
- **F16** (critical, segment 37): “코인의 크기는 누군가의 재산이 아니며” can mean the coin is not anyone's property. The limitation is that the size of a coin does not represent anyone's wealth.  
  Proposed fix: <b>보여 주지 않는 것.</b> 코인 하나에 담긴 금액은 어느 개인의 재산 규모를 나타내지 않으며, 그 코인의 잠금 조건은 코인이 얼마나 안전했는지를 나타내는 척도가 아닙니다.
- **F17** (major, segment 38): “Read the study”, “Reuse package”, “Facts file”, and “Data” remain untranslated, and an unrelated bracketed study title has been appended.  
  Proposed fix: Keep the anchors and URLs unchanged. Replace the four labels, in order, with “연구 읽기”, “재사용 자료 모음”, “주요 사실 파일”, and “데이터”. Delete the appended bracketed title.
- **F18** (major, segment 39): “여러 키를 지정한 잠금을 보인 비율” can read as coins displaying a lock, rather than the proportion for which a locking condition listing several keys was visible.  
  Proposed fix: 세 기간마다 막대가 두 개씩 있습니다. 여러 키가 명시된 잠금 조건이 나타난 비율은 아주 작은 코인에서 5.0%, 4.1%, 0.5%, 중간 크기 코인에서 21.0%, 23.7%, 11.1%입니다. 마지막 기간에는 일부 잠금 조건이 가려져 있습니다.
- **F19** (major, segment 40): “잠금을 드물게 보였습니다” obscures the observed condition, and “일부를” lacks a clear referent in the standalone caption.  
  Proposed fix: 비트코인에서 아주 작은 코인에는 여러 키가 명시된 잠금 조건이 드물게 나타났습니다. 2017년부터 2025년까지 중간 크기 코인에서는 이런 조건이 네 배 넘는 빈도로 나타났습니다. 더 새로운 형식에서는 일부 잠금 조건이 드러나지 않을 수 있습니다.
- **F20** (major, segment 46): In the standalone title, “지출되었나요?” can ask whether bitcoin was used to make purchases, rather than whether it moved.  
  Proposed fix: <a href="/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/">After an hour, was bitcoin spent more often than usual?</a> [한 시간 뒤에 비트코인이 평소보다 더 자주 지출(이동)되었나요?]
- **F21** (major, segment 48): “100건당” suggests a denominator of events or transactions. The surrounding finding counts coins, not transactions.  
  Proposed fix: 코인 100개당 26개 → 4개
- **F22** (major, segment 49): “도착한 지 … 지출되었고” can suggest receipt by a person followed by a purchase. “그 솟아오름의 작은 일부” does not clearly refer to the excess over the expected coin count.  
  Proposed fix: 2015년부터 네 해 동안 비트코인 기록에 처음 나타난 지 약 한 시간 뒤에 옮겨진 코인은 예상보다 많았습니다. 2025년에 이르러서는 그 초과분이 조금만 남았습니다.
- **F23** (major, segment 50): “도착한 지 … 지출되었고” can suggest receipt followed by a purchase, and “그 솟아오름” does not name the measured excess.  
  Proposed fix: <b>발견.</b> 2015년부터 네 해 동안 비트코인 기록에 처음 나타난 지 약 한 시간 뒤에 옮겨진 코인은 예상보다 많았습니다. 2025년에 이르러서는 그 초과분이 조금만 남았습니다.
- **F24** (critical, segment 51): “지금은 덜 기다리는지” can mean waiting less often. The limitation concerns how long people waited, including whether anyone ever waited an hour.  
  Proposed fix: <b>보여 주지 않는 것.</b> 비트코인의 기록이 보여 주는 것은 사람이 아니라 코인입니다. 따라서 이 발견은 누군가가 한 시간을 기다린 적이 있는지, 지금은 기다리는 시간이 더 짧은지 보여 줄 수 없습니다.
- **F25** (major, segment 52): The four navigation labels remain in English, and the bracketed title is not in the source segment.  
  Proposed fix: Keep the anchors and URLs unchanged. Replace the four labels, in order, with “연구 읽기”, “재사용 자료 모음”, “주요 사실 파일”, and “데이터”. Delete the appended bracketed title.
- **F26** (major, segment 53): “도착한 지 한 시간 뒤에 지출된 코인” can be read as coins paid out an hour after someone received them. The alt text should identify the timing of the recorded movement without implying a recipient or purchase.  
  Proposed fix: 막대는 2015년부터 2025년까지 해마다 하나씩 있습니다. 막대가 높을수록 비트코인 기록에 처음 나타난 지 한 시간 뒤에 옮겨진 코인이 그 직전이나 직후보다 훨씬 많았다는 뜻입니다. 처음 네 막대는 높고 마지막 세 막대는 매우 낮아, 그 차이가 대부분 사라졌음을 보여 줍니다.
- **F27** (major, segment 54): “도착한 지 … 지출된” leaves the start of the timing unclear and can make the standalone caption sound like it tracks purchases after receipt.  
  Proposed fix: 2015년부터 2018년까지는 비트코인 기록에 처음 나타난 지 약 한 시간 뒤에 옮겨진 코인이 그 시점 직전이나 직후보다 많았습니다. 몇 해 뒤에는 그 차이가 대부분 사라졌습니다.
- **F28** (critical, segment 56): “지출이 늘곤 했습니다” can describe an increase in money spent, not the increase in the number of coins moved at that age. The last sentence also leaves the thing that is “더 낮습니다” unnamed.  
  Proposed fix: 예전에는 비트코인 기록에 처음 나타난 지 한 시간 뒤에 옮겨지는 코인 수가 늘곤 했습니다. 월별 추이를 나타낸 선은 이 증가분이 2015년부터 줄어 거의 남지 않게 된 모습을 보여 줍니다. 파선으로 표시된 2018년 11월 이후에는 증가분이 대체로 더 작았습니다.
- **F29** (critical, segment 57): “사라졌으며” states that the excess disappeared, whereas “faded” says it diminished. “가장 잘 맞는 단일 하락 지점” also obscures that November 2018 is the best fit when modeling the change as one step down.  
  Proposed fix: 월별로 보면, 비트코인에서 생성된 지 블록 여섯에서 일곱 개가 지난 코인이 예상보다 많이 옮겨지는 현상은 2015년부터 2026년까지 약해졌습니다. 이 초과분이 한 번에 줄어드는 형태로 자료에 맞춰 보면, 가장 잘 들어맞는 시점은 2018년 11월이었습니다.
- **F30** (major, segment 63): The Korean title omits “like $50”, the concrete example that explains what “딱 떨어지는 달러 금액” means when the title is read on its own.  
  Proposed fix: <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Do Bitcoin amounts match round dollar figures, like $50?</a> [비트코인 금액은 $50처럼 딱 떨어지는 달러 금액과 일치하나요?]
- **F31** (major, segment 65): “달러는 분명히 찾았습니다” reads as finding the currency itself, not finding a clear excess of bitcoin amounts at round dollar values.  
  Proposed fix: 비트코인 금액이 딱 떨어지는 달러 금액에 몰리는 현상은 뚜렷했습니다. 10,000달러 미만인 비트코인 금액 100건당, $50처럼 딱 떨어지는 달러 금액에 해당하는 경우가 바로 위아래 금액의 빈도로 예상한 것보다 약 2.7건 더 많았습니다.
- **F32** (major, segment 66): “옆에 있는 금액보다 … 더 많이 놓였으며” does not clearly say that the finding compares frequencies at round dollar values with frequencies at immediately neighboring values.  
  Proposed fix: <b>발견.</b> 2020년 이후 10,000달러 미만인 비트코인 금액은 바로 위아래의 비슷한 금액보다 딱 떨어지는 달러 금액에 더 자주 해당합니다. 딱 떨어지는 유로, 엔, 파운드, 위안 금액에 해당하는 경우는 훨씬 드뭅니다.
- **F33** (major, segment 68): The link labels remain in English, and the bracketed study title is an addition that does not belong to the navigation row.  
  Proposed fix: Keep the anchors and URLs unchanged. Replace the four labels, in order, with “연구 읽기”, “재사용 자료 모음”, “주요 사실 파일”, and “데이터”. Delete the appended bracketed title.
- **F34** (critical, segment 70): “달러의 추가 딱 떨어지는 금액은 유로의 약 13배” can read as comparing monetary amounts. The factor of about 13 compares excess occurrences, and “no extra” does not mean there were no round yen or pound amounts.  
  Proposed fix: 2023년 이후 비트코인 금액이 바로 위아래 금액보다 딱 떨어지는 값에 더 자주 해당한 정도는 달러가 유로의 약 13배였습니다. 엔과 파운드에서는 딱 떨어지는 값이 주변 금액보다 더 자주 나타나지 않았습니다.
- **F35** (major, segment 72): “딱 떨어지는 달러 비트코인 금액” makes it unclear whether the chart is about amounts denominated in dollars or bitcoin amounts that match round figures when expressed in dollars.  
  Proposed fix: 2020년부터 2026년 11월까지 비트코인 금액을 달러로 환산했을 때 딱 떨어지는 금액이 우연히 나올 것으로 예상되는 것보다 얼마나 더 많았는지 보여 주는 막대 차트입니다. 금액대별 100건당 초과분은 3,000달러 미만 2.81건, 3,000달러에서 10,000달러 1.06건, 10,000달러에서 30,000달러 1.18건, 30,000달러 이상 0.04건입니다.
- **F36** (critical, segment 73): “추가로 나타난 딱 떨어지는 달러 금액” can mean additional amounts observed, rather than the excess over what was expected. The 97% applies to that excess, not to all round dollar amounts.  
  Proposed fix: 비트코인 금액이 딱 떨어지는 달러 값에 해당한 경우 중 예상보다 더 많이 나타난 몫은 대부분 소액이었습니다. 그 초과분의 97%가 3,000달러 미만이었습니다.
- **F37** (major, segment 75): “딱 떨어지는 달러 선” and “딱 떨어지는 유로 선” sound as if the lines themselves are round, and the caption never makes clear what the plotted values count.  
  Proposed fix: 2020년부터 2026년 11월까지 10,000달러 미만인 비트코인 금액을 해마다 비교한 차트입니다. 딱 떨어지는 달러 금액의 초과분은 매년 100건당 1.9~3.2건으로 영보다 뚜렷이 높았습니다. 딱 떨어지는 유로 금액의 초과분은 100건당 0.4건 미만이었으며, 2020년부터 2022년까지의 유로 추정치는 신뢰하기에 너무 불안정합니다.
- **F38** (major, segment 76): “금액 … 쪽으로 기울었고” is unclear as a standalone description of the measured comparison: round values occurred more often than nearby values.  
  Proposed fix: 2020년 이후 해마다 10,000달러 미만인 비트코인 금액은 바로 위아래의 비슷한 금액보다 딱 떨어지는 달러 금액에 더 자주 해당했습니다. 딱 떨어지는 유로 금액에서는 그 차이가 훨씬 작았습니다.
- **F39** (major, segment 78): “0.06건이 추가됩니다” sounds as if cases were added to the chart or sample. The invented currencies show the excess that can arise by chance alone.  
  Proposed fix: 2023년부터 2026년 11월까지의 비트코인 금액을 비교한 점 차트입니다. 가상 통화 열여섯 개를 비교한 결과, 우연만으로 나타난 초과분은 100건당 최대 0.06건이었습니다. 유로는 0.19건으로 그보다 훨씬 높았습니다. 위안과 엔은 우연으로 나타나는 범위 안에 있었고, 파운드는 그 범위보다 낮았습니다.
- **F40** (major, segment 79): “유로 금액은 … 가상 통화 16개 모두보다 위” reads as comparing monetary values with currencies, not results from the same test. “체인” also lacks its first-use gloss.  
  Proposed fix: 비트코인 체인(비트코인의 공개 기록)의 금액을 같은 방식으로 비교했을 때, 딱 떨어지는 유로 금액에서 나타난 초과분은 가상 통화 16개 각각에서 나온 초과분보다 컸습니다. 딱 떨어지는 위안, 엔, 파운드 금액에서는 그렇지 않았습니다.
- **F41** (major, segment 85): “함께 속도를 늦출 수 있었습니다” leaves whose speed is at issue unclear in the standalone title. The English pronoun points back to Bitcoin, not to the miners' own speed.  
  Proposed fix: <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they?</a> [비트코인 채굴자들이 함께 움직이면 블록 생성 속도를 늦출 수도 있었습니다. 실제로 그랬을까요?]
- **F42** (critical, segment 88): “기간 중간에서 같은 비교를 뺀 뒤” reverses or obscures the subtraction, and “추세의 2% 이내” does not clearly say the result was within 2% above or below trend in each half.  
  Proposed fix: 채굴자에게 공통된 유인은 두 주마다 되풀이됩니다. 하지만 2009년 12월 이후 분석 대상에 해당한 470개 기간을 보면, 난이도 조정 직전 마지막 날의 관측값이 추세에서 벗어난 정도에서 기간 중간의 관측값에 대해 같은 방식으로 구한 편차를 뺀 결과는, 데이터를 두 절반으로 나누어 보아도 각각 평균적으로 2% 이내였습니다(한쪽은 −0.8%, 다른 쪽은 +1.6%).
- **F43** (critical, segment 89): “블록 시간이나 블록에 적힌 시각” can be read as two names for timestamps. The finding covers two distinct measures: block production timing and the timestamps written on blocks.  
  Proposed fix: <b>발견.</b> 비트코인의 두 주짜리 기간 235개를 네트워크 전체 평균으로 살펴본 결과, 블록이 생성되는 간격과 블록에 기록된 시각 어느 쪽에서도 의미가 있을 만큼 큰 패턴은 나타나지 않았습니다.
- **F44** (major, segment 91): The link labels remain in English and are followed by a bracketed title absent from the source.  
  Proposed fix: Keep the anchors and URLs unchanged. Replace the four labels, in order, with “연구 읽기”, “재사용 자료 모음”, “주요 사실 파일”, and “데이터”. Delete the appended bracketed title.
- **F45** (major, segment 92): “블록은 … 느려졌습니다” does not tell the reader that the slowdown was in how quickly blocks were produced. “끝날 때마다” can also read as a drop in every individual period rather than a pattern described by day-of-period averages.  
  Proposed fix: 블록(비트코인의 지불 묶음)은 두 주짜리 기간의 끝무렵에 조금 더 느리게 생성됐습니다. 평균적으로 14일째의 블록 생성 속도는 평소보다 1.4% 느려 14일 중 가장 느렸습니다. 파선은 차이의 크기를 가늠하기 위한 표시일 뿐입니다.
- **F46** (major, segment 93): “블록은 … 1.4% 느렸습니다” leaves what was 1.4% slower unclear in the standalone caption.  
  Proposed fix: 분석 대상 기간을 평균하면, 두 주짜리 기간의 마지막 날에는 비트코인 블록이 평소보다 1.4% 느리게 생성됐습니다. 5%를 표시한 파선은 차이의 크기를 가늠하기 위한 것입니다.
- **F47** (critical, segment 104): “블록이 10% 느려졌을 때” can describe a change in the blocks themselves. “범위는 21%에서 46%” leaves unclear that this range is for how much higher the median fee rate was, not for the level of the rate.  
  Proposed fix: 2016년부터 2024년까지 블록이 생성되는 속도가 10% 더 느렸을 때 수수료율의 중앙값은 약 36% 더 높았습니다. 수수료율이 더 높았던 정도의 추정 범위는 21%에서 46%였습니다.
- **F48** (critical, segment 105): “느릴수록” asserts a graded relationship: the slower the blocks, the higher the fees. “Went with” reports an association without asserting that gradient.  
  Proposed fix: <b>발견.</b> 2016년부터 2024년까지 블록이 더 느리게 생성됐을 때 수수료는 더 높았습니다. 가장 낮은 수수료에서 차이가 가장 컸습니다.
- **F49** (critical, segment 106): “블록의 공간을 남겨 두는” covers incidental unused space. The limitation concerns miners deliberately holding back space and that behavior possibly not appearing in aggregate figures.  
  Proposed fix: <b>보여 주지 않는 것.</b> 블록 공간 일부를 의도적으로 비워 두는 채굴자가 전혀 없다고는 말할 수 없습니다. 한 집단이 그렇게 했다면 이 집계 수치에는 드러나지 않을 수 있습니다.
- **F50** (major, segment 107): The four link labels remain in English and the appended bracketed title is not part of the navigation row.  
  Proposed fix: Keep the anchors and URLs unchanged. Replace the four labels, in order, with “연구 읽기”, “재사용 자료 모음”, “주요 사실 파일”, and “데이터”. Delete the appended bracketed title.
- **F51** (critical, segment 108): “하루 블록 수가 10% 적으면” reads as a general if–then rule rather than a comparison in the observed data. “공간” also fails to name the block space used as the fee denominator.  
  Proposed fix: 비트코인에서는 트랜잭션 묶음인 블록이 약 십 분마다 하나씩 추가됩니다. 막대는 하루 블록 수가 10% 더 적었던 경우 블록 공간 단위당 수수료의 중앙값이 약 36% 더 높았음을 보여 줍니다.
- **F52** (critical, segment 109): “적으면” turns an observed comparison into a general condition. “공간 단위당” also leaves the unit of space unidentified.  
  Proposed fix: 비트코인에서는 트랜잭션 묶음인 블록이 약 십 분마다 하나씩 추가됩니다. 하루 블록 수가 10% 더 적었던 경우, 블록 공간 단위당 수수료의 중앙값은 약 36% 더 높았습니다.
- **F53** (major, segment 111): “공간 단위당” leaves the fee denominator unspecified, and “더 느린 기간” does not say what the dots show was slower.  
  Proposed fix: 비트코인이 하루에 생성한 블록(트랜잭션 묶음) 수가 더 적었던 두 주짜리 기간 124개 중 78개에서 블록 공간 단위당 수수료의 중앙값이 올랐습니다. 오른쪽에 있는 점일수록 블록 생성 속도가 더 느렸던 기간을 나타냅니다.
- **F54** (major, segment 112): “더 적게 만들 때, 공간 단위당” does not clearly identify the observed periods or which space the fee is measured against.  
  Proposed fix: 비트코인에서 하루에 생성된 트랜잭션 묶음(블록) 수가 더 적었던 두 주짜리 기간 124개 중 78개에서 블록 공간 단위당 수수료의 중앙값이 올랐습니다.
- **F55** (critical, segment 114): “144개의 일정한 블록” makes steadiness a property of the blocks rather than the daily production rate. “두 주 기간이 그보다 … 위와 … 아래” then compares time periods with a block count.  
  Proposed fix: 비트코인의 규칙은 트랜잭션 묶음인 블록이 하루 144개씩 꾸준히 생성되도록 하는 것을 목표로 합니다. 선은 실제 하루 블록 수를 두 주 단위로 살펴보면 목표보다 훨씬 많거나 훨씬 적었던 기간이 있었음을 보여 줍니다.
- **F56** (critical, segment 115): “144개의 일정한 트랜잭션 묶음” can mean uniform batches. “실제 두 주 기간은 그보다 … 벗어났습니다” leaves the number being compared with 144 unclear.  
  Proposed fix: 비트코인의 규칙은 트랜잭션 묶음인 블록이 하루 144개씩 꾸준히 생성되도록 하는 것을 목표로 합니다. 하지만 실제 하루 블록 수를 두 주 단위로 살펴보면 144개를 훨씬 웃돌거나 밑돌았습니다.
- **F57** (major, segment 121): The study title is shown only in English. The glossary requires the English title followed by its Korean translation in square brackets.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25년에는 큰 비트코인 코인이 더 자주 지출(이동)됐지만, 최근에는 그 차이가 줄었습니다]
- **F58** (critical, segment 123): “여덟 가지 크기 전체를 지나는 선” suggests a line that passes through all eight values exactly. The figures come from one line fitted using all eight size groups.  
  Proposed fix: 여덟 가지 코인 크기의 데이터를 모두 사용해 선 하나를 맞추면, 같은 비트코인 양을 기준으로 가장 큰 코인에 담긴 비트코인의 지출 빈도는 가장 작은 코인에 담긴 비트코인의 약 54배(2014–19년), 38배(2020–22년), 6.5배(2023–25년)였습니다.
- **F59** (major, segment 126): “Read the study”, “Reuse package”, “Facts file”, and “Data” have not been translated.  
  Proposed fix: Keep the anchors and URLs unchanged. Replace the four labels, in order, with “연구 읽기”, “재사용 자료 모음”, “주요 사실 파일”, and “데이터”.
- **F60** (major, segment 133): “큰 코인과 작은 코인은 … 훨씬 가깝습니다” can refer to their physical or monetary size. What moved closer was their annual spending frequency.  
  Proposed fix: 세 기간에 걸쳐 여덟 가지 크기의 코인이 각각 한 해에 얼마나 자주 지출(이동)됐는지 보여 주는 점 차트입니다. 2023–25년에는 큰 코인과 작은 코인의 연간 지출 빈도 차이가 훨씬 작았습니다.
- **F61** (critical, segment 136): “한곳으로 모입니다” suggests the lines meet; the rates move closer but remain distinct. “각 코인 크기가 담긴 비트코인당” also obscures normalization by the amount of bitcoin in each size group.  
  Proposed fix: 세 기간에 걸쳐 코인 크기별 연간 지출(이동) 빈도를 각 그룹에 담긴 비트코인 양을 기준으로 비교한 차트입니다. 100 비트코인 이상인 코인은 43.7, 74.4, 16.8이고, 가장 작은 코인은 0.66, 0.65, 1.95입니다. 2023–25년에는 두 선의 간격이 줄어듭니다.
- **F62** (major, segment 139): “큰 코인 전체 지출” can mean expenditure by the coins. The chart attributes a share of the recorded movement in the large-coin group to its largest subgroup.  
  Proposed fix: 막대 세 개가 세 기간을 비교합니다. 2020–22년에는 큰 코인 그룹에서 지출된 몫, 즉 옮겨진 몫의 절반 넘게가 가장 큰 코인에서 나왔습니다. 나머지 두 기간에는 그 비중이 훨씬 낮았습니다. 사람이 아니라 코인을 비교한 것입니다.
- **F63** (critical, segment 140): “가장 큰 코인은 큰 코인 지출의 절반이 넘었고” equates coins with an amount of activity. The finding is that the largest subgroup accounted for over half of the large-coin group's spending.  
  Proposed fix: 코인은 아직 지출되지 않은, 즉 옮겨지지 않은 비트코인 조각입니다. 2020–22년에는 가장 큰 코인이 큰 코인 그룹의 전체 지출분에서 절반이 넘는 몫을 차지했으며, 생성된 지 하루도 안 되어 옮겨졌습니다. 사람이 아니라 코인을 센 것입니다.
- **F64** (critical, segment 143): “십이월 초까지 … 일 년에 약 18번 지출” can be read as 18 observed movements by early December. The early-December cutoff is for the data; 18 is an annual rate.  
  Proposed fix: 2026년 자료는 십이월 초까지의 분량을 마지막에 살펴봤습니다. 연간 빈도로 환산하면 가장 큰 코인은 한 해에 약 18번 지출(이동)됐으며, 앞선 세 해의 빈도와 비슷했습니다.
- **F65** (major, segment 149): “더 많이 지출되나요, 덜 지출되나요?” can be read as a question about spending bitcoin on purchases. The title is about recorded bitcoin movement.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [비트코인은 예전보다 더 많이 지출(이동)되나요, 아니면 덜 지출되나요?]
- **F66** (major, segment 152): The first use of “sats” is unglossed. “한 번의 추가 지출” can sound like an additional purchase rather than one additional recorded movement per five or six coins.  
  Proposed fix: 작은 비트코인 코인은 더 자주 지출됩니다. 2023–25년에는 1,000 sats(sat은 비트코인의 일억분의 일) 이상 0.01 BTC 미만인 코인이 2013–16년의 같은 나이인 코인보다 더 자주 옮겨졌습니다. 코인 다섯 또는 여섯 개당 한 해에 약 한 번 더 옮겨진 셈입니다(코인당 연 +0.18회, 범위 +0.10~+0.28회).
- **F67** (major, segment 155): The four navigation labels remain untranslated and the extra bracketed title is not part of the source segment.  
  Proposed fix: Keep the anchors and URLs unchanged. Replace the four labels, in order, with “연구 읽기”, “재사용 자료 모음”, “주요 사실 파일”, and “데이터”. Delete the appended bracketed title.
- **F68** (critical, segment 157): “더 많이 지출됩니다” can mean a greater amount of bitcoin is spent. This comparison is about how often coins of the same age move.  
  Proposed fix: 생성된 지 같은 시간이 지난 코인, 예를 들어 생성된 지 네 해가 지난 코인을 비교해 보십시오. 그중 비트코인의 백분의 일 미만인 코인은 2013–16년에 생성 후 네 해가 지난 같은 크기의 코인보다 지금 더 자주 지출(이동)됩니다.
- **F69** (critical, segment 159): “코인에 담긴 전체 비트코인의 비중” obscures the denominator. The figures are shares of all bitcoin, not shares within the subset of coins unmoved for at least four years.  
  Proposed fix: 2012년부터 2026년까지를 보여 주는 누적 띠 차트입니다. 전체 비트코인 중 네 해 이상 옮겨지지 않은 코인에 담긴 몫은 2016년 21%에서 2025년 39%로 늘었습니다. 사람이 아니라 코인을 집계한 것입니다.
- **F70** (critical, segment 162): “비트코인 100개마다 … 100개 … 67개” can be read as a count of individual coins. These figures are amounts of bitcoin moved relative to the total bitcoin in existence.  
  Proposed fix: 2012년부터 2026년까지 하락 추세를 보여 주는 선 차트입니다. 전체 비트코인 양을 100 BTC로 놓고 보면, 한 해에 옮겨진 양은 2016–17년에 거의 100 BTC, 2023–25년에 약 67 BTC였습니다. 더 오래된 코인이 차이의 일부를 설명합니다. 사람이 아니라 코인을 집계한 결과입니다.
- **F71** (critical, segment 165): “코인은 … 일 년에 약 2% … 22%였습니다” can make the percentages sound like shares of the number of coins. They are shares of the bitcoin amount in coins that had gone unspent for four to eight years.  
  Proposed fix: 세 기간에 걸쳐, 코인이 직전까지 옮겨지지 않은 기간별로 그 코인에 담긴 비트코인 양 중 한 해에 옮겨진 비중을 보여 주는 선 차트입니다. 눈금선마다 값이 열 배씩 커집니다. 네 해에서 여덟 해 동안 옮겨지지 않은 코인에 담긴 비트코인 중 한 해에 옮겨진 비중은 2013–16년에 약 2%, 2022–25년에 22%였습니다.
- **F72** (critical, segment 174): “1,000 sats로 딱 떨어지는” can be read as amounts exactly equal to 1,000 sats. The measure includes amounts that are multiples of 1,000 sats.  
  Proposed fix: 전보다 줄었습니다. 1,000 sats의 배수인 금액이 차지한 연도별 비중은 2015–19년에 평균 21.5%, 2022–26년에 평균 6.7%였습니다.
- **F73** (major, segment 177): The four navigation labels are untranslated and are followed by a bracketed study title absent from this segment.  
  Proposed fix: Keep the anchors and URLs unchanged. Replace the four labels, in order, with “연구 읽기”, “재사용 자료 모음”, “주요 사실 파일”, and “데이터”. Delete the appended bracketed title.
- **F74** (major, segment 179): “깔끔한 달러 값”, “굵은 비트코인 단위”, and “촘촘한 단위” do not tell a standalone reader that the chart compares how often amounts match round dollar values or multiples of larger and smaller bitcoin increments.  
  Proposed fix: 한 해 전체 자료가 있는 마지막 해인 2025년에는, 달러로 딱 떨어지는 금액이 큰 비트코인 단위의 배수인 금액보다 흔했지만 작은 비트코인 단위의 배수인 금액보다는 드물었습니다. 제목의 연도별 비중 평균은 작은 비트코인 단위의 배수에 해당하는 경우를 기준으로 한 것입니다.
- **F75** (critical, segment 181): “십 달러 비트코인 단위 2.0%, 일 달러 단위 5.6%” can be read as dollar-denominated groups or simply as unit labels. The percentages are frequencies of matching multiples of two bitcoin increments, distinct from matching round dollar amounts.  
  Proposed fix: 2025년 금액대별 막대 차트입니다. 각 금액대에서 달러로 딱 떨어지는 비율, 십 달러급 비트코인 단위의 배수인 비율, 일 달러급 비트코인 단위의 배수인 비율을 이 순서로 보여 줍니다. 100달러 미만은 3.9%, 2.0%, 5.6%입니다. 100달러에서 10,000달러는 3.0%, 5.8%, 8.4%입니다. 10,000달러 초과는 0.4%, 10.9%, 12.2%입니다.
- **F76** (critical, segment 184): “십 달러 비트코인 단위 1.9%” does not say that the second percentage is the share matching multiples of a bitcoin increment, rather than another dollar rounding measure.  
  Proposed fix: 2025년 100달러 미만 금액을 그날의 가격 변동 폭에 따라 나눈 막대 차트입니다. 달러로 딱 떨어지는 비율과 십 달러급 비트코인 단위의 배수인 비율을 이 순서로 보여 줍니다. 가격이 가장 적게 움직인 날(2% 미만)은 5.5%와 1.9%, 2%에서 4%는 4.1%와 2.1%, 4%에서 8%는 2.0%와 2.1%, 8% 초과는 1.2%와 2.8%입니다.
- **F77** (critical, segment 187): “모든 날에” reads as a result for every individual day. The comparison is for the sample with all days included. “깔끔한 달러 값이 굵은 비트코인 단위를 앞선” also leaves the quantities being compared unclear.  
  Proposed fix: 2018년부터 2026년까지의 연도별 막대입니다(2026년은 일부 기간만 포함). 작은 비트코인 코인 100개당, 달러로 딱 떨어지는 금액이 큰 비트코인 단위의 배수인 금액보다 얼마나 더 많이 나타났는지 보여 줍니다. 달러로 딱 떨어지는 금액은 2021년, 2022년, 2025년, 2026년에 더 자주 나타났습니다. 2025년의 모든 날을 합쳐 보면, 작은 비트코인 단위의 배수인 금액이 달러로 딱 떨어지는 금액보다 더 자주 나타났습니다.
- **F78** (critical, segment 188): “달러 가격표” can imply that actual posted prices were observed, and “모든 날에” turns a comparison with all days included into a claim about each day.  
  Proposed fix: 한 해 전체 자료가 있는 마지막 해인 2025년에 모든 날을 합쳐 보면, 작은 비트코인 단위의 배수인 금액이 달러로 딱 떨어지는 금액보다 더 흔했습니다. 달러로 딱 떨어지는 금액은 모든 날을 합친 경우에도, 가격 변동이 작은 날만 따로 본 경우에도 큰 비트코인 단위의 배수인 금액보다 더 흔했습니다.
- **F79** (major, segment 194): “자유롭게 쓸 수 있는” can imply unrestricted use. The following text specifies that the charts are available without charge under an attribution licence.  
  Proposed fix: 무료로 사용할 수 있는 차트
- **F80** (major, segment 195): The quoted labels “Download (credit included)” and “Embed code” do not match the Korean labels shown on the controls. Readers are told to look for the wrong text.  
  Proposed fix: Replace “Download (credit included)” with “다운로드(출처 표시 포함)” and “Embed code” with “임베드 코드”. For “Embed this chart”, quote the exact label on the Korean study page; if that control has not yet been translated, use “이 차트 임베드하기” both there and here.
- **F81** (major, segment 196): “차트의 설명” does not clearly identify the caption, and “연구로 연결” leaves the request to include a link implicit.  
  Proposed fix: 차트를 다시 게재할 때는 차트의 캡션과 “보여 주지 않는 것” 문구를 함께 싣고, 해당 연구의 링크를 넣어 주십시오.
- **F82** (major, segment 200): “당신의 우리 작업 사용을 지지하는 것처럼 암시하지 마십시오” is difficult to parse and obscures the instruction not to imply the project's endorsement.  
  Proposed fix: 저희가 귀하의 연구 자료 이용을 지지한다는 인상을 주지 마십시오.
- **F83** (major, segment 206): “사람 편집자가 모든 발표를 공개 전에 승인합니다” can read as a statement about presentations or announcements rather than a disclosure that a human editor approves every publication.  
  Proposed fix: 모든 발행물은 공개 전에 사람이 편집자로서 검토하고 승인합니다.
- **F84** (major, segment 210): “편지를 보내십시오” ordinarily suggests sending a letter despite the email address and mail link.  
  Proposed fix: <a href="mailto:research@theeconomicnode.com?subject=Media%20inquiry">research@theeconomicnode.com</a>으로 이메일을 보내 주십시오.
- **F85** (critical, segment 211): “가격 전망” narrows “price views” to forecasts. The English disclosure excludes price opinions more broadly.  
  Proposed fix: 저희의 발견과 연구 방법은 설명해 드릴 수 있습니다. 투자 조언, 가격에 대한 견해, 매매 신호는 제공하지 않습니다.

## Could not verify

- The exact Korean labels and cross-page headings on the linked study pages, including “Embed this chart” and “What it doesn't show”, were not provided.
- Segment 48 does not specify whether the 100 coins are the expected count or another reference group. The proposed wording preserves the coin unit without choosing a reference group.
- Segment 88 does not name the measured variable in the last-day and mid-period comparison. The proposed wording preserves the subtraction without choosing a variable not named in the sentence.
- The precise definitions of the larger and smaller bitcoin increments in the pricing study, and the chart rendering and underlying datasets, were not supplied for verification.

## Minimal-diff review, 2026-12-28

Segments [12, 13, 14, 15, 16, 17, 19, 20, 22, 23, 30, 83, 86, 87, 90, 92, 95, 121, 122, 125, 126, 128, 129, 131, 132, 170, 173, 174, 176, 179, 180, 183, 192, 195, 196, 198, 199, 201, 202, 204, 205] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The Korean needs to preserve the conditional force of the signature-cost estimates, distinguish counts from amounts of bitcoin, and make clear what the chart comparisons measure.

- **F86** (major, segment 12): The link gives only the Korean title, but citations of TEN pages must retain the English title followed by the translation in brackets. “작은” also drops the distinction between “tiny” and “small.”  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold? [비트코인의 새 서명을 쓰면 수수료가 아주 작은 코인에 담긴 금액보다 더 많이 들까요?]</a>
- **F87** (critical, segment 15): “더 많이 듭니다” states the modeled result as a fact rather than what would happen under the model's assumptions. “고정된 수수료 가격” can also be read as a fixed total fee rather than a fixed fee rate.  
  Proposed fix: 수수료율을 한 값으로 고정한 모델에서 가장 가벼운 새 서명을 사용한다면, 비트코인 코인의 거의 절반은 옮기는 데 드는 수수료가 코인에 담긴 금액보다 많을 것입니다. 이 코인들은 모두 아주 작습니다.
- **F88** (critical, segment 16): “더 많이 듭니다” drops the conditional force of “would make.” “고정된 수수료 가격” leaves it unclear whether the model holds the fee rate or the total fee fixed.  
  Proposed fix: <b>발견.</b> 수수료율을 한 값으로 고정한 모델에서 가장 가벼운 새 서명을 사용한다면, 비트코인 코인의 거의 절반은 옮기는 데 드는 수수료가 코인에 담긴 금액보다 많을 것입니다. 이 코인들은 모두 아주 작습니다.
- **F89** (critical, segment 17): “코인을 누가 가졌는지” asks who had the coins, not who owns them. “누가 무엇을 할지” also shifts the first limitation toward identifying who would do what, rather than saying the study does not show what anyone would do.  
  Proposed fix: <b>보여 주지 않는 것.</b> 사람들이 어떤 행동을 할지, 코인의 소유자가 누구인지, 수수료가 어떻게 달라질지는 알 수 없습니다.
- **F90** (critical, segment 19): “수수료가 가진 가치와 같거나 더 큽니다” can make the fee, rather than the coin, the thing that contains the comparison value. It also makes the model result categorical instead of conditional.  
  Proposed fix: 여섯 가지 새 서명 유형을 비교한 막대 그래프입니다. 수수료율을 고정한 모델에서는 비트코인 코인의 46%에서 67%가 옮기는 데 드는 수수료가 코인에 담긴 금액과 같거나 더 많을 것입니다. 이 코인들에는 각각 아주 적은 양의 비트코인이 담겨 있습니다.
- **F91** (critical, segment 20): “이 비율은 수수료가 가진 가치보다 큽니다” compares a share with a monetary value. The share is actually the proportion of coins for which the modeled fee would exceed the amount in the coin.  
  Proposed fix: 수수료율을 고정한다면 옮기는 데 드는 수수료가 코인에 담긴 금액보다 많을 비트코인 코인의 비율을, 막대가 새 서명 유형별로 보여 줍니다.
- **F92** (major, segment 22): “고정된 수수료 가격” can suggest a fixed total fee, and “소액에 대한 수수료 비율” does not clearly distinguish that model input from the plotted percentages, which are shares of the recorded amount.  
  Proposed fix: 일곱 가지 서명 유형의 막대 그래프입니다. 수수료율을 한 값으로 고정한 모델에서, 기록된 전형적인 소액을 기준으로 수수료가 그 금액에서 차지하는 비율은 현재 사용되는 가장 최신 유형에서 3%, ML-DSA에서 23%, 가장 무거운 유형에서 96%입니다.
- **F93** (major, segment 23): “수수료 가격을 하나로 고정한” can be read as fixing the transaction fee itself, which is the quantity being compared across signature types.  
  Proposed fix: 수수료율을 한 값으로 고정한 모델에서, 표준 비트코인 트랜잭션의 수수료가 전형적인 소액(약 11달러)에서 차지하는 비율을 일곱 가지 서명 유형별로 보여 줍니다.
- **F94** (major, segment 83): “바로 옆의 값” does not clearly say that the comparison is with amounts close to the round amounts. “초과분” then leaves a standalone reader to guess what the other currencies are being compared with.  
  Proposed fix: <b>발견.</b> 2020년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액 중에서는 달러로 딱 떨어지는 금액이 그에 가까운 금액보다 더 자주 나타났습니다. 유로, 엔, 파운드, 위안에서는 딱 떨어지는 금액과 그에 가까운 금액 사이의 건수 차이가 훨씬 작았습니다.
- **F95** (major, segment 86): “지어낸 환율” can suggest fabricated data rather than rates constructed for a check. The phrase “16개 중 3개” also leaves implicit that these are the yuan's own comparison rates.  
  Proposed fix: 막대 차트, 2023년부터 2026년 11월까지. 딱 떨어지는 금액이 그에 가까운 금액에 비해 얼마나 더 자주 나타났는지를 100개당 초과 건수로 표시했습니다. 달러는 2.57개, 유로는 0.19개, 위안은 0.15개였습니다. 위안에 적용한 가상의 환율 16개 가운데 3개에서도 그만큼의 초과분이 나왔으므로, 위안의 결과는 패턴으로 해석하지 않았습니다. 엔은 −0.01개, 파운드는 −0.09개로, 두 통화에서는 초과분이 발견되지 않았습니다. 10,000달러 미만의 비트코인 금액만 해당합니다.
- **F96** (critical, segment 87): “딱 떨어지는 금액의 달러 초과분” can be read as an excess sum of dollars. The 13-fold comparison concerns excess counts of round amounts, not sums of money.  
  Proposed fix: 2023년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액에서, 주변 금액에 비해 딱 떨어지는 금액이 더 많이 나타난 건수는 달러가 유로의 약 13배였습니다. 엔과 파운드에서는 초과분이 발견되지 않았지만, 작은 초과분은 놓쳤을 수 있습니다.
- **F97** (major, segment 92): “예상보다” introduces an unspecified expectation where the source describes the line's position above zero. “0.4개 미만” also leaves the euro limit liable to be read as a raw count rather than a value per 100 amounts.  
  Proposed fix: 2020년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액을 연도별로 보여 주는 차트입니다. 달러로 딱 떨어지는 금액을 나타내는 선은 해마다 영보다 뚜렷이 위에 있으며, 그 값은 금액 100개당 1.9~3.2개입니다. 유로로 딱 떨어지는 금액을 나타내는 선은 100개당 0.4개 미만입니다. 2020~2022년의 유로 데이터는 이 방법이 해당 기간의 유로 결과를 왜곡하므로 해석할 수 없습니다.
- **F98** (critical, segment 95): “환율 16개를 모두 넘었습니다” and “환율보다 낮았습니다” read as comparisons between excess counts and exchange-rate values. The chart compares excess counts with the excess counts obtained using the constructed rates.  
  Proposed fix: 2023년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액을 보여 주는 점 차트입니다. 결과를 점검하기 위해 통화마다 가상의 환율 16개를 적용해 다시 검정했습니다. 유로의 초과분은 100개당 0.19개로, 유로의 가상 환율 16개에서 나온 초과분을 모두 웃돌았습니다. 위안과 엔은 각 통화의 가상 환율에서 나온 초과분을 모두 웃돌지는 못했고, 파운드의 초과분은 자체 가상 환율에서 나온 값보다 낮았습니다.
- **F99** (major, segment 128): “더 느린 기간” does not tell a standalone reader what was slower and can be read as describing the period itself. The dots farther right represent slower block production.  
  Proposed fix: 2016년부터 2024년까지 비트코인이 하루에 블록(트랜잭션 묶음)을 더 적게 만든 두 주짜리 기간 124개 중 78개에서, 블록 공간 한 단위당 통상적인 수수료가 올랐습니다. 블록이 더 느리게 만들어진 기간일수록 점이 오른쪽에 있습니다.
- **F100** (critical, segment 131): “144개의 일정한 블록” attaches “steady” to the blocks, not to the daily count. “두 주 기간이 그보다 훨씬 위와 훨씬 아래에서 움직였음” then makes the periods, rather than their daily block counts, the thing compared with 144.  
  Proposed fix: 비트코인 규칙은 하루에 생성되는 블록(트랜잭션 묶음) 수를 144개로 일정하게 유지하는 것을 목표로 합니다. 선은 2016년부터 2024년까지 실제 하루 블록 수를 두 주 단위로 살펴보면, 목표치를 크게 웃돈 기간도 크게 밑돈 기간도 있었음을 보여 줍니다.
- **F101** (critical, segment 132): “144개의 일정한 트랜잭션 묶음” describes the batches as steady, while “실제 두 주 기간은 그보다 훨씬 위와 아래로 벗어났습니다” compares the periods themselves with the target. The target and the plotted departures both concern batches per day.  
  Proposed fix: 비트코인 규칙은 하루 트랜잭션 묶음(블록) 수를 144개로 일정하게 유지하는 것을 목표로 하지만, 2016년부터 2024년까지 실제 하루 묶음 수를 두 주 단위로 살펴보면 목표치를 크게 웃돈 기간도 크게 밑돈 기간도 있었습니다.
- **F102** (critical, segment 174): “비트코인의 백분의 일” leaves open whether the fraction is of one bitcoin or of bitcoin overall. The source sets a size threshold of one hundredth of one bitcoin per coin.  
  Proposed fix: 두 해에서 네 해 된 코인을 보십시오. 비트코인 한 개의 백분의 일 미만을 담은 코인은 2023–25년에 2013–16년의 같은 나이 코인보다 더 자주 지출되었습니다.
- **F103** (critical, segment 179): “100개당 약 99개” and “약 63개” can be read as counts of separate coins. The source compares the amount of bitcoin moved in a year with the amount already in existence, including repeated moves.  
  Proposed fix: 2012년부터 2026년까지의 하락 추세를 보여 주는 선 차트입니다. 이미 존재하던 비트코인의 양을 100으로 놓으면, 한 해에 지출(옮겨짐)된 비트코인의 양은 2016–17년에 약 99, 2023–25년에 약 63이었습니다. 일부 비트코인은 한 해에 두 번 이상 옮겨져 그때마다 집계됐습니다. 더 오래된 코인이 하락의 일부를 설명할 수 있습니다.
- **F104** (critical, segment 180): “이미 존재하던 비트코인 중 … 지출된 비트코인의 비율” reads as the fraction of existing bitcoin that moved at least once. The source compares the amount moved during the year with the amount that already existed.  
  Proposed fix: 한 해에 지출(옮겨짐)된 비트코인의 양을 이미 존재하던 비트코인의 총량으로 나눈 비율은 2023–25년에 2016–17년보다 낮았습니다. 코인이 지출되지 않은 채 더 오래 남아 있었던 것이 그 이유의 일부일 수 있습니다. 집계 대상은 코인입니다.
- **F105** (major, segment 192): “한 단위 크기에서는 … 더 촘촘한 단위에서는” leaves it unclear that only the criterion for what counts as a round bitcoin amount changes, not the criterion for round dollar amounts.  
  Proposed fix: <b>발견.</b> 2025년에 달러로 딱 떨어지는 금액은 비트코인의 더 큰 단위로 딱 떨어지는 금액보다 흔했지만, 비트코인의 더 작은 단위로 딱 떨어지는 금액보다는 덜 흔했습니다.
- **F106** (major, segment 196): “깔끔한 달러 값은 큰 비트코인 단위를 앞섰지만” reads as a comparison between dollar values and bitcoin units, rather than between how often amounts were round under each criterion.  
  Proposed fix: 2025년에 달러로 딱 떨어지는 금액은 비트코인의 더 큰 단위로 딱 떨어지는 금액보다 흔했지만, 비트코인의 더 작은 단위로 딱 떨어지는 금액보다는 덜 흔했습니다. 제목에 나온 연평균은 비트코인의 더 작은 단위를 기준으로 한 값입니다.
- **F107** (major, segment 198): “굵은 비트코인 단위 … 2.0%, 촘촘한 단위 … 5.6%” is not a clear standalone label for the shares that were round at two different bitcoin increments.  
  Proposed fix: 2025년의 금액 크기별 막대 차트입니다. 100달러 미만에서는 달러로 딱 떨어지는 비율이 3.9%, 비트코인의 큰 단위(0.0001 비트코인)로 딱 떨어지는 비율이 2.0%, 작은 단위(0.00001 비트코인)로 딱 떨어지는 비율이 5.6%였습니다. 100달러에서 10,000달러까지는 각각 3.0%, 5.8%, 8.4%였고, 10,000달러 초과에서는 각각 0.4%, 10.9%, 12.2%였습니다.
- **F108** (major, segment 199): “비트코인을 더 촘촘한 단위로 세면” can mean counting bitcoin in a smaller denomination. The exception concerns which amounts qualify as round.  
  Proposed fix: 2025년에 큰 금액에서는 비트코인으로 딱 떨어지는 경우가 달러로 딱 떨어지는 경우보다 훨씬 많았습니다. 달러로 딱 떨어지는 금액은 소액에서만 앞섰으며, 비트코인 금액이 딱 떨어지는지를 더 작은 단위로 판단했을 때는 소액에서도 앞서지 못했습니다.
- **F109** (major, segment 201): “비트코인은 0.0001 단위로 셉니다” sounds like a counting denomination. The number specifies which bitcoin amounts the chart classifies as round.  
  Proposed fix: 비트코인 금액은 0.0001 비트코인의 배수일 때 딱 떨어지는 것으로 셌습니다.
- **F110** (major, segment 204): “비트코인은 0.0001 단위로 셉니다” does not identify 0.0001 as the increment for deciding whether a bitcoin amount is round.  
  Proposed fix: 비트코인 금액은 0.0001 비트코인의 배수일 때 딱 떨어지는 것으로 셌습니다.
- **F111** (critical, segment 205): “모든 날과 잔잔한 날 모두에서” can be read as saying the result held on every individual day. The comparison is between two groups: all days pooled and calm days pooled.  
  Proposed fix: 2025년에는 모든 날을 합쳐 보아도, 가격 변동이 작았던 날만 따로 보아도, 달러로 딱 떨어지는 소액이 비트코인으로 딱 떨어지는 소액보다 많았습니다. 비트코인 금액이 딱 떨어지는지를 더 작은 단위로 판단하면, 모든 날을 합쳤을 때는 비트코인 쪽이 앞섰습니다.

## Minimal-diff review, 2026-12-28

Segments [12, 13, 15, 16, 17, 19, 20, 22, 50, 56, 57, 64, 65, 73, 74, 81, 87, 95, 103, 109, 110, 112, 113, 120, 128, 131, 132, 139, 140, 145, 147, 148, 154, 157, 160, 167, 174, 179, 180, 190, 196, 198, 205] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. Several standalone texts change what the charts measure, the scope of a comparison, or what the study can tell readers.

- **F112** (major, segment 15): “수수료율” specifies a fee rate where the English says “fee price.” It also changes the term used for the same model in segment 23, “수수료 가격.”  
  Proposed fix: 수수료 가격을 하나로 고정한 모델에서
- **F113** (major, segment 16): “수수료율” specifies a fee rate rather than retaining “fee price” and the established wording “수수료 가격.”  
  Proposed fix: 수수료 가격을 하나로 고정한 모델에서
- **F114** (critical, segment 17): “알 수 없습니다” says the answers cannot be known, without limiting that claim to what this study shows. The English states a limitation of the study.  
  Proposed fix: <b>보여 주지 않는 것.</b> 이 연구는 사람들이 어떻게 행동할지, 코인을 누가 소유하는지, 수수료가 어떻게 달라질지를 보여 주지 않습니다.
- **F115** (major, segment 19): “수수료율” departs from the established wording for “fee price.” In “비트코인 코인의 46%에서 67%가 옮기는 데,” the percentage of coins can also be read as the subject doing the moving, rather than the share of coins that would cost at least their value to move.  
  Proposed fix: 여섯 가지 새 서명 유형을 비교한 막대 그래프입니다. 수수료 가격을 하나로 고정한 모델에서는 서명 유형에 따라 비트코인 코인의 46%에서 67%를 옮기는 데 드는 수수료가 해당 코인에 담긴 금액과 같거나 더 많을 것입니다. 이 코인에는 각각 아주 적은 양의 비트코인이 담겨 있습니다.
- **F116** (major, segment 20): “수수료율을 고정한다면” substitutes a fee rate for the fixed fee price used in the comparison.  
  Proposed fix: 수수료 가격이 고정되어 있을 때, 옮기는 데 드는 수수료가 코인에 담긴 금액보다 많을 비트코인 코인의 비율을 막대가 새 서명 유형별로 보여 줍니다.
- **F117** (major, segment 22): “수수료율” specifies a fee rate and is inconsistent with “수수료 가격” for the same model in segment 23.  
  Proposed fix: 수수료 가격을 하나로 고정한 모델에서
- **F118** (critical, segment 56): “세 기간마다 막대 두 개” can mean two bars every three periods. The chart has two bars for each of three periods.  
  Proposed fix: 세 기간 각각에 막대가 두 개씩 있습니다.
- **F119** (critical, segment 57): “중간 크기 코인은 … 네 배 넘게 자주 보였습니다” reads as saying that mid-sized coins themselves appeared more than four times as often. The comparison is how often coins in each size group showed the lock, and 2017 to 2025 is the period for that comparison.  
  Proposed fix: 2017년부터 2025년까지 단독으로 지출된 비트코인 코인 가운데, 여러 키를 지정한 잠금이 나타난 비율은 아주 작은 코인에서 낮았고 중간 크기 코인에서는 그보다 네 배 넘게 높았습니다. 더 새로운 형식에서는 일부 잠금이 드러나지 않을 수 있습니다.
- **F120** (critical, segment 73): “비트코인 지출이 껑충 늘었습니다” can read as a jump in purchase spending or in the amount of bitcoin spent. The chart tracks the jump in the number of coins moved about an hour after they arrived.  
  Proposed fix: 2015년부터 2026년까지 월별로 보여 주는 선 그래프입니다. 초기 몇 년에는 비트코인에서 코인이 도착한 지 약 한 시간 뒤에 지출된(옮겨진) 코인 수가 크게 늘었습니다. 선은 시간이 지나면서 내려가고, 2026년에는 그 증가분이 조금만 남아 있습니다. 파선은 2018년 11월을 표시합니다.
- **F121** (critical, segment 74): “비트코인 지출의 급증” obscures that the jump is in the number of coins moved, not purchase spending or the amount spent. “달들을 두 수준으로 나눌 때” also makes the dashed line sound like a division of months into categories, rather than the date that gives the best fit when a separate level is fitted on each side.  
  Proposed fix: 비트코인에서 코인이 도착한 지 약 한 시간 뒤에 지출된(옮겨진) 코인 수가 늘어난 폭은 2026년에 2015년보다 훨씬 작았습니다. 월별 수치를 앞뒤 두 구간으로 나눠 구간마다 하나의 수준을 적용했을 때 자료에 가장 잘 맞는 경계인 2018년 11월을 파선으로 표시했습니다.
- **F122** (critical, segment 87): “주변 금액에 비해” adds a specific comparison with nearby amounts that the English does not state. “더 많이 나타난 건수” also obscures that the ratio of about 13 compares the excess of round amounts in each currency, not the raw counts of round amounts.  
  Proposed fix: 2023년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액에서, 딱 떨어지는 금액의 초과분은 달러 기준이 유로 기준의 약 13배였습니다. 엔과 파운드에서는 초과분이 발견되지 않았지만, 작은 초과분은 놓쳤을 수 있습니다.
- **F123** (major, segment 95): “모두 웃돌지는 못했고” explicitly says the yuan and yen failed to beat all 16 results, leaving open that they beat some. “Did not beat theirs” does not specify how many individual results they beat.  
  Proposed fix: 위안과 엔의 초과분은 각자의 가상 환율을 적용한 결과를 웃돌지 못했고, 파운드의 초과분은 자체 가상 환율을 적용한 결과보다 낮았습니다.
- **F124** (major, segment 109): “블록은 … 느렸으며, 14일 중 가장 느린 날이었습니다” leaves it unclear what was slower and grammatically makes the blocks, rather than day 14, the slowest day. The chart describes the pace at which blocks were produced.  
  Proposed fix: 살펴본 2주 기간을 평균하면, 비트코인에서 블록(트랜잭션 묶음)이 생성되는 속도는 14일째에 평소보다 1.4% 느렸습니다. 14일 가운데 블록 생성 속도가 가장 느린 날이었습니다. 파선은 그 크기를 가늠하기 위한 것일 뿐입니다.
- **F125** (major, segment 110): “블록은 … 느렸습니다” can refer to slow processing of a block rather than a slower pace of block production. “파선 5%” also fails to say that the line is drawn at 5%.  
  Proposed fix: 살펴본 2주 기간의 마지막 날에는 비트코인에서 블록이 생성되는 속도가 평균적으로 평소보다 1.4% 느렸습니다. 5%에 그은 파선은 그 크기를 가늠하기 위한 것입니다.
- **F126** (major, segment 131): “실제 하루 블록 수를 두 주 단위로 살펴보면” can be read as looking at individual daily counts grouped by fortnight. The line compares the daily pace for each two-week period with the 144-block target.  
  Proposed fix: 비트코인 규칙은 하루에 블록(트랜잭션 묶음) 144개가 꾸준히 생성되는 것을 목표로 합니다. 선은 2016년부터 2024년까지 2주 기간별 하루 평균 블록 수가 목표치를 크게 웃돈 때도, 크게 밑돈 때도 있었음을 보여 줍니다.
- **F127** (major, segment 132): “실제 하루 묶음 수를 두 주 단위로 살펴보면” does not make clear that it is the daily pace over each two-week period, not the count on individual days, that was above or below target.  
  Proposed fix: 비트코인 규칙은 하루에 트랜잭션 묶음(블록) 144개가 꾸준히 생성되는 것을 목표로 하지만, 2016년부터 2024년까지 2주 기간별 하루 평균 블록 수가 목표치를 크게 웃돈 때도, 크게 밑돈 때도 있었습니다.
- **F128** (major, segment 140): “여덟 가지 크기 전체를 지나는 선” sounds as though the line passes through every observed value. The estimate uses one line fitted to data from all eight size groups.  
  Proposed fix: 여덟 크기 집단의 자료에 선 하나를 맞춰 추정하면
- **F129** (major, segment 160): “2023~25년과 가깝습니다” compares the result directly with a date range and leaves the reader to infer what was close. The comparison is between annual spending frequencies.  
  Proposed fix: 2026년 12월 8일까지 100 비트코인 이상 코인은 같은 양의 비트코인을 기준으로 연간 약 18번 지출되었습니다. 이는 2023–25년의 연간 지출 빈도와 비슷했습니다.

## Minimal-diff review, 2026-12-28

Segments [2, 12, 13, 14, 15, 16, 17, 19, 20, 22, 23, 30, 36, 37, 50, 56, 57, 64, 65, 73, 74, 81, 83, 86, 87, 90, 92, 95, 103, 109, 110, 112, 113, 120, 121, 122, 125, 126, 128, 129, 131, 132, 138, 139, 140, 145, 147, 148, 154, 157, 160, 167, 170, 173, 174, 176, 179, 180, 183, 190, 192, 195, 196, 198, 199, 201, 202, 204, 205] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The Korean needs to distinguish coins moving from money being spent, fees attributed to coins from bitcoin contained in them, and a share of existing bitcoin from an absolute amount. Several standalone labels and captions also need clearer references.

- **F130** (major, segment 2): “언론 연락처” can mean contact details for news outlets, rather than a way for journalists to contact The Economic Node. “출처 표시와 인용 방법” also leaves out who or what to credit and cite.  
  Proposed fix: 저희 자료의 출처 표기 및 인용 방법, 언론 문의 연락처가 있습니다.
- **F131** (major, segment 12): “아주 작은 코인” is the first supplied use of “coin” and lacks the required gloss. A reader can take it to mean a whole unit of currency rather than a separate piece of bitcoin that can contain any amount.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold? [새 비트코인 서명을 쓰면 아주 작은 코인(비트코인의 개별 조각)을 옮기는 데 그 안에 담긴 금액보다 더 많은 수수료가 들까요?]</a>
- **F132** (major, segment 19): “코인의 46%에서 67%가 옮기는 데 드는 수수료가” makes the coins sound like the ones doing the moving. The percentage is the share of coins for which the fee to move the coin would meet or exceed its value.  
  Proposed fix: 수수료율을 고정한 모델에서는 서명 유형에 따라 비트코인 코인의 46%에서 67%는 해당 코인을 옮기는 데 드는 수수료가 그 안에 담긴 금액과 같거나 더 높을 것입니다.
- **F133** (critical, segment 23): “수수료 가격을 하나로 고정한” can be read as fixing the total transaction fee. The other captions describe the same model as fixing the fee rate, with the resulting fee varying by signature type.  
  Proposed fix: 수수료율을 한 값으로 고정한 모델에서, 일반적인 소액(약 11달러) 대비 표준 비트코인 트랜잭션 수수료의 비율을 일곱 가지 서명 유형별로 보여 줍니다.
- **F134** (critical, segment 36): “전체 수수료의 약 12%에서 57%를 담았습니다” says the coins contained the fees. The finding is about the share of fees attributed to those coins, not part of the bitcoin they contained.  
  Proposed fix: 비트코인에서 2015년부터 2026년 12월 20일까지 매년, 0.01 비트코인 미만 코인은 전체 비트코인의 반 퍼센트 미만을 차지했지만, 이 코인에 배정된 수수료는 전체 수수료의 약 12%에서 57%를 차지했습니다. 코인은 소유자가 아닙니다.
- **F135** (critical, segment 37): “전체 수수료의 약 12%에서 57%를 담았습니다” describes fees as contained in the coins rather than attributed to them.  
  Proposed fix: 비트코인에서 2015년부터 2026년 12월 20일까지 매년, 0.01 비트코인 미만 코인은 전체 비트코인의 반 퍼센트 미만을 차지했지만, 이 코인에 배정된 수수료는 전체 수수료의 약 12%에서 57%를 차지했습니다. 코인은 소유자가 아닙니다.
- **F136** (major, segment 56): In standalone alt text, “단독으로 지출된” can be read as a separate payment, and “여러 키를 지정한 잠금” does not clearly say what was observed. The chart counts coins moved alone and a feature of their recorded lock conditions.  
  Proposed fix: 세 기간에 각각 막대가 두 개씩 있습니다. 단독으로 지출된(옮겨진) 비트코인 코인 중 잠금 조건에 여러 디지털 키가 명시된 비율은 아주 작은 코인에서 각각 5.0%, 4.1%, 0.5%, 중간 크기 코인에서 각각 21.0%, 23.7%, 11.1%였습니다. 마지막 기간에는 일부 잠금 조건이 가려져 있을 수 있습니다.
- **F137** (critical, segment 57): “중간 크기 코인은 … 네 배 넘게 자주 보였습니다” says that mid-sized coins themselves appeared more than four times as often. The comparison concerns how often a lock named several keys among coins moved alone.  
  Proposed fix: 2017년부터 2025년까지 단독으로 지출된(옮겨진) 비트코인 코인 가운데, 아주 작은 코인은 잠금 조건에 여러 디지털 키가 명시된 경우가 드물었습니다. 중간 크기 코인에서는 그런 경우의 비율이 아주 작은 코인의 네 배를 넘었습니다. 더 새로운 형식이 일부 잠금 조건을 가릴 수 있습니다.
- **F138** (critical, segment 73): “비트코인 지출이 껑충 늘었습니다” sounds like an increase in expenditure or in the amount of bitcoin spent. The chart concerns how many coins moved about an hour after arriving.  
  Proposed fix: 초기 몇 년에는 코인이 도착하고 약 한 시간 뒤에 지출된(옮겨진) 코인의 수가 비트코인에서 급증했습니다. 선은 시간이 지나면서 내려가고, 2026년에는 그 증가 폭의 작은 일부만 남아 있습니다.
- **F139** (critical, segment 74): “비트코인 지출의 급증” suggests expenditure rather than a jump in the number of coins moved. “달들을 두 수준으로 나눌” also obscures that the dashed line marks the best-fitting boundary between two periods, each fitted at a different level.  
  Proposed fix: 비트코인에서 코인이 도착하고 약 한 시간 뒤에 지출된(옮겨진) 코인 수의 증가 폭은 2026년에 2015년보다 훨씬 작았습니다. 2018년 11월의 파선은 월별 수치를 두 구간으로 나누어 구간마다 하나의 수준을 적용했을 때 자료에 가장 잘 맞는 경계를 표시합니다.
- **F140** (critical, segment 86): “3개가 그 이상을 보임” allows a reading that the three comparison rates produced a higher result; the English says they gave as much. “지어낸 환율” also makes the comparison rates sound like fabricated data rather than deliberately constructed checks.  
  Proposed fix: 위안 0.15개(패턴으로 보지 않음: 가상의 환율 16개 중 3개에서 그만큼의 초과분이 나옴)
- **F141** (major, segment 109): “블록 … 은 … 느렸으며, 14일 중 가장 느린 날이었습니다” leaves the blocks as the grammatical subject of “was the slowest day” and does not clearly identify the measured quantity as the rate at which blocks were produced.  
  Proposed fix: 살펴본 두 주 단위 기간을 평균하면, 비트코인 블록(트랜잭션 묶음)이 생성되는 속도는 14일째에 평소보다 1.4% 느렸습니다. 14일 가운데 블록 생성 속도가 가장 느린 날이었습니다. 파선은 차이의 크기를 가늠하기 위한 것일 뿐입니다.
- **F142** (major, segment 110): “비트코인의 블록은 … 느렸습니다” leaves a standalone reader to infer whether blocks took longer to produce or were being produced less frequently. “검증한 두 주 기간” also sounds as if the two-week periods themselves were validated.  
  Proposed fix: 살펴본 두 주 단위 기간의 마지막 날에는 비트코인 블록이 생성되는 속도가 평균적으로 평소보다 1.4% 느렸습니다. 5%에 그은 파선은 차이의 크기를 가늠하기 위한 것입니다.
- **F143** (major, segment 112): “두 주를 마감하는 블록” leaves out “each,” obscuring that the averages use the closing block from every two-week period.  
  Proposed fix: 두 주 단위의 각 기간을 마감한 블록에 적힌 시각은 평균적으로 예상보다 늦었습니다.
- **F144** (major, segment 113): “두 주를 마감하는 블록” does not say that there is one such observation for each two-week period.  
  Proposed fix: 블록은 트랜잭션 묶음이며, 두 주 단위의 각 기간을 마감한 블록에 적힌 시각은 평균적으로 예상보다 32초에서 131초 늦었습니다.
- **F145** (major, segment 126): “공간 단위당” leaves the fee denominator unclear in a standalone caption. It means space in a Bitcoin block, not storage space generally.  
  Proposed fix: 블록 공간 한 단위당 일반적인 수수료는 저희 추정으로 약 36% 더 높았습니다.
- **F146** (major, segment 129): “공간 단위당” does not identify block space, even though that is what the fee is measured against.  
  Proposed fix: 2016년부터 2024년까지 비트코인에서 하루에 생성된 트랜잭션 묶음(블록)이 더 적었던 두 주 단위 기간 124개 중 78개에서, 블록 공간 한 단위당 일반적인 수수료가 올랐습니다.
- **F147** (critical, segment 138): “그 기간 동안” omits 2014–25 from the Korean title and relies on the English beside it. “더 많이 지출되었지만” suggests a larger amount spent rather than more frequent movement, and the Korean title does not identify the coins as Bitcoin coins.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25년에 큰 비트코인 코인이 더 자주 지출되었지만(옮겨졌지만), 최근에는 빈도 차이가 줄었습니다]
- **F148** (major, segment 160): “2023~25년과 가깝습니다” reads as a comparison between dates. The annualized spending frequency is close to the frequency in 2023–25.  
  Proposed fix: 2026년 12월 8일까지 100 비트코인 이상 코인은 같은 양의 비트코인을 기준으로 연간 약 18번 지출되었으며, 이는 2023–25년의 연간 빈도와 비슷했습니다.
- **F149** (critical, segment 170): “지출된 양은 더 적었습니다” turns a smaller share of existing bitcoin into a smaller absolute amount. The finding compares the portion of existing bitcoin that moved.  
  Proposed fix: 이미 존재하던 비트코인 중 지출된(옮겨진) 비트코인이 차지하는 비중은 더 낮았습니다. 그 이유는 확정되지 않았습니다.
- **F150** (major, segment 192): “한 단위 크기에서는 … 더 촘촘한 단위에서는” does not say which currency’s step changes. Only the step used to decide whether a bitcoin amount is round changes.  
  Proposed fix: <b>발견.</b> 2025년에 비트코인 금액이 딱 떨어지는지를 한 가지 단위로 판단했을 때는 달러로 딱 떨어지는 금액이 더 흔했고, 비트코인에 더 촘촘한 단위를 적용했을 때는 달러로 딱 떨어지는 금액이 덜 흔했습니다.
- **F151** (major, segment 195): “작은 단위(0.00001): 37.5%, 이후 5.6%” leaves the second figure at an unspecified later date. The English pairs these figures with the same two years just named.  
  Proposed fix: 작은 비트코인 단위(0.00001): 같은 두 해에 각각 37.5%와 5.6%.
- **F152** (major, segment 199): “비트코인을 더 촘촘한 단위로 세면” can mean counting bitcoin in smaller units. The finer step is the rule for deciding whether an amount is round.  
  Proposed fix: 딱 떨어지는 달러 금액은 소액에서만 앞섰으며, 비트코인 금액이 딱 떨어지는지를 더 촘촘한 단위로 판단하면 소액에서도 앞서지 못했습니다.
- **F153** (major, segment 201): “비트코인은 0.0001 단위로 셉니다” can make 0.0001 sound like the unit used to count bitcoin. It is the step used to decide which bitcoin amounts count as round.  
  Proposed fix: 비트코인 금액이 딱 떨어지는지는 0.0001 비트코인 단위로 판단합니다.
- **F154** (major, segment 204): “잔잔한 날” does not identify price volatility in standalone alt text, and “비트코인은 0.0001 단위로 셉니다” makes the step sound like a counting unit rather than a roundness criterion.  
  Proposed fix: 막대는 2025년과 2026년에 영보다 위였고, 가격 변동이 작았던 날만 보면 2020년부터 2022년까지도 그랬습니다. 비트코인 금액이 딱 떨어지는지는 0.0001 비트코인 단위로 판단합니다.

## Minimal-diff review, 2026-12-29

Segments [12, 13, 14, 15, 16, 17, 19, 20, 22, 23, 25, 26, 43, 112, 167, 177, 196] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The changed Korean segments need to distinguish rates from raw counts, expected results under chance from observed results, and on-chain movement from payment.

- **F155** (major, segment 14): As a standalone label, “반복되는 비트코인 금액” suggests that the numerical amounts repeat. The comparison concerns amounts received on separate occasions, whether or not they match.  
  Proposed fix: 같은 주소로 반복해서 들어온 비트코인 금액
- **F156** (critical, segment 15): “우연만으로는 약 3쌍이 나옵니다” states the chance result as a fact. The English gives an expected count under chance alone, not an observed count.  
  Proposed fix: 우연만으로라면 약 3쌍이 달러 가치를 유지할 것으로 예상됩니다.
- **F157** (critical, segment 16): “경우는 … 더 많았고 … 더 적었습니다” reads as a comparison of counts, whereas the finding compares how often the values matched. “비트코인 수량” also departs from the glossary’s “비트코인 양” and can suggest a count.  
  Proposed fix: <b>발견.</b> 같은 비트코인 주소로 반복해서 들어온 금액 쌍을 보면, 가격 변동에도 달러 가치가 같았던 비율은 2011–15년보다 2024–26년에 높았고, 비트코인 양이 같았던 비율은 더 낮았습니다.
- **F158** (major, segment 17): “달러로 생각한다” is a literal rendering that leaves unclear what people are thinking about in dollar terms. The limitation concerns whether people use dollars as their reference when thinking about amounts.  
  Proposed fix: <b>보여 주지 않는 것.</b> 달러 가치가 유지됐다는 사실만으로는 누군가가 금액을 달러 기준으로 생각하는지 알 수 없습니다.
- **F159** (critical, segment 19): “경우는 시간이 갈수록 많아졌습니다” suggests rising counts rather than a rising share. “우연만으로 나올 수를 넘는 분” does not clearly identify the figures as excess matches above the count expected by chance, and “가장 작은 크기” leaves the dashed line’s unit unclear.  
  Proposed fix: 같은 비트코인 주소에 두 차례 들어온 금액을 한 쌍으로 보면, 큰 가격 변동에도 두 금액의 달러 가치가 같았던 비율은 시간이 갈수록 높아졌습니다. 100쌍당 달러 가치가 같았던 쌍은 우연만으로 예상되는 수보다 2011–15년에 약 0.2쌍, 2016–20년에 1.8쌍, 2021–23년에 2.9쌍, 2024–26년에 5.8쌍 많았습니다. 점선은 100쌍당 예상보다 1쌍 더 많은 지점으로, 미리 정한 최소 기준을 나타냅니다.
- **F160** (major, segment 20): “사이에 … 반복 비트코인 금액 100쌍” does not clearly place the price swing between the two receipts in each pair. “우연만으로 나올 수보다” obscures that the comparison is with an expected count, not the most that chance could produce.  
  Proposed fix: 같은 주소로 반복해서 들어온 비트코인 금액 중 두 수령 시점 사이에 가격이 크게 변한 쌍을 보면, 2024–26년에는 100쌍당 달러 가치가 같았던 쌍이 우연만으로 예상되는 수보다 약 6쌍 많았습니다.
- **F161** (critical, segment 22): “경우는 시간이 갈수록 적어졌습니다” suggests falling counts rather than a falling share. “비트코인으로 같게 유지된” obscures what matched, and “우연만으로 나올 수를 넘는 분” does not clearly say the figures count matches above the chance expectation.  
  Proposed fix: 같은 비트코인 주소에 두 차례 들어온 금액을 한 쌍으로 보면, 큰 가격 변동에도 두 금액의 비트코인 양이 같았던 비율은 시간이 갈수록 낮아졌습니다. 100쌍당 비트코인 양이 같았던 쌍은 우연만으로 예상되는 수보다 2011–15년에 약 43쌍, 2016–20년에 29쌍, 2021–23년에 22쌍, 2024–26년에 18쌍 많았습니다.
- **F162** (major, segment 23): “반복 비트코인 금액” can suggest that the amounts were already identical, and “비트코인으로 같게 유지된” does not clearly identify equality in bitcoin amount as the measured outcome. “우연만으로 나올 수보다” also obscures the expected-count comparison.  
  Proposed fix: 같은 주소로 반복해서 들어온 비트코인 금액 중 두 수령 시점 사이에 가격이 크게 변한 쌍을 보면, 100쌍당 비트코인 양이 같았던 쌍은 우연만으로 예상되는 수보다 2011–15년에 약 43쌍, 2024–26년에 18쌍 많았습니다.
- **F163** (critical, segment 25): “100건당” does not identify the denominator as second amounts, and “약 24건 많았지만, 62쌍에만 근거한” can read as 24 additional cases out of the 62 observed pairs. Both differences are per 100 second amounts.  
  Proposed fix: 2024–26년에 한 주소로 들어온 두 금액 사이에 비트코인 가격이 두 배가 된 경우, 둘째 금액이 비트코인 양으로도 달러 가치로도 첫째 금액과 일치하지 않은 경우는 가격이 20–30% 오른 뒤보다 둘째 금액 100건당 약 20건 많았습니다. 가격이 절반으로 떨어진 뒤에는 둘째 금액 100건당 약 24건 많았지만, 이 수치는 62쌍에만 근거합니다. 이 비율은 관측값 그대로이며, 우연만으로 예상되는 비율과 비교한 값이 아닙니다.
- **F164** (major, segment 26): “두 범위를 모두 벗어난 금액이 … 많았으며” can be read as a comparison of raw totals rather than of the observed shares described in segment 25. The standalone caption also leaves the two comparison ranges unnamed.  
  Proposed fix: 2024–26년에는 가격이 두 배가 되거나 절반으로 떨어진 뒤, 둘째 금액이 첫째 금액과 비교해 비트코인 양과 달러 가치 양쪽의 일치 범위를 모두 벗어난 비율이 가격이 20–30% 변동한 뒤보다 높았습니다. 이는 가격 상승과 하락 모두에서 나타났지만, 가격이 절반으로 떨어진 경우는 62쌍뿐이었습니다.
- **F165** (major, segment 43): “수수료율” replaces the model input called “수수료 가격” in segment 36 with an unexplained technical term. In a standalone caption, readers may mistake it for the fee as a percentage of the $11 amount, which is what the model compares across signature types.  
  Proposed fix: 수수료 가격(트랜잭션이 차지하는 공간 단위당 수수료)을 한 값으로 고정한 모델에서, 표준 비트코인 트랜잭션의 수수료가 전형적인 소액인 약 11달러에서 차지하는 비율을 일곱 가지 서명 유형별로 보여 줍니다.
- **F166** (major, segment 167): In standalone alt text, “코인 크기” does not explain that each column groups separate pieces of bitcoin by the amount they contain. “지출되었다” without a gloss also invites a reading about payments rather than movements.  
  Proposed fix: 색의 진하기로 비트코인 지출 빈도를 보여 주는 차트입니다. 2014년부터 2025년까지 해마다 한 행, 2026년은 12월 8일까지 한 행으로 표시하며, 각 열은 코인(비트코인의 개별 조각)에 담긴 비트코인 양의 한 구간을 나타냅니다. 색이 짙을수록 같은 양의 비트코인을 기준으로 코인이 더 자주 지출되었다는 뜻입니다. 여기서 지출은 옮겨졌다는 뜻입니다. 가장 큰 코인(100 비트코인 이상)은 대부분의 해에 색이 가장 짙었고, 지출 빈도는 2022년에 106.8회로 가장 높았습니다.
- **F167** (major, segment 196): Without a gloss, “네 해 이상 지출되지 않은 코인” can be read as bitcoin not used for purchases, rather than separate pieces of bitcoin not moved for four years or more. “이것은 사람이 아니라 코인입니다” also leaves unclear what the chart counts.  
  Proposed fix: 2012년부터 2026년까지를 보여 주는 누적 띠 차트입니다. 네 해 이상 지출되지 않은(옮겨지지 않은) 코인(비트코인의 개별 조각)에 담긴 비트코인이 당시 존재하던 비트코인 전체에서 차지하는 비중은 2016년의 21%에서 2025년의 39%로 올랐습니다(2009년에 지출된 코인을 빼면 각각 19%와 37%). 이 차트는 사람이 아니라 코인을 기준으로 집계한 것입니다.

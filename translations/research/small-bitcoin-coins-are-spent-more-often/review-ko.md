# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `463607ff4c679cc37bb2cbcc7c81d0b1d6e8b630ccc9edd1b6e62067e13b5427`; 47791 tokens in, 13371 out; about $0.11.

## Verdict

Only after the fixes below. The most consequential problems are that some chart texts blur the distinction between a count of coins and an amount of bitcoin, one passage compares small coins with the wrong size group, and some wording obscures the conditional nature of the estimate for how much older coins would explain.

## Findings

- **F1** (major, segment 1): In the standalone title, «지출됩니까» reads as spending on payments. The study uses «spent» for recorded movement, whether or not anyone was paid.  
  Proposed fix: 비트코인이 지출되는(옮겨지는) 정도는 예전보다 커졌습니까, 작아졌습니까?
- **F2** (major, segment 2): The standalone description opens with «작은 코인» without identifying the coins as pieces of bitcoin. «지출» can be read as payments, and the wording does not clearly contrast higher frequency for small coins with a lower total amount of bitcoin moved.  
  Proposed fix: 최근 작은 비트코인 코인은 2013–16년의 같은 나이 코인보다 더 자주 지출(이동)되었습니다. 반면 지출된 비트코인 양은 줄었습니다. 나이로 그 감소분이 얼마나 설명되는지는 확정되지 않았습니다.
- **F3** (major, segment 4): «지출됩니까» makes the headline sound like a question about payments rather than recorded bitcoin movement.  
  Proposed fix: 비트코인이 지출되는(옮겨지는) 정도는 예전보다 커졌습니까, 작아졌습니까?
- **F4** (major, segment 5): «비트코인은 일부를 직접 확인해 볼 수 있습니다» makes Bitcoin sound like the party doing the checking and no longer identifies what can be checked: part of the claim. This is also the first body use of «지출», but its movement gloss is delayed until the next segment.  
  Proposed fix: 비트코인의 경우 이 주장 중 일부는 직접 확인할 수 있습니다. 코인(비트코인의 개별 조각)이 지출될 때, 즉 옮겨질 때마다 공개 기록에 남기 때문입니다. 다만 지출이 항상 지불을 뜻하는 것은 아닙니다.
- **F5** (major, segment 9): «더 자주 지출되었으며, 전체적으로는 지출된 비트코인이 줄었습니다» flattens the contrast and shifts the recent finding into a completed past. The standalone sentence should explicitly distinguish frequency from total bitcoin amount.  
  Proposed fix: <b>최근 작은 비트코인 코인은 2013–16년의 같은 나이 코인보다 더 자주 지출(이동)되지만, 전체 지출량을 비트코인 양으로 보면 예전보다 적습니다. 그 이유는 확정되지 않았습니다.</b>
- **F6** (major, segment 12): «더 자주 지출되었으며, 전체적으로는 지출된 비트코인이 줄었습니다» does not clearly preserve the contrast between the recent frequency for small coins and the lower overall amount moved.  
  Proposed fix: 최근 작은 비트코인 코인은 2013–16년의 같은 나이 코인보다 더 자주 지출(이동)되지만, 전체 지출량을 비트코인 양으로 보면 예전보다 적습니다. 그 이유는 확정되지 않았습니다.
- **F7** (major, segment 13): «한 해 동안의 지출» can read as ordinary expenditure, and «최근에는 그 약 삼분의 이» can point back to the earlier stock instead of the stock against which recent spending was measured.  
  Proposed fix: 2016–17년에는 한 해 동안 지출된 비트코인 양이 당시 이미 존재하던 비트코인 양의 거의 전부에 해당했습니다. 최근에는 연간 지출량이 이미 존재하던 비트코인 양의 약 삼분의 이에 해당합니다.
- **F8** (major, segment 22): «돈 전체는 느려질 것입니다» says the money itself would slow down, obscuring the analogy about how often the money moves.  
  Proposed fix: 여러분의 돈에서 오래된 저축이 차지하는 몫이 커진다면, 지갑 속 현금을 예전과 똑같이 쓰더라도 돈 전체가 움직이는 속도는 느려질 것입니다.
- **F9** (major, segment 23): «두 살 된 작은 코인» sounds like an age label for a living thing and does not clearly tell a cold reader that the chart compares small pieces of bitcoin that were created two years earlier.  
  Proposed fix: 생성된 지 두 해 된 작은 비트코인 코인은 요즘 2013–16년보다 더 자주 지출됩니다
- **F10** (major, segment 24): The standalone subtitle «코인 크기별로, 코인이 …» never identifies what kind of coin is being measured.  
  Proposed fix: 비트코인 코인의 크기별로, 2013–16년보다 얼마나 더 자주 지출되었는지
- **F11** (major, segment 25): «코인은 … 영보다 위에 있으며» makes the coins, rather than the frequency difference, the thing above zero. «코인당 한 해 약 +0.18» also leaves the unit implicit in standalone alt text.  
  Proposed fix: 2014년부터 2026년까지 비트코인 코인의 크기별로, 2013–16년의 같은 나이 코인보다 코인당 한 해에 몇 번 더 지출되었는지 보여 주는 꺾은선 그래프입니다. 0.01 비트코인 미만 코인은 2018년부터 비교 대상보다 더 자주 지출되었고, 2023–25년에는 그 차이가 코인당 연 약 +0.18회였습니다. 더 큰 코인의 차이는 영에 가깝거나 그보다 낮았습니다.
- **F12** (major, segment 30): «코인은 … 영보다 위에 있으며» obscures that zero refers to a difference in spending frequency; «약 +0.18» omits the unit of that difference.  
  Proposed fix: 2014년부터 2026년까지 비트코인 코인의 크기별로, 2013–16년의 같은 나이 코인보다 코인당 한 해에 몇 번 더 지출되었는지 보여 주는 꺾은선 그래프입니다. 0.01 비트코인 미만 코인은 2018년부터 비교 대상보다 더 자주 지출되었고, 2023–25년에는 그 차이가 코인당 연 약 +0.18회였습니다. 더 큰 코인의 차이는 영에 가깝거나 그보다 낮았습니다.
- **F13** (major, segment 35): «각 선은 코인 크기 하나» can suggest an exact coin size rather than a size group. The reading «코인당 한 해 +0.21» does not name the unit.  
  Proposed fix: <b>읽는 방법:</b> 각 선은 비트코인 코인의 크기 구간 하나를 나타냅니다. 영보다 위는 그 구간의 코인이 2013–16년의 같은 나이 코인보다 더 자주 지출되었다는 뜻입니다. 작은 코인의 선은 2018년부터 해마다 영보다 위였습니다(2025년에는 코인당 연 +0.21회). 속이 빈 점은 한 해 전체가 아닌 2026년 12월 11일까지를 나타냅니다.
- **F14** (critical, segment 48): «비트코인 한 개당» invites a count of individual coins. The denominator is an amount of bitcoin, and the numerator is the amount spent per year.  
  Proposed fix: 이미 존재하던 비트코인 한 BTC당 한 해에 지출된 비트코인 양, 2012–26년. 두 가지 비교를 함께 표시합니다.
- **F15** (critical, segment 49): «비트코인 100개 중 … 거의 100개 … 약 67개» makes an amount-based rate sound like a count of separately identified coins out of a group of 100.  
  Proposed fix: 2012년부터 2026년까지 하락하는 꺾은선 그래프입니다. 당시 존재하던 비트코인 100 BTC당 한 해 지출량은 2016–17년에 거의 100 BTC, 2023–25년에 약 67 BTC였습니다. 더 오래된 코인이 감소분의 일부를 설명합니다. 사람이 아니라 코인을 대상으로 한 수치입니다.
- **F16** (critical, segment 54): «100개 중 … 100개 … 67개» presents the chart’s BTC amounts as counts of individual coins.  
  Proposed fix: 2012년부터 2026년까지 하락하는 꺾은선 그래프입니다. 당시 존재하던 비트코인 100 BTC당 한 해 지출량은 2016–17년에 거의 100 BTC, 2023–25년에 약 67 BTC였습니다. 더 오래된 코인이 감소분의 일부를 설명합니다. 사람이 아니라 코인을 대상으로 한 수치입니다.
- **F17** (critical, segment 59): «하락의 약 절반이 설명될 것이지만» can read as a future claim instead of a result under the preceding counterfactual. «그 범위» then leaves unclear what the two-fifths-to-nearly-all range describes.  
  Proposed fix: 그 가정에서는 코인의 나이 구성 변화만으로 감소분의 약 절반이 설명될 것입니다. 다만 그렇게 설명될 수 있는 몫은 감소분의 오분의 이에서 거의 전부까지입니다.
- **F18** (major, segment 66): «지출된 가치» and «코인들의 가치» can be read as market values rather than quantities of bitcoin. The label defines an amount-based rate.  
  Proposed fix: 기존 코인에서 한 해 동안 지출된 비트코인 양을 그 코인들에 담겨 있던 비트코인 양으로 나눈 값.
- **F19** (major, segment 69): «지갑이 … 나머지 금액을 돌려받는 방식» reverses the direction: the English describes how wallets return the remainder as change, not how wallets receive it.  
  Proposed fix: 지갑이 트랜잭션에서 남은 금액을 돌려주는 방식이 달라지는 것이 한 예입니다. 이렇게 돌려주는 금액을 거스름돈이라고 합니다.
- **F20** (major, segment 73): «해마다 … 비교합니다. 예를 들어» suggests a separate comparison every year and makes the specified comparison between the two periods sound merely illustrative.  
  Proposed fix: 그래서 서로 다른 시기의 같은 나이 코인을 비교합니다. 2023–25년에 생성된 지 이 년에서 사 년 된 코인을 2013–16년에 그 나이였던 코인과 비교합니다.
- **F21** (major, segment 78): The first use of «체인» leaves a key term in the holding-period limitation unexplained for a general reader.  
  Proposed fix: 체인(비트코인의 공개 블록체인 기록)은 누군가가 비트코인을 얼마나 오래 보유했는지 보여 주지 않습니다.
- **F22** (major, segment 89): «비트코인이 얼마나 빠르게 손을 바꾸는지» literally makes bitcoin the thing changing its hands. The gloss concerns bitcoin passing between owners and is not a definition of the study’s own measure.  
  Proposed fix: 다른 곳에서 본 <dfn>유통 속도</dfn> 수치, 즉 비트코인이 한 소유자에게서 다른 소유자에게 얼마나 빠르게 넘어가는지를 나타내는 수치와 같은 것입니까?
- **F23** (major, segment 94): In «비중이 … 떨어졌고 미해결이 되었습니다», the grammatical subject remains the share. «Unresolved» is the resulting classification, not a property of the numerical share.  
  Proposed fix: 각 기간의 시작 시점에 실제로 존재한 코인을 정확히 집계하자, 코인의 나이 구성 변화로 설명되는 비중은 약 사분의 삼에서 약 절반으로 낮아졌고, 결과 판정은 미해결로 바뀌었습니다.
- **F24** (critical, segment 98): «검정이 넘어야 하는 기준» makes the test itself clear a threshold rather than identifying each test’s passing criterion. «이후의 수정은 … 발행하며» also reads as a statement about revisions going ahead, rather than what would happen if there were a revision.  
  Proposed fix: 검정과 각 검정의 통과 기준, 비교 기간은 첫 실행 전에 정해졌고 바뀌지 않았습니다. 다만 코인의 생성 시점을 정하는 방식과 실행 시점은 계획과 달랐으며, 무엇이 어떻게 달랐는지는 정정 기록에 나와 있습니다. 나중에 수정할 일이 생기면 날짜를 붙인 새 버전으로 발행하고 이 버전도 남겨 둡니다.
- **F25** (major, segment 105): The trailing «와 함께» reads as a dangling instruction to do something together with another study, rather than identifying the related study for the question.  
  Proposed fix: <span class="muted">관련 연구: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins are spent more, but the gap shrank</a> [큰 비트코인 코인이 더 많이 지출되지만, 격차는 줄었습니다].</span>
- **F26** (major, segment 118): The first «sats» threshold is unglossed. Later, «네 분기 부트스트랩 블록» can be read as four blocks rather than bootstrap blocks of four quarters each, a distinction that changes how the sensitivity check is understood.  
  Proposed fix: At first use: «1,000 sats 이상의 출력(sat은 비트코인의 일억분의 일)». In the sensitivity sentence: «조건 (a)의 하한은 0.05를 0.002 넘을 뿐이며, 분기 네 개를 한 블록으로 묶어 부트스트랩하면 하한이 0.042로 떨어져 판정은 미해결이 됩니다.»
- **F27** (critical, segment 120): «더 큰 출력은 영과 구분되지 않음» makes the outputs themselves sound indistinguishable from zero. The comparison with zero is about their spending-frequency differences relative to the age-based reference.  
  Proposed fix: 0.01 BTC 미만의 출력은 2013–16년의 나이별 지출률로 예측한 것보다 더 자주 지출되었으나, 더 큰 출력에서는 실제 지출 빈도와 예측 빈도의 차이를 영과 구별할 수 없었음
- **F28** (major, segment 124): «두 분기 블록을 넷», «한 분기 블록», «네 분기 블록» do not consistently distinguish the number of blocks drawn from the number of quarters in each block.  
  Proposed fix: 초기 기간에서는 한 번 재표집할 때마다 분기 두 개를 묶은 블록을 네 개만 뽑습니다. … 조건 (a)의 하한은 블록당 한 분기일 때 0.063, 동결된 규칙대로 블록당 두 분기일 때 0.052, 블록당 네 분기일 때 0.042이며, 마지막 경우의 판정은 미해결입니다.
- **F29** (major, segment 126): «새로 나온 것은 대안 설정과 구간 추정 결과» presents the alternative specifications as outputs of the run instead of specifications newly used in it.  
  Proposed fix: 이번 실행에서는 대안 설정을 새로 적용하고 구간을 새로 산출했습니다. 탐색 때 보지 않은 별도의 과거 데이터를 사용한 것은 아닙니다.
- **F30** (major, segment 140): «라이트닝 네트워크(Lightning Network) 같은 세컨드 레이어» replaces one unexplained term with another. Repeating the English name does not gloss Lightning, and the reader may miss which payments the study cannot see.  
  Proposed fix: <b>제외된 것.</b> 1,000 sats 미만의 코인은 제외합니다. 라이트닝 네트워크처럼 비트코인 기본 체인 밖에서 지불을 처리하는 2계층에서 이루어진 지불은 이 기록에 나타나지 않습니다.
- **F31** (major, segment 145): «기준 스톡의 0.5% 미만을 보유한 나이대» makes an age band a holder. The rule uses the share of the reference stock that falls within the age band.  
  Proposed fix: 기준 스톡에서 차지하는 비중이 0.5% 미만인 나이대에는 바로 한 단계 더 어린 나이대의 해저드를 적용합니다.
- **F32** (major, segment 156): «검증» conflates this statistical test with the separate validation of the extraction and snapshot comparison.  
  Proposed fix: 실행 전에 정해 둔 검정
- **F33** (major, segment 182): «버전 2는 … 담고 있습니다» attributes the later corrections and additions to version 2 itself, rather than describing version 2.4 as version 2 plus those changes.  
  Proposed fix: <b>버전:</b> 이 페이지는 버전 2.4입니다. 정확한 분기 시작 데이터로 만든 버전 2에 아래의 수정 사항(2.1), 2.2에서 추가한 문헌, 2.3에서 추가한 “대안에도 살아남는 것” 표를 반영한 버전입니다.
- **F34** (major, segment 184): «분기 시작 시점의 소속» does not say what was wrongly included, and «표시 변형» does not clearly identify a separately labeled analysis variant.  
  Proposed fix: «11번 지적: 분기 시작 시점의 스톡에 어떤 출력이 포함되는지». Later: «별도로 표시한 변형 분석에서는 2009년 지출분도 차감했으나, 중요한 변화는 없었습니다(H1 0.54, H2 0.81).»
- **F35** (major, segment 196): «코인 전체가 오래되었는가» can mean that every coin got older rather than that the stock shifted toward older coins. «해마다» also suggests comparisons run separately each year rather than comparisons across years.  
  Proposed fix: 둘째, 전체 코인의 나이 구성이 더 오래된 쪽으로 바뀌었습니까? … 둘을 구분하기 위해, 인구통계학의 표준 방법을 사용해 서로 다른 시기의 같은 나이 코인을 비교합니다.
- **F36** (major, segment 198): The heading «작은 코인» does not say that the subject is pieces of bitcoin, so it is not clear when read on its own.  
  Proposed fix: 작은 비트코인 코인은 예전보다 더 자주 지출됩니다
- **F37** (critical, segment 201): «나머지 두 크기 등급 중 더 큰 쪽» identifies the physically larger size class. The +0.22 is measured against the higher of the two other classes’ frequency differences from the same-age reference, not against the larger class by BTC size.  
  Proposed fix: 작은 코인과 다른 크기의 코인 사이의 차이는 최종 실행 전에 정한 기준을 넘었습니다. 같은 나이의 과거 코인과 비교한 지출 빈도 차이를 크기 등급별로 보면, 작은 코인의 차이는 나머지 두 등급의 차이 중 더 높은 값보다 코인당 연 +0.22회 컸습니다(범위 +0.14~+0.33).
- **F38** (critical, segment 202): «기존 코인 중 오래된 코인의 비중은 커졌다» introduces what reads as a share of the number of coins. The heading says the coins got older; the share reported below is a share of the bitcoin amount, not a coin count.  
  Proposed fix: 움직인 비트코인 양은 줄었고, 기존 코인의 나이 구성은 더 오래된 쪽으로 바뀌었습니다
- **F39** (critical, segment 206): «사 년 이상 지출되지 않은 코인에 담긴 전체 비트코인의 비중» puts «전체» inside the description of the bitcoin in old coins, obscuring the denominator for 21% and 39%. The denominator is all bitcoin.  
  Proposed fix: 2012년부터 2026년까지의 누적 띠 그래프입니다. 전체 비트코인 양에서 사 년 이상 지출되지 않은 코인에 담긴 양이 차지하는 비중은 2016년 21%에서 2025년 39%로 올랐습니다. 사람이 아니라 코인에 대한 수치입니다.
- **F40** (critical, segment 214): «코인에 담긴 전체 비트코인의 비중» does not clearly say that 21% and 39% are shares of all bitcoin, with the amount in coins unspent for at least four years as the numerator.  
  Proposed fix: 2012년부터 2026년까지의 누적 띠 그래프입니다. 전체 비트코인 양에서 사 년 이상 지출되지 않은 코인에 담긴 양이 차지하는 비중은 2016년 21%에서 2025년 39%로 올랐습니다. 사람이 아니라 코인에 대한 수치입니다.
- **F41** (major, segment 222): «맨 위의 층, 즉 가장 오래된 코인은 … 커집니다» turns multiple upper bands getting thicker into the oldest coins themselves growing larger.  
  Proposed fix: 나이가 가장 많은 코인 집단을 나타내는 위쪽 띠들은 시간이 지날수록 두꺼워집니다.
- **F42** (major, segment 232): «기존 비트코인의 가치» can be read as its market value. The chart divides the existing bitcoin amount across coin age groups.  
  Proposed fix: 기존 비트코인 양에서 각 나이대의 코인에 담긴 양이 차지하는 비중.
- **F43** (major, segment 239): In the standalone title, «지출 감소» can mean a drop in purchases or in the number of spends. The percentages refer to the decline in the amount of bitcoin spent.  
  Proposed fix: 비트코인 코인의 나이 변화는 지출량 감소분의 37%에서 60%를 설명할 수 있습니다
- **F44** (major, segment 241): «코인이 더 오래 머문 것으로 설명될 수 있는 지출된 비트코인 감소의 비중» obscures both the quantity that fell and the age-based explanation being estimated.  
  Proposed fix: 비트코인 코인을 나이별로 나누는 27가지 방법을 각각 점 하나로 표시한 그래프입니다. 모든 점은 37%와 60% 사이에 있습니다. 이는 지출된 비트코인 양의 감소분 가운데 코인의 나이 구성이 더 오래된 쪽으로 바뀐 것으로 설명할 수 있는 비중입니다.
- **F45** (major, segment 246): «시작 기간 세 가지» can be read as three early comparison windows. The chart explanation identifies them as the three reference periods.  
  Proposed fix: 점: 기준 기간 세 가지. 음영: 주된 나이 묶음 방식의 95% 구간.
- **F46** (major, segment 247): «코인이 더 오래 머문 것으로 설명될 수 있는 지출된 비트코인 감소의 비중» leaves the standalone reader to infer that the percentages apply to a decline in the amount spent and are estimates based on the age mix.  
  Proposed fix: 비트코인 코인을 나이별로 나누는 27가지 방법을 각각 점 하나로 표시한 그래프입니다. 모든 점은 37%와 60% 사이에 있습니다. 이는 지출된 비트코인 양의 감소분 가운데 코인의 나이 구성이 더 오래된 쪽으로 바뀐 것으로 설명할 수 있는 비중입니다.
- **F47** (major, segment 252): «시작 기간 세 가지» can point to the early comparison windows rather than the reference periods varied in this chart.  
  Proposed fix: 점: 기준 기간 세 가지. 음영: 주된 나이 묶음 방식의 95% 구간.
- **F48** (major, segment 268): «더 지출되지만 … 덜 지출됩니다» in this standalone chart title can suggest total quantities or spending frequency, rather than the annual share spent for each age group.  
  Proposed fix: 수년간 지출되지 않았던 비트코인은 연간 지출 비중이 예전보다 높았지만, 새로 만들어진 비트코인보다는 낮았습니다
- **F49** (major, segment 269): «코인에 대해 … 지출된 비트코인의 비중» can mean the share of all spending attributable to these coins. The denominator is the bitcoin contained in the four-to-eight-year-old coins.  
  Proposed fix: 사 년에서 팔 년 동안 지출되지 않았던 코인에 담긴 비트코인 중 한 해에 지출된 비중
- **F50** (major, segment 270): «지출된 가치의 비중» can be read as a share of market value and does not identify the denominator within each age group.  
  Proposed fix: 코인이 지출되지 않았던 기간별로, 그 코인에 담긴 비트코인 중 한 해 동안 지출된 비중을 세 시기에 걸쳐 비교한 꺾은선 그래프입니다. 격자선 한 칸마다 눈금값이 열 배씩 달라집니다. 사 년에서 팔 년 동안 지출되지 않았던 코인의 연간 지출 비중은 2013–16년에 약 2%, 2022–25년에 22%였습니다.
- **F51** (major, segment 278): «지출된 가치의 비중» leaves the standalone reader without a clear Bitcoin denomination or an age-group denominator.  
  Proposed fix: 코인이 지출되지 않았던 기간별로, 그 코인에 담긴 비트코인 중 한 해 동안 지출된 비중을 세 시기에 걸쳐 비교한 꺾은선 그래프입니다. 격자선 한 칸마다 눈금값이 열 배씩 달라집니다. 사 년에서 팔 년 동안 지출되지 않았던 코인의 연간 지출 비중은 2013–16년에 약 2%, 2022–25년에 22%였습니다.
- **F52** (major, segment 296): «보유된 가치» suggests wealth held by people or market value. The denominator is the bitcoin contained in coins of each age.  
  Proposed fix: 각 나이대에서 한 해 동안 지출된 비트코인 양을 그 나이대의 코인에 담겨 있던 비트코인 양으로 나눈 값.
- **F53** (major, segment 299): The repeated title «두 살 된 작은 코인» uses a human-age expression where the chart is measuring time since the pieces of bitcoin were created.  
  Proposed fix: <b>생성된 지 두 해 된 작은 비트코인 코인은 요즘 2013–16년보다 더 자주 지출됩니다.</b>
- **F54** (critical, segment 300): «하락의 약 절반이 설명될 것입니다» reads as a categorical future claim before the hypothetical condition is introduced. The English gives a counterfactual calculation, with a range.  
  Proposed fix: 나이별 지출 빈도가 2013–16년과 같았다고 가정하면, 코인의 나이 구성 변화만으로 감소분의 약 절반이 설명될 것입니다(범위 39%에서 96%).
- **F55** (major, segment 303): «잔돈» replaces the fixed transaction term «거스름돈». «오래된 코인이 어려 보입니다» sounds like a visual impression rather than a change in the age shown by the record.  
  Proposed fix: «지갑이 거스름돈을 돌려주는 방식의 변화». Later: «대형 수탁 기관이 자기 코인을 옮기면 기록상 오래된 코인의 나이가 더 짧게 잡힙니다.»
- **F56** (major, segment 333): «각각을 공개된 출력 결과와 대조합니다» does not make clear that each rerun is checked against its own corresponding published output.  
  Proposed fix: 공개된 합계, 로더 수정판 보완 데이터, 첫 번째 실행의 데이터에 각각 동결된 검정을 실행하고, 각 실행 결과를 그에 해당하는 공개 결과와 대조합니다.

## Could not verify

- Whether the chart label quoted in segment 234, “Older coins explain part of the slowdown,” exactly matches its heading in the rendered Korean article; no corresponding heading is identified in the supplied segments.
- How chart labels, units and first-use glosses are positioned in the rendered page and chart images; only the text segments were supplied.

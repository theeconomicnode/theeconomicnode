# Translation review: /ko/work-with-us/sample-standard/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0f25e8829d36c717c6513df7de0e9b56d1db07b22efb4e443a3badeae14f14db`; 19397 tokens in, 10285 out; about $0.07.

## Verdict

Only after the fixes below. The translation is not yet faithful enough to publish as a labelled translation: several passages obscure which coins were counted, what the percentages measure, or what the evidence cannot establish. The title and chart alt text also replace the English’s plain description of the lock with unexplained jargon.

## Findings

- **F1** (major, segment 1): The standalone title replaces “multi-key locks” with “멀티시그 잠금,” which does not tell an unfamiliar reader that the locks name several keys.  
  Proposed fix: 표준 조사 샘플: 금액이 더 큰 비트코인 코인과 여러 키를 지정하는 잠금
- **F2** (major, segment 5): “멀티시그 잠금을 더 자주 사용할까요?” leaves the lock type unexplained and makes the coins sound as if they actively use the locks.  
  Proposed fix: 금액이 더 큰 비트코인 코인(비트코인의 개별 조각)에는 여러 키를 지정하는 잠금이 더 흔할까요?
- **F3** (major, segment 6): “코인의 크기가 지출될 때” can read as though the size is spent. This is also the first use of “지출,” before the explanation that it means movement, and “가상의 고객 보고서” can make the report itself sound fictional.  
  Proposed fix: 코인이 지출될 때(옮겨졌다는 뜻) 드러나는 잠금 방식이 코인의 크기와 어떤 관계가 있는지, 그리고 그 관계가 시간에 따라 어떻게 달라졌는지를 다룬 고객용 보고서 샘플입니다.
- **F4** (major, segment 8): “사람이나 기관이 자산을 어떻게 지키는지” broadens the limitation to assets generally; “their holdings” here refers to the bitcoin they hold.  
  Proposed fix: 블록체인에는 소유자나 전체 보유량이 아니라 개별 코인이 기록됩니다. 따라서 이 보고서는 코인이 지출될 때 코인을 측정하며, 사람이나 기관이 보유한 비트코인을 어떻게 보호하는지는 측정하지 않습니다.
- **F5** (major, segment 12): The summary’s “멀티시그 잠금” replaces the plain description of what was observed with an unexplained technical label.  
  Proposed fix: <strong>1. 중간 크기 코인에서는 여러 키를 지정하는 잠금이 더 자주 관찰됐습니다.</strong> 시험한 세 기간 모두에서, 0.1~1비트코인에 해당하는 코인은 0.01비트코인 미만인 코인보다 이런 잠금이 더 자주 관찰됐습니다.
- **F6** (critical, segment 14): “10,000~100,000달러 구간의 비중이 가장 높았습니다” can be read as saying this group contained the largest share of all coins. The finding is about the share within that group showing a multi-key lock.  
  Proposed fix: 달러 가치로 보면, 2020~22년과 2023~25년 모두 여러 키를 지정하는 잠금이 관찰된 코인의 비중은 10,000~100,000달러 구간에서 가장 높았습니다(수치는 3절).
- **F7** (critical, segment 15): “코인 하나씩 지출된 건” can mean coins were moved one after another. The denominator is cases in which only one coin was spent.  
  Proposed fix: 핵심 비교: 코인 한 개만 지출된 건 가운데 여러 키를 지정하는 잠금이 드러난 건의 비중. 아주 작은 코인은 0.01비트코인 미만, 중간 크기 코인은 0.1~1비트코인입니다.
- **F8** (critical, segment 22): “코인 하나씩 지출되어 멀티시그 잠금을 보인 비트코인 코인의 비중” can read as the share of all Bitcoin coins meeting both conditions. The denominator is only coins spent on their own. The standalone alt text also introduces “멀티시그” in place of the plain lock description.  
  Proposed fix: 단독으로 지출된(옮겨진) 비트코인 코인 가운데 여러 키를 지정하는 잠금이 드러난 코인의 비중을 나타낸 막대그래프입니다. 0.01비트코인 미만인 아주 작은 코인: 2017~2019년 5.0%, 2020~2022년 4.1%, 2023~2025년 0.5%. 0.1~1비트코인에 해당하는 중간 크기 코인: 각각 21.0%, 23.7%, 11.1%. 2023~2025년에는 더 새로운 코인 형식이 일부 잠금을 가릴 수 있습니다.
- **F9** (critical, segment 26): The standalone caption ends with “코인 하나씩 지출된 건,” which can suggest sequential spending instead of restricting the chart to coins spent on their own.  
  Proposed fix: 2025년 12월 17일까지 단독으로 지출된(옮겨진) 코인만 집계했습니다.
- **F10** (major, segment 29): “코인은 더 복잡한 키 구성을 쓸 가능성” makes the coin sound like the party that uses the arrangement, rather than the thing to which the arrangement applies.  
  Proposed fix: “금액이 더 큰 비트코인 코인에는 더 복잡한 키 구성이 적용되어 있을 가능성이 더 클까요? 이 경향은 시간에 따라 어떻게 달라지고 있나요?”
- **F11** (critical, segment 31): “코인 하나씩 지출된 건” does not clearly restrict the scoped question to spends involving just one coin.  
  Proposed fix: 코인 한 개만 지출된 건 가운데 여러 키를 지정하는 잠금이 드러난 건의 비중은 코인의 크기에 따라 어떻게 달랐으며, 기간이 바뀌면서 어떻게 달라졌나요?
- **F12** (major, segment 33): “저희가 발행한 연구가 읽은 것” is a literal rendering that obscures the relationship between the data source and the published study.  
  Proposed fix: 저희가 발표한 연구(2026년 12월 22일)에서 읽어 들인 공개 비트코인 블록체인 데이터
- **F13** (critical, segment 37): “코인 하나씩 지출된 건(코인 하나의 지출)” does not clearly define the unit as a coin moved on its own; the parenthetical can also sound like an expenditure.  
  Proposed fix: 단독으로 지출된 코인(코인 한 개만 지출된 건)
- **F14** (major, segment 39): “그런 지출” can read as expenditures, and “멀티시그(다중 키)” leads with jargon where the English gives the plain lock description first.  
  Proposed fix: 코인 한 개만 지출된 건 가운데 여러 키를 지정하는 잠금(멀티시그 잠금)이 드러난 건의 비중
- **F15** (major, segment 46): “코인 하나씩 지출된 건” can describe how coins were processed in sequence rather than which spends were classified.  
  Proposed fix: <strong>공개 블록체인을 스캔해 코인 한 개만 지출된 건을 분류했습니다.</strong> 코인 크기, 기간, 각 건에서 드러난 잠금을 기준으로 했습니다.
- **F16** (major, segment 47): “합리적인 다른 측정 선택 아래에서” is a literal calque, and “다뤘습니다” leaves unclear that the results were tested under the two stated measurement choices, not merely discussed.  
  Proposed fix: <strong>결과를 시험했습니다.</strong> 각 기간에서 시험하고, 측정 방식을 합리적으로 달리했을 때도 시험했습니다. 코인 크기를 비트코인 단위 대신 달러 가치로 재는 경우와, 여러 키를 지정하는 잠금을 가릴 수 있는 더 새로운 형식(Taproot)을 고려하는 경우를 살폈습니다.
- **F17** (critical, segment 50): “멀티시그 잠금의 비중” can read as a share of locks. The heading reports the share of mid-sized coins that showed this type of lock.  
  Proposed fix: 여러 키를 지정하는 잠금이 관찰된 코인의 비중은 중간 크기 구간에서 더 높았습니다
- **F18** (critical, segment 51): “첫 번째 시험은 세 기간 모두에서 유지되었습니다” says the test itself was maintained, not that its criterion was met in all three periods.  
  Proposed fix: 세 기간 모두에서 연구의 첫 번째 시험 기준을 충족했습니다.
- **F19** (critical, segment 52): “코인 하나씩 지출된 건” leaves the table’s denominator open to a sequential-spending reading.  
  Proposed fix: 코인 크기와 기간별로 본, 코인 한 개만 지출된 건 가운데 여러 키를 지정하는 잠금이 드러난 건의 비중
- **F20** (critical, segment 58): “그 수치의 비중을 크게 두기 어렵습니다” sounds like another numerical share. The limitation is that few spends make the group’s figures carry little evidential weight.  
  Proposed fix: 100비트코인 이상 구간에서는 코인이 지출된 건수가 적으므로 이 구간의 수치에 큰 무게를 둘 수 없습니다.
- **F21** (critical, segment 60): “멀티시그 지출을 키 하나의 지출처럼” can sound as though a key is spent or as though the number of keys actually used was measured. The limitation concerns how the lock appears in the record.  
  Proposed fix: 더 새로운 코인 형식인 Taproot에서는 여러 키를 지정하는 잠금이 있는 코인도 지출될 때 키 하나만 지정하는 잠금이 있는 것처럼 보일 수 있습니다. 따라서 2023~25년의 비중은 하한값입니다.
- **F22** (critical, segment 63): “코인 하나씩 지출된 건” blurs the denominator, and “그날” does not identify the day used for the dollar valuation in this table label.  
  Proposed fix: 코인의 지출 당일 달러 가치별로 본, 코인 한 개만 지출된 건 가운데 여러 키를 지정하는 잠금이 드러난 건의 비중
- **F23** (critical, segment 72): “아주 작은 코인의 비중이 0.5%로 떨어졌기 때문” can attribute 0.5% to the fraction of coins that were tiny, rather than the fraction of tiny coins that showed a multi-key lock.  
  Proposed fix: 2023~25년의 비율이 큰 것은 아주 작은 코인 가운데 여러 키를 지정하는 잠금이 관찰된 비중이 0.5%로 떨어졌기 때문일 뿐입니다.
- **F24** (critical, segment 75): “마지막 수치인 0.30” calls 0.30 the last value, although 0.79 is last in the list. The interval belongs to the 2020–22 value for the last size group.  
  Proposed fix: 마지막 크기 구간인 100비트코인 이상 구간의 2020~22년 비율은 0.30이었고, 그 구간은 0.21~0.42였습니다.
- **F25** (critical, segment 76): “Taproot 키 하나 지출” does not make clear that the scenario starts with spends that appear to have a one-key lock. “아주 작은 코인은 18.4%, 중간 크기 코인은 15.9%” also leaves the percentages’ referent implicit.  
  Proposed fix: 2023~25년에 Taproot에서 키 하나만 지정하는 잠금으로 보인 지출 건이 모두 실제로는 여러 키를 지정하는 잠금을 가리고 있었다면, 그런 잠금이 있는 코인의 비중은 아주 작은 코인에서 18.4%, 중간 크기 코인에서 15.9%에 이를 것입니다.
- **F26** (major, segment 78): “코인은 보유량이 아닙니다” reads as a statement about units rather than the distinction between one recorded coin and an owner’s holdings. “여러 사람을 위해” also blurs that a service can spend on their behalf.  
  Proposed fix: <strong>소유와 전체 보유량.</strong> 개별 코인 하나가 소유자의 전체 보유분을 뜻하지는 않습니다. 한 소유자가 코인을 여러 개 보유할 수 있고, 거래소나 지갑 서비스가 여러 사람을 대신해 코인을 지출할 수 있습니다.
- **F27** (major, segment 82): “여러 개 중 하나라는 패턴” does not say what there is more than one of or that one key suffices. This obscures what the classifier counts as multi-key.  
  Proposed fix: 분류기는 여러 키 중 하나만 있으면 되는 패턴도 다중 키 잠금으로 집계하며, Taproot script의 한 유형은 포착하지 못합니다.
- **F28** (critical, segment 82): “개별 수치의 비중을 크게 두기 어렵습니다” turns a limitation on evidential weight into wording that sounds like a numerical share.  
  Proposed fix: 100비트코인 초과 구간에서는 코인이 지출된 건수가 적으므로 개별 수치에 큰 무게를 둘 수 없습니다.
- **F29** (critical, segment 82): “나머지 100건 중 99건” can make the 100 sound like the remaining sample. The tests used the 99 left out of each original 100 after the exploratory sample was removed.  
  Proposed fix: 탐색 분석에는 매년 전체 100건 중 1건을 표본으로 사용했습니다. 이후 확인 시험에는 전체 100건 중 탐색에 쓰지 않은 나머지 99건을 사용했습니다.
- **F30** (critical, segment 84): “서비스가 관리하는 코인” is broader than “service-controlled coins.” Managing or administering coins does not necessarily mean controlling them, which is the distinction the evidence would need to establish.  
  Proposed fix: 그러려면 서비스가 통제하는 코인을 다른 코인과 구분할 수 있는 증거가 필요한데, 블록체인만으로는 그런 증거를 신뢰할 만하게 얻을 수 없습니다.
- **F31** (critical, segment 87): “중간 크기 코인의 비중” can mean the share of coins that are mid-sized, “구간이 차이 없음 위” obscures the interval criterion, and “중간 크기 코인보다 50% 이상 오르는” can sound like a rise over time rather than a comparison with the mid-sized share.  
  Proposed fix: <strong>실행 전에 정한 시험.</strong> 여러 키를 지정하는 잠금이 관찰된 비중은 중간 크기 코인에서 아주 작은 코인의 해당 비중보다 최소 두 배여야 하며, 추정 구간 전체가 차이가 없음을 나타내는 값보다 높아야 합니다. 1비트코인을 넘는 어느 크기 구간에서도 이 비중은 중간 크기 코인의 해당 비중보다 50% 이상 높아서는 안 됩니다.
- **F32** (critical, segment 88): “2013년 1월 1일부터 2025년 12월 17일까지 동결된 스캔” can attach the dates to when the scan was frozen or conducted. They delimit the spends counted.  
  Proposed fix: <strong>동결된 스캔.</strong> 동결된 스캔을 사용해 공개 블록체인에서 2013년 1월 1일부터 2025년 12월 17일까지의 코인 지출 건수를 집계하고, 코인 크기 여섯 구간과 네 기간으로 나눴습니다.
- **F33** (critical, segment 89): “따로 남겨 둔 100건 중 99건” can imply that 100 were held out and 99 of those were used. “두 결과를 똑같이 보고했습니다” can also suggest identical reported outcomes rather than equal treatment in reporting.  
  Proposed fix: 시험은 전체 100건 중 탐색에 쓰지 않고 따로 남겨 둔 99건으로 진행했으며, 두 시험의 결과는 같은 방식으로 보고했습니다.
- **F34** (major, segment 93): “보고된 결과는 … 연구를 다시 실행한 것입니다” equates the results with the act of rerunning the study. The disclosure identifies which run produced the reported results.  
  Proposed fix: 보고된 결과는 프로토콜에 정해진 무작위 시드로 다시 실행해 얻은 것입니다. 첫 실행에서는 약간 다른 시드를 사용했으며, 연구에는 이처럼 프로토콜에서 벗어난 사실이 기록되어 있습니다.
- **F35** (critical, segment 94): “구간을 다시 실행할 수 없습니다” does not clearly state the reproducibility limitation: the package alone lacks the inputs needed to recalculate the intervals.  
  Proposed fix: 스캔에서 생성된 일별 건수는 공개되지 않아 패키지만으로는 구간을 다시 계산할 수 없습니다. 코드와 풀 노드가 있으면 체인(블록체인)에서 데이터를 읽어 전체 스캔을 다시 실행할 수 있습니다.

## Could not verify

Nothing listed.

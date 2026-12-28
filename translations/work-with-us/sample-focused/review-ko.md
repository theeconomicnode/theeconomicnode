# Translation review: /ko/work-with-us/sample-focused/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `21b3269bf41a2b04f7f5769913c47db0526cbf9a0ef3876b400db866934adf4a`; 16212 tokens in, 10241 out; about $0.07.

## Verdict

Only after the fixes below. The Korean obscures what several headline figures measure, drops a qualification on the recorded-time finding, and changes parts of the report’s limitations and proposed follow-up.

## Findings

- **F1** (major, segment 5): “고객과 의뢰 내용은 가상” says the client and the content of the commission are fictional. The disclosure says the client and the engagement itself are fictional, not that the research content is made up.  
  Proposed fix: 고객과 의뢰 건은 가상이며, 바탕이 된 연구와 그 연구에서 얻은 발견은 실제입니다.
- **F2** (major, segment 7): “채굴자들은 업계로서” does not clearly convey that the incentive is being considered at the level of the mining industry as a whole.  
  Proposed fix: 채굴 업계 전체로 보면, 난이도 조정 전에 채굴 속도를 늦출 유인이 있는 것으로 보입니다. 실제로 속도를 늦춥니까? 그렇다면 얼마나 늦춥니까?
- **F3** (critical, segment 14): In “의미가 있을 만큼 큰 속도 저하나 더 늦은 기록 시각의 흔적은 찾지 못했습니다,” the size qualification attaches to the slowdown alone. The Korean can therefore be read as finding no sign of later recorded times at all.  
  Proposed fix: 네트워크 전체의 평균을 살펴본 결과, 속도 저하와 기록 시각의 지연 어느 쪽에서도 의미가 있을 만큼 큰 효과의 징후는 찾지 못했습니다.
- **F4** (major, segment 17): “발행된 블록 시각에 다시 실행하자” can mean the code was run at the published block times rather than run using those times as data. The first use of “체인” also lacks its required gloss.  
  Proposed fix: 공개된 블록 시각 데이터를 사용해 동결된 코드를 다시 실행한 결과, 공개된 결과 파일과 바이트 단위로 일치했습니다. 여기서는 체인(블록체인)의 데이터를 독립적으로 읽어 오지는 않았습니다.
- **F5** (critical, segment 18): “마지막 하루는 … 1.6% 느리게 진행되었고” makes the day itself sound slower rather than the pace at which blocks arrived. “각 기간의 마지막 블록은 … 74초 늦게 기록되었습니다” can mean every last block was logged exactly 74 seconds late; the result is an average shift in the time written into those blocks.  
  Proposed fix: 시험한 235개 기간에서, 기간 중간에 같은 비교를 한 값을 빼고 나면 마지막 날의 블록 생성 속도는 그 앞 닷새보다 평균 1.6% 느렸습니다. 각 기간의 마지막 블록에 적힌 시각은 앞뒤 블록과의 시간 간격으로 예상한 시각보다 평균 74초 늦었습니다. 이 수치는 각 기간의 나머지 블록에 대해 같은 방식으로 구한 값의 평균을 뺀 결과입니다.
- **F6** (major, segment 19): In the standalone chart text, “마지막 하루의 속도” reads as the speed of a day and does not make clear what the 1.6% refers to.  
  Proposed fix: 마지막 날의 블록 생성 속도: 1.6% 느림, 구간 −0.7%~+3.9%, 기준 5%.
- **F7** (major, segment 20): “마지막 하루의 속도” names the day, not block production, as the thing whose pace is compared.  
  Proposed fix: 마지막 날의 블록 생성 속도와 그 앞 닷새의 속도 비교
- **F8** (major, segment 23): “기록 시각 이동” sounds like a time was moved. The chart label refers to the difference between the time written into the block and the expected time.  
  Proposed fix: 마지막 블록에 적힌 시각과 예상 시각의 차이
- **F9** (major, segment 31): “다음 난이도 조정을 더 쉽게 만들” reads as making the adjustment procedure easier, rather than making mining easier after the adjustment. “얼마나 보이나요?” asks how visible the change is, not how large it is.  
  Proposed fix: <strong>질문.</strong> 각 두 주 기간이 끝나갈 무렵, 다음 난이도 조정 뒤 채굴이 더 쉬워지는 쪽으로 작용할 만한 블록 생성 속도 저하나 기록 시각 지연이 나타납니까? 그렇다면 그 폭은 얼마나 됩니까? 특정 채굴자가 아니라 네트워크 전체의 평균을 대상으로 시험했습니다.
- **F10** (major, segment 32): “저희가 발행한 연구가 읽은 것이며 … 함께 있습니다” obscures the provenance of the evidence: the published study read the public blockchain, and the frozen protocol, code and data are that study’s materials.  
  Proposed fix: <strong>근거.</strong> 저희가 발표한 연구에서 읽어 온 공개 블록체인 데이터가 근거입니다. 그 연구의 동결된 프로토콜과 코드, 데이터도 함께 제시됩니다. 실제 의뢰에서는 고객과 범위를 합의하고 공개 데이터로 무엇을 확립할 수 있는지 판단합니다.
- **F11** (critical, segment 34): “마지막 하루의 속도” obscures the first metric. “마지막 블록으로 들어오는 간격과 나가는 간격” does not clearly identify the two time intervals used in the second metric: from the preceding block to the last block, and from the last block to the next block.  
  Proposed fix: <strong>측정치.</strong> 마지막 날의 블록 생성 속도(하루는 블록 144개)를 그 앞 닷새의 추세와 비교한 뒤, 기간 중간에서 같은 방식으로 비교한 값을 뺍니다. 마지막 블록의 기록 시각이 예상 시각과 얼마나 다른지도 초 단위로 측정합니다. 직전 블록에서 마지막 블록까지의 시간 간격에서 마지막 블록부터 다음 블록까지의 시간 간격을 뺀 값의 절반을 구한 뒤, 그 기간의 나머지 블록에 대해 같은 방식으로 구한 값의 평균을 뺍니다.
- **F12** (critical, segment 36): “시험 대상 데이터를 실행하기 전에” says the data were executed, rather than that the tests were run on them. “마지막 블록의 기록 시각 600초” leaves 600 seconds attached to the recorded time itself, rather than to a shift in that time.  
  Proposed fix: <strong>동결된 프로토콜을 읽었습니다.</strong> 이 프로토콜은 시험 대상 데이터에 시험을 적용하기 전에 시험 방법과 의미가 있다고 볼 최소 효과 크기를 정했습니다. 그 기준은 마지막 날의 블록 생성 속도가 5% 느려지거나 마지막 블록의 기록 시각에 600초 차이가 나는 것이었습니다.
- **F13** (critical, segment 42): “마지막 하루는 … 1.6% 느리게 진행되었으며” attaches the 1.6% to how the day passed rather than to the pace of block production.  
  Proposed fix: 마지막 날의 블록 생성 속도는 그 앞 닷새보다 1.6% 느렸습니다. 이 수치는 기간 중간에서 같은 비교를 한 값을 뺀 결과이며, 구간은 −0.7%~+3.9%였습니다.
- **F14** (critical, segment 43): “기록 시각을 … 미는 흐름” does not clearly describe the measured shift, and “74초 늦게 기록되었으며” can mean the block was logged late rather than that its recorded time was later. “다른 블록들에서 같은 측정치를 뺀” also obscures that the comparison subtracts the average of the same measure over the other blocks.  
  Proposed fix: <strong>기록 시각이 늦어진 폭은 의미가 있을 만큼 크지 않았습니다.</strong> 각 기간의 마지막 블록에 적힌 시각은 앞뒤 블록과의 시간 간격으로 예상한 시각보다 평균 74초 늦었습니다. 이 수치는 각 기간의 나머지 블록에 대해 같은 방식으로 구한 값의 평균을 뺀 결과이며, 구간은 18~132초였습니다. 저희가 정한 600초는 이 구간의 상한보다 훨씬 큽니다.
- **F15** (major, segment 44): “연도별” suggests separate annual figures, but the chart labels show groups of years. “기록 시각 이동” also fails to tell a reader seeing the title alone that the chart shows a difference from the expected time.  
  Proposed fix: 두 주마다 마지막 블록에 적힌 시각과 예상 시각의 차이(연도 구간별, 초)
- **F16** (critical, segment 53): “같은 순 측정치로” does not convey that the 5.1% and 0.8% both use the same adjustment: subtracting the comparison made in the middle of the period.  
  Proposed fix: <strong>한 연도 구간에서는 마지막 날의 블록 생성 속도가 더 느려 보였습니다.</strong> 2018~2021년에 기간 중간에서 같은 비교를 한 값을 빼는 동일한 방식으로 계산한 결과, 마지막 날의 블록 생성 속도는 시험 대상 절반(49개 기간)에서 5.1%, 나머지 절반에서 0.8% 느렸습니다.
- **F17** (major, segment 54): “시험 대상 절반은 74초 늦게 기우는 반면 나머지 절반은 더 일찍 기웁니다” makes the halves themselves sound earlier or later. It is the estimated difference in recorded block times that points in opposite directions. “풀” is also unclear on first use here.  
  Proposed fix: <strong>기록 시각의 작은 차이는 의도에 관한 발견이 아닙니다.</strong> 시험 대상 절반의 추정치는 예상보다 74초 늦은 쪽을, 나머지 절반의 추정치는 예상보다 이른 쪽을 가리킵니다. 기간이 끝날 무렵에는 아무도 시계를 조정하지 않아도 채굴 소프트웨어나 마이닝 풀의 관행 때문에 기록 시각에 작은 차이가 생길 수 있습니다.
- **F18** (major, segment 56): “짝수 번째 기간에 대해 발행된 블록 시각 표” reads as though a table was published specifically for the even-numbered periods. The English says the rerun selected those periods from the published table.  
  Proposed fix: 공개된 블록 시각 표에서 번호가 짝수인 기간의 데이터를 사용해 동결된 스크립트를 다시 실행했습니다.
- **F19** (critical, segment 61): “고립되었거나 … 효과” can be read as effects statistically isolated from other influences. The limitation concerns effects that may occur only in isolated instances, as well as smaller effects.  
  Proposed fix: 일부 사례에서만 나타나는 효과나 더 작은 효과가 있는지 여부. 시험으로는 저희가 정한 5%와 600초의 기준에 못 미치는 효과를 배제할 수 없습니다.
- **F20** (critical, segment 62): “최대 약 두 시간 앞서 정해질 수” can mean that the time is set up to about two hours beforehand. The bound concerns how far ahead of the network clock the value written into the block can be.  
  Proposed fix: 정확한 시각. 블록에 적는 시각은 네트워크 시계가 가리키는 시각보다 최대 약 두 시간 뒤의 시각으로 설정될 수 있으며, 하루의 시작과 끝 시각의 오차가 반드시 서로 상쇄되는 것은 아닙니다.
- **F21** (major, segment 63): “더 시험할 수 있는 것” means what else can be tested. The heading introduces a way to test the same question further.  
  Proposed fix: 7. 이 질문을 더 검정하는 방법
- **F22** (critical, segment 64): “미리 정해 둔 시험” implies the follow-up test has already been specified. The English proposes a test whose design would be set before it was run.  
  Proposed fix: 시험 방법을 사전에 정한 뒤, 같은 기간에 걸쳐 개별 마이닝 풀을 추적해 검정하는 방법입니다.
- **F23** (critical, segment 67): “어떻게 의존하는지는” presupposes that one period depends on the next. The English says that dependence is possible and was not modeled.  
  Proposed fix: 한 기간과 그다음 기간 사이에 있을 수 있는 의존 관계를 모형에 반영하지 않았으므로, 그런 관계가 구간에 얼마나 영향을 미치는지는 알 수 없습니다.
- **F24** (critical, segment 68): “공격 제안” makes the untested object sound like the proposal rather than the proposed attack itself. “블록 날짜를 거짓으로 적는” also suggests changing calendar dates rather than misreporting the times written into blocks.  
  Proposed fix: 이 보고서는 컴퓨팅 파워의 대부분을 가진 채굴자들이 블록에 실제와 다른 시각을 적는 것으로 제안된 공격을 시험하지 않습니다. 제안된 규칙 변경이 그 공격을 막을 수 있을지도 시험하지 않습니다.

## Could not verify

Nothing listed.

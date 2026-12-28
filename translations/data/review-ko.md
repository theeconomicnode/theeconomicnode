# Translation review: /ko/data/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8ab9de817f44adfa8ba3dc673f4a8069e8bf5b528c2782133629a2f2a6cb45bf`; 26477 tokens in, 14762 out; about $0.10.

## Verdict

Only after the fixes below. The Korean changes several comparisons and measurement definitions, obscures which periods were used for testing, and leaves one study title untranslated. The truncated English column descriptions also need to be checked against the complete source before publication.

## Findings

- **F1** (major, segment 1): “무료 연구 데이터 내려받기” turns the page title “Data” into a download instruction and adds a research-only emphasis.  
  Proposed fix: 데이터
- **F2** (major, segment 5): “허락 없이 쓰십시오” reads as an instruction to proceed without permission. The English grants permission and says that readers do not need to ask.  
  Proposed fix: 강의, 과제, 시험, 교재에 사용하기 위해 별도로 허락을 구할 필요는 없습니다.
- **F3** (major, segment 6): “키 없음” does not identify the key as an API credential and can be read as a statement about the data structure rather than access requirements.  
  Proposed fix: API 키 불필요
- **F4** (critical, segment 8): “가치보다 훨씬 많은 수수료를 담습니다” says that fees exceed the coins’ value, rather than that the coins’ share of fees far exceeds their share of value. The page’s first use of “코인” also lacks the required gloss.  
  Proposed fix: [금액이 작은 비트코인 코인(비트코인의 개별 조각)에 배정된 수수료가 전체 수수료에서 차지하는 비중은 이 코인들이 전체 비트코인 금액에서 차지하는 비중보다 훨씬 큽니다]
- **F5** (major, segment 9): “자기 몫보다 더 많은 수수료를 담나요?” reads as a question about a fair allotment or fees contained in a coin. The benchmark is the coins’ share of value.  
  Proposed fix: <strong>질문.</strong> 비트코인에서 0.01 비트코인 미만인 코인에 배정된 수수료의 비중은 이 코인들이 전체 비트코인 금액에서 차지하는 비중보다 큰가요?
- **F6** (major, segment 10): “그 트랜잭션이 지출하는 코인들에 가치에 비례해” leaves the allocation rule hard to parse. Each transaction’s fee is allocated among the coins spent in that transaction in proportion to their respective values.  
  Proposed fix: <strong>측정 대상.</strong> 지출된(옮겨졌다는 뜻) 트랜잭션 출력인 코인을 금액 구간별로 나눕니다. 각 트랜잭션의 수수료는 그 트랜잭션에서 지출된 코인 각각의 금액에 비례해 배분합니다. 달력 연도마다 비율을 하나씩 산출합니다.
- **F7** (critical, segment 30): “계속 줄어들면” makes the continued decline hypothetical. The English takes that ongoing decline as the premise and asks only which way the fee share moves.  
  Proposed fix: 채굴자에게 새로 발행되는 비트코인 양이 계속 줄어드는 가운데, 작은 코인에 배정되는 수수료의 비중은 높아지나요, 낮아지나요?
- **F8** (major, segment 32): “키가 더 많은 잠금을 갖나요?” is hard to place as a standalone title: it does not clearly say that the comparison is about the number of keys specified in the coin’s locking condition.  
  Proposed fix: [금액이 더 큰 비트코인 코인은 잠금 조건에 지정된 키도 더 많나요?]
- **F9** (major, segment 34): “코인 하나의 지출” can read as expenditure of one coin, and the dangling “기간별로” leaves the grouping of the measured inputs unfinished.  
  Proposed fix: <strong>측정 대상.</strong> 입력이 하나인 트랜잭션(코인 하나가 지출된 경우)의 입력을 코인 금액 구간과 기간별로 집계합니다.
- **F10** (major, segment 63): “일정 크기의 코인이 더 많이” can be read as a greater amount of bitcoin being moved. The question is whether the number of coins of a given size increases.  
  Proposed fix: 비트코인 도난 사건이나 지갑 결함이 널리 알려진 뒤, 다중 서명 잠금 조건으로 옮겨지는 특정 금액의 코인 수가 늘어나나요? 그 변화는 지속되나요?
- **F11** (major, segment 64): “멀티시그 잠금의 크기별 패턴” makes size sound like a property of the locks. The comparison is across coin sizes.  
  Proposed fix: 비트코인 코인 금액에 따라 나타나는 다중 서명 잠금의 차이 중 어느 정도가 여러 사람의 코인을 맡아 두는 거래소와 그 밖의 서비스에서 비롯되나요?
- **F12** (major, segment 66): “채굴자들은 함께 속도를 늦출 수 있었습니다” leaves the object of “slow” unstated, so the standalone title can read as miners slowing their own activity rather than slowing Bitcoin together.  
  Proposed fix: [비트코인 채굴자들이 함께 움직였다면 비트코인 네트워크의 속도를 늦출 수 있었습니다. 실제로 그렇게 했나요?]
- **F13** (major, segment 67): “원래보다 늦은 시각을 담고 있나요?” suggests a comparison with an original timestamp. The question is whether the recorded times are later than expected.  
  Proposed fix: <strong>질문.</strong> 두 주가 끝날 무렵의 블록에는 예상보다 늦은 시각이 기록되어 있나요?
- **F14** (major, segment 87): “초기화” suggests initialization rather than the periodic difficulty adjustment. “타임스탬프의 시점” can also mean when the timestamp is applied rather than the time it records.  
  Proposed fix: 두 주마다 이루어지는 난이도 재조정 전후에 개별 마이닝 풀의 블록 생성 시점이나 타임스탬프에 기록하는 시각에 차이가 있나요? 그런 차이가 네트워크 전체 평균에는 드러나지 않나요?
- **F15** (major, segment 88): “앞으로 밀리는” is ambiguous about direction. Here the last timestamp is shifted to a slightly later recorded time.  
  Proposed fix: 한 난이도 기간의 마지막 타임스탬프가 조금 더 늦은 시각으로 밀리는 이유는 무엇인가요? 채굴 소프트웨어 때문인가요, 마이닝 풀의 시계 때문인가요, 아니면 다른 원인이 있나요?
- **F16** (major, segment 92): “기간 중앙값” does not clearly say that a separate median is taken across blocks for each percentile, and “연속한 기간의 로그 변화” can be read as changes within periods rather than between consecutive periods.  
  Proposed fix: <strong>측정 대상.</strong> 2,016개 블록으로 이루어진 완전한 난이도 기간, 하루 블록 수, 각 블록의 전체 트랜잭션에서 구한 제10·제50·제90백분위 수수료율(가상 바이트당 sats, 1 sat는 비트코인의 일억분의 일)의 기간별 중앙값, 연속하는 두 기간 사이의 로그 변화
- **F17** (critical, segment 93): “2025~26 기술적 서술” sounds like technical exposition. It does not preserve the distinction that 2025–26 was used only to describe the fee floor, not as part of the test window.  
  Proposed fix: <strong>기간.</strong> 2016–2024년(검정 기간), 2025–26년(수수료율 하한을 기술하는 데만 사용)
- **F18** (major, segment 109): “맞지 않는 블록” can mean an invalid or nonconforming block. “Unmatched” refers to a block that could not be matched to a mining pool.  
  Proposed fix: 해당 기간의 블록을 식별된 마이닝 풀별로 분류해 계산한 허핀달 지수: 하한(태그가 없거나 마이닝 풀에 대응시키지 못한 각 블록을 별개의 채굴자가 생성한 것으로 간주)과 상한(그런 블록을 모두 한 채굴자가 생성한 것으로 간주)
- **F19** (major, segment 111): “맞지 않는 블록” can mean an invalid or nonconforming block rather than a block that could not be matched to a mining pool.  
  Proposed fix: 해당 기간의 블록을 식별된 마이닝 풀별로 분류해 계산한 허핀달 지수: 하한(태그가 없거나 마이닝 풀에 대응시키지 못한 각 블록을 별개의 채굴자가 생성한 것으로 간주)과 상한(그런 블록을 모두 한 채굴자가 생성한 것으로 간주)
- **F20** (major, segment 115): “기간 내 블록 … 의 각 블록의 … 수수료율의 중앙값” leaves it unclear whether the percentiles are pooled. The median is taken across qualifying blocks separately for each percentile.  
  Proposed fix: 해당 기간에 트랜잭션이 두 개 이상인 블록을 대상으로, 각 블록의 제10·제50·제90백분위 수수료율을 구한 뒤 백분위별로 블록 간 중앙값을 계산한 값. 단위는 가상 바이트당 sats.
- **F21** (major, segment 117): “각 블록의 10번째, 50번째, 90번째 백분위 수수료율의 중앙값” can be read as a median of the three percentile values within a block, rather than a separate median across blocks for each percentile.  
  Proposed fix: 해당 기간에 트랜잭션이 두 개 이상인 블록을 대상으로, 각 블록의 제10·제50·제90백분위 수수료율을 구한 뒤 백분위별로 블록 간 중앙값을 계산한 값. 단위는 가상 바이트당 sats.
- **F22** (major, segment 119): “각 블록의 10번째, 50번째, 90번째 백분위 수수료율의 중앙값” obscures that the median for each percentile is taken across qualifying blocks.  
  Proposed fix: 해당 기간에 트랜잭션이 두 개 이상인 블록을 대상으로, 각 블록의 제10·제50·제90백분위 수수료율을 구한 뒤 백분위별로 블록 간 중앙값을 계산한 값. 단위는 가상 바이트당 sats.
- **F23** (major, segment 121): “블록이 더 느려질 때” makes individual blocks sound slower. The comparison is about how often blocks arrive.  
  Proposed fix: 아직 아무도 보지 못한 2027년의 난이도 기간을 대상으로 검정해도, 블록이 덜 자주 생성될 때 수수료가 여전히 오르나요?
- **F24** (critical, segment 122): “관찰된 가장 낮은 수준” drops the rate unit in the definition of the floor. “그 위의 트랜잭션” then leaves unclear that the transactions are above that fee-rate floor.  
  Proposed fix: 수수료율이 하한(관측된 가장 낮은 수수료율)에 머물 때 블록 공간은 얼마나 남으며, 그 하한보다 높은 수수료율을 제시하는 트랜잭션은 어떤 수수료를 제시하나요?
- **F25** (major, segment 124): The linked English title is retained, but the required Korean title in square brackets is missing. Korean readers are not given the finding or the qualification that the gap narrowed.  
  Proposed fix: Append after the unchanged link: [2014–25년에 큰 비트코인 코인은 작은 코인보다 더 자주 지출됐지만, 최근에는 그 격차가 줄었습니다]
- **F26** (major, segment 126): “가치와 개수 회전율” can read as two fields, value and count turnover. Both measures are turnover rates, one based on value and one based on count.  
  Proposed fix: <strong>측정 대상.</strong> 1,000 sats 이상인 트랜잭션 출력을 sats 단위의 금액 구간(b1 1,000–9,999 … b8 100 BTC 이상)별로 나누어, 금액 기준 회전율과 출력 개수 기준 회전율, 생성부터 지출까지의 평균 경과 시간을 측정합니다.
- **F27** (critical, segment 141): “지출한 블록 높이 − 만든 블록 높이” makes the blocks the actors and does not clearly identify the two heights as those of the blocks in which the same output was spent and created.  
  Proposed fix: 지출된 각 출력에 대해 (그 출력이 지출된 블록의 높이 − 그 출력이 생성된 블록의 높이)를 구해 합산한 값
- **F28** (critical, segment 147): “그렇게 많은 비트코인” preserves a large amount but drops “so much more”: the question asks why the amount was much larger after 2020 than before.  
  Proposed fix: 2020년 이후 0.001 BTC에서 1 BTC 사이의 코인에 포함된 비트코인 양이 왜 이전보다 훨씬 많아졌나요?
- **F29** (major, segment 148): “가장 작은 코인이 빨라진” sounds as if the coins themselves gained speed. The question concerns how quickly they were spent.  
  Proposed fix: 2022년 이후 가장 작은 코인의 지출 속도가 빨라진 것은 수수료 여건이 코인의 이동을 가능하게 했기 때문인가요, 아니면 그 코인이 생성된 방식 때문인가요?
- **F30** (major, segment 152): “연간 가치 가중(sats)과 개수 가중 지출 속도” does not clearly attach both weighting schemes to annual spending velocity. It can read as annual value weighting alongside a separate count-weighted measure.  
  Proposed fix: <strong>측정 대상.</strong> 각 달력 분기 시작 시점에 존재하는 1,000 sats 이상의 트랜잭션 출력, 금액(sats)으로 가중한 연간 지출 회전율과 출력 개수로 가중한 연간 지출 회전율, 생성 이후 경과 시간 구간, 금액 등급(0.01 BTC 미만, 0.01 BTC 이상 1 BTC 미만, 1 BTC 이상)
- **F31** (critical, segment 153): “2026년은 12월 11일까지 기술적 서술” reads as technical exposition and obscures the limitation that the 2026 data are descriptive only.  
  Proposed fix: <strong>기간.</strong> 2012년부터 2026년까지의 분기. 기준 기간은 2013–16년, 초기 구간은 2016–17년, 후기 구간은 2023–25년입니다. 2020–22년 결과도 보고하며, 2026년 자료는 12월 11일까지이며 관측된 양상을 기술하는 데만 사용합니다.
- **F32** (critical, segment 159): “존재하는 코인의 총량” can mean total bitcoin in existence and implies a single amount. The quarter-opening stock is recorded as both unspent output count and value.  
  Proposed fix: 분기(UTC). 분기가 시작되는 시점에 미지출 출력의 개수와 금액을 측정합니다.
- **F33** (critical, segment 161): “존재하는 코인의 총량” conflates the opening stock of unspent outputs, recorded by count and value, with an overall quantity of bitcoin.  
  Proposed fix: 분기(UTC). 분기가 시작되는 시점에 미지출 출력의 개수와 금액을 측정합니다.
- **F34** (critical, segment 167): “sats 십진 자릿수 0에서 2” reads as a digit count. The values 0–2 are codes for powers-of-ten size bands, not numbers of digits.  
  Proposed fix: 1,000 sats 미만(0-2: sats 금액을 십의 거듭제곱을 기준으로 나눈 구간의 번호 0에서 2)
- **F35** (major, segment 169): “분기 초에 그 등급에서 지출되지 않은 출력” can mean outputs that were not spent at the start of the quarter. It means outputs that were still unspent as of that instant.  
  Proposed fix: 분기 시작 시점에 해당 등급에 속하며 아직 지출되지 않은 출력과 그 금액(sats)
- **F36** (major, segment 171): “분기 초에 … 지출되지 않은” makes the start of the quarter sound like the time of a non-spending event, rather than the time at which unspent status is measured.  
  Proposed fix: 분기 시작 시점에 해당 등급에 속하며 아직 지출되지 않은 출력과 그 금액(sats)
- **F37** (critical, segment 177): “이 파일의 총량은 더 이상 예정된 발행량을 넘지 않습니다” sounds like a claim about one total across the file. The English refers to the stock balances at the individual snapshots.  
  Proposed fix: 이 파일에서 각 분기 시작 시점의 미지출 출력 총금액은 더 이상 해당 시점까지의 예정 발행량을 넘지 않습니다.
- **F38** (critical, segment 182): “존재하는 코인의 총량” can be read as total bitcoin in existence rather than the opening stock measured by both output count and value.  
  Proposed fix: 분기(UTC). 분기가 시작되는 시점에 미지출 출력의 개수와 금액을 측정합니다.
- **F39** (critical, segment 184): “존재하는 코인의 총량” obscures that the quarter-opening stock includes both the number of unspent outputs and their value.  
  Proposed fix: 분기(UTC). 분기가 시작되는 시점에 미지출 출력의 개수와 금액을 측정합니다.
- **F40** (critical, segment 190): “sats 십진 자릿수 0에서 2” calls the size-band codes digit counts. The codes identify powers-of-ten ranges.  
  Proposed fix: 1,000 sats 미만(0-2: sats 금액을 십의 거듭제곱을 기준으로 나눈 구간의 번호 0에서 2)
- **F41** (major, segment 192): “분기 초에 그 등급에서 지출되지 않은 출력” can mean outputs not spent at the start of the quarter, rather than outputs that remained unspent as of that instant.  
  Proposed fix: 분기 시작 시점에 해당 등급에 속하며 아직 지출되지 않은 출력과 그 금액(sats)
- **F42** (major, segment 194): “분기 초에 … 지출되지 않은” does not clearly mark the quarter start as the snapshot at which the outputs were still unspent.  
  Proposed fix: 분기 시작 시점에 해당 등급에 속하며 아직 지출되지 않은 출력과 그 금액(sats)
- **F43** (major, segment 200): “예전보다 작은 코인을 더 자주” can mean coins smaller than before. “Than before” modifies spending frequency, not coin size.  
  Proposed fix: 어떤 종류의 트랜잭션에서 작은 코인이 지출되는 빈도가 예전보다 높아졌으며, 수수료 여건에 따라 이런 코인이 옮겨지는 시점이 달라지나요?
- **F44** (major, segment 203): “아니면 모두 달러인가요?” leaves the standalone title open to a reading about what currency is used for payment, whereas both alternatives ask what unit prices are set in.  
  Proposed fix: [비트코인으로 가격이 매겨진 것이 있나요, 아니면 모두 달러로 가격이 매겨지나요?]
- **F45** (critical, segment 205): “달러로 딱 떨어지는 비중” can imply exact matches, though the measure uses proximity to round dollar levels. “10,000 sats 또는 1,000 sats의 배수인 비중” also reads as one combined share, rather than the two separately reported shares.  
  Proposed fix: <strong>측정 대상.</strong> 1,000 sats 이상의 트랜잭션 출력(OP_RETURN과 coinbase(블록 보상 트랜잭션) 제외), 달러로 환산한 금액이 딱 떨어지는 기준값에 가까운 출력의 비중(우연 보정 후), 10,000 sats의 배수인 출력의 비중과 1,000 sats의 배수인 출력의 비중
- **F46** (major, segment 218): “가장 큰 둥근 비트코인 단위” does not express the largest listed unit that divides the output value exactly. The final ellipsis also omits the addition stated in the visible English fragment.  
  Proposed fix: 금액이 다음 단위 중 해당 열의 단위로는 나누어떨어지지만 더 큰 단위로는 나누어떨어지지 않는 출력: 1,000, 10,000, 100,000, 1,000,000, 10,000,000, 100,000,000 sats. 각 출력은 해당하는 가장 큰 단위의 열에 한 번만 집계합니다. “10,000 sats의 배수”는 10,000 sats 단위 열부터 그보다 큰 단위의 열까지 합한 값입니다. “1,000 sats의 배수”는 그 합에 1,000 sats 단위 열을 더한 값입니다.
- **F47** (major, segment 220): “가장 큰 둥근 비트코인 단위” obscures the divisibility rule, and “1,000 sats의 배수”는 … leaves the calculation incomplete.  
  Proposed fix: 금액이 다음 단위 중 해당 열의 단위로는 나누어떨어지지만 더 큰 단위로는 나누어떨어지지 않는 출력: 1,000, 10,000, 100,000, 1,000,000, 10,000,000, 100,000,000 sats. 각 출력은 해당하는 가장 큰 단위의 열에 한 번만 집계합니다. “10,000 sats의 배수”는 10,000 sats 단위 열부터 그보다 큰 단위의 열까지 합한 값입니다. “1,000 sats의 배수”는 그 합에 1,000 sats 단위 열을 더한 값입니다.
- **F48** (major, segment 222): “둥근 비트코인 단위” is a literal calque that does not define how an output is assigned to a column. The last calculation stops at an ellipsis.  
  Proposed fix: 금액이 다음 단위 중 해당 열의 단위로는 나누어떨어지지만 더 큰 단위로는 나누어떨어지지 않는 출력: 1,000, 10,000, 100,000, 1,000,000, 10,000,000, 100,000,000 sats. 각 출력은 해당하는 가장 큰 단위의 열에 한 번만 집계합니다. “10,000 sats의 배수”는 10,000 sats 단위 열부터 그보다 큰 단위의 열까지 합한 값입니다. “1,000 sats의 배수”는 그 합에 1,000 sats 단위 열을 더한 값입니다.
- **F49** (major, segment 224): “가장 큰 둥근 비트코인 단위” does not say what makes a unit qualify, and the ellipsis drops the instruction to add a column for the 1,000-sats multiple.  
  Proposed fix: 금액이 다음 단위 중 해당 열의 단위로는 나누어떨어지지만 더 큰 단위로는 나누어떨어지지 않는 출력: 1,000, 10,000, 100,000, 1,000,000, 10,000,000, 100,000,000 sats. 각 출력은 해당하는 가장 큰 단위의 열에 한 번만 집계합니다. “10,000 sats의 배수”는 10,000 sats 단위 열부터 그보다 큰 단위의 열까지 합한 값입니다. “1,000 sats의 배수”는 그 합에 1,000 sats 단위 열을 더한 값입니다.
- **F50** (major, segment 226): “가장 큰 둥근 비트코인 단위” obscures assignment to the largest applicable divisor, and “1,000 sats의 배수”는 … gives no calculation.  
  Proposed fix: 금액이 다음 단위 중 해당 열의 단위로는 나누어떨어지지만 더 큰 단위로는 나누어떨어지지 않는 출력: 1,000, 10,000, 100,000, 1,000,000, 10,000,000, 100,000,000 sats. 각 출력은 해당하는 가장 큰 단위의 열에 한 번만 집계합니다. “10,000 sats의 배수”는 10,000 sats 단위 열부터 그보다 큰 단위의 열까지 합한 값입니다. “1,000 sats의 배수”는 그 합에 1,000 sats 단위 열을 더한 값입니다.
- **F51** (major, segment 228): “가장 큰 둥근 비트코인 단위” does not describe the exact-multiple rule, and the ellipsis leaves out how the 1,000-sats multiple is obtained.  
  Proposed fix: 금액이 다음 단위 중 해당 열의 단위로는 나누어떨어지지만 더 큰 단위로는 나누어떨어지지 않는 출력: 1,000, 10,000, 100,000, 1,000,000, 10,000,000, 100,000,000 sats. 각 출력은 해당하는 가장 큰 단위의 열에 한 번만 집계합니다. “10,000 sats의 배수”는 10,000 sats 단위 열부터 그보다 큰 단위의 열까지 합한 값입니다. “1,000 sats의 배수”는 그 합에 1,000 sats 단위 열을 더한 값입니다.
- **F52** (major, segment 232): “순 달러 비중” can mean the share of dollars or of dollar-denominated activity. The formula estimates the chance-adjusted share of outputs near round dollar amounts.  
  Proposed fix: 달러 기준값에서 3–5% 떨어진 배경 구간(기준값 주변 구간의 약 두 배 폭)에 속하는 출력으로, 우연 보정에 사용합니다. 달러 기준값에 가까운 출력의 보정 후 비중 = (usd_near − usd_bg / 2) / n
- **F53** (critical, segment 234): “1, 2, 2.5 또는 5 × 10ⁿ 달러” can be read as applying the power-of-ten multiplier only to 5. It applies to each of the four coefficients.  
  Proposed fix: 당일 종가로 달러로 환산한 금액이 기준값의 ±1% 이내(로그 척도에서 대칭)에 드는 출력. 기준값은 1, 2, 2.5 또는 5 각각에 10ⁿ을 곱한 달러 금액이며, $0.50부터 적용합니다.
- **F54** (major, segment 236): “비트코인 반올림 검증” sounds like checking a rounding operation, not testing for round bitcoin amounts. “금액에 비례해” also specifies strict proportionality that “scales with the amount” does not require.  
  Proposed fix: 비트코인 단위로 딱 떨어지는 금액을 판별하는 기준을 금액의 크기에 맞춰 조정해도 같은 경향이 나타나나요?
- **F55** (major, segment 237): “반복 결제는 달러로 고정되나요” can refer to the currency in which settlement is locked. The question is whether the amount stays constant in dollars or in bitcoin. “결제” also replaces the fixed term “지불.”  
  Proposed fix: 반복되는 지불의 금액은 달러 기준으로 일정하게 유지되나요, 아니면 비트코인 기준으로 일정하게 유지되나요?

## Could not verify

- The English in segments 218, 220, 222, 224, 226 and 228 ends at “adds bt”. The proposed last sentence follows from the visible column names and the exclusive-band definition, but the complete source wording was not supplied.
- The destination heading for “Validation” in segment 177 was not supplied, so its exact spelling on the Korean study page could not be checked.

## Minimal-diff review, 2026-12-28

Segments [1, 5, 6, 7, 9, 10, 11, 12, 13, 19, 21, 25, 27, 31, 33, 35, 39, 41, 45, 47, 49, 53, 55, 65, 68, 69, 73, 93, 129, 150, 151, 154, 155, 156, 172, 174, 178, 180, 182, 185, 187, 188, 204, 210, 211, 214, 215, 216, 222, 224, 230, 232, 234, 240, 245, 247, 253, 255, 257, 263, 267, 268, 300] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The Korean title in segment 187 drops the study period and can be read as a finding about the amount spent rather than how often coins were spent. Other fixes clarify what the datasets measure and how those measurements are calculated.

- **F56** (major, segment 9): “작은 코인이 가진 가치” makes the coin the holder and can suggest the coin’s market value rather than the amount it contains.  
  Proposed fix: Replace the bracketed title with “[비트코인에 새 서명을 쓰면 그 비용이 작은 코인에 담긴 금액보다 더 클까요?]”
- **F57** (major, segment 10): “그 코인이 가진 가치” should refer to the amount contained in the coin, without making the coin the holder.  
  Proposed fix: <strong>질문.</strong> 새 비트코인 서명을 쓰면 작은 코인을 트랜잭션에 추가하는 비용이 그 코인에 담긴 금액보다 커질까요?
- **F58** (major, segment 11): After “출력 유형과 가치 구간별로 나누고,” the word “각각” can refer to the groups rather than the individual coins. The fixed fee for one additional input is applied to each coin.  
  Proposed fix: <strong>측정 대상.</strong> 코인(아직 지출되지 않은, 즉 옮겨지지 않은 트랜잭션 출력)을 출력 유형과 금액 구간별로 나누고, 코인마다 입력 하나를 더 추가할 때의 고정 수수료를 적용해 비용을 산정합니다. 기록된 출력 금액은 형태와 금액 구간별로 나눕니다.
- **F59** (major, segment 69): “오래된 코인” suggests that eligibility depends on how long ago a coin was created. In this migration question, “old coins” refers to existing coins being moved to the new signatures.  
  Proposed fix: 기존 코인을 새 서명을 쓰는 방식으로 옮길 때, 코인 하나당 한 번만 드는 비용은 얼마일까요?
- **F60** (major, segment 150): The dangling “네트워크 전체 평균이 가리는 방식으로요?” leaves it unclear what the average hides. The question is whether the average masks differences in timing across individual pools.  
  Proposed fix: 두 주마다 이루어지는 난이도 재조정 전후에 개별 마이닝 풀이 블록 생성 시점이나 타임스탬프를 정하는 방식에, 네트워크 전체 평균으로는 드러나지 않는 차이가 있나요?
- **F61** (major, segment 155): “백분위수는 블록 무게 기준” does not clearly identify protocol weight as the basis for calculating the fee-rate percentiles within each block. It can sound as if whole blocks are ranked by weight.  
  Proposed fix: Replace “백분위수는 블록 무게 기준” with “백분위수는 각 블록 안에서 트랜잭션이 차지하는 가중치를 기준으로 산출”.
- **F62** (major, segment 156): “수수료 하한” can mean a minimum total fee per transaction. The descriptive analysis concerns the lowest observed fee rate, as defined in segment 185.  
  Proposed fix: Replace “수수료 하한” with “수수료율 하한”.
- **F63** (major, segment 172): “연결된 마이닝 풀별 기간 블록의 허핀달 지수” can read as a separate index for each connected pool. The index measures concentration across pools using the blocks attributed to them.  
  Proposed fix: 해당 기간의 블록을 마이닝 풀에 대응시켜 계산한 허핀달 지수: 하한(태그가 없거나 어느 마이닝 풀에도 대응되지 않은 블록은 각각 다른 채굴자가 만든 것으로 간주)과 상한(그런 블록은 모두 한 채굴자가 만든 것으로 간주)
- **F64** (major, segment 174): “연결된 마이닝 풀별 기간 블록의 허핀달 지수” can read as a separate index for each connected pool. The index measures concentration across pools using the blocks attributed to them.  
  Proposed fix: 해당 기간의 블록을 마이닝 풀에 대응시켜 계산한 허핀달 지수: 하한(태그가 없거나 어느 마이닝 풀에도 대응되지 않은 블록은 각각 다른 채굴자가 만든 것으로 간주)과 상한(그런 블록은 모두 한 채굴자가 만든 것으로 간주)
- **F65** (critical, segment 187): The Korean title omits “In 2014–25.” It also says “더 많이 지출됐지만,” which can mean a greater amount was spent rather than more frequent spending, the comparison made explicit in segment 188.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25년 비트코인에서는 큰 코인이 작은 코인보다 더 자주 지출됐지만, 최근에는 그 차이가 줄었습니다]
- **F66** (critical, segment 214): “기존 비트코인은 예전보다 덜 지출됩니다” can be read as a decline in spending frequency rather than less of the existing bitcoin being spent. “그 나이에 비해” sounds like a comparison with the coin’s age itself rather than a comparison among coins of similar age.  
  Proposed fix: <strong>질문.</strong> 기존 비트코인 가운데 지출되는 양은 예전보다 줄었습니다. 그런데 생성 후 경과 시간이 비슷한 코인끼리 비교하면, 왜 작은 코인이 더 자주 지출되나요?
- **F67** (major, segment 222): “존재하는 출력의 총량” can be read as just a count of outputs. The opening stock described in the dataset has both a count and a value in sats.  
  Proposed fix: 분기(UTC). 미지출 출력의 개수와 sats 단위 가치는 분기가 시작되는 순간에 측정합니다.
- **F68** (major, segment 224): “존재하는 출력의 총량” can be read as just a count of outputs. The opening stock described in the dataset has both a count and a value in sats.  
  Proposed fix: 분기(UTC). 미지출 출력의 개수와 sats 단위 가치는 분기가 시작되는 순간에 측정합니다.
- **F69** (major, segment 240): “각 시점별 총량” leaves open which totals no longer exceed scheduled issuance. The statement applies to the bitcoin in the opening stock, not to all totals in the file.  
  Proposed fix: 이 파일에서 각 분기 초 미지출 출력에 담긴 비트코인 양은 더 이상 예정된 발행량을 넘지 않습니다.
- **F70** (major, segment 245): “존재하는 출력의 총량” can be read as just a count of outputs. The opening stock described in the dataset has both a count and a value in sats.  
  Proposed fix: 분기(UTC). 미지출 출력의 개수와 sats 단위 가치는 분기가 시작되는 순간에 측정합니다.
- **F71** (major, segment 247): “존재하는 출력의 총량” can be read as just a count of outputs. The opening stock described in the dataset has both a count and a value in sats.  
  Proposed fix: 분기(UTC). 미지출 출력의 개수와 sats 단위 가치는 분기가 시작되는 순간에 측정합니다.
- **F72** (major, segment 267): “$20.00 같은 달러로” attaches the example to the currency itself. $20.00 is an example of a price expressed in dollars, not a kind of dollar.  
  Proposed fix: <strong>질문.</strong> 2025년의 소액은 $20.00처럼 달러 단위로 가격이 매겨진 듯했나요, 아니면 비트코인 단위로 가격이 매겨진 듯했나요?
- **F73** (major, segment 268): “우연 보정 후” leaves the adjustment unspecified. “Net of chance” says that the expected share attributable to chance is subtracted from the observed share.  
  Proposed fix: Replace “달러로 딱 떨어지는 비중(우연 보정 후)” with “달러로 딱 떨어지는 비중에서 우연히 그렇게 될 것으로 예상되는 비중을 뺀 값”.

## Minimal-diff review, 2026-12-28

Segments [70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below. The Korean wording should make clear that Kaggle includes a code notebook, not a laptop.

- **F74** (major, segment 70): In “연구의 차트를 재현하는 노트북 포함,” the unqualified “노트북” ordinarily means a laptop to Korean general readers. The English refers to a computational notebook that reproduces the study’s charts.  
  Proposed fix: (연구의 차트를 재현하는 코드가 담긴 노트북 포함)

# Translation review: /ko/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f7aeb4c8faeadfcedf3bce1542653bd61cf6fe6ca1613a3f6ebe6ca4c9d0a2a1`; 23398 tokens in, 8323 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs corrections to the averaging procedure, the direction of the timestamp shift, the dollar rounding rule, and the distinction between a fee rate and a total fee. Several labels also obscure what the measures actually count.

## Findings

- **F1** (major, segment 1): “운영 정의” suggests definitions for running or operating something, rather than operational definitions that specify how concepts are measured.  
  Proposed fix: TEN 조작적 정의
- **F2** (major, segment 2): “우리가 측정하는 비트코인 지표” makes the indicators sound like the things being measured. “집계 방식” also drops the promise to explain exactly how the counting is done.  
  Proposed fix: 우리가 사용하는 비트코인 지표와 핵심 용어의 뜻을 쉬운 말로 설명하고, 정확한 집계 방법과 각 항목의 한계 및 인용 방법을 안내합니다.
- **F3** (major, segment 4): “운영 정의” misidentifies the page as giving definitions about operations rather than definitions that specify how concepts are measured.  
  Proposed fix: TEN 조작적 정의
- **F4** (major, segment 10): “알파벳으로 이동” can mean moving to the alphabet index itself. The control goes to the section for a selected letter.  
  Proposed fix: 선택한 알파벳 글자 항목으로 이동
- **F5** (major, segment 22): “비트코인 블록이 느려지면” makes the blocks themselves sound slow. The title is about blocks arriving less frequently.  
  Proposed fix: [비트코인 블록이 더 뜸하게 나오면 수수료가 오른다]
- **F6** (major, segment 29): “보유 기간” can be read as how long an owner has held the coin. The measure uses the coin's age, not an owner's holding period.  
  Proposed fix: 코인의 나이(생성된 뒤 경과한 시간)를 고정해, 오래된 코인이 많이 쌓였다는 이유만으로 지출이 적어 보이지 않게 하는 지출률입니다.
- **F7** (major, segment 37): “더 많이 움직이고 … 덜 움직인다” can be read as comparing the amounts moved rather than how often coins move.  
  Proposed fix: [작은 비트코인 코인은 더 자주 움직이고, 비트코인 전체는 덜 자주 움직인다]
- **F8** (major, segment 52): “비트코인 블록이 느려지면” makes the blocks themselves sound slow rather than saying that blocks arrive less frequently.  
  Proposed fix: [비트코인 블록이 더 뜸하게 나오면 수수료가 오른다]
- **F9** (major, segment 65): “다른 곳에서는 큰 움직임이 가려져 있을 수 있습니다” makes it sound as though the move is hidden in another market. The limitation is that this exchange's calm-day classification can miss a large price move elsewhere.  
  Proposed fix: 한 거래소의 가격 범위를 사용합니다. 이 거래소에서 잔잔한 날로 분류되더라도 다른 곳에서는 가격이 크게 움직였을 수 있습니다.
- **F10** (major, segment 79): “더 많이 움직이고 … 덜 움직인다” can be read as comparing the amounts moved rather than how often coins move.  
  Proposed fix: [작은 비트코인 코인은 더 자주 움직이고, 비트코인 전체는 덜 자주 움직인다]
- **F11** (critical, segment 101): “나눈 뒤 연도별로 평균한 값” says to average the ratios after division. The supplied formula places the average across years in the denominator: it averages the yearly daily stocks before division.  
  Proposed fix: 연간 소진된 코인 수를, 해당 크기 구간의 연도별 일평균 미지출 코인 수를 여러 해에 걸쳐 평균한 값으로 나눕니다.
- **F12** (major, segment 120): “채굴 재설정” can mean restarting mining rather than resetting mining difficulty, and “그렇게 하는” does not clearly refer to miners acting on the temptation.  
  Proposed fix: [비트코인의 채굴 난이도 재설정은 채굴자를 유혹한다. 채굴자가 그 유혹에 따라 행동했다는 징후는 없다]
- **F13** (major, segment 133): “채굴 재설정” can mean restarting mining rather than resetting mining difficulty, and “그렇게 하는” does not clearly refer to miners acting on the temptation.  
  Proposed fix: [비트코인의 채굴 난이도 재설정은 채굴자를 유혹한다. 채굴자가 그 유혹에 따라 행동했다는 징후는 없다]
- **F14** (major, segment 142): “그 앞 닷새를 지나는 직선을 뺀” leaves the reader subtracting a line rather than a value. The English is shorthand; the supplied formula shows that the line is evaluated on the target day.  
  Proposed fix: 마지막 144개 블록에 걸린 시간의 자연로그에서, 그 앞 닷새의 값으로 그은 직선을 마지막 날까지 연장해 얻은 값을 뺍니다. 그런 다음 우연에 의한 차이인지 점검하기 위해 주기 중간의 하루에 대해 같은 방식으로 구한 값도 뺍니다.
- **F15** (critical, segment 146): “채굴자마다 정반대로 행동했다면” reads as a condition on every miner. The limitation is that opposing actions by different miners can cancel in the network-wide measure.  
  Proposed fix: 이 지표는 네트워크 전체를 봅니다. 서로 다른 채굴자들이 반대 방향으로 행동했다면 그 효과는 서로 상쇄됩니다.
- **F16** (major, segment 148): “채굴 재설정” can mean restarting mining rather than resetting mining difficulty, and “그렇게 하는” does not clearly refer to miners acting on the temptation.  
  Proposed fix: [비트코인의 채굴 난이도 재설정은 채굴자를 유혹한다. 채굴자가 그 유혹에 따라 행동했다는 징후는 없다]
- **F17** (critical, segment 154): “앞으로 밀렸는지” can be read as moving the timestamp to an earlier time. Here the forward shift is toward a later recorded time relative to where it would otherwise have been.  
  Proposed fix: 마지막 블록에 기록된 시각이, 밀리지 않았다면 기록됐을 시각보다 얼마나 더 늦은 쪽으로 밀렸는지를 나타냅니다.
- **F18** (major, segment 162): “채굴 재설정” can mean restarting mining rather than resetting mining difficulty, and “그렇게 하는” does not clearly refer to miners acting on the temptation.  
  Proposed fix: [비트코인의 채굴 난이도 재설정은 채굴자를 유혹한다. 채굴자가 그 유혹에 따라 행동했다는 징후는 없다]
- **F19** (major, segment 181): “둥근 금액” is a literal rendering that does not communicate numerical roundness in Korean. This heading names the exact-multiple measure.  
  Proposed fix: 비트코인 기준으로 딱 떨어지는 금액(1,000 sats)
- **F20** (major, segment 182): The standalone link label “둥근 금액” does not communicate numerical roundness or identify the measure clearly.  
  Proposed fix: 링크: 비트코인 기준으로 딱 떨어지는 금액(1,000 sats)
- **F21** (major, segment 195): “둥근 금액” is a literal rendering that does not communicate numerical roundness in Korean. This heading names the exact-multiple measure.  
  Proposed fix: 비트코인 기준으로 딱 떨어지는 금액(10,000 sats)
- **F22** (major, segment 196): The standalone link label “둥근 금액” does not communicate numerical roundness or identify the measure clearly.  
  Proposed fix: 링크: 비트코인 기준으로 딱 떨어지는 금액(10,000 sats)
- **F23** (major, segment 209): “둥근 금액” does not communicate numerical roundness, and “우연 제외” can imply that individual chance matches were identified and excluded. The estimate subtracts an expected share.  
  Proposed fix: 달러 기준으로 딱 떨어지는 금액(우연 기대분 차감)
- **F24** (major, segment 210): “둥근 금액(우연 제외)” obscures the measure and can make the adjustment sound like the exclusion of individual coins rather than the subtraction of an expected share.  
  Proposed fix: 링크: 달러 기준으로 딱 떨어지는 금액(우연 기대분 차감)
- **F25** (major, segment 212): “둥근 달러 수치” is a literal rendering that leaves the numerical reference unclear.  
  Proposed fix: 금액이 딱 떨어지는 달러 기준값에 가까운 코인의 비율에서, 우연히 그렇게 나타날 것으로 기대되는 비율을 뺀 값입니다.
- **F26** (critical, segment 214): “1, 2, 2.5, 5 × 10ⁿ 달러” can be read as multiplying only 5 by 10ⁿ. The English notation is compressed, but the list describes a family of reference points formed by scaling all four coefficients.  
  Proposed fix: 그날 종가로 환산한 코인의 가치가 1, 2, 2.5, 5 각각에 10ⁿ을 곱해 얻은 달러 기준값($0.50부터) 중 하나에서 1% 이내에 있으면 셉니다. 기준값에서 3~5% 떨어진 코인의 비율을 구해 그 절반을 우연에 따른 몫의 추정치로 뺍니다. $0.50 미만의 코인은 전체에는 포함하지만 기준값에 가까운 코인으로는 세지 않습니다.
- **F27** (major, segment 218): “일별 가격이 일부 둥근 금액을 놓칩니다” uses the same unclear literal term and makes the daily prices, rather than the method that uses them, sound responsible for the omission.  
  Proposed fix: 가격 변동이 큰 날에는 일별 가격을 사용하면 딱 떨어지는 금액을 일부 놓칠 수 있습니다.
- **F28** (major, segment 237): “주요 둥근 금액 수치는 이것을 사용합니다” obscures both what the figures concern and what they are calculated from.  
  Proposed fix: 딱 떨어지는 금액에 관한 주요 수치는 이러한 트랜잭션을 바탕으로 산출합니다.
- **F29** (major, segment 267): “채굴 재설정” can mean restarting mining rather than resetting mining difficulty, and “그렇게 하는” does not clearly refer to miners acting on the temptation.  
  Proposed fix: [비트코인의 채굴 난이도 재설정은 채굴자를 유혹한다. 채굴자가 그 유혹에 따라 행동했다는 징후는 없다]
- **F30** (major, segment 281): “더 많이 움직이고 … 덜 움직인다” can be read as comparing the amounts moved rather than how often coins move.  
  Proposed fix: [작은 비트코인 코인은 더 자주 움직이고, 비트코인 전체는 덜 자주 움직인다]
- **F31** (critical, segment 289): “그 속도로 한 해 동안 … 40%가 지출된다” can be read as an actual annual outcome. The English gives a hypothetical annual equivalent if the pace were maintained.  
  Proposed fix: 0.4라는 값은 그 속도가 한 해 동안 유지된다면 그 코인에 들어 있는 비트코인의 40%가 지출될 것이라는 뜻입니다.
- **F32** (major, segment 295): “더 많이 움직이고 … 덜 움직인다” can be read as comparing the amounts moved rather than how often coins move.  
  Proposed fix: [작은 비트코인 코인은 더 자주 움직이고, 비트코인 전체는 덜 자주 움직인다]
- **F33** (major, segment 307): “비트코인 블록이 느려지면” makes the blocks themselves sound slow rather than saying that blocks arrive less frequently.  
  Proposed fix: [비트코인 블록이 더 뜸하게 나오면 수수료가 오른다]
- **F34** (critical, segment 314): “낸 금액” reads as the total fee paid. The measure ranks transactions by the rate paid per unit of block space, not by their total fees.  
  Proposed fix: 두 주 동안 트랜잭션이 블록 공간 단위당 얼마를 냈는지, 수수료율이 낮은 쪽 십분의 일, 중간 또는 높은 쪽 십분의 일을 기준으로 보여 줍니다.
- **F35** (major, segment 322): “비트코인 블록이 느려지면” makes the blocks themselves sound slow rather than saying that blocks arrive less frequently.  
  Proposed fix: [비트코인 블록이 더 뜸하게 나오면 수수료가 오른다]

## Could not verify

Nothing listed.

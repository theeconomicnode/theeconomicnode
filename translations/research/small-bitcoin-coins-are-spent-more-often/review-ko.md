# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `338131ead6be62953b0e3d1e8b741308bc6c32456b2cd9e769abb7e4e67ee6a4`; 34707 tokens in, 9834 out; about $0.08.

## Verdict

Only after the fixes below. The Korean text misstates some measures and comparisons, and several passages obscure the distinction between a descriptive result and a tested finding.

## Findings

- **F1** (critical, segment 2): “전체 지출은 줄었지만” says total spending fell. The English refers to how much is spent relative to existing bitcoin, not to a fall in total spending across the network.  
  Proposed fix: 비트코인 전체로 보면 기존 코인의 비트코인 금액 대비 지출 비율은 낮아졌지만, 그 하락 중 얼마가 단지 코인이 오래되었기 때문인지는 아직 결론이 나지 않았습니다.
- **F2** (critical, segment 12): “약 절반이 설명되지만” presents the ageing-only estimate as an established attribution. “Would explain” describes the result of a hypothetical comparison. The 39%–96% range is for the share of the slowdown explained by ageing alone.  
  Proposed fix: 코인이 오래된 것만 반영한 비교에서는 둔화의 약 절반이 설명되는 것으로 추정되지만, 그 비중의 범위는 39%에서 96%까지입니다.
- **F3** (major, segment 17): “비트코인이 손을 바꾸는 일” is a literal rendering of “bitcoin is changing hands” and does not clearly mean that bitcoin passes from one owner to another.  
  Proposed fix: 비트코인의 소유자가 바뀌는 일이 점점 줄고 있다는 글을 읽은 적이 있을지 모릅니다.
- **F4** (critical, segment 37): “나머지 두 크기 중 큰 쪽” makes +0.22 a comparison with the physically larger coin class. The test uses the larger of the two other classes’ residuals, as specified in segment 193.  
  Proposed fix: (작은 코인의 잔차는 나머지 두 크기 등급의 잔차 중 더 큰 값보다 연 +0.22 높음, 범위 +0.14~+0.33)
- **F5** (critical, segment 62): “그 코인들에 대한 비율” leaves it unclear whether the denominator is the number of existing coins or the bitcoin they contain. This chart reports the latter.  
  Proposed fix: 기존 코인에 들어 있던 비트코인 총액 대비 그 코인에서 해마다 지출된 비트코인 금액의 비율, 2012~2026년
- **F6** (critical, segment 67): “기술용” can mean “for technical use” and does not convey that the 2026 points are descriptive only and are not used in the test.  
  Proposed fix: 속이 빈 점: 2026년 12월 11일까지의 관측값으로, 현황을 보여 주기 위한 것이며 검정에는 포함되지 않음. 음영: 검정에서 비교한 기간.
- **F7** (critical, segment 72): “2026년(기술용)” obscures the distinction between the descriptive 2026 points and the windows used in the test.  
  Proposed fix: 속이 빈 점: 2026년(현황 표시만, 검정 제외). 음영: 검정 기간.
- **F8** (critical, segment 78): After “두 가지 설명 모두와 부합합니다,” the stand-alone sentence “같은 나이의 코인도 덜 자주 지출되고 있습니다” asserts that explanation as a finding. The English says the results are consistent with it.  
  Proposed fix: 결과는 코인이 오래되었다는 설명과 같은 나이의 코인이 덜 자주 지출된다는 설명 모두와 부합합니다. 하지만 각각이 둔화의 얼마만큼을 설명하는지는 이 증거로 알 수 없습니다.
- **F9** (major, segment 93): “후자는 거의 차이가 없습니다” reads as though the three minimum coin sizes themselves are nearly identical. The English modifier is ambiguous in isolation, but segment 174 clarifies that changing the minimum size makes little difference to the estimates.  
  Proposed fix: (서로 다른 시작 기간 세 가지와 최소 코인 크기 세 가지를 조합했습니다. 최소 크기를 바꿔도 추정치는 거의 달라지지 않습니다.)
- **F10** (critical, segment 98): “약 사분의 삼이었습니다” leaves the fraction unattached after a sentence about both the size of the slowdown and its attribution. The fraction is the share of the slowdown attributed to older coins.  
  Proposed fix: 그 결과 둔화가 더 크게 나타났고, 그중 약 사분의 삼이 코인이 오래된 탓으로 설명되는 것처럼 보였습니다.
- **F11** (critical, segment 99): “이는 지금까지 만들어진 모든 비트코인보다 많은 양입니다” makes the 352,633 bitcoin itself larger than all bitcoin ever created. The English attachment is ambiguous in isolation; segments 167, 217 and 278 specify that it was the erroneous totals that exceeded issuance.  
  Proposed fix: 2009년에 이미 지출된 코인을 시작 합계에서 한 번도 빼지 않았기 때문에, 2010년부터 모든 합계에 더 이상 존재하지 않는 352,633 비트코인이 포함되었습니다. 그 결과 각 합계가 그때까지 만들어진 비트코인의 총량을 넘어섰습니다.
- **F12** (critical, segment 101): “비트코인의 약 2%” can be read as a share of all bitcoin. Both 2% and 22% are annual shares of the bitcoin held specifically in coins aged four to eight years.  
  Proposed fix: 나이가 사 년에서 팔 년인 코인에 들어 있던 비트코인 중 해마다 지출된 비중은 2013–16년에 약 2%, 2022–25년에 약 22%였습니다(이 기간들은 검정한 기간과 조금 다릅니다).
- **F13** (major, segment 120): “기술일 뿐” can be read as “only a technique.” The English is classifying the chart as a descriptive result.  
  Proposed fix: 관찰된 양상을 보여 주는 그래프일 뿐이며, 검정의 일부가 아닙니다.
- **F14** (major, segment 123): “경제적으로 의미 있는 거래” uses “거래,” which can mean market trades, where the glossary requires “트랜잭션” for “transactions.” The distinction matters in a paragraph explaining why on-chain movement is not necessarily a payment.  
  Proposed fix: 비트코인 온체인 거래량의 약 90%가 경제적으로 의미 있는 트랜잭션과 연결되어 있지 않다고 추정했습니다.
- **F15** (major, segment 132): “코인을 깔고 앉아” translates the idiom “sitting on their coins” literally rather than saying holders keep their bitcoin without moving it.  
  Proposed fix: 우리는 비트코인이 덜 움직인다는 사실이 보유자들이 비트코인을 옮기지 않고 계속 보유한다는 뜻인지 묻는 데서 출발했습니다.
- **F16** (major, segment 132): “그것은 미해결인 절반으로 줄어들었습니다” does not identify what fell and can read as an exact half rather than an estimate whose classification is unresolved.  
  Proposed fix: 첫 번째 실행에서는 둔화의 대부분이 코인이 오래된 탓으로 나타났습니다. 그러나 각 기간의 시작 시점에 존재한 코인을 정확히 집계하자 그 비중의 추정치는 약 절반으로 낮아졌고, 절반 이상인지는 결론이 나지 않았습니다.
- **F17** (major, segment 135): “예전보다 작은 코인” can mean “coins smaller than before.” The comparison with the past applies to spending frequency, not coin size.  
  Proposed fix: 어떤 종류의 트랜잭션이 작은 코인을 예전보다 더 자주 지출하는가? 그리고 그런 코인이 움직일 때 수수료 상황은 달라지는가?
- **F18** (critical, segment 167): In “분기 중 지출된 가치 ÷ 그 가치,” “그 가치” reads as the spent value just named in the numerator. The denominator is the value of all eligible outputs present at quarter start.  
  Proposed fix: 4 × 분기 시작 시점에 존재한 출력에서 분기 중 지출된 가치 ÷ 분기 시작 시점에 존재한 그 출력 전체의 가치
- **F19** (critical, segment 167): “다른 크기 중 큰 쪽과의 차이” makes +0.22 a comparison with the largest size class instead of with the higher of the two other size classes’ residuals.  
  Proposed fix: 0.01 BTC 미만 출력의 잔차는 +0.18이며, 나머지 두 크기 등급의 잔차 중 더 큰 값과의 차이는 +0.22(+0.14~+0.33)입니다.
- **F20** (critical, segment 173): “2026년은 기술용입니다” does not convey that the 2026 figures are descriptive rather than part of the tests.  
  Proposed fix: 2026년 수치는 관찰된 양상을 보여 주기 위한 것이며, 검정에는 포함되지 않습니다.
- **F21** (critical, segment 178): “다른 두 크기 등급 중 큰 쪽” attributes +0.22 to a comparison with the physically larger class. It is the gap to the larger residual of the two comparison classes.  
  Proposed fix: 나머지 두 크기 등급의 잔차 중 더 큰 값과의 차이는 +0.22(+0.14~+0.33)였습니다.
- **F22** (critical, segment 182): “정확한 분기 시작이 아니라 … 시작점에 두자” unambiguously says switching to the bin-start proxy produced 0.54. The English clause order invites that reading, but the run labels and correction log identify 0.74 as the proxy result and 0.54 as the exact-quarter-start result.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">I1</a> · 해석 · <b>뒷받침됨</b></span><br>코인이 오래된 것만으로 설명되는 비중은 출력의 생성 시점을 1,000블록 구간의 시작점으로 근사했을 때 0.74(뒷받침됨), 분기 시작 시점에 어떤 출력이 존재했는지 정확히 구분했을 때 0.54(미해결)였습니다. 가치 기준 결과의 경제적 해석은 이 측정 선택에 달려 있습니다.
- **F23** (critical, segment 203): “기술용” fails to label the row as descriptive and can instead be read as a row intended for technical use.  
  Proposed fix: 2026년 12월 11일까지(현황 표시만, 검정 제외)
- **F24** (critical, segment 210): “기준 해저드와 구성은 … 스톡과 지출을 합산한 것입니다” equates the reference parameters with raw sums. The stock and spends are pooled first and then used to calculate the hazards and age mix.  
  Proposed fix: 기준 해저드와 나이 구성은 기준 기간의 각 분기에서 스톡과 지출을 각각 합산한 뒤 산출합니다.
- **F25** (critical, segment 211): “시각 … 으로 환산합니다” does not identify the timestamp as the end of the period used to annualise the rate. “2026년은 기술용입니다” also obscures the descriptive-only limitation.  
  Proposed fix: <b>마지막 분기:</b> 동결된 검정은 지출을 12월 11일까지 집계했지만, 연율로 환산할 때는 마지막 1,000블록 구간의 시각(2026년 12월 6일)까지의 기간을 사용합니다. 그래프와 위의 2026년 행은 12월 11일을 사용합니다(버전 2.1). 2026년 수치는 현황을 보여 주기 위한 것이며, 검정에는 포함되지 않습니다.
- **F26** (major, segment 216): “분기 시작 시점 소속” does not tell a Korean reader what belonged to what. The review finding concerns which outputs counted as already present at quarter start.  
  Proposed fix: 발견 11: 분기 시작 시점에 존재한 것으로 집계되는 출력의 판정
- **F27** (critical, segment 217): “마지막 분기의 노출 기간이 그 지출보다 사흘 일찍 끝났다” compares the exposure end with spending itself rather than with the end of spending coverage.  
  Proposed fix: 마지막 분기의 노출 기간이 지출 집계 종료일보다 사흘 먼저 끝났다는 점
- **F28** (critical, segment 217): “2026년의 기술용 수치” does not preserve the qualification that the 2026 figures are descriptive.  
  Proposed fix: 검정에 사용하지 않는 2026년 현황 수치와 그래프는 이제 12월 11일까지를 다룹니다.
- **F29** (major, segment 219): “비트코인 체인을 거래소 및 기타 중개 기관과 연결했습니다” can sound like the researchers technically connected the blockchain to exchanges. The English describes linking on-chain activity to those intermediaries in the analysis.  
  Proposed fix: <a href="https://www.nber.org/papers/w29396">Makarov와 Schoar</a>(2021)는 비트코인 블록체인상의 활동을 거래소와 그 밖의 중개 기관에 대응시켜 분석했습니다.
- **F30** (critical, segment 219): “경제적으로 의미 있는 거래” departs from the glossary term for transactions, and “실질 거래량” leaves the denominator of the 75% figure unclear. It refers to economically meaningful volume, not all on-chain volume or a volume adjusted for prices.  
  Proposed fix: 온체인 거래량의 약 90%는 경제적으로 의미 있는 트랜잭션과 연결되어 있지 않고, 경제적으로 의미 있는 트랜잭션의 거래량 중 약 75%는 거래소나 비슷한 중개 기관과 연결되어 있으며
- **F31** (major, segment 234): “더 좁은 형태로만” can suggest a change in presentation rather than a restriction in the scope of the claim. It also departs from the glossary’s fixed label for “narrower.”  
  Proposed fix: 완료(2026년 12월 13일): "더 좁은 범위에서만", 발견 17건. 답변 공개
- **F32** (critical, segment 278): “정확한 분기 시작 소속” makes the withdrawn claim unintelligible, and “기술용 수치” drops the descriptive qualification for 2026. The log should identify what was no longer claimed and which figures were corrected.  
  Proposed fix: 이제 페이지는 H3이 아슬아슬하게 통과했고 네 분기 부트스트랩 블록을 사용하면 결론이 나지 않는다고 밝힙니다. 또한 분기 시작 시점에 존재한 출력을 정확히 판별했다는 주장 대신 검증의 한계를 설명하고, 검정에는 쓰지 않는 2026년 현황 수치와 그래프를 바로잡습니다.
- **F33** (critical, segment 279): “2026년 기술용 가치 유통 속도” can be read as a measure for technical use rather than a descriptive figure outside the test.  
  Proposed fix: 검정에 포함되지 않은 2026년 현황 수치: 가치 기준 유통 속도 0.66 -&gt; 0.65, 구성 고정 0.92 -&gt; 0.90, 잔차 +0.04 -&gt; +0.02.
- **F34** (major, segment 281): “수정” gives “Revision” the same change-type label as “Correction” in segment 277, erasing the revision log’s distinction between the literature revision and the data correction.  
  Proposed fix: 개정

## Could not verify

- Whether the link text in segment 156 is the official title of the linked methods page or descriptive anchor text. The linked page title is not supplied, so the glossary rule for citing the project’s own pages cannot be checked there.

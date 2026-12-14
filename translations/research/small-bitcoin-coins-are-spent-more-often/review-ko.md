# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `15ba291714d6b582d3258b34931f141e2b47e07b32eef6cd1ce97cec5afa6cd2`; 36303 tokens in, 9256 out; about $0.08.

## Verdict

Only after the fixes below. The Korean needs to distinguish the share of the slowdown from the share of bitcoin spent, preserve the historical same-age comparison, and state the test verdicts and limitations precisely. The English description of the correction in segment 189 also needs clarification before publication.

## Findings

- **F1** (critical, segment 2): “그중 코인 노화 때문인 몫” can refer to a share of the bitcoin spent, rather than a share of the decline in spending. It also does not explicitly preserve “just older coins.”  
  Proposed fix: 비트코인 전체는 덜 지출되지만, 그 감소분 가운데 코인의 나이 구성 변화만으로 설명되는 몫이 얼마나 되는지는 아직 확정할 수 없습니다.
- **F2** (critical, segment 7): In “비트코인 전체는 덜 지출되며, 그중 얼마가,” the referent of “그중” can be the bitcoin spent. The unresolved quantity is the share of the decline.  
  Proposed fix: 비트코인 전체는 덜 지출되며, 그 감소분 가운데 코인의 나이 구성 변화만으로 설명되는 몫이 얼마나 되는지는 아직 밝혀지지 않았습니다.
- **F3** (critical, segment 10): “뚜렷한 변화가 없었습니다” states that there was no clear change. The English reports that the larger coins did not show one, a limitation on what the data reveal.  
  Proposed fix: 더 큰 코인에서는 뚜렷한 변화가 관찰되지 않았습니다.
- **F4** (critical, segment 18): “코인이 그저 오래되었고, 오래된 코인일수록 덜 지출되는 것일 수 있습니다” puts the established pattern that older coins are spent less under the hedge. The possibility in the English is that the coins simply got older.  
  Proposed fix: 아니면 단지 코인들의 나이 구성이 더 오래된 쪽으로 바뀌었을 수 있습니다. 오래된 코인은 덜 지출됩니다.
- **F5** (major, segment 37): “눈을 가린 예측” is a literal rendering of “blind prediction.” The disclosure concerns whether the estimate was already known when the criterion was chosen, not whether anyone was blinded during the run.  
  Proposed fix: 이 기준은 대략적인 추정치를 본 뒤에 정했으므로, 추정치를 보지 않은 상태에서 세운 예측은 아니었습니다.
- **F6** (major, segment 37): “지갑이 작은 코인을 더 자주 모으고” can mean that wallets accumulate more small coins by receiving them. The hypothesis is that wallets consolidate existing small coins more often.  
  Proposed fix: 지갑에서 여러 작은 코인을 한데 합치는 일이 더 잦아졌을 수도 있고
- **F7** (critical, segment 67): “서술용” does not clearly convey “descriptive only”: the partial-year points are shown to describe the data, not used in the test.  
  Proposed fix: 속이 빈 점: 2026년 12월 11일까지의 수치로, 현황 설명에만 사용합니다. 음영: 검정에서 비교한 기간.
- **F8** (major, segment 72): “2026년(서술용)” is an unclear chart label for the distinction between descriptive figures and the test windows.  
  Proposed fix: 속이 빈 점: 2026년(현황 설명용). 음영: 검정 기간.
- **F9** (critical, segment 99): “이미 지출된 352,633 비트코인” omits that the spent coins no longer existed as outputs eligible for the starting totals. The Korean also resolves the ambiguous attachment of “more than all the bitcoin ever created”; the technical account supports comparing each inflated stock total with issuance.  
  Proposed fix: 2009년에 이미 지출된 코인을 기초 합계에서 한 번도 빼지 않아, 2010년부터 모든 기초 합계에 이미 지출되어 더는 존재하지 않는 코인에 해당하는 352,633 비트코인이 포함되었습니다. 그 결과 각 합계가 해당 시점까지 발행된 비트코인 총량을 넘었습니다.
- **F10** (major, segment 123): “연구들은” explicitly attributes the caution to multiple studies. The English uses the unnumbered “Work” and gives one named estimate.  
  Proposed fix: 코인을 거래소까지 추적한 연구는 체인에서 일어나는 이동의 대부분이 이런 종류임을 시사합니다.
- **F11** (major, segment 124): “눈을 가린 검정” is a literal rendering of “blind test” that obscures what was not blind: the authors had seen the main figures before setting the tests.  
  Proposed fix: 검정을 정하기 전 탐색 단계에서 주요 연간 수치를 이미 보았으므로, 그 수치를 보지 않고 설계한 검정은 아니었습니다.
- **F12** (critical, segment 130): The standalone “약 절반이며” states the share as a fact before adding a caveat. In the English, “about half” is the uncertain estimate of a share the evidence could not settle.  
  Proposed fix: 이미 존재하는 코인의 경우, 둔화의 일부는 그저 코인이 오래되면서 나타나는 변화입니다. 그 몫은 약 절반으로 추정되지만, 불확실성 범위가 넓어 얼마인지는 확정할 수 없었습니다.
- **F13** (major, segment 135): “어떤 종류의 트랜잭션 때문에” asks what types of transactions cause the increase. The English asks which transaction types themselves spend small coins more often than before.  
  Proposed fix: 어떤 종류의 트랜잭션이 예전보다 더 자주 작은 코인을 지출하며, 작은 코인이 움직일 때 수수료 상황은 달라집니까?
- **F14** (critical, segment 155): “같은 나이라면 작은 코인이 더 자주 지출된다” reads as a comparison with larger coins of the same age, with no historical baseline. The linked title also omits the required English title.  
  Proposed fix: <b>배경 제공:</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [큰 비트코인 코인은 더 빨리 움직이지만 격차는 줄었습니다]</a>. 연구 #9는 코인 크기별 회전을 각 크기의 스톡 대비로 측정합니다. 이 연구는 기존 스톡의 나이와 각 나이에서의 지출을 구분하고, 작은 코인이 과거의 같은 나이 코인보다 더 자주 지출된다는 사실을 발견했습니다.
- **F15** (major, segment 159): The link replaces the cited Economic Node page’s English title with a Korean-only title. The glossary requires the English title followed by the translation in brackets.  
  Proposed fix: <span class="muted">관련: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [큰 비트코인 코인은 더 빨리 움직이지만 격차는 줄었습니다]</a>.</span>
- **F16** (major, segment 167): “받아 보십시오” adds a direct exhortation where the English simply lists ways to receive the studies. “다른 채널” also drops “our.”  
  Proposed fix: 새 연구는 이메일이나 <a href="/feed.xml">RSS</a> 또는 저희의 <a href="/subscribe/">다른 채널</a>을 통해 받아 볼 수 있습니다.
- **F17** (critical, segment 174): “2010년 이후 발행된 모든 스톡” can mean stocks issued since 2010, or stock figures published since then. The error applies to every published stock total for a period from 2010 onward.  
  Proposed fix: 버전 2.1: 동결된 로더가 2009년에 이루어진 지출을 한 번도 빼지 않았으므로, 2010년부터 각 기간에 대해 공개한 스톡 합계에는 이미 지출된 352,633 BTC가 포함되어 각 시점의 예정 발행량을 넘었습니다.
- **F18** (critical, segment 174): “차이는 +0.22(+0.14~+0.33)로 뒷받침됨” attaches the support verdict to the size-class gap. The verdict applies to H3 as a whole because both conditions passed.  
  Proposed fix: 0.01 BTC 미만 출력의 잔차는 +0.18이고, 다른 두 크기 등급의 잔차 중 높은 쪽과의 차이는 +0.22(+0.14~+0.33)입니다. 두 조건을 모두 통과해 H3은 뒷받침되지만, 아슬아슬하게 통과했습니다. 조건 (a)의 하한은 0.05를 0.002 넘을 뿐이며, 네 분기 부트스트랩 블록을 사용하면 하한이 0.042로 떨어져 판정은 미해결이 됩니다.
- **F19** (major, segment 176): The formal evidence-class labels “이미 탐색한 데이터에 대한 사전에 정한 점검” and “따로 남겨 둔 데이터로 한 확인” do not use the fixed glossary terms.  
  Proposed fix: 분류: 사전 지정 점검(이미 탐색한 데이터에 대한)이며, 따로 남겨 둔 데이터로 하는 확인은 아닙니다.
- **F20** (major, segment 180): “눈을 가린 검정이 아님” is a literal rendering of the study-design disclosure. “2026년은 서술용” also fails to clearly mark the 2026 figures as descriptive rather than part of the tests.  
  Proposed fix: <b>주요 수치를 미리 본 검정:</b> 주요 연간 계열은 탐색 중에 집계했고, 기준값은 그 뒤에 정했습니다. 대안 설정과 구간은 이번 실행에서 새로 나온 것이지만, 새로운 과거 데이터는 아닙니다. 2026년 수치는 현황 설명에만 사용합니다.
- **F21** (critical, segment 189): “근사하던 방식에서 … 정확히 세는 방식으로 바꾸자” attributes the move from 0.74 to 0.54 to switching from the proxy to the exact count. The English sentence, read literally, describes the opposite switch. The correction history supports the Korean attribution, but the authoritative sentence needs clarification rather than a silent reversal.  
  Proposed fix: After confirming the attribution against the correction record, use: “출력의 생성 시점을 1,000블록 구간의 시작점으로 근사했을 때 노화로 설명되는 비중은 0.74(뒷받침됨)였고, 각 분기 시작 시점에 존재한 출력을 정확히 셌을 때는 0.54(미해결)였습니다.”
- **F22** (critical, segment 224): “2010년 이후 발행된 모든 스톡” places the time reference on publication or issuance, rather than on the periods whose starting stocks are overstated.  
  Proposed fix: 그래서 2010년부터 각 기간에 대해 공개한 스톡 합계에는 이미 지출된 352,633 BTC(출력 2,887개)가 포함되어 각 시점의 예정 발행량을 넘었습니다.
- **F23** (major, segment 241): “더 좁은 주장으로만 발표 가능” adds an explicit publication permission and limits the narrowing to claims. The quoted verdict only says “only in narrower form,” and the glossary fixes “narrower” as “더 좁은 범위.”  
  Proposed fix: "더 좁은 범위로만"
- **F24** (major, segment 257): “가치 지출 속도” can read as the speed of spending value. The measure name identifies value as the basis of the rate, in contrast to output count.  
  Proposed fix: <a href="/methods/measures/#value-velocity-existing-stock">기존 스톡의 가치 기준 지출 속도</a> <span class="muted">(버전 1)</span>
- **F25** (major, segment 258): “개수 지출 속도” does not clearly identify count as the basis of the rate.  
  Proposed fix: <a href="/methods/measures/#count-velocity-existing-stock">기존 스톡의 개수 기준 지출 속도</a> <span class="muted">(버전 1)</span>
- **F26** (major, segment 277): The revision log quotes the evidence classification using “이미 탐색한 데이터에 대한 사전에 정한 점검” and “따로 남겨 둔 데이터로 한 확인” instead of the fixed labels.  
  Proposed fix: 결과는 이제 따로 남겨 둔 데이터로 하는 확인이 아니라 사전 지정 점검(이미 탐색한 데이터에 대한)으로 표시됩니다.
- **F27** (major, segment 281): The log says the page displays “마지막 개정,” but the actual translated label in segment 3 is “최종 수정.” A reader cannot find the quoted label.  
  Proposed fix: 페이지는 이 기록에서 생성한 &quot;최종 수정&quot; 날짜를 표시합니다.
- **F28** (critical, segment 285): “2010년 이후 발행된 모든 스톡” again attaches the year to publication or issuance, not to the periods covered by the erroneous stock figures.  
  Proposed fix: 그래서 2010년부터 각 기간에 대해 공개한 스톡 합계에는 이미 지출된 352,633 BTC가 포함되어 각 시점의 예정 발행량을 넘었습니다.

## Could not verify

- Segment 189: The intended direction of the method switch cannot be established from that English sentence alone. The correction history assigns 0.74 to the bin-start proxy and 0.54 to the exact quarter-start count.
- Segment 99: The English does not clearly attach “more than all the bitcoin ever created” to the inflated totals or specify the comparison date. Segments 174, 224 and 285 support the reading that each affected total exceeded issuance as of the corresponding period.
- The date associated with block 979,718 cannot be reconciled from the supplied English: segment 177 gives December 9, whereas segments 211 and 285 give December 11. The Korean preserves the dates as supplied.

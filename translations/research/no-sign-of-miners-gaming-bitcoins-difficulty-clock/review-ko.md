# Translation review: /ko/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `57f731b14eead527812a711b3a221deccca6e789a89f27091181a4e2629e93c8`; 28354 tokens in, 9282 out; about $0.07.

## Verdict

Only after the fixes below. The Korean version needs to clarify what the slowdown figures are compared with, preserve the limitation on how the confirmation data were set aside, and avoid overstating the historical coverage or implying that individual miners were observed acting on the incentive.

## Findings

- **F1** (major, segment 1): “비트코인 채굴 난이도 조정의 유혹, 이용한 흔적은 없다” omits who is tempted. In a standalone headline, “이용한” can also be read as ordinary use of the adjustment rather than acting on the incentive to influence it.  
  Proposed fix: 비트코인의 채굴 난이도 조정은 채굴자를 유혹합니다. 그 유혹에 따라 행동했다는 징후는 없습니다.
- **F2** (major, segment 2): “다음 난이도 조정 때 채굴을 쉽게 하려고” can mean making mining easier at the moment of adjustment, rather than influencing the difficulty set by the next adjustment. “기록 시각을 옮겼다” can also mean changing when a record was made rather than changing the time written into a block.  
  Proposed fix: 2009년부터 2026년까지 비트코인 채굴자들이 다음 조정에서 난이도가 낮아지도록 채굴 속도를 늦추거나 블록에 적는 시각을 바꿨다는 증거는 없습니다. 규모가 작거나 일부에 국한된 효과는 배제할 수 없습니다.
- **F3** (major, segment 5): “직전 두 주가 얼마나 걸렸는지” reads as asking how long two weeks lasted. The rule uses the elapsed time taken to produce the previous period’s blocks.  
  Proposed fix: 약 두 주마다 비트코인은 직전 기간의 블록이 생성되는 데 걸린 시간에 따라 채굴을 더 쉽게 또는 더 어렵게 만듭니다.
- **F4** (major, segment 22): “이곳은 살펴보기에 유난히 분명한 자리입니다” does not clearly convey the point of the preceding facts: public block data make Bitcoin an unusually clear setting in which to look for coordination.  
  Proposed fix: 이런 조건 덕분에 비트코인에서는 채굴자들의 공조 여부를 다른 경우보다 명확하게 살펴볼 수 있습니다.
- **F5** (critical, segment 63): “그 앞날들의 추세보다 평균 얼마나 느리게 나왔는지를 … 비교하면 1.6%였습니다” obscures what the 1.6% measures. “앞날들” can mean days still to come, whereas the first baseline is the trend in the preceding days. The second step subtracts the corresponding mid-period measure.  
  Proposed fix: 기간 마지막 날의 블록 생성이 그보다 앞선 날들의 추세보다 얼마나 느렸는지 구한 뒤, 기간 중반에 같은 방식으로 구한 값을 빼면 평균 1.6%의 둔화가 나왔습니다(범위: −0.7%~+3.9%).
- **F6** (major, segment 79): “열네 날 전체를 지나는 직선” appears twice and can be read as a line passing through each day’s observed value. The descriptive baseline is a straight line fitted using all fourteen days, including the last day.  
  Proposed fix: 두 곳 모두 “열네 날 전체의 데이터에 맞춘 직선”으로 바꾸세요.
- **F7** (critical, segment 137): “행동에 나서는 쪽은 누구일까요?” presupposes that someone acts if the average hides the behavior. The English asks who might act, without establishing that anyone does.  
  Proposed fix: 그러면 더 흥미로운 질문이 남습니다. 전체 평균에 가려질 수 있는 그런 행동을 할 가능성이 있는 쪽은 누구일까요?
- **F8** (critical, segment 147): “비트코인 역사 전체에 걸친” says the study covered the entirety of Bitcoin’s history. The English describes observations spanning its history without claiming that every period was included.  
  Proposed fix: 비트코인의 여러 시기에 걸쳐 통상적인 채굴 양상을 살펴본 결과, 평균적으로 기록 시각이 의미 있게 늦어진 흔적은 찾지 못했습니다.
- **F9** (critical, segment 168): “짝수 기간 데이터에 대한 접근을 물리적으로 차단하지는 않았습니다” describes an access-control measure that was not taken. The disclosure is that the data themselves were not physically held out, even though no even-period result was computed before the freeze.  
  Proposed fix: 동결 전에 짝수 기간의 결과를 계산하지는 않았지만, 짝수 기간 데이터 자체를 물리적으로 따로 떼어 두지는 않았습니다.
- **F10** (major, segment 168): “추정치는 기간에 대한 평균” can be read as averaging the periods themselves, and “95% 구간은 … 부트스트랩 … 입니다” identifies the interval with the procedure. The source averages period-level measurements and constructs intervals by resampling periods.  
  Proposed fix: 추정치는 기간별 측정값의 평균이며, 95% 구간은 기간을 단위로 재표집하는 백분위 부트스트랩으로 산출했습니다(10,000회 재표집, 시드 19).
- **F11** (major, segment 173): “두 쌍 모두 기준보다 한참 아래” does not distinguish the tests’ effect thresholds from the approximate 80% power benchmark also called “기준” in this segment. The comparison is with the pre-set effect threshold for each test.  
  Proposed fix: 두 쌍의 수치 모두 각 검정에서 미리 정한 최소 효과 기준을 크게 밑돕니다. 차이는 분석 방법이 바뀌어서가 아니라 두 절반의 산포가 다르기 때문입니다.
- **F12** (major, segment 243): “더 넓은 블록 표” can suggest a table covering a wider range of blocks. The contrast here is between the original table with additional columns and the two columns published for reproduction.  
  Proposed fix: <b>공개한 블록 표:</b> 동결된 분석은 우리의 블록 공급 연구에서 가져온, 열이 더 많은 블록 표를 읽었습니다. 분석이 실제로 읽는 열은 블록 높이와 시각뿐이므로 이 두 열을 공개합니다. 이 두 열로 다시 실행하면 두 절반의 결과가 모두 정확히 재현됩니다.
- **F13** (major, segment 246): In “난이도 조정 시점에 체인 데이터로 … 검정한,” the time phrase can modify when the researchers ran the test. It describes when the slowdown or timestamp shift would occur, not when the test was run.  
  Proposed fix: 검토한 연구 중에서는 비트코인의 난이도 조정 무렵에 블록 생성 속도가 느려지거나 타임스탬프가 더 늦은 쪽으로 이동하는지를 체인 데이터로 검정한 사례를 찾지 못했습니다.
- **F14** (major, segment 271): After “매니페스트 … 에 동결,” the dangling “OpenTimestamps 증명, 합성 테스트, 분할 파일 포함” can be read as saying that the manifest contains its own timestamp proof. The proof accompanies and attests the manifest.  
  Proposed fix: <b>프로토콜:</b> <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">PF19</a>(SHA-256 <code>6e1fee56…1956</code>)는 매니페스트 <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">MANIFEST-2026-12-14-pf19.txt</a>(SHA-256 <code>4826cc57…d59d</code>)로 동결했습니다. 이 매니페스트의 <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">OpenTimestamps 증명</a>과 합성 테스트, 분할 파일도 함께 제공합니다.
- **F15** (major, segment 277): “타임스탬프의 지연” can label a delay in recording or receiving a timestamp. The measure concerns how much later the time written in the timestamp is, not a delay in recording or arrival.  
  Proposed fix: <a href="/methods/measures/#difficulty-reset-timestamp-shift">난이도 조정 전 마지막 타임스탬프에 적힌 시각이 더 늦은 쪽으로 이동한 정도</a> <span class="muted">(버전 1)</span>

## Could not verify

- The rendered charts and any table cells or labels not included in the supplied segments.
- The contents of linked pages, files, and archives.

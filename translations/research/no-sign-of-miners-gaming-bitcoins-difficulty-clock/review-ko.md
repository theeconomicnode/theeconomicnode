# Translation review: /ko/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `75ae45f863a96b85455d50e546d924240905dec9c365f03dbc648d889d0e16fe`; 38886 tokens in, 12171 out; about $0.10.

## Verdict

Only after the fixes below. The Korean translation changes the question in the title, blurs the distinction between an effect too small to matter and no effect at all, and alters several statements about the study’s limits, conditional calculations, and timestamp attestation.

## Findings

- **F1** (major, segment 1): “더 벌려는 사람이 있을까?” asks whether anyone intends to earn more by cheating. The English asks whether anyone is actually doing it.  
  Proposed fix: 더 벌려고 비트코인 규칙을 악용하는 사람이 있을까요? 확인해 봤습니다
- **F2** (critical, segment 2): “일부에 그친 효과” can mean a partial effect. The limitation concerns effects confined to isolated cases.  
  Proposed fix: 효과가 작았거나 개별 사례에 국한됐을 가능성은 배제할 수 없습니다.
- **F3** (major, segment 4): “더 벌려는 사람이 있을까?” asks about an intention or attempt, not whether anyone is actually cheating to earn more.  
  Proposed fix: 더 벌려고 비트코인 규칙을 악용하는 사람이 있을까요? 확인해 봤습니다
- **F4** (critical, segment 5): In “의미가 있을 만큼 큰 둔화도, 기록 시각을 밀어낸 흔적도,” the size qualification applies only to the slowdown. The English applies it to both effects.  
  Proposed fix: 블록 생성 속도가 느려지거나 기록된 시각이 더 늦은 쪽으로 이동한 정도가 의미 있는 수준에 이르렀다는 흔적은 찾지 못했습니다.
- **F5** (major, segment 6): “지난 두 주가 얼마나 걸렸는지” makes it sound as if Bitcoin measures how long two calendar weeks lasted. What varies is the time it took to produce the period’s blocks.  
  Proposed fix: 비트코인은 약 두 주마다, 직전 조정 이후 정해진 수의 블록이 생성되는 데 걸린 시간에 따라 채굴을 더 쉽게 또는 더 어렵게 만듭니다.
- **F6** (critical, segment 11): “채굴을 더 쉽게 만들었다는” makes easier mining an achieved outcome. In the English, “to make mining easier” states the purpose of the actions being investigated.  
  Proposed fix: <b>2009년부터 2026년까지 비트코인의 두 주 기간 중 절반을 살펴본 결과, 채굴을 더 쉽게 하려고 채굴자들이 함께 블록 생성 속도를 늦추거나 기록된 시각을 더 늦은 쪽으로 밀었다는 의미 있는 흔적은 찾지 못했습니다.</b>
- **F7** (major, segment 14): “100분이 걸려야 하는 블록” reads as a requirement imposed on the blocks. The 100 minutes are the expected time for a batch of blocks at the earlier days’ pace.  
  Proposed fix: 앞선 날들의 속도라면 생성에 100분이 걸릴 것으로 예상되는 블록(트랜잭션 묶음) 여러 개를 떠올려 보세요. 조정 전 마지막 날에는 그만큼의 블록이 생성되는 데 평균 약 101.6분이 걸렸습니다.
- **F8** (critical, segment 15): “데이터의 다른 절반에서 같은 해들은 0.8%였습니다” leaves 0.8% without a clear measure and changes the other half of the periods to the other half of the data.  
  Proposed fix: 따로 보면, 검정에 사용한 기간 중 2018년부터 2021년까지의 둔화 수치는 5.1%였습니다. 시기별로 따로 검정하지는 않았으며, 나머지 절반의 기간에서 같은 연도의 둔화 수치는 0.8%였습니다.
- **F9** (critical, segment 16): “그렇지 않았을 경우로 우리가 추정한 위치” obscures the reference for 74 seconds. It is the estimated timestamp without the shift, not a position.  
  Proposed fix: 기간의 마지막 블록에 적힌 시각은, 시각이 늦춰지지 않았다면 기록됐을 것으로 우리가 추정한 시각보다 평균 74초 늦었습니다.
- **F10** (critical, segment 23): In “블록 생성을 늦추거나 기록 시각을 의미가 있을 만큼 밀었다는,” the size qualification attaches only to the timestamp shift. It applies to both effects in the English.  
  Proposed fix: 우리가 검정한 두 주 기간에서, 채굴자들이 함께 블록 생성 속도를 늦추거나 기록된 시각을 더 늦은 쪽으로 옮긴 정도가 평균적으로 의미 있는 수준에 이르렀다는 흔적은 찾지 못했습니다.
- **F11** (critical, segment 23): “제안된 규칙 변경은 그런 공격 하나를 막게 됩니다” presents the effect of a proposal as a future fact. The English says what would happen if the change were adopted.  
  Proposed fix: 제안된 규칙 변경이 적용된다면 그런 공격 한 가지는 막히게 될 것입니다.
- **F12** (major, segment 24): “공동 주택” normally refers to multi-unit housing, not people sharing one flat. That obscures why the occupants share the savings on the heating bill.  
  Proposed fix: 여러 사람이 한집에 살면서 난방비를 나누어 낸다고 생각해 보세요. 난방을 줄이면 모두가 내는 요금이 내려가겠지만, 각자는 자기 방의 난방을 켜 두는 편이 더 따뜻합니다.
- **F13** (major, segment 46): “두 주의 윤곽은 평평에 가깝습니다” is a literal calque that does not tell readers what is nearly flat. It is the day-by-day profile of block timing relative to the period trend.  
  Proposed fix: 기간의 추세를 기준으로 블록 생성 속도를 하루씩 살펴보면, 두 주 동안의 그래프는 거의 평평합니다.
- **F14** (major, segment 47): “비트코인의 조정” does not identify what is adjusted in this standalone title, and “시각이 조금만 늦게 적혔습니다” can mean the act of recording happened late rather than that the recorded time value was late.  
  Proposed fix: 비트코인 난이도 조정 직전 마지막 블록에 기록된 시각은 어느 시기에서나 예상보다 조금 늦었습니다
- **F15** (major, segment 48): “마지막 기록 블록 시각” can be read as the time of the last block that was logged. The chart measures the shift in the time recorded in each period’s last block.  
  Proposed fix: 각 기간의 마지막 블록에 적힌 시각이 더 늦은 쪽으로 얼마나 이동했는지를 시기별로 평균해 초 단위로 나타냅니다.
- **F16** (major, segment 84): “마지막 블록으로 들어오는 간격” and “그 블록에서 나가는 간격” do not clearly identify the endpoints of the two intervals.  
  Proposed fix: 시각 검정에서는 기간의 마지막 블록과 바로 앞 블록 사이의 시간 간격을, 그 마지막 블록과 바로 다음 블록 사이의 시간 간격과 비교했습니다.
- **F17** (critical, segment 89): “한 채굴자나 풀 하나의 일부 조작” means partial manipulation rather than manipulation confined to one miner or pool. That changes what the test cannot rule out.  
  Proposed fix: <b>작거나 개별 사례에 국한된 효과.</b> 이 검정은 한 채굴자나 채굴 풀 하나에 국한된 조작이나, 우리가 미리 정한 두 기준인 5%와 600초에 각각 못 미치는 효과를 배제할 수 없습니다.
- **F18** (critical, segment 98): “낮아지고, … 찾습니다” states the consequences directly. The English presents them as what would follow in an all-else-equal calculation. “같은 작업량이 블록을 … 찾습니다” also makes the amount of work the actor.  
  Proposed fix: 다른 조건이 같다는 가정에서 마지막 날의 블록 생성에 5% 더 오래 걸린다면, 다음 난이도는 약 0.36% 낮아지고 이후 두 주 동안에는 같은 양의 작업으로 찾는 블록이 조금 더 많아질 것입니다.
- **F19** (major, segment 101): “바뀔 수 있습니까?” asks whether change is possible. The English asks whether these particular reported numbers will change, which the answer distinguishes from a separate future rerun.  
  Proposed fix: 이 수치는 앞으로 바뀝니까?
- **F20** (major, segment 130): “체인” is introduced without its required first-use gloss. For a general reader, the sentence does not identify what record the observation counts.  
  Proposed fix: 관찰은 체인(블록이 차례로 이어진 공개 기록)에 나타난 것을 셉니다.
- **F21** (major, segment 134): “난이도 시계를 둘러싼 분석한 기간에는” is malformed and obscures what the coordination concerns. The English concerns coordination around the difficulty rule, not around a time span.  
  Proposed fix: 난이도 조정 규칙을 둘러싸고 경제적으로 의미 있는 체계적 공조는 없었다는 해석입니다. 개별 채굴 풀의 행동이 서로 상쇄되어 더 작거나 개별 사례에 국한된 효과가 가려졌는지는 미해결입니다.
- **F22** (major, segment 138): “가격, 트랜잭션, 풀 표시는 없습니다” can be read as saying those records are absent from the blockchain or the source. The English says the analysis did not use them.  
  Proposed fix: 가격 데이터, 트랜잭션 데이터, 채굴 풀 식별 정보는 사용하지 않았습니다.
- **F23** (major, segment 139): “높이와 시각” translates the two dataset column names, making them harder to locate in the published file. The glossary requires those names to remain in English.  
  Proposed fix: 분석에는 이 표의 두 열 height와 time만 사용합니다.
- **F24** (major, segment 149): “비트코인 블록 980,194에 기록되었습니다” says the timestamp was written into the block. The English says it was attested there.  
  Proposed fix: 약 35분 뒤 비트코인 블록 980,194를 통해 해당 타임스탬프가 증명되었습니다.
- **F25** (major, segment 150): “타임스탬프 기록 … 기록을 먼저 확인” substitutes recording for attestation, both as the event from which the delay is measured and as what the gate checks.  
  Proposed fix: <b>2026년 12월 15일, 타임스탬프가 증명된 지 두 시간을 조금 넘긴 뒤:</b> 증명 여부를 먼저 확인하는 절차를 거쳐 짝수 기간에서 첫 실행을 시도했으나, 출력 폴더가 없어 결과를 기록하기 전에 중단되었습니다.
- **F26** (major, segment 168): “예상보다 늦은 정도” labels H2 as lateness only. The source label names a signed timestamp shift, which can also be negative.  
  Proposed fix: H2 마지막 타임스탬프의 이동량(초)
- **F27** (major, segment 204): “타임스탬프 기록 두 시간 남짓 뒤” measures the delay from recording rather than from attestation.  
  Proposed fix: 첫 실행 시도(2026년 12월 15일, 타임스탬프가 증명된 지 두 시간을 조금 넘긴 뒤)
- **F28** (major, segment 205): “높이와 시각 열” translates the names of the two published dataset columns. The exact names are needed to identify those columns in the file.  
  Proposed fix: 우리는 분석에 사용하는 두 열 height와 time만 공개하며, 이 두 열로 분석을 다시 실행하면 두 절반 각각의 원래 결과가 그대로 재현됩니다.
- **F29** (critical, segment 209): “길어지고 … 많아집니다” states the results in the indicative. The English gives both as consequences of the preceding hypothetical.  
  Proposed fix: 그 경우 해당 기간은 더 길어지고, 이어지는 두 주 동안에는 같은 양의 작업으로 찾는 블록이 조금 더 많아질 것입니다.
- **F30** (critical, segment 213): “채굴을 줄이면 … 더 오래 걸립니다” reads as a general rule rather than as what would happen in the scenario the English poses.  
  Proposed fix: 많은 채굴자가 채굴 속도를 늦춘다면, 기간의 마지막 날에는 그 앞의 날들보다 블록이 생성되는 데 더 오래 걸릴 것입니다.
- **F31** (critical, segment 215): “여전히 허용됩니다” describes current permission without carrying forward the proposed-change condition. The English says what would still be allowed under that change.  
  Proposed fix: 그 변경이 적용되더라도 블록 하나에 두 시간 더 늦은 시각을 기록하는 일반적인 경우는 여전히 허용될 것입니다.
- **F32** (critical, segment 216): “다음 난이도를 약 0.36% 낮춥니다” presents the calculated reduction as a direct statement rather than a conditional estimate.  
  Proposed fix: 둔화 기준은 마지막 날 블록 생성에 추세보다 5% 더 오래 걸리는 경우로 정했습니다. 다른 조건이 같다면 이 경우 다음 난이도는 약 0.36% 낮아질 것입니다(열네 날 중 하루의 5%).
- **F33** (major, segment 222): “마지막 블록의 시각이 더 늦음” can be read as the block occurring later. “Dated later” specifies the time recorded in the block, distinct from block production or arrival.  
  Proposed fix: <tspan font-weight="650">마지막 블록에 기록된 시각이 더 늦음(주 검정):</tspan> +74초 (+18~+132초)
- **F34** (major, segment 224): “마지막 블록의 시각이 더 늦음” does not specify that the measure concerns the time recorded in the block rather than when the block actually arrived.  
  Proposed fix: <tspan font-weight="650">마지막 블록에 기록된 시각이 더 늦음(데이터의 다른 절반):</tspan> −48초 (−103~+5초)
- **F35** (major, segment 229): “마지막 블록의 시각” loses the distinction between a recorded timestamp and the block’s actual timing.  
  Proposed fix: 마지막 블록에 기록된 시각이 더 늦음
- **F36** (major, segment 233): “마지막 블록의 시각” loses the distinction between a recorded timestamp and the block’s actual timing.  
  Proposed fix: 마지막 블록에 기록된 시각이 더 늦음
- **F37** (critical, segment 235): “먼저 탐색한 기간의 다른 절반” can mean the other half of the periods already explored. The grey rows represent the other half of all the periods, which is itself the half explored first.  
  Proposed fix: 주황색 행은 검정 결과이고, 회색 행은 나머지 절반, 즉 먼저 탐색한 기간의 결과입니다.
- **F38** (major, segment 257): “두 주의 윤곽은 평평에 가깝습니다” is a literal calque that obscures what is almost flat: the day-by-day profile relative to the period trend.  
  Proposed fix: 기간의 추세를 기준으로 블록 생성 속도를 하루씩 살펴보면, 두 주 동안의 그래프는 거의 평평합니다.
- **F39** (critical, segment 282): “행동에 나서는 쪽은 누구일까요?” presupposes that someone acts. “Who might act” leaves that open.  
  Proposed fix: 그러면 더 흥미로운 질문이 남습니다. 평균에 가려 드러나지 않는다면, 누가 그런 행동을 할 가능성이 있을까요?
- **F40** (major, segment 284): “코인” appears without the required first-use gloss. Readers may take it to mean cryptocurrencies generally, rather than separate pieces of bitcoin.  
  Proposed fix: 그 전략이 코인(크기와 무관하게 따로 구분되는 비트코인 한 조각)을 공격에 노출시킨다고 주장했습니다.
- **F41** (major, segment 294): “이 증명 파일은 … 비트코인 블록 980,194에 기록되었습니다” says the proof file itself was stored in the block. The English says the proof was attested there.  
  Proposed fix: 이 증명은 확인에 사용할 절반의 데이터에서 분석을 실행하기 전에 비트코인 블록 980,194를 통해 뒷받침되었습니다.
- **F42** (major, segment 301): “블록 980,194에 기록” repeats the claim of on-chain recording where the English specifies attestation.  
  Proposed fix: 완료(2026년 12월 14일, 비트코인 블록 980,194를 통해 타임스탬프 증명)

## Could not verify

- The supplied segments do not show the rendered charts, so I could not verify visual placement or whether standalone labels are cut off.
- I could not verify the official Korean titles or headings on linked pages that were not supplied.

# Translation review: /ko/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f446c927ff4904c84c243ab9add4d8adef1ead04d79501b5bc68bbc58602cf65`; 16568 tokens in, 7135 out; about $0.05.

## Verdict

Only after the fixes below. The translation needs to distinguish spending from general use, define what the studies count and measure, and make clear that the effect of older coins on the overall decline remains unresolved.

## Findings

- **F1** (major, segment 2): “쓰일까, 저축될까” contrasts general use with saving, although saving can itself be a use. The English contrasts spending with saving.  
  Proposed fix: 처음이신가요? ‘비트코인은 지출됩니까, 아니면 저축됩니까?’처럼 돈에 관한 쉬운 질문에서 시작해, 우리 연구가 무엇을 발견했고 무엇을 보여 줄 수 없는지 확인해 보세요.
- **F2** (major, segment 8): “쓰이는가” asks about general use rather than spending. The link text should also match the corrected heading in segment 18.  
  Proposed fix: <a href="#spent">비트코인은 지출됩니까, 아니면 저축됩니까?</a>
- **F3** (major, segment 18): “쓰이는가, 저축되는가” blurs the distinction between spending and saving in the question that names this reading path.  
  Proposed fix: 비트코인은 지출됩니까, 아니면 저축됩니까?
- **F4** (major, segment 19): The first “코인” is unglossed. A general reader could take it to mean a cryptocurrency or a whole bitcoin, rather than one separate piece of bitcoin of any size.  
  Proposed fix: 우리가 볼 수 있는 것은 사람이 아니라 코인(비트코인의 개별 조각)뿐입니다. 코인이 얼마나 자주 움직이는지와 각 코인에 비트코인이 얼마나 들어 있는지를 볼 수 있습니다.
- **F5** (major, segment 24): In the standalone title, “더 빠르게 움직이지만” can mean that large coins transfer faster. The study description in segment 25 makes clear that the comparison is about how often the bitcoin moves, not how long transfers take.  
  Proposed fix: [비트코인에서는 큰 코인이 더 자주 움직이지만 작은 코인과의 격차는 좁아졌다]
- **F6** (critical, segment 25): “비트코인의 양을 기준으로 비교하면” can be read as describing how coins were grouped, rather than what the spending frequency is measured relative to. “쓰이지만” also leaves the first measured use of “spent” undefined and can be read as payment or general use.  
  Proposed fix: 각 집단에 담긴 비트코인 양에 견주어 보면, 큰 코인에 담긴 비트코인이 작은 코인에 담긴 비트코인보다 훨씬 더 자주 지출됩니다. 여기서 ‘지출’은 옮겨졌다는 뜻이며, 반드시 지불을 뜻하지는 않습니다. 다만 두 집단의 격차는 2014–19년 이후 크게 좁아졌습니다.
- **F7** (major, segment 26): “얼마나 자주 쓰이는지” describes general use rather than the frequency with which the study records coins being spent.  
  Proposed fix: <b>이 경로에 있는 이유:</b> 코인의 크기에 따라 지출 빈도가 어떻게 다른지 비교합니다.
- **F8** (major, segment 28): “더 많이 움직이고” can be read as a larger amount moving rather than movement occurring more often. “전체 물량” also leaves the second half of the standalone title without the glossary’s explicit “비트코인 전체.”  
  Proposed fix: [비트코인: 작은 코인은 더 자주 움직이고, 비트코인 전체는 덜 움직인다]
- **F9** (critical, segment 29): “예전의 같은 나이 코인” does not clearly express matching by time since creation, and “쓰이는” does not identify the measured event as spending. In the limitation, “그중” leaves unclear that what remains unresolved is how much of the overall decline can be explained simply by older coins.  
  Proposed fix: 비트코인에서 작은 코인은 생성 후 경과 시간이 같았던 과거의 코인보다 더 자주 지출되지만, 비트코인 전체로 보면 예전보다 덜 지출됩니다. 전체 지출 감소가 단순히 생성된 지 더 오래된 코인으로 얼마나 설명되는지는 아직 확정되지 않았습니다.
- **F10** (major, segment 30): “코인이 단지 나이를 먹은 것인지” sounds like a question about whether individual coins aged. In context, the question is whether the change in overall spending frequency simply reflects older coins.  
  Proposed fix: <b>이 경로에 있는 이유:</b> 기존 비트코인이 전체적으로 얼마나 자주 지출되는지 살펴보고, 지출 빈도의 변화가 단순히 코인 생성 후 경과 시간이 길어졌기 때문인지 묻습니다.
- **F11** (major, segment 36): “비트코인은 쓰이는가, 저축되는가?” repeats the general-use wording and must match the corrected spending-versus-saving heading.  
  Proposed fix: 이 연구의 발견과 한계는 <a href="#spent">비트코인은 지출됩니까, 아니면 저축됩니까?</a>에 요약되어 있습니다.
- **F12** (major, segment 48): As in segment 28, “더 많이 움직이고” can suggest greater volume rather than greater frequency, while “전체 물량” does not explicitly identify bitcoin overall.  
  Proposed fix: [비트코인: 작은 코인은 더 자주 움직이고, 비트코인 전체는 덜 움직인다]
- **F13** (major, segment 49): “쓰이는지” and “쓸 때마다” imply general use or purchase activity. The English describes recorded spends and says a fee applies to each spend, without saying the study measured fees.  
  Proposed fix: <b>이 경로에 있는 이유:</b> 작은 코인이 얼마나 자주 지출되는지 보여 줍니다. 지출할 때마다 수수료가 들지만, 이 연구는 수수료를 측정하지 않습니다.
- **F14** (major, segment 50): “비트코인은 쓰이는가, 저축되는가?” repeats the general-use wording and must match the corrected spending-versus-saving heading.  
  Proposed fix: 이 연구의 발견과 한계는 <a href="#spent">비트코인은 지출됩니까, 아니면 저축됩니까?</a>에 요약되어 있습니다.
- **F15** (critical, segment 55): “기록된 시각이 어긋난 정도” describes a discrepancy, as if the study compared recorded times with correct times. The English reports that recorded times were barely shifted, without attributing that shift to any particular miner.  
  Proposed fix: 블록 생성 속도가 의미 있는 수준으로 느려지지 않았고, 기록된 시각이 밀린 정도도 미미했습니다.

## Could not verify

- Whether the Korean attribute strings in segments 13–15 replace the English button tooltips embedded in the HTML in segment 12 on the rendered page.

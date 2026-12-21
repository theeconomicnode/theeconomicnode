# Translation review: /ko/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7a147b0c1b920b6f2dad35c10c4a17c5776e827103dcae23a8a7d6288c1e3b04`; 16647 tokens in, 6114 out; about $0.05.

## Verdict

Only after the fixes below. The translation generally preserves the studies’ limitations, but the first uses of ‘지출’ can be read as payments, and several titles and summaries blur what was measured: movement frequency, transfer speed, or the amount of bitcoin moved.

## Findings

- **F1** (major, segment 2): In this standalone description, ‘비트코인은 지출될까, 저축될까’ leaves ‘지출’ unglossed. A reader can take it to mean paying for something rather than moving bitcoin, and the explanation later on the page will not travel with the description.  
  Proposed fix: 처음이신가요? 비트코인은 지출될까요, 아니면 저축될까요? 여기서 ‘지출’은 비트코인이 옮겨졌다는 뜻입니다. 이처럼 돈에 관한 쉬운 질문에서 시작해 우리 연구가 무엇을 발견했고 무엇을 보여 줄 수 없는지 살펴보세요.
- **F2** (major, segment 8): ‘지출되는가’ is the first visible use of the term in the page body, but the required movement gloss does not appear until segment 25. The navigation question can therefore be read as asking specifically about payments.  
  Proposed fix: <a href="#spent">비트코인은 지출되는가, 저축되는가?</a> (‘지출’은 비트코인이 옮겨졌다는 뜻이며, 반드시 지불을 뜻하지는 않습니다.)
- **F3** (major, segment 24): ‘더 빠르게 움직이지만’ can read as a claim about how quickly an individual transfer completes. Segment 25 makes clear that ‘move faster’ refers to more frequent movement relative to the amount of bitcoin in the coins.  
  Proposed fix: Replace the bracketed translation with ‘[비트코인 네트워크에서 담긴 비트코인 양을 기준으로 보면 큰 코인이 작은 코인보다 더 자주 옮겨지지만, 그 격차는 좁아졌습니다]’.
- **F4** (major, segment 28): ‘더 많이 지출될까, 더 적게 지출될까’ naturally asks about the quantity spent. The English title is ambiguous in isolation, but segment 30 identifies frequency as the measure.  
  Proposed fix: Replace the bracketed translation with ‘[비트코인은 예전보다 더 자주 지출되나요, 아니면 덜 자주 지출되나요?]’.
- **F5** (critical, segment 29): ‘비트코인 전체는 덜 지출됩니다’ can say that a smaller quantity of bitcoin was moved. This obscures the contrast between increased movement frequency for small coins and decreased movement frequency for bitcoin overall.  
  Proposed fix: 비트코인에서 작은 코인은 생성 후 경과 시간이 같았던 과거의 코인보다 더 자주 지출되지만, 비트코인 전체로 보면 과거보다 덜 자주 지출됩니다. 전체 지출 빈도의 감소를 코인이 더 오래되었다는 점만으로 얼마나 설명할 수 있는지는 확정되지 않았습니다.
- **F6** (major, segment 45): ‘수수료 시장에서 저렴한 쪽이 가장 많이 올랐습니다’ does not clearly say what rose. The finding concerns the fee rates at the low end of the market.  
  Proposed fix: 2016년부터 2024년까지 비트코인에서 하루에 생성된 블록 수가 적었던 기간에는 수수료율이 더 높았고, 낮은 수수료율 구간에서 상승 폭이 가장 컸습니다.
- **F7** (major, segment 48): As in segment 28, ‘더 많이 지출될까, 더 적게 지출될까’ points to the amount spent rather than how often bitcoin moved.  
  Proposed fix: Replace the bracketed translation with ‘[비트코인은 예전보다 더 자주 지출되나요, 아니면 덜 자주 지출되나요?]’.
- **F8** (major, segment 54): ‘비트코인의 규칙을 속이고’ reads as deceiving the rules themselves. The title asks whether anyone is using the rules improperly to earn more.  
  Proposed fix: Replace the bracketed translation with ‘[누군가 더 많이 벌려고 비트코인의 규칙을 편법으로 이용하고 있나요? 확인해 봤습니다]’.

## Could not verify

- Whether the rendered page inserts the localized tooltip text from segments 13–15 into the button title attributes shown in segment 12.
- Whether the cited study titles match the headings on the linked pages; those pages were not included.

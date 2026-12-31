# Translation review: /ko/podcast/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8488df422b5e76174312961609e7361f09b02d9e904356dd1a094fde88e22768`; 16277 tokens in, 4716 out; about $0.04.

## Verdict

Only after the fixes below. The Korean description does not clearly say that the AI voice performs the narration, the voice disclosure does not clearly identify the written page as the version that takes precedence, and all nine study links are missing the required Korean titles in square brackets.

## Findings

- **F1** (major, segment 2): “전사본과 밝혀진 AI 음성이 함께 제공됩니다” presents the AI voice as something supplied alongside the transcript. The English invites readers to listen and discloses that the voice used for the narration is AI.  
  Proposed fix: The Economic Node가 발표한 연구를 원문 그대로 낭독해 들려드립니다. 낭독에 AI 음성을 사용했음을 밝히며, 낭독 내용은 글로도 제공합니다.
- **F2** (critical, segment 6): “글로 된 페이지가 공식 버전” labels the written page as official but does not clearly convey that it takes precedence over the audio. That distinction matters because the narration may mispronounce words.  
  Proposed fix: 게시된 글이 기준이 되는 판본이며, 낭독 중 발음이 정확하지 않을 수 있습니다.
- **F3** (major, segment 12): “On Bitcoin, small coins carry far more fees than value” is left entirely in English. Keep the English title, add the Korean title in square brackets, and gloss “코인” at this first use on the page.  
  Proposed fix: On Bitcoin, small coins carry far more fees than value [비트코인에서는 작은 코인(비트코인의 개별 조각)이 전체 가치에서 차지하는 비중보다 전체 수수료에서 차지하는 비중이 훨씬 큽니다]
- **F4** (major, segment 13): “Do bigger Bitcoin coins have locks with more keys?” is missing the required Korean title in square brackets.  
  Proposed fix: Do bigger Bitcoin coins have locks with more keys? [금액이 더 큰 비트코인 코인에는 더 많은 열쇠가 연결된 잠금장치가 있습니까?]
- **F5** (major, segment 14): “After an hour, was bitcoin spent more often than usual?” is missing the required Korean title in square brackets. This is also the first use of “spent” on the page, so the Korean needs to clarify that it means moved, not necessarily paid to someone.  
  Proposed fix: After an hour, was bitcoin spent more often than usual? [한 시간이 지난 시점에 비트코인은 평소보다 더 자주 지출됐습니까? (여기서 지출됐다는 것은 옮겨졌다는 뜻입니다.)]
- **F6** (major, segment 15): “Do Bitcoin amounts match round dollar figures, like $50?” is missing the required Korean title in square brackets.  
  Proposed fix: Do Bitcoin amounts match round dollar figures, like $50? [비트코인 금액을 미국 달러로 환산하면 50달러처럼 딱 떨어지는 금액과 일치합니까?]
- **F7** (major, segment 16): “Bitcoin&#x27;s miners could slow it down together. Did they?” is missing the required Korean title in square brackets. The Korean needs to retain the distinction between what miners could do together and whether they actually did it.  
  Proposed fix: Bitcoin&#x27;s miners could slow it down together. Did they? [비트코인 채굴자들은 함께 비트코인 네트워크의 속도를 늦출 수 있었습니다. 실제로 함께 속도를 늦췄습니까?]
- **F8** (major, segment 17): “Bitcoin sometimes ran slow. Did its fees go up when it did?” is missing the required Korean title in square brackets.  
  Proposed fix: Bitcoin sometimes ran slow. Did its fees go up when it did? [비트코인 네트워크가 느려진 때가 있었습니다. 그때 수수료가 올랐습니까?]
- **F9** (major, segment 18): “In 2014–25, big coins were spent more, but less so lately” is missing the required Korean title in square brackets. The Korean title also needs to identify the coins as Bitcoin coins.  
  Proposed fix: In 2014–25, big coins were spent more, but less so lately [2014–25년에 큰 비트코인 코인은 작은 코인보다 더 자주 지출됐지만, 최근에는 그 차이가 줄었습니다]
- **F10** (major, segment 19): “Is bitcoin spent more or less than it used to be?” is missing the required Korean title in square brackets. The linked path points to spending frequency, but the English title does not explicitly name the measure.  
  Proposed fix: Is bitcoin spent more or less than it used to be? [비트코인은 예전보다 더 자주 지출됩니까, 아니면 덜 자주 지출됩니까?]
- **F11** (major, segment 20): “Is anything priced in bitcoin, or is it all dollars?” is missing the required Korean title in square brackets.  
  Proposed fix: Is anything priced in bitcoin, or is it all dollars? [비트코인으로 가격이 매겨지는 것이 있습니까, 아니면 모든 가격이 달러로 매겨집니까?]

## Could not verify

- The linked study text was not supplied, so the intended measure behind “more or less” in segment 19 could not be verified beyond the URL’s reference to frequency.

## Minimal-diff review, 2026-12-28

Segments [12, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 12 needs a clearer comparison between the cost of using new signatures and the amount in a tiny bitcoin coin. Both study links need the glossary’s English-title-plus-Korean-translation format.

- **F12** (major, segment 12): “새 비트코인 서명은 작은 코인이 가진 가치보다 더 비쌀까요?” can read as a question about the price of the signatures themselves versus a coin’s market value. The English asks whether using the new signatures would cost more than the amount contained in a tiny coin.  
  Proposed fix: Use this Korean title: “비트코인에서 새 서명 방식을 쓴다면, 그 비용이 아주 작은 코인에 담긴 금액보다 클까요?” If this is the first use of “코인” on the page, write “코인(비트코인의 개별 조각)” here.
- **F13** (major, segment 12): The research link gives only the Korean title, “새 비트코인 서명은 작은 코인이 가진 가치보다 더 비쌀까요?” The glossary requires the exact English title followed by the Korean translation in square brackets.  
  Proposed fix: Would new Bitcoin signatures cost more than tiny coins hold? [비트코인에서 새 서명 방식을 쓴다면, 그 비용이 아주 작은 코인에 담긴 금액보다 클까요?]
- **F14** (major, segment 16): “Do Bitcoin amounts match round dollar figures, like $50?” is left entirely in English. Keep the English title for the research link, but add the Korean translation in square brackets.  
  Proposed fix: Do Bitcoin amounts match round dollar figures, like $50? [비트코인 금액을 미 달러로 환산하면 50달러처럼 딱 떨어지는 금액과 일치합니까?]

## Minimal-diff review, 2026-12-29

Segments [12] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The Korean title should be part of the clickable title, and it should make clear that the comparison is between the dollar values of the two bitcoin receipts.

- **F15** (major, segment 12): The Korean title follows `</a>`, so the clickable episode title is English-only. The glossary requires retaining the English title with its bracketed translation, but the Korean title should also be part of the link.  
  Proposed fix: Move the bracketed Korean title inside the existing link, immediately after the English title and before `</a>`. Keep the link target unchanged.
- **F16** (major, segment 12): “달러 가치는 일치할까요?” can be read as asking about the value of the dollar itself. The English compares the dollar values of the bitcoin received on the two occasions.  
  Proposed fix: [한 비트코인 주소에 비트코인이 두 번 들어오면, 각각 달러로 환산한 금액은 같을까요?]

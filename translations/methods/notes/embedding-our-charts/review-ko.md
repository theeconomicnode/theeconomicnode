# Translation review: /ko/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `f2aec88bf82429e677b489a51e0fbff9941771ec6a413525b62521eb873da0fc`; 6509 tokens in, 2822 out; about $0.02.

## Verdict

Only after the fixes below. The translation should distinguish linking to an image from displaying it, make clear that the attribution directs readers to the chart’s limitations, and avoid implying that the chart shows the amounts themselves getting smaller.

## Findings

- **F1** (major, segment 11): “같은 이미지를 불러와 표시하는 데” narrows “linking the same image” to displaying it inline. The English also covers linking to the image by its address.  
  Proposed fix: <b>Copy image URL</b>과 <b>Copy HTML embed code</b>: 자신의 페이지에서 같은 이미지에 링크하는 데 사용합니다.
- **F2** (major, segment 17): “독자를 차트에 따르는 한계로 안내합니다” makes the limitations themselves sound like a destination. The English says the attribution helps readers find the explanation of the chart’s limitations.  
  Proposed fix: 이 띠는 라이선스가 요구하는 저작자 표시이며, 독자가 이 차트와 관련된 한계 설명을 찾아볼 수 있게 해 줍니다.
- **F3** (critical, segment 32): “자릿수가 깔끔하게 떨어지는 금액이 줄어드는” can be read as saying that the amounts themselves are getting smaller. The finding concerns amounts that are round in bitcoin becoming less common, not a decline in their size.  
  Proposed fix: 이 연구의 주요 차트는 비트코인 단위로 표시했을 때 딱 떨어지는 금액이 덜 흔해지는 양상을 보여 주지만,

## Could not verify

- Segment 32’s English does not specify whether the decline is in a count or a share. The chart and its underlying data were not supplied, so the proposed wording does not choose between them.
- The credit band, HTML and Markdown examples, and conversion command introduced in the text were not included in the supplied segments.

# Translation review: /ko/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d3833dd00721d3246290c5e626a936c4806e5eca6ff9e05a604ea5e0f0f2a7d2`; 8066 tokens in, 2666 out; about $0.02.

## Verdict

Only after the fixes below. The Korean blurs what the main chart shows and can mislead readers about cropping a chart from a web page and which version a linked image displays.

## Findings

- **F1** (major, segment 16): Between “복사하거나” and “붙여 넣거나,” “웹 페이지에서 잘라 내거나” reads like the clipboard Cut operation. The English means cropping the chart out of the web page.  
  Proposed fix: Replace “웹 페이지에서 잘라 내거나” with “웹 페이지 화면에서 차트 영역을 잘라 가져오거나”.
- **F2** (major, segment 30): “그 시점에 우리 사이트가 제공하는 버전” can refer to the version available when the link is created, suggesting that the link preserves that version. The English contrasts an image displayed as published on the site with a fixed copy.  
  Proposed fix: 이미지 주소로 링크한 이미지는 우리 사이트에서 불러오므로, 우리 사이트에 게시되어 있는 모습 그대로 표시됩니다.
- **F3** (critical, segment 32): “딱 떨어지는 금액에 관한 지표가 하락” changes “bitcoin-round amounts falling” into a decline in an unspecified indicator related to those amounts. The English does not introduce a separate indicator.  
  Proposed fix: Replace “비트코인으로 표시했을 때 딱 떨어지는 금액에 관한 지표가 하락하는 모습을 보여 주지만” with “비트코인 단위로 딱 떨어지는 금액의 감소를 보여 주지만”.

## Could not verify

- Segment 32 does not specify whether the decline is in the value, count or share of bitcoin-round outputs. The chart and its data were not supplied.
- The credit-band text and the HTML, Markdown and conversion-command examples introduced in the prose were not supplied for comparison.

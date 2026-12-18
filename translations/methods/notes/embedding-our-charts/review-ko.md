# Translation review: /ko/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `9392192fa405ee527916ecf5d45f9084634ae7c0cae821ca575162712832e455`; 8062 tokens in, 2054 out; about $0.02.

## Verdict

Only after the fixes below. The Korean can be read as saying that the amounts themselves fell, and it can suggest that the attribution survives even when only the plot is cropped from the page.

## Findings

- **F1** (major, segment 16): “웹 페이지에서 차트 부분만 잘라 가져오거나” can mean cropping out just the plot, excluding the credit band. The English refers to cropping the chart image from the surrounding web page, not cropping the band off the image.  
  Proposed fix: 웹 페이지에서 출처 표시가 포함된 이미지 영역을 잘라 가져오거나
- **F2** (critical, segment 32): “딱 떨어지는 금액이 줄어드는” can mean that the amounts became smaller. The finding is that outputs with amounts that are round in bitcoin became less common. This sentence does not specify an absolute count or a share, so the correction should not introduce either.  
  Proposed fix: 이 연구의 주요 차트는 비트코인 단위로 표시할 때 딱 떨어지는 금액을 가진 출력이 나타나는 빈도가 낮아지는 추세를 보여 주지만,

## Could not verify

- The supplied segments do not include the credit-band text after segment 16, the HTML example referenced in segments 19–20, the Python script and Markdown example referenced in segments 22–23, or the conversion command introduced in segment 25.

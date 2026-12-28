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

## Minimal-diff review, 2026-12-28

Segments [1, 3, 4, 5, 6, 8, 9, 10, 29, 38, 41, 44, 45, 53] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The guide should distinguish its publication type from the authorship of the research, identify its scope as reuse, and retain the English title in the suggested citation.

- **F3** (major, segment 8): “우리의 연구가 아니며” can read as a denial that the research is ours. The English says that this guide is not itself one of our studies.  
  Proposed fix: <b>이 페이지에 대해:</b> 우리가 발표하는 자료를 사용하는 방법을 안내합니다. 이 페이지는 우리 연구 중 하나가 아니며, 새로운 발견을 보고하지 않습니다.
- **F4** (major, segment 41): “우리 연구를 사용하는 방법” drops “reusing.” As a standalone label, it describes a guide to using the research generally rather than to reusing published research materials.  
  Proposed fix: <span class="badge b-guide">안내서</span> 우리 연구 자료의 재사용 안내서이며, 실증적 발견을 보고하는 글이 아닙니다.
- **F5** (major, segment 53): The citation replaces the English title with “우리 차트를 웹사이트나 슬라이드에 사용해도 될까요?” The glossary requires the exact English title followed by the Korean translation in square brackets.  
  Proposed fix: The Economic Node (2026). Can you use our charts on your website or in slides? [우리 차트를 웹사이트나 슬라이드에 사용해도 될까요?]. 안내서. https://theeconomicnode.com/methods/notes/embedding-our-charts/

# Translation review: /ko/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `57c9050f306ca48bc6f06842564009c14dfea1817261f8787219b65c63afb633`; 6298 tokens in, 3140 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to distinguish linking from displaying an image, make clear that a linked image is not a fixed copy, and avoid making the study’s finding sound like a decrease in the size of individual amounts.

## Findings

- **F1** (major, segment 11): “같은 이미지를 링크하기 위한 것” can read as instructions for adding a clickable link to the image, rather than displaying that same image on the reader’s own page.  
  Proposed fix: <b>Copy image URL</b>과 <b>Copy HTML embed code</b>: 자신의 페이지에서 같은 이미지를 불러와 표시하는 데 사용합니다.
- **F2** (major, segment 12): “차트 뒤에 있는 정확한 숫자” sounds spatial and does not clearly identify the CSV as the exact numerical data underlying the chart.  
  Proposed fix: <b>Data:</b> 차트의 바탕이 된 정확한 수치를 CSV 형식으로 제공합니다.
- **F3** (major, segment 16): “어떤 크기로 키워도” covers enlargement only. “It scales to any size” covers both enlarging and reducing the image.  
  Proposed fix: 어떤 크기로 확대하거나 축소해도 흐려지지 않습니다.
- **F4** (major, segment 29): “링크할까, 복사할까” turns the neutral heading “Linking or copying” into a rhetorical question.  
  Proposed fix: 링크와 복사
- **F5** (major, segment 30): “우리가 발표한 그대로 나타납니다” can suggest that the image stays as originally published. The English contrasts an image served from the site as published with a fixed copy.  
  Proposed fix: 이미지 주소로 링크하면 우리 사이트에서 제공하는 버전이 표시됩니다.
- **F6** (critical, segment 32): “비트코인 기준으로 딱 떨어지는 금액이 줄어드는” reads as a decrease in the size of the amounts. The finding concerns bitcoin-round amounts occurring less often, not individual amounts becoming smaller. The English excerpt does not specify whether the decline is in a count or a share.  
  Proposed fix: 연구 #1의 주요 차트는 비트코인 단위로 딱 떨어지는 금액이 예전보다 덜 나타난다는 점을 보여 주지만,

## Could not verify

- The supplied segments do not show the live controls or the sample code and images, so their displayed labels and contents could not be checked.
- The excerpt does not identify the exact measure behind “bitcoin-round amounts falling,” such as a count or a share.

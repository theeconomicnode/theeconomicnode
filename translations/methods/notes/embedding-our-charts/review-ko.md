# Translation review: /ko/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `06712727d8a21fad3beeb5ba9da24ef68d1b470091581bdc9e1d6ed2961fa5a5`; 8071 tokens in, 2893 out; about $0.02.

## Verdict

Only after the fixes below. The instructions should make clear where the embed control is located, and the chart summary should not specify a decline in prevalence when the English leaves the measure unstated.

## Findings

- **F1** (major, segment 9): “연구 페이지에서 재사용할 수 있는 각 차트” can read as “each chart that can be reused on the study page.” The English locates the reusable charts and their controls on the study page; it does not limit where the charts can be reused.  
  Proposed fix: 연구 페이지에 있는 재사용 가능한 각 차트 아래에는 접혀 있는 <b>Embed this chart</b> [이 차트 삽입하기] 컨트롤이 있으며, 그 안에는 다음 항목이 들어 있습니다.
- **F2** (critical, segment 32): “금액이 덜 흔해지는” says that these amounts became less common. The English “bitcoin-round amounts falling” does not specify whether the decline is in their count, their share, or another measure. A falling count does not necessarily mean a falling share.  
  Proposed fix: 이 연구의 주요 차트는 비트코인으로 표시했을 때 딱 떨어지는 금액에 관한 지표가 하락하는 모습을 보여 주지만,

## Could not verify

- The chart and its measure definition were not supplied, so the exact measure behind “bitcoin-round amounts falling” could not be verified.
- The SVG credit-band text and the HTML, Markdown, and conversion command examples referenced in the note were not included in the supplied segments.

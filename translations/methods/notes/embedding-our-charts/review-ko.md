# Translation review: /ko/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `c02798caf98c94711ff8a7a43cc48bf95370048c7681c431ada547f0f05d851f`; 6517 tokens in, 3336 out; about $0.02.

## Verdict

Only after the fixes below. The Korean can narrow the main chart’s finding to whole-bitcoin amounts and leave readers unsure whether a linked image is fixed at the time they embed it.

## Findings

- **F1** (major, segment 30): “그때 우리가 공개해 둔 버전” leaves “그때” without a clear reference. Readers may take it to mean the version available when they added the link, missing the contrast between an image served from the site and a fixed copy.  
  Proposed fix: 이미지 주소로 링크하면 우리 사이트에서 이미지를 불러오므로, 우리 사이트에서 제공하는 이미지가 그대로 표시됩니다.
- **F2** (critical, segment 32): “비트코인 단위로 딱 떨어지는 금액” can mean exact multiples of one bitcoin. The English says “bitcoin-round amounts,” which does not restrict the finding to whole-bitcoin amounts.  
  Proposed fix: 연구 #1의 주요 차트는 비트코인으로 표시했을 때 자릿수가 깔끔하게 떨어지는 금액이 덜 나타나는 추세를 보여 주지만,

## Could not verify

- The exact rule study #1 uses to classify an amount as “bitcoin-round” is not given in the supplied segments.
- The credit band, HTML snippet, Python script, Markdown output and conversion command are referenced but not included in the supplied segments.

# Translation review: /ko/research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `30ee869dd6e3c26c1b292528e7f34016acbd0a950829459938ae523f31dc30d3`; 9712 tokens in, 1578 out; about $0.02.

## Verdict

Only after the fixes below. The translation narrows what it means for a result to fall short of expectations and leaves the protocol fingerprint unclear to a general reader.

## Findings

- **F1** (major, segment 4): “예상보다 적게 발견한” suggests that the researchers made fewer discoveries than expected. The English does not specify how the results fell short.  
  Proposed fix: 아무것도 발견하지 못한 결과나 예상에 못 미친 결과도 함께 실려 있습니다.
- **F2** (major, segment 29): “프로토콜의 지문” uses the ordinary Korean word for a physical fingerprint without making clear that it refers to a digital value that identifies the protocol.  
  Proposed fix: 저희의 공개 프로토콜 원장에는 저희가 동결한 모든 프로토콜을 식별하는 값인 디지털 지문이 기록되어 있습니다. 실제 날짜와 비트코인 타임스탬프가 실행 전에 찍혔는지 후에 찍혔는지도 함께 기록되어 있습니다.

## Could not verify

Nothing listed.

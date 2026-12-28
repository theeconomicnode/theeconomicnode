# Translation review: /ko/contact/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ed51348c1a47a8dc0349c870f1114b1371dfbb783a20cab7530f8d534539b795`; 12135 tokens in, 2811 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to clarify which data readers can ask about, what funding proposals the project accepts, what the work page says about turnaround, and the scope of the exclusion on price commentary.

## Findings

- **F1** (major, segment 2): “공개된 연구나 데이터” presents studies and data as separate topics and can mean any publicly available data. The English refers to a published study or the data for that study.  
  Proposed fix: 발표된 연구나 해당 연구의 데이터, 유료 연구 의뢰, 연구 자금 지원 또는 언론 문의에 관해 The Economic Node에 연락해 주십시오.
- **F2** (major, segment 4): “편지를 보내 주십시오” suggests sending a postal letter, whereas “Write to us” does not specify a medium and the page gives an email address. “연구 비용을 돕고 싶거나” also obscures that the reader can help cover the cost of research.  
  Proposed fix: 연구에 대해 질문이 있거나, 비트코인에 관한 질문을 저희와 함께 다루고 싶거나, 연구 비용을 지원하고 싶거나, 기자라면 저희에게 메시지를 보내 주십시오.
- **F3** (major, segment 14): “제한 없는 연구 지원” can be read as funding with no cap, rather than support with no restrictions on how it is used. “기관 후원” can also mean sponsorship of an institution, rather than funding provided by an institution.  
  Proposed fix: 용도 제한이 없는 연구 지원, 기관의 자금 지원, 연구 보조금에 관한 제안을 받습니다.
- **F4** (major, segment 16): “언론 논의에 응할 수 있습니다” can sound like an offer to respond to debates in the press. The English says The Economic Node is available to discuss the listed topics with the media.  
  Proposed fix: 비트코인, 돈, 경제학, 그리고 The Economic Node의 연구에서 나온 발견에 관해 언론과 이야기할 수 있습니다.
- **F5** (major, segment 18): “전달 시간” can refer to the time of handoff or the time spent transmitting a report. In this list of service terms, “delivery times” means how long clients can expect to wait for the work.  
  Proposed fix: <a href="/review/">Work With Us</a> [함께 일하기] 페이지에서 제공하는 서비스, 가격, 결과물을 받기까지 걸리는 기간, 보고서 예시, 그리고 무엇을 공개하고 무엇을 비공개로 유지하는지에 관한 규칙을 확인할 수 있습니다.
- **F6** (critical, segment 20): “가격 전망” limits the exclusion to forecasts. “Price views” also covers opinions about prices that do not predict future movements.  
  Proposed fix: 투자 조언, 가격에 대한 견해, 매매 신호.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [18] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below.

- **F7** (major, segment 18): The link to the site’s own “Work With Us” page gives only the English title. It omits the Korean title required by the glossary and does not match the established wording “함께 일하기” in segment 17.  
  Proposed fix: <a href="/work-with-us/">Work With Us</a> [함께 일하기]에는

## Minimal-diff review, 2026-12-28

Segments [2, 18] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The search description should distinguish published studies, paid research commissions, and research funding, and the body should present the services as alternatives and identify the linked page in Korean.

- **F8** (major, segment 2): “공개된 연구” means research made public, which can include publicly shared drafts. The English says “a published study,” rendered as “발표된 연구” elsewhere on this page.  
  Proposed fix: 발표된 연구나 그 데이터
- **F9** (major, segment 2): “유료 연구 작업” does not make clear in the standalone description that readers can contact The Economic Node to commission paid research; it can also read as paid research employment.  
  Proposed fix: 유료 연구 의뢰
- **F10** (major, segment 2): “연구 후원” can be read as sponsorship rather than the broader “research funding,” which also covers institutional funding and grants.  
  Proposed fix: 연구 자금 지원
- **F11** (major, segment 18): “질문을 조사하고, … 검증하고, … 브리핑하거나 … 자문해 드릴 수 있습니다” can read as bundling investigation and testing with either a briefing or advice. The English lists all four as separate options.  
  Proposed fix: 비트코인 경제에 관한 질문을 조사하거나, 근거로 삼으시는 주장이나 지표가 타당한지 검증하거나, 팀에 브리핑하거나, 조직에 자문해 드릴 수 있습니다.
- **F12** (major, segment 18): The link gives only “Work With Us,” omitting the required Korean title in brackets. The page’s Korean heading already supplies “함께 일하기.”  
  Proposed fix: <a href="/work-with-us/">Work With Us</a> [함께 일하기]에는

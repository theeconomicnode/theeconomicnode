# Translation review: /ko/support/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8e1850ff819fd9215a3cdf387a678e9369f4aacd46353a2b1a9cf8cfc2cf33d4`; 12579 tokens in, 2857 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to clarify what contributions support, how funding is kept separate from research findings, and what the two Bitcoin payment options mean. The Lightning instructions should describe payment speed without urging readers to pay immediately.

## Findings

- **F1** (major, segment 2): “Lightning(라이트닝 네트워크)” gives the Korean pronunciation but does not explain what Lightning is. In the standalone description, readers unfamiliar with it cannot tell that it is a way to pay with bitcoin.  
  Proposed fix: 카드, 비트코인 또는 Lightning(비트코인 결제용 네트워크)으로 비트코인 경제에 대한 독립 연구를 후원해 주십시오. 후원해도 회원 자격이나 특별한 접근 권한은 제공되지 않습니다.
- **F2** (major, segment 4): “기여금은 발표를 지원하며 발견에 영향을 주지 않습니다” can make the funding sound as though it supports a presentation or announcement, rather than publication. It also leaves unclear that the findings are those of the research.  
  Proposed fix: 경제 시스템으로서의 비트코인을 살피는 독립 연구에 후원해 주십시오. 후원금은 이 연구를 펴내는 데 도움이 되며, 연구에서 얻는 발견에는 영향을 주지 않습니다.
- **F3** (major, segment 12): “온체인” is the correct glossary term, but without a first-use explanation readers unfamiliar with it cannot distinguish this payment option from Lightning.  
  Proposed fix: 비트코인 <span>— 온체인(비트코인 블록체인에 직접 기록되는 방식)</span>
- **F4** (major, segment 16): The first visible use of “Lightning” in the page body does not explain what it is. The search description may be shown separately and cannot supply that explanation for readers on the page.  
  Proposed fix: 비트코인 <span>— Lightning(비트코인 결제용 네트워크)</span>
- **F5** (major, segment 17): “즉시 지불하십시오” reads as an instruction to pay right away. The English describes how fast a Lightning payment goes through, not when the reader should pay.  
  Proposed fix: Lightning 지갑을 사용하면 즉시 지불할 수 있습니다.
- **F6** (major, segment 20): “자금을 발견과 분리하는 방법” makes the funding-independence disclosure unclear: it does not tell readers that the linked policy explains how funding is kept from influencing the research findings.  
  Proposed fix: 후원금은 독립 연구를 지원합니다. 회원 자격이나 특별한 접근 권한은 제공되지 않습니다. 연구 자금이 연구에서 얻는 발견에 영향을 미치지 않도록 하는 방법은 <a href="/independence/">독립성 정책</a>에 설명되어 있습니다.

## Could not verify

Nothing listed.

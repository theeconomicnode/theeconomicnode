# Translation review: /tr/support/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b3750429f25a5b1d18a6b549f8ff9d4a14629912d1ed9c02d1160e5990165081`; 12575 tokens in, 1265 out; about $0.02.

## Verdict

Only after the fixes below. The standalone description and the on-chain payment heading need first-use explanations, and the independence disclosure should refer to funding rather than to a specific fund.

## Findings

- **F1** (major, segment 2): The standalone description leaves “Lightning” unexplained. A reader seeing only the description may not know that it is a payment network for Bitcoin.  
  Proposed fix: Bitcoin ekonomisi üzerine bağımsız araştırmayı kartla, bitcoinle ya da Lightning (Bitcoin için ayrı bir ödeme ağı) üzerinden destekleyin. Üyelik ya da özel erişim yok.
- **F2** (major, segment 12): At its first use, “zincir üzerinde” does not identify the chain or explain what it means for this payment option.  
  Proposed fix: Bitcoin <span>— zincir üzerinde (işlemlerin kaydedildiği Bitcoin blokzincirinde)</span>
- **F3** (major, segment 20): “Fonu” can be read as referring to a specific fund. The English says the policy explains how the project keeps its funding separate from its findings.  
  Proposed fix: Finansmanı bulgulardan nasıl ayrı tuttuğumuzu <a href="/independence/">bağımsızlık politikamızda</a> açıklıyoruz.

## Could not verify

Nothing listed.

# Translation review: /pt/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `a88d2a33396f5f3b3234b38403494743ee91accc90a1292c59ffc2e0d2d2a615`; 6598 tokens in, 3512 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to preserve what the change-detection rule tests and make clear that the error rates that can introduce a trend belong to the heuristics, not to the wallets.

## Findings

- **F1** (major, segment 28): “Muito citada” says the rule is often cited. The English says it has been widely described, not that it is frequently cited.  
  Proposed fix: Outra regra amplamente descrita
- **F2** (major, segment 28): “Valor quebrado” can be read as an amount with a fractional part. The heuristic contrasts a round amount with a non-round amount, whether or not either has a fractional part.  
  Proposed fix: supõe que o valor redondo é o pagamento e que o valor não redondo é o troco
- **F3** (critical, segment 29): In “as carteiras modernas trabalham para frustrá-los, e suas taxas de erro mudam”, “suas” can naturally refer to the wallets. The English identifies changes in the heuristics’ error rates as the source of a possible artificial trend.  
  Proposed fix: Primeiro, são palpites: as carteiras modernas procuram frustrá-los, e as taxas de erro desses palpites mudam com o tempo à medida que o software das carteiras muda, o que introduziria uma tendência própria.

## Could not verify

- The annual table rows and the Python script referred to in segment 37 were not included in the supplied segments.

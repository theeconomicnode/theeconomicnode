# Translation review: /pt/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `0c194b9b146aad70f629a05e34f800dac3525c97d8af3351e9f3b6324366a754`; 6300 tokens in, 3136 out; about $0.02.

## Verdict

Only after the fixes below. The description needs to restore the focus on how the studies handle predictions, and the body needs to distinguish a narrower result from a narrower test, identify the blockchain clearly, and use a consistent verdict label for the same test.

## Findings

- **F1** (major, segment 2): “Previsões sobre Bitcoin que falham ou saem mais restritas” makes the description about the predictions themselves. It omits that the note explains how our Bitcoin studies handle those predictions.  
  Proposed fix: Como nossos estudos sobre Bitcoin lidam com previsões que não se sustentam ou que só se sustentam de forma mais restrita: regras de decisão fixas, publicação de resultados nulos e de afirmações mais restritas, e por que isso importa.
- **F2** (major, segment 14): “Cujo teste principal saiu mais restrito” can be read as saying that the main test itself was narrower. The English refers to the result of that test.  
  Proposed fix: Um estudo em que o teste principal produziu um resultado mais restrito informa isso nas primeiras linhas.
- **F3** (major, segment 20): “Valores pequenos na cadeia” is a literal rendering that leaves the blockchain reference unclear. “On-chain” specifies where the amounts are recorded.  
  Proposed fix: Replace “valores pequenos na cadeia” with “valores pequenos registrados na blockchain”.
- **F4** (major, segment 24): “O veredito é ‘não sustentada’” shifts the label to an unstated feminine referent. The English repeats the verdict for the same test introduced in segment 23, where it is rendered as “não sustentado”.  
  Proposed fix: Quem decide é a regra de decisão escrita, então o veredito do teste é "não sustentado".

## Could not verify

Nothing listed.

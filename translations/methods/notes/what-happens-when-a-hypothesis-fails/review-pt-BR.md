# Translation review: /pt/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `ff42c57450411070f6411719a31ef94edb51293c073976a584040edb5fc70ab1`; 6280 tokens in, 3110 out; about $0.02.

## Verdict

Publicável como tradução identificada somente após as correções abaixo. A descrição deve recuperar o foco em como os estudos tratam as previsões, e os segmentos 18 e 20 precisam distinguir com precisão o que cada teste compara.

## Findings

- **F1** (major, segment 2): “Previsões sobre Bitcoin que falham ou saem mais restritas” omite que a nota explica como os estudos do projeto lidam com essas previsões. “Afirmações restritas” também perde o comparativo de “narrower claims”.  
  Proposed fix: Como nossos estudos sobre Bitcoin lidam com previsões que não se sustentam ou só se sustentam de forma mais restrita: regras de decisão fixas, publicação de resultados nulos e de afirmações mais restritas e por que essas práticas são importantes.
- **F2** (critical, segment 18): “A diferença entre as faixas de valor em BTC” pode ser lida como a distância entre as próprias faixas. O teste verifica se a diferença observada no padrão de gasto entre moedas de valores distintos persiste quando se controla a composição por tipo de transação.  
  Proposed fix: a diferença no padrão de gasto entre moedas de diferentes valores em BTC persiste quando se mantém constante a composição por tipo de transação (sim, embora diminua) e essa diferença mudou ao longo do tempo (diminuiu acentuadamente desde 2023)?
- **F3** (critical, segment 20): “Quando o critério é ser um múltiplo exato de 10.000 sats” pode ser entendido como um filtro aplicado a todas as saídas da comparação. No inglês, o critério define apenas quais valores contam como redondos em bitcoin. “Com múltiplos de 1.000 sats” deixa implícita a mesma distinção no segundo teste.  
  Proposed fix: Se forem considerados redondos em bitcoin os múltiplos exatos de 10.000 sats, os valores redondos em dólares são mais frequentes do que os redondos em bitcoin entre as saídas de pequeno valor em 2025. Se o critério para o bitcoin for o de múltiplos de 1.000 sats, uma medida mais fina, os valores redondos em bitcoin ainda são mais frequentes do que os redondos em dólares.

## Could not verify

Nothing listed.

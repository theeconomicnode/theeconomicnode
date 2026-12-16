# Translation review: /pt/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `c7a29f730a9051638f9a1ee0da47db92d4d9ddf02bc9ac9d23bee192a6a6276c`; 6544 tokens in, 2737 out; about $0.02.

## Verdict

Somente após as correções abaixo. A tradução precisa deixar claro quando a versão dos dados se torna imutável e que a correção pelo acaso se aplica à proporção medida, não aos valores individuais.

## Findings

- **F1** (major, segment 15): Em «ficam fixos na publicação», «na publicação» pode indicar onde os dados ficam fixos, não quando. O original estabelece que o conteúdo da versão fica fixo no momento em que ela é publicada.  
  Proposed fix: Os dados em <code>/v1/</code> ficam fixos a partir do momento em que são publicados.
- **F2** (major, segment 19): «No arredondamento em dólares, desconta-se o efeito do acaso» pode dar a entender que o desconto faz parte de uma operação de arredondar os valores. O desconto é aplicado à proporção medida, pois alguns valores ficam perto de um valor redondo por acaso.  
  Proposed fix: A proporção de saídas com valores próximos de um valor redondo em dólares é ajustada para descontar o efeito do acaso: a proporção líquida é <code>(usd_near − usd_bg / 2) / n</code>, porque alguns valores ficam perto de um valor redondo em dólares por acaso.

## Could not verify

- Os blocos de código dos exemplos não constam dos segmentos fornecidos, por isso não foi possível verificar se foram mantidos sem alterações.
- Sem a tradução do estudo citado, não foi possível conferir se «O que não mostra», no segmento 34, coincide com o título da seção nessa tradução.

# Translation review: /pt/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `fa5de56eb3f90da2510b0ba2a1eec77a761c711f65693a91f3b17b8fe45fdf07`; translation sha256 `483de261610cbfd2e68a59ecfd891b292e3935159928f425715e63ccca7f9e30`; 5857 tokens in, 3596 out; about $0.05.

## Verdict

Somente após as correções abaixo. A principal é explicitar que os 36% se referem às replicações que relataram resultados estatisticamente significativos, não às que obtiveram os mesmos resultados dos estudos originais.

## Findings

- **F1** (minor, segment 2): “São escritos” pode indicar apenas que os testes são formulados. “Are written down” explicita que ficam registrados por escrito.  
  Proposed fix: os testes de cada estudo são registrados por escrito e carimbados no Bitcoin
- **F2** (minor, segment 9): “Parecer o mais forte possível” sugere maximizar a força aparente do padrão. O original compara como o padrão parece sob as diferentes escolhas de janela, limiar ou grupo.  
  Proposed fix: escolher a janela, o limiar ou o grupo de comparação em que um padrão parece mais forte
- **F3** (critical, segment 10): “36% das replicações obtiveram o mesmo” troca o relato de resultados significativos pela obtenção do que pode ser entendido como os mesmos resultados dos estudos originais. Os dois percentuais medem a proporção que relatou resultados estatisticamente significativos.  
  Proposed fix: 97% dos estudos originais haviam relatado resultados estatisticamente significativos, mas apenas 36% das replicações relataram resultados estatisticamente significativos
- **F4** (minor, segment 15): “Correção para testes múltiplos” usa o termo técnico, mas deixa implícita a explicação do original: a correção se aplica porque vários testes são realizados de uma só vez.  
  Proposed fix: os testes, os limiares e a correção por realizar vários testes de uma só vez;
- **F5** (minor, segment 39): “Criado pela Lei” atribui a criação do registro diretamente à lei. “Created under” indica que ele foi criado nos termos dela.  
  Proposed fix: O registro foi criado nos termos da Lei de Modernização da Food and Drug Administration dos EUA, de 1997.

## Could not verify

- Os dois comandos mencionados nos segmentos 24–25 não constam do material fornecido; não foi possível verificar se foram preservados na tradução.

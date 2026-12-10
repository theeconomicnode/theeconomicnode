# Translation review: /pt/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `fa5de56eb3f90da2510b0ba2a1eec77a761c711f65693a91f3b17b8fe45fdf07`; translation sha256 `250737e40fb2372e914a9a244914a7b9305bea66d3906616624da9eb4fc6e6fc`; 5002 tokens in, 3878 out; about $0.05.

## Verdict

Only after the fixes below. In particular, segment 10 should make clear that the rules are fixed before the confirming data are examined, not that the result is judged before then.

## Findings

- **F1** (minor, segment 2): “São escritos” says the tests are written, but does not explicitly convey that they are put on record, as “written down” does.  
  Proposed fix: são registrados por escrito e carimbados no Bitcoin
- **F2** (major, segment 10): “Os critérios para determinar se o resultado passa ou não nos testes antes que os dados de confirmação sejam examinados” narrows the general “pass/fail rules” to whether the result passes the tests. It also lets the timing clause attach to passing the tests rather than to fixing the rules in advance.  
  Proposed fix: A defesa padrão na pesquisa empírica é o pré-registro: antes de examinar os dados de confirmação, fixar as hipóteses, as definições, os testes e os critérios de aprovação ou reprovação.
- **F3** (minor, segment 15): “A correção para testes múltiplos” names the correction but leaves implicit what the English states directly: it applies when several tests are run together.  
  Proposed fix: os testes, os limiares e a correção aplicada quando se realizam vários testes em conjunto;
- **F4** (minor, segment 35): “Redigida como arquivo separado” is a calque that makes “arquivo separado” sound like a format rather than the separate file in which the amendment was written.  
  Proposed fix: que foi redigida em um arquivo separado e carimbada à parte

## Could not verify

- The two OpenTimestamps commands referred to in segments 24 and 25 were not provided, so I could not check whether the command text was preserved.

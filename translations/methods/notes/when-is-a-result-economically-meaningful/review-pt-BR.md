# Translation review: /pt/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `f68455032eaa93869faba76b7f8e4e5105291de2635c2dc17ddfc1a03ee592a0`; 6403 tokens in, 3442 out; about $0.02.

## Verdict

Only after the fixes below. The description omits that the thresholds are set before the data are seen, and several passages need to clarify what is being compared or what a test failed to detect.

## Findings

- **F1** (critical, segment 2): The translation ends at “o que o teste consegue detectar” and omits “before seeing the data.” That timing applies to both quantities.  
  Proposed fix: Por que um resultado estatisticamente real não basta: como definimos em nossos estudos, antes de ver os dados, o menor efeito que importa e o que o teste consegue detectar.
- **F2** (major, segment 15): “Carimbamos nossos testes” can suggest stamping or approving the tests. It does not make clear that the stamp records time, as “timestamp” does.  
  Proposed fix: <a href="/methods/notes/why-we-timestamp-protocols/">por que aplicamos um carimbo de tempo aos nossos testes</a>
- **F3** (major, segment 17): “Moedas grandes de bitcoin se movem mais rápido, mas a diferença diminuiu” replaces the cited study’s English title. The glossary requires the English title followed by its translation in square brackets.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [Moedas grandes de bitcoin se movem mais rápido, mas a diferença diminuiu]</a>
- **F4** (major, segment 17): “Seu teste por período” suggests a test run separately for each period. The passage describes one test that compares periods.  
  Proposed fix: O teste de comparação entre períodos fixou o efeito relevante em <b>um fator de 2</b> para a diferença por tamanho e para a mudança entre períodos.
- **F5** (major, segment 19): “O período mais alto e o mais baixo” leaves it unclear what is higher or lower. The comparison is between the periods with the highest and lowest fitted ratios, not between the periods themselves.  
  Proposed fix: O teste avaliou se a razão ajustada do período com o maior valor era pelo menos 2 vezes a do período com o menor valor, tomando como referência o limite inferior do intervalo.
- **F6** (major, segment 24): “Uma falha teria sido informativa” can read as a failure of the test procedure. In this discussion of detection, “a failure” refers to the test not finding the effect.  
  Proposed fix: Seu protocolo observa que os efeitos vistos na exploração (razões por tamanho de cerca de 8 a mais de 100) superam em muito um fator de 2, de modo que não detectar o efeito teria sido informativo.

## Could not verify

Nothing listed.

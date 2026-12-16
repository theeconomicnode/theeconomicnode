# Translation review: /pt/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `9eb3a64c141b66c0c7cb4e47429af69e53e6bec4061715072ed317b5664a1825`; 6477 tokens in, 2815 out; about $0.02.

## Verdict

Only after the fixes below. The translation should make clear that 8,3 is a ratio, that the turnover test required a reduction of at least half, and that it was the proposed reduction—not the test itself—that lacked support. The description should also retain the reference to the project's studies.

## Findings

- **F1** (major, segment 2): “Como fixamos” leaves out “our studies,” which specifies where the advance choices are made.  
  Proposed fix: Por que um resultado estatisticamente real não basta: como, em nossos estudos, fixamos, antes de ver os dados, o menor efeito que importa e o que o teste consegue detectar.
- **F2** (critical, segment 19): “A diferença foi de 8,3” can be read as a subtraction. The value 8,3 and its interval describe the ratio of the highest period's fitted ratio to the lowest period's fitted ratio.  
  Proposed fix: A razão entre esses dois valores foi de 8,3, com intervalo de 5,9 a 11,3.
- **F3** (critical, segment 20): “Reduziria pelo menos à metade” can be read as leaving at least half of the original turnover. The English requires the reduction itself to be at least half.  
  Proposed fix: Um segundo teste perguntava se retirar as maiores moedas de todas (as criadas com 10.000 BTC ou mais) reduziria em pelo menos metade a rotatividade das moedas de 100+ BTC em 2020–22.
- **F4** (major, segment 20): “O teste é relatado como não sustentado” can make it sound as though the test itself lacks justification. The result did not support the proposed reduction of at least half.  
  Proposed fix: É um efeito grande e próximo do limiar, mas o limiar era de 50%. Por isso, registra-se que o teste não sustentou a hipótese de uma redução de pelo menos metade.

## Could not verify

- Segment 24: The English does not specify whether “a failure” means non-detection, as “não detectar o efeito” assumes, or failure to meet the test criterion.

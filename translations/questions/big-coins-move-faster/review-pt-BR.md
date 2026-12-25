# Translation review: /pt/questions/big-coins-move-faster/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2c3e9f1de0a3e5c05125ffba4b5a6d9d3d4543bc023e271bbb8fe083cd665220`; 11754 tokens in, 3943 out; about $0.03.

## Verdict

Only after the fixes below. The Portuguese needs to make the 39-to-1 frequency comparison unambiguous, explain that spending here means movement rather than necessarily payment, and supply the translated study title. The description’s final sentence also needs to be checked against the complete English source.

## Findings

- **F1** (critical, segment 2): “Moedas de 100 ou mais” does not say that 100 is the amount of bitcoin in each coin. “Cerca de 39 vezes mais vezes” obscures the reported ratio: the bitcoin in larger coins was spent at about 39 times the frequency, not 39 times in total. The standalone description also leaves “foi gasto” open to being read as payment.  
  Proposed fix: For the two complete English sentences: “Ao longo de doze anos, o bitcoin contido em moedas de 100 bitcoin ou mais cada foi gasto (isto é, movimentado, não necessariamente em um pagamento) com cerca de 39 vezes a frequência com que foi gasto o bitcoin contido nas menores moedas de bitcoin. A diferença diminuiu no período mais recente.”
- **F2** (major, segment 2): The Portuguese stops at “A diferença diminuiu ultimamente” and omits the start of the next statement, “Big coins still”. The supplied English cuts off before saying what still happened.  
  Proposed fix: Restore and translate the complete final sentence once the source is available. If it matches segment 8, add: “As moedas grandes de bitcoin ainda se moveram mais rápido.”
- **F3** (major, segment 6): “Uma peça de bitcoin esperando para ser gasta” can evoke a physical coin and does not explain that “gasta” means moved, not necessarily paid to someone.  
  Proposed fix: Uma moeda é uma porção separada de bitcoin que ainda não foi gasta. Aqui, gastar significa movimentar, não necessariamente fazer um pagamento.
- **F4** (major, segment 7): “O que o estudo achou” can read as what the study thought rather than what it found.  
  Proposed fix: Achados do estudo
- **F5** (major, segment 8): “Uma peça de bitcoin esperando para ser gasta” can suggest a physical piece rather than a separate portion of bitcoin that has not yet been moved.  
  Proposed fix: Aqui, uma moeda é uma porção separada de bitcoin que ainda não foi gasta.
- **F6** (critical, segment 8): “Cerca de 39 vezes mais vezes” obscures the 39-to-1 frequency ratio. Placing “para a mesma quantidade de bitcoin” at the end also makes it less clear that the comparison is for equal amounts of bitcoin, not equal numbers of coins.  
  Proposed fix: Ao longo de doze anos, para a mesma quantidade de bitcoin, as moedas grandes (com 100 bitcoin ou mais cada) foram gastas com cerca de 39 vezes a frequência com que as menores moedas foram gastas.
- **F7** (major, segment 13): The citation keeps “In 2014–25, big coins were spent more, but less so lately” in English but omits the required Portuguese title in square brackets, leaving Portuguese readers without the meaning of the linked headline.  
  Proposed fix: Escrito a partir do estudo <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately [Em 2014–25, as moedas grandes de bitcoin foram gastas com mais frequência, mas a diferença diminuiu no período mais recente]</a>, 14 de dezembro de 2026.

## Could not verify

- The intended ending of segment 2: the supplied English description ends mid-sentence at “Big coins still”.

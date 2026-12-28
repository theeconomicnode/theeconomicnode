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

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description needs to state the frequency ratio unambiguously and distinguish bitcoin movement from payment. The offer also needs to make clear what data the analyses use, what clients receive, and what options the link leads to.

- **F8** (critical, segment 2): “Cerca de 39 vezes mais vezes” does not clearly express a frequency ratio. The English says the frequency was about 39 times the comparison frequency, not 39 times more than it.  
  Proposed fix: Replace “cerca de 39 vezes mais vezes do que o das menores moedas” with “com cerca de 39 vezes a frequência observada para o bitcoin nas menores moedas”.
- **F9** (major, segment 2): In the standalone description, “foi gasto” can be read as payment or expenditure. Here it means the bitcoin was moved, whether or not anyone was paid.  
  Proposed fix: Replace “foi gasto” with “foi gasto (isto é, movimentado, não necessariamente em um pagamento)”.
- **F10** (major, segment 14): “Sobre a blockchain pública do Bitcoin” makes the blockchain sound like the subject of every analysis rather than the source of the data.  
  Proposed fix: Usamos dados da blockchain pública do Bitcoin para fazer análises voltadas a uma única pergunta.
- **F11** (major, segment 14): “Uma nota curta sobre o método, os dados e o código” reads as one note about all three. The English promises three deliverables: a short methods note, the data, and the code.  
  Proposed fix: Uma análise focada trata de uma única pergunta, segue um método explicitado e é entregue com uma breve nota metodológica, os dados e o código.
- **F12** (major, segment 15): “Veja os tamanhos” does not tell Brazilian readers what is being sized. The link is to options for the scope of the commissioned work.  
  Proposed fix: <a href="/work-with-us/">Veja as opções de escopo e exemplos de perguntas</a>

## Minimal-diff review, 2026-12-28

Segments [2, 8, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description and body need to state the frequency ratio unambiguously and make clear that a coin counted as spent was moved, not necessarily used in a payment.

- **F13** (critical, segment 2): “cerca de 39 vezes mais vezes do que” obscures the ratio and can be read as 39 times more in addition to the comparison frequency. The English says about 39 times as often.  
  Proposed fix: Replace “cerca de 39 vezes mais vezes do que as menores estudadas” with “com cerca de 39 vezes a frequência das menores moedas testadas”.
- **F14** (major, segment 2): In the standalone description, “para quantidades iguais” leaves it unclear whether the groups had equal numbers of coins or equal quantities of bitcoin. “Foram gastas” can also be read as payments rather than recorded movements.  
  Proposed fix: Use “para a mesma quantidade de bitcoin em cada grupo” and “foram gastas (isto é, movimentadas na blockchain, não necessariamente usadas em um pagamento)”.
- **F15** (critical, segment 8): “cerca de 39 vezes mais vezes do que” does not unambiguously state that the frequency was about 39 times that of the smallest coins tested.  
  Proposed fix: Ao longo de doze anos, para a mesma quantidade de bitcoin, as moedas grandes (100 bitcoin ou mais) foram gastas com cerca de 39 vezes a frequência das menores moedas testadas.
- **F16** (major, segment 8): “Esperando para ser gasta” leaves ‘gasta’ unexplained in the definition used to introduce the result. A reader can take the subsequent count to be a count of payments rather than movements.  
  Proposed fix: Aqui, uma moeda é uma porção separada de bitcoin que ainda não foi gasta. Neste contexto, uma moeda gasta é uma moeda movimentada na blockchain, não necessariamente usada em um pagamento.

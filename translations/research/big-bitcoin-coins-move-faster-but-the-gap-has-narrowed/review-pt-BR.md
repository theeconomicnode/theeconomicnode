# Translation review: /pt/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `273e74d0f95f9caa61e7cdbe439d5e3a26410612780d049d1c9d450b25191eb9`; 38161 tokens in, 9811 out; about $0.09.

## Verdict

Only after the fixes below. The main result and most of its qualifications are preserved, but several standalone texts obscure what was measured, and some passages blur the comparison periods, the spending-rate unit, or the coin-size threshold.

## Findings

- **F1** (major, segment 1): “Giram mais” does not clearly convey more frequent movement in a standalone title; it can suggest a greater volume in circulation instead.  
  Proposed fix: Moedas grandes de bitcoin se movimentam com mais frequência, mas a diferença diminuiu
- **F2** (major, segment 2): “Uma moeda” omits “bitcoin,” so the standalone description could be about a currency or a physical coin. “As grandes giraram bem mais” also leaves the frequency comparison unclear.  
  Proposed fix: O tamanho de uma moeda de bitcoin prevê com que frequência ela se movimenta? Em 2014–2025, as moedas maiores se movimentaram com muito mais frequência, mas a diferença, que era de cerca de 54 vezes, ficou em 6,5 vezes em 2023–25.
- **F3** (major, segment 4): “Se movem mais rápido” can be read as saying that individual transfers take less time. The headline is about how often the coins move, not how fast a transfer happens.  
  Proposed fix: Moedas grandes de bitcoin se movimentam com mais frequência, mas a diferença diminuiu
- **F4** (major, segment 25): “Rotatividade anual de oito tamanhos de moeda” and “maior rotatividade” leave the standalone alt text dependent on the article’s definition of the measure. “Anualizado” also has no clear referent.  
  Proposed fix: Replace the first two sentences with: “Gasto de moedas de bitcoin por tamanho: o mapa de calor mostra quantas vezes por ano o bitcoin de cada uma das oito faixas de tamanho foi gasto em relação ao saldo médio da faixa. O gráfico cobre 2014 a 2025 e inclui os dados de 2026 até 8 de dezembro, expressos como taxa anual. Tons mais escuros indicam uma taxa de gasto maior.”
- **F5** (major, segment 37): “Rotatividade anual de oito tamanhos de moeda” and “maior rotatividade” leave the standalone alt text dependent on the article’s definition of the measure. “Anualizado” also has no clear referent.  
  Proposed fix: Replace the first two sentences with: “Gasto de moedas de bitcoin por tamanho: o mapa de calor mostra quantas vezes por ano o bitcoin de cada uma das oito faixas de tamanho foi gasto em relação ao saldo médio da faixa. O gráfico cobre 2014 a 2025 e inclui os dados de 2026 até 8 de dezembro, expressos como taxa anual. Tons mais escuros indicam uma taxa de gasto maior.”
- **F6** (critical, segment 53): “A maior diferença por tamanho estimada pelo ajuste […] a menor” leaves the comparison periods implicit. The 6-to-11 multiple compares the size gap in the period with the largest gap with the size gap in the period with the smallest gap, not two coin-size bands.  
  Proposed fix: Mesmo levando em conta o quanto meses específicos podem alterar esses números, a diferença por tamanho no período em que ela foi maior continua sendo cerca de 6 a 11 vezes a do período em que foi menor.
- **F7** (major, segment 56): “Rotatividade anual por tamanho de moeda” does not tell a reader of the standalone alt text whether the dots represent spending counts, amounts, or spending relative to the amount held.  
  Proposed fix: Gasto de moedas de bitcoin por tamanho: o gráfico de pontos mostra, em três períodos, quantas vezes por ano o bitcoin de cada faixa de tamanho foi gasto em relação ao saldo médio da faixa. Em 2023–25, os pontos de todas as faixas ficaram muito mais próximos.
- **F8** (major, segment 65): “Rotatividade anual por tamanho de moeda” does not tell a reader of the standalone alt text whether the dots represent spending counts, amounts, or spending relative to the amount held.  
  Proposed fix: Gasto de moedas de bitcoin por tamanho: o gráfico de pontos mostra, em três períodos, quantas vezes por ano o bitcoin de cada faixa de tamanho foi gasto em relação ao saldo médio da faixa. Em 2023–25, os pontos de todas as faixas ficaram muito mais próximos.
- **F9** (major, segment 76): “O tamanho dessa vantagem” casts higher spending frequency as an advantage. The English says only that the size of the difference changed.  
  Proposed fix: Em 2014–2025, moedas maiores foram gastas com mais frequência, mas a diferença de frequência mudou bastante. Portanto, a diferença por tamanho não é uma característica fixa do sistema.
- **F10** (major, segment 79): “Moedas de tamanho extremo” introduces an unexplained category in the chart title and could include coins at either end of the size range. The English refers only to the very largest coins.  
  Proposed fix: As moedas de bitcoin de maior valor: um breve aumento dos gastos logo após a criação
- **F11** (major, segment 98): “Moedas de 100 BTC ou mais vão de 43,7 a 74,4 e depois 16,8” does not identify those values as rates. “Diferença ajustada do topo à base” also leaves a standalone reader guessing what is compared and whether the multiples are fitted or directly observed.  
  Proposed fix: Gasto de moedas de bitcoin por tamanho: gráfico em escala logarítmica com linhas que ligam as taxas de gasto de três períodos. As taxas mostram quantas vezes por ano o bitcoin foi gasto em relação ao saldo médio de cada faixa. Para as moedas de 100 BTC ou mais, foram 43,7, 74,4 e 16,8; para as menores, 0,66, 0,65 e 1,95. As linhas se aproximaram em 2023-25. Pelo ajuste às faixas de tamanho, a taxa das maiores moedas foi estimada em 54 vezes a das menores no primeiro período, 38 vezes no segundo e 6,5 vezes no terceiro.
- **F12** (major, segment 107): “Diferença ajustada do topo à base” does not identify the quantities being compared and can sound like a subtraction or a reference to positions on the chart. The values are fitted ratios between the spending rates of the largest and smallest coins.  
  Proposed fix: Razão estimada entre as taxas de gasto das maiores e das menores moedas: 54× em 2014–19, 38× em 2020–22, 6,5× em 2023–25.
- **F13** (major, segment 108): “Moedas de 100 BTC ou mais vão de 43,7 a 74,4 e depois 16,8” does not identify those values as rates. “Diferença ajustada do topo à base” also leaves a standalone reader guessing what is compared and whether the multiples are fitted or directly observed.  
  Proposed fix: Gasto de moedas de bitcoin por tamanho: gráfico em escala logarítmica com linhas que ligam as taxas de gasto de três períodos. As taxas mostram quantas vezes por ano o bitcoin foi gasto em relação ao saldo médio de cada faixa. Para as moedas de 100 BTC ou mais, foram 43,7, 74,4 e 16,8; para as menores, 0,66, 0,65 e 1,95. As linhas se aproximaram em 2023-25. Pelo ajuste às faixas de tamanho, a taxa das maiores moedas foi estimada em 54 vezes a das menores no primeiro período, 38 vezes no segundo e 6,5 vezes no terceiro.
- **F14** (major, segment 117): “Diferença ajustada do topo à base” does not identify the quantities being compared and can sound like a subtraction or a reference to positions on the chart. The values are fitted ratios between the spending rates of the largest and smallest coins.  
  Proposed fix: Razão estimada entre as taxas de gasto das maiores e das menores moedas: 54×, 38×, 6,5×.
- **F15** (critical, segment 122): “As menores moedas ficaram em cerca de 2 por ano” can be read as a count of about two coins per year. The figure is the annual spending rate for that band.  
  Proposed fix: Para as menores moedas, a taxa de gasto permaneceu em cerca de 2 vezes por ano, como em 2023–25.
- **F16** (major, segment 125): “Gráfico de pirulito da rotatividade anual” leaves a standalone reader with a chart-type label and an undefined measure instead of an explanation of what the points represent.  
  Proposed fix: Gasto de moedas de bitcoin de 100 BTC ou mais: em cada período, o ponto no fim da linha mostra quantas vezes por ano o bitcoin dessa faixa foi gasto em relação ao saldo médio: 43,7 em 2014-19, 74,4 em 2020-22, 16,8 em 2023-25 e 18,0 em 2026 até 8 de dezembro. Os dados desse último período ficaram reservados até o teste.
- **F17** (major, segment 128): “Gráfico de pirulito da rotatividade anual” leaves a standalone reader with a chart-type label and an undefined measure instead of an explanation of what the points represent.  
  Proposed fix: Gasto de moedas de bitcoin de 100 BTC ou mais: em cada período, o ponto no fim da linha mostra quantas vezes por ano o bitcoin dessa faixa foi gasto em relação ao saldo médio: 43,7 em 2014-19, 74,4 em 2020-22, 16,8 em 2023-25 e 18,0 em 2026 até 8 de dezembro. Os dados desse último período ficaram reservados até o teste.
- **F18** (major, segment 141): “O mesmo vale para” does not clearly carry over the English “so could.” It can attach the list to the preceding claim about spending habits rather than present these factors as possible explanations for the narrowing.  
  Proposed fix: A redução também pode ter vindo das configurações padrão das carteiras para seleção de moedas e troco, dos envios em lote, da consolidação (juntar muitas moedas pequenas em uma) ou de variações de preço que deslocam quantias entre faixas fixas em bitcoin.
- **F19** (major, segment 147): “Moedas de tamanho extremo” can refer to either end of the range. The bound applies only to the very largest coins.  
  Proposed fix: delimita quanto do pico de 2020–22 depende das moedas de maior valor de todas
- **F20** (major, segment 153): “Quanto maior a cédula” can be read as a claim about the physical dimensions of euro banknotes. The comparison concerns their denominations.  
  Proposed fix: quanto maior o valor nominal da cédula, maior a chance de ela ser guardada como reserva de valor
- **F21** (critical, segment 161): “Moedas de 10.000 BTC” reads as coins worth exactly 10,000 BTC. The question refers to the study’s cohort of coins worth 10,000 BTC or more.  
  Proposed fix: Então as moedas de 10.000 BTC ou mais não eram importantes?
- **F22** (major, segment 236): “Fora da exploração” can describe the status of the analysis rather than the status of the data. The qualifier says the 2026 data were not examined during exploration.  
  Proposed fix: H4 2026 até 8 de dezembro (descritiva, com dados não examinados na exploração): rotatividade de b8 ≤ metade do seu nível de 2020–22
- **F23** (major, segment 297): “Moedas de tamanho extremo” can refer to either end of the range. The bound applies only to the very largest coins.  
  Proposed fix: delimita quanto do pico de 2020–22 depende das moedas de maior valor de todas
- **F24** (major, segment 318): “Com resposta a cada achado” can be read as referring to the study’s own findings. The English refers to the points raised by the outside AI review.  
  Proposed fix: Concluído (10–11 de dezembro de 2026); revisão externa por IA desta versão (12 de dezembro de 2026), com resposta a cada apontamento da revisão

## Could not verify

- Segment 241: “outside review” could mean an external review, as translated, or a check conducted outside the review. The English does not settle which meaning is intended.
- The rendered charts and reused assets were not supplied, so chart placement, visual context, and text clipping could not be checked.

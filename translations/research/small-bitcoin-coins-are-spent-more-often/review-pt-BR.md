# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `ada49e4a2d34d1fa548d03b4c84126d2f354bb711dba8bb111020c3a5e3f886a`; 36767 tokens in, 10731 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to preserve the scope of the overall spending result, make several chart measures and units clear when read on their own, and clarify what the reported figures and validation limits refer to.

## Findings

- **F1** (major, segment 1): The standalone title drops “overall” in “o bitcoin, menos,” making it easier to read the title as a comparison between small coins and bitcoin rather than as two trends over time.  
  Proposed fix: Moedas pequenas de bitcoin se movem mais; o bitcoin como um todo se move menos
- **F2** (critical, segment 2): “Gasta-se menos bitcoin” can mean a lower absolute volume, while the finding concerns the share spent. “Quanto é efeito da idade” also drops “just” and does not distinguish a shift toward older coins from the effect of age on spending.  
  Proposed fix: No conjunto, gasta-se uma parcela menor do bitcoin; ainda não se sabe quanto dessa redução se deve apenas ao envelhecimento das moedas.
- **F3** (major, segment 5): In the opening, “A cadeia” does not name the source of the evidence in terms a Brazilian reader unfamiliar with Bitcoin can place.  
  Proposed fix: Os dados da blockchain mostram um quadro menos uniforme.
- **F4** (major, segment 26): “Resíduo da taxa anual de gasto calculada pela contagem de moedas” leaves a reader of the alt text unable to tell what zero means or what the +0,18 measures.  
  Proposed fix: Gráfico de linhas da diferença no número anual de gastos por moeda de bitcoin em relação a moedas da mesma idade em 2013–16, por faixa de valor, de 2014 a 2026. Para as moedas de menos de 0,01 BTC, a diferença ficou acima de zero a partir de 2018, em cerca de +0,18 em 2023–25; para as maiores, ficou perto de zero ou abaixo.
- **F5** (major, segment 31): “Resíduo da taxa anual de gasto calculada pela contagem de moedas” leaves a reader of the alt text unable to tell what zero means or what the +0,18 measures.  
  Proposed fix: Gráfico de linhas da diferença no número anual de gastos por moeda de bitcoin em relação a moedas da mesma idade em 2013–16, por faixa de valor, de 2014 a 2026. Para as moedas de menos de 0,01 BTC, a diferença ficou acima de zero a partir de 2018, em cerca de +0,18 em 2023–25; para as maiores, ficou perto de zero ou abaixo.
- **F6** (major, segment 43): “Participação do valor das moedas existentes” does not make clear that each age group is shown as a share of the total value of the eligible existing coins.  
  Proposed fix: Gasto de moedas de bitcoin por idade: gráfico de áreas empilhadas que mostra, por faixa de idade, a parcela do valor total das moedas existentes de 1.000 sats ou mais, contadas no início de cada trimestre, de 2012 a 2026. As moedas com quatro anos ou mais detinham 21% desse total em 2016 e 39% em 2025.
- **F7** (major, segment 51): “Participação do valor das moedas existentes” does not make clear that each age group is shown as a share of the total value of the eligible existing coins.  
  Proposed fix: Gasto de moedas de bitcoin por idade: gráfico de áreas empilhadas que mostra, por faixa de idade, a parcela do valor total das moedas existentes de 1.000 sats ou mais, contadas no início de cada trimestre, de 2012 a 2026. As moedas com quatro anos ou mais detinham 21% desse total em 2016 e 39% em 2025.
- **F8** (major, segment 52): “a” does not clearly identify years as the age unit in this chart label.  
  Proposed fix: 8+ anos: 25%
- **F9** (major, segment 53): In “4–8 a 14%,” “a” can read as a range connector rather than the unit for the age band.  
  Proposed fix: 4–8 anos: 14%
- **F10** (major, segment 54): In “2–4 a 11%,” “a” can read as a range connector rather than the unit for the age band.  
  Proposed fix: 2–4 anos: 11%
- **F11** (major, segment 55): In “1–2 a 12%,” “a” can read as a range connector rather than the unit for the age band.  
  Proposed fix: 1–2 anos: 12%
- **F12** (major, segment 56): “m” does not clearly identify months as the age unit in this chart label.  
  Proposed fix: 3–12 meses: 23%
- **F13** (major, segment 57): “m” does not clearly identify months as the age unit in this chart label.  
  Proposed fix: menos de 3 meses: 15%
- **F14** (major, segment 64): “Velocidade real em valor” does not explain the rate in standalone alt text. “Real” can also suggest an inflation adjustment rather than the observed series.  
  Proposed fix: Gasto de moedas de bitcoin por idade: gráfico de três linhas, de 2012 a 2026. A taxa anual observada de gasto, medida como proporção do valor das moedas existentes, caiu de cerca de 0,99 em 2016–17 para 0,63 em 2023–25. A taxa prevista considerando apenas o envelhecimento caiu de 0,79 para 0,60; a taxa calculada mantendo fixa a distribuição do valor das moedas por idade caiu menos.
- **F15** (major, segment 69): “Velocidade real em valor” does not explain the rate in standalone alt text. “Real” can also suggest an inflation adjustment rather than the observed series.  
  Proposed fix: Gasto de moedas de bitcoin por idade: gráfico de três linhas, de 2012 a 2026. A taxa anual observada de gasto, medida como proporção do valor das moedas existentes, caiu de cerca de 0,99 em 2016–17 para 0,63 em 2023–25. A taxa prevista considerando apenas o envelhecimento caiu de 0,79 para 0,60; a taxa calculada mantendo fixa a distribuição do valor das moedas por idade caiu menos.
- **F16** (critical, segment 82): “Em três linhas por agrupamento de idade” reads as three rows per grouping, rather than three rows total, one for each grouping.  
  Proposed fix: em três linhas, uma para cada forma de agrupar as moedas por idade:
- **F17** (critical, segment 88): “Em três linhas por agrupamento de idade” reads as three rows per grouping, rather than three rows total, one for each grouping.  
  Proposed fix: em três linhas, uma para cada forma de agrupar as moedas por idade:
- **F18** (critical, segment 100): “352.633 bitcoins que já não existiam, mais do que todo o bitcoin já criado” reads as if the 352.633 BTC alone exceeded issuance. As segments 177 and 227 clarify, it was the inflated stock total at each date that exceeded issuance.  
  Proposed fix: Assim, todos os totais a partir de 2010 incluíam 352.633 bitcoins que já não existiam. Com isso, cada total superava a quantidade de bitcoin emitida até a data correspondente.
- **F19** (major, segment 104): “Pela idade da sua moeda” can point to the reader’s own coin, rather than to the age groups of the coins measured in the chart.  
  Proposed fix: Parcela do bitcoin gasta a cada ano, por faixa de idade das moedas, em três períodos (cada linha da grade marca dez vezes o valor da linha logo abaixo)
- **F20** (major, segment 114): “m” does not clearly identify months as the age unit in this chart label.  
  Proposed fix: menos de 3 meses
- **F21** (major, segment 115): “m” does not clearly identify months as the age unit in this chart label.  
  Proposed fix: 3–12 meses
- **F22** (major, segment 116): “a” does not clearly identify years as the age unit in this chart label.  
  Proposed fix: 1–2 anos
- **F23** (major, segment 117): “a” does not clearly identify years as the age unit in this chart label.  
  Proposed fix: 2–4 anos
- **F24** (major, segment 118): “a” does not clearly identify years as the age unit in this chart label.  
  Proposed fix: 4–8 anos
- **F25** (major, segment 119): “a” does not clearly identify years as the age unit in this chart label.  
  Proposed fix: 8+ anos
- **F26** (major, segment 121): “Quase nenhuma moeda tinha ainda oito anos” can mean almost none was still eight years old. The source says almost none had yet reached that age.  
  Proposed fix: Em 2013–16, quase nenhuma moeda tinha chegado aos oito anos.
- **F27** (critical, segment 144): “Gastos com as moedas existentes” reads as expenditure on the coins, not bitcoin spent from coins that already existed.  
  Proposed fix: Aqui, parte da desaceleração no gasto de bitcoin a partir das moedas já existentes se deve simplesmente ao envelhecimento dessas moedas.
- **F28** (major, segment 177): “Com o que isso foi conferido, e com o que não foi” takes the elliptical English to mean only which comparison sources were used or not used. The validation section also specifies which aspects of the scan were not checked.  
  Proposed fix: veja em "Limites da validação" com que dados a varredura foi comparada e o que ficou sem verificação
- **F29** (critical, segment 189): In “saídas com quatro anos ou mais detinham 21% do seu valor,” “seu valor” can refer to the older outputs themselves. The denominator for both percentages is the value of the entire existing stock.  
  Proposed fix: saídas com quatro anos ou mais concentravam 21% do valor do estoque existente em 2016 e 39% em 2025.
- **F30** (critical, segment 191): In “ausência de uma queda relevante (pelo menos 0,75),” the parenthesis can attach to the size of the fall. The threshold is 0,75 of the earlier velocity level, not a fall of 0,75.  
  Proposed fix: não fica estabelecida nem a classificação "sem queda relevante" (pelo menos 0,75 do nível de 2016–17) nem a classificação "queda relevante".

## Could not verify

- Whether the expanded age-unit labels fit in the rendered charts; only the text segments were supplied.

# Translation review: /pt/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f0e5145701a76203f461755b0d304eb11048fc4cc71aaabad79d7c4476a4c1e3`; 48735 tokens in, 14693 out; about $0.12.

## Verdict

Only after the fixes below. Several standalone texts blur the distinction between turnover by value and the number of coins moved, or describe movement frequency as speed. The annualised 2026 figures also need to be distinguished from forecasts, and several passages need to make clear that the study measures bitcoin in each size band, not anyone’s savings.

## Findings

- **F1** (critical, segment 1): “Se movem mais” can mean that more bitcoin moves, rather than that it moves more often. “Moedas grandes” is also unclear on its own.  
  Proposed fix: Moedas grandes de bitcoin se movem com mais frequência, mas a diferença diminuiu
- **F2** (critical, segment 2): “Quanto ela se move” asks how much it moves, not how often. “As grandes giraram bem mais” leaves both the subject and the frequency comparison unclear in a standalone description.  
  Proposed fix: No Bitcoin, o tamanho de uma moeda de bitcoin prevê com que frequência ela se move? De 2014 a 2025, o bitcoin nas moedas grandes se moveu com muito mais frequência do que nas pequenas, mas a razão entre essas frequências caiu de cerca de 54 vezes para 6,5 vezes em 2023–25.
- **F3** (major, segment 4): “Se movem mais rápido” can refer to how quickly a transfer happens. The headline is about how often bitcoin moves, and the glossary requires “moedas de bitcoin” in titles.  
  Proposed fix: Moedas grandes de bitcoin se movem com mais frequência, mas a diferença diminuiu
- **F4** (major, segment 5): “Tamanho de uma cédula” and “cédulas grandes de euro” can refer to physical dimensions. The cash comparison is about denomination.  
  Proposed fix: Com dinheiro em espécie, o valor nominal de uma cédula é um indício. O <a href="https://www.ecb.europa.eu/pub/economic-bulletin/articles/2021/html/ecb.ebart202102_03~58cc4e1b97.en.html">Banco Central Europeu</a> estimou que, em 2019, as cédulas de euro de maior valor nominal eram amplamente guardadas como poupança. Com o bitcoin é igual?
- **F5** (major, segment 7): “Cédulas grandes” carries the physical-size reading into the research question.  
  Proposed fix: Então examinamos o registro público do Bitcoin e perguntamos: as moedas grandes ficam paradas, assim como as cédulas de maior valor nominal costumam ser guardadas como poupança?
- **F6** (major, segment 14): “O bitcoin contido nesse tamanho” does not say clearly that the denominator is the amount of bitcoin in all coins of that size on an average day.  
  Proposed fix: Para cada tamanho de moeda, comparamos a quantidade de bitcoin gasto em um ano com a quantidade de bitcoin contido nas moedas daquele tamanho em um dia médio.
- **F7** (major, segment 15): “Os anos intermediários [...] dependem de como se conta” makes the years, rather than the result for those years, depend on the method. “No seu ponto mais largo” obscures that the gap was largest in that period under the two-band comparison.  
  Proposed fix: Para os anos intermediários, 2020–22, o resultado depende de como se mede a diferença. Considerando os oito tamanhos, a diferença já era menor. Comparando apenas as maiores moedas com as menores, a diferença foi a maior dos três períodos.
- **F8** (major, segment 23): “O tamanho de uma cédula é fixado quando ela é impressa” reads as a statement about the dimensions of the paper, not the denomination being fixed.  
  Proposed fix: O valor nominal de uma cédula é fixado quando ela é impressa.
- **F9** (major, segment 24): The standalone chart title uses “moedas grandes” and “as pequenas” without identifying them as pieces of bitcoin in the noun phrase, as the glossary requires for titles.  
  Proposed fix: Moedas grandes de bitcoin se movem com muito mais frequência do que as pequenas, mas a diferença é menor desde 2022
- **F10** (major, segment 26): “Moedas gastas” names the coins, inviting a count-of-coins or purchases reading. “Rotatividade por ano” does not resolve that ambiguity in standalone alt text.  
  Proposed fix: Gráfico de pontos da movimentação anual de bitcoin por tamanho de moeda em três períodos. A taxa compara a quantidade de bitcoin movimentada com a quantidade contida nas moedas de cada tamanho. Os pontos de todos os tamanhos ficam bem mais próximos em 2023–25.
- **F11** (major, segment 36): “Moedas gastas” invites a count-of-coins or purchases reading instead of identifying the amount-based turnover shown in the chart.  
  Proposed fix: Gráfico de pontos da movimentação anual de bitcoin por tamanho de moeda em três períodos. A taxa compara a quantidade de bitcoin movimentada com a quantidade contida nas moedas de cada tamanho. Os pontos de todos os tamanhos ficam bem mais próximos em 2023–25.
- **F12** (major, segment 46): “Os pontos mais fortes” does not clearly identify the bold markers. “Os oito tamanhos ficam bem mais próximos” and “ajustada entre os oito tamanhos” obscure that the rates converge and that the estimate uses all eight groups.  
  Proposed fix: <b>Como ler:</b> em 2023–25 (os pontos de maior destaque), as taxas de movimentação do bitcoin nos oito tamanhos de moeda ficaram bem mais próximas do que antes. Cada linha representa um tamanho e cada ponto, um período. Quanto mais à direita, maior a frequência de movimentação em relação à quantidade de bitcoin contida nas moedas daquele tamanho. Pelo ajuste que usa os oito tamanhos, a diferença passou de cerca de 54 vezes em 2014–19 para 6,5 vezes em 2023–25.
- **F13** (major, segment 49): “Sats” appears for the first time without its required gloss. A reader unfamiliar with the unit cannot interpret the size range.  
  Proposed fix: 1k–10k sats (um sat é um cem milionésimo de um bitcoin)
- **F14** (critical, segment 60): “Os tamanhos de moeda se aproximaram” reads as a change in the sizes themselves. What converged after 2022 was turnover across sizes.  
  Proposed fix: Depois de 2022, as taxas de movimentação do bitcoin se aproximaram entre as faixas de tamanho, e isso não se limitou às maiores moedas. Três coisas aconteceram ao mesmo tempo.
- **F15** (major, segment 63): “As moedas [...] passaram de 44 vezes por ano [...] para 17” can be read as the number of times individual coins moved. These figures are annual turnover rates for the whole size band.  
  Proposed fix: A taxa de movimentação também caiu na faixa das maiores moedas. Para as moedas de 100 bitcoin ou mais, passou de 44 vezes por ano em 2014–19 e 74 em 2020–22 para 17.
- **F16** (major, segment 67): “Moedas gastas” suggests a count; the chart shows a rate based on the amount of bitcoin. “Período não examinado” also loses the fact that the 2026 data were deliberately set aside until the test.  
  Proposed fix: Gráfico com linhas terminadas em pontos que mostra a taxa anual de movimentação do bitcoin em moedas de 100 BTC ou mais: 43,7 em 2014-19, 74,4 em 2020-22, 16,8 em 2023-25 e 18,0 em 2026 até 8 de dezembro. Os dados de 2026 foram reservados até o teste.
- **F17** (major, segment 69): “Projetado para um ano inteiro” can be read as a forecast for the rest of 2026. The observed partial-year rate was expressed on an annual basis.  
  Proposed fix: Dados de 2026 até 8 de dezembro, expressos como taxa anual; não examinados antes do teste.
- **F18** (major, segment 70): “Moedas gastas” suggests a count rather than amount-based turnover, and “período não examinado” does not convey that the 2026 data were deliberately reserved.  
  Proposed fix: Gráfico com linhas terminadas em pontos que mostra a taxa anual de movimentação do bitcoin em moedas de 100 BTC ou mais: 43,7 em 2014-19, 74,4 em 2020-22, 16,8 em 2023-25 e 18,0 em 2026 até 8 de dezembro. Os dados de 2026 foram reservados até o teste.
- **F19** (major, segment 72): “Projetado para um ano inteiro” makes the annualised observation sound like a full-year forecast.  
  Proposed fix: Dados de 2026 até 8 de dezembro, expressos como taxa anual.
- **F20** (major, segment 73): “O ponto vazado é 2026 [...] projetado” can make the plotted value sound like a forecast rather than a rate calculated from observations through December 8.  
  Proposed fix: O ponto vazado mostra a taxa anual calculada com os dados de 2026 até 8 de dezembro.
- **F21** (major, segment 76): “Quantas vezes [...] as moedas [...] foram gastas” invites an individual-coin count, and “quantia guardada” suggests deliberate saving. The denominator is the quantity of bitcoin in the band.  
  Proposed fix: Taxa anual de movimentação do bitcoin em moedas de 100 BTC ou mais, em relação à quantidade de bitcoin contida nessas moedas
- **F22** (major, segment 81): “Ficar guardado” can imply deliberate saving, which this hypothesis does not require and the data cannot establish.  
  Proposed fix: Ou pode ter passado a haver mais bitcoin em moedas de tamanho intermediário, sem nenhuma mudança na frequência com que alguém gasta.
- **F23** (major, segment 82): “Dividimos a mudança de cada tamanho [...] em bitcoin gasto e bitcoin contido” can be read as a change in the sizes themselves. The analysis decomposes the change in each band’s turnover between two individual years.  
  Proposed fix: Comparamos dois anos isolados, 2016 e 2025, e separamos a mudança na taxa de cada faixa de tamanho em duas partes: a mudança na quantidade de bitcoin gasto e a mudança na quantidade de bitcoin contido nas moedas da faixa.
- **F24** (major, segment 84): “Bitcoin guardado” can imply bitcoin being saved. The denominator includes the bitcoin contained in the size band, regardless of anyone’s purpose.  
  Proposed fix: Dividimos esse total pela quantidade de bitcoin contida em moedas desse tamanho em um dia médio.
- **F25** (major, segment 85): “Quantia guardada” gives the measured stock a saving connotation. The comparison is with the average quantity of bitcoin in the band.  
  Proposed fix: Ou seja, em um ano médio, a quantidade de bitcoin gasto foi cerca de 45 vezes a quantidade contida nas moedas dessa faixa em um dia médio.
- **F26** (major, segment 89): “Quem detém uma faixa de tamanho nem por que ela se move” makes the size band itself the thing held and moved. The limitation concerns coins in the band.  
  Proposed fix: <b>Moedas, não pessoas.</b> Não podemos dizer quem detém as moedas de cada faixa de tamanho nem por que elas se movem, e não tentamos identificar ninguém.
- **F27** (major, segment 91): At first use, “Lightning Network” is named but not glossed. “Segundas camadas” alone does not tell a general reader what kind of payments are excluded.  
  Proposed fix: Os pagamentos em redes de segunda camada, como a Lightning Network, uma rede de pagamentos que funciona sobre o Bitcoin, não aparecem de forma alguma.
- **F28** (major, segment 98): “O que é uma moeda aqui?” uses a term that can mean a currency and a reference to “here.” The glossary requires the Bitcoin subject in headings that use “moeda.”  
  Proposed fix: O que é uma moeda de bitcoin neste estudo?
- **F29** (major, segment 125): “A idade média ao ser gasta” and “razão de idade ao ser gasta b1/b8” grammatically make age, rather than coins, what is spent. This obscures the variable and the comparison in the technical summary.  
  Proposed fix: Use “a idade média das moedas no momento do gasto cai, de 96 para 7–8 dias” for P09 and “reduz de 13,9 para 4,78 a razão b1/b8 entre as idades médias das moedas no momento do gasto” for P009b.
- **F30** (major, segment 127): “P009b (construção, o gradiente se mantém)” does not identify what was adjusted. “Construção” on its own does not convey transaction construction in Portuguese.  
  Proposed fix: P009b (estrutura das transações: o gradiente se mantém após o ajuste)
- **F31** (major, segment 135): The first use of “a cadeia” does not carry the required gloss. In this definition of observation, a reader should know which record is being counted.  
  Proposed fix: uma observação conta o que a cadeia (o registro público de transações do Bitcoin) mostra
- **F32** (major, segment 204): The first use of “coinbase” is unglossed. “Incluindo a coinbase” does not identify it as a transaction type rather than, for example, the company name.  
  Proposed fix: <b>Moeda:</b> uma saída de transação gastável de 1.000 sats ou mais, de qualquer transação, incluindo a transação coinbase, pela qual o minerador pode receber a recompensa do bloco.
- **F33** (major, segment 210): “Entradas adicionais” can be mistaken for transaction inputs, and “verificação de construção” does not identify the subject of the check.  
  Proposed fix: <b>Duas fontes adicionais de dados:</b> a verificação da estrutura das transações analisou todas as transações não coinbase nos blocos 276.000–931.000 que ficaram fora da amostra de exploração de 1 em 100 (1.251.096.310 transações).
- **F34** (major, segment 211): “Saídas congeladas da verificação de construção” obscures that the published items are fixed results from a check of transaction structure, not blockchain outputs.  
  Proposed fix: os resultados congelados da verificação da estrutura das transações e do teste por períodos
- **F35** (major, segment 213): “Verificação de construção” leaves it unclear which check cannot be reconstructed from the published files.  
  Proposed fix: <b>O que não é publicado:</b> os agregados mensais usados na verificação da estrutura das transações e os registros de toda a cadeia usados para calcular os limites. Esses dois resultados podem ser consultados nos resultados congelados, mas não podem ser reconstruídos a partir dos arquivos publicados.
- **F36** (major, segment 217): “A idade ao ser gasta sobe” says grammatically that the age is spent. The prediction concerns the age of coins when spent.  
  Proposed fix: H2 (a idade das moedas no momento do gasto sobe com o tamanho; sustentada se ρ ≥ 0,8)
- **F37** (major, segment 249): “Verificação de construção” does not tell readers what is being constructed and can sound like a check of a software build.  
  Proposed fix: Verificação da estrutura das transações
- **F38** (major, segment 251): “Mistura agrupada de 2014–2025 dos tipos de transação” does not clearly identify the pooled distribution used as the common standard.  
  Proposed fix: Medida: idade média das moedas no momento do gasto (em dias), ponderada pelo valor e calculada por faixa de tamanho, com padronização pela composição dos tipos de transação no conjunto do período 2014–2025 (envio simples de uma entrada, simples, multientrada, lote, consolidação, inscrição, outros).
- **F39** (major, segment 264): “O gradiente sobrevive à construção” does not convey the named outcome: the age gradient persists after accounting for transaction structure.  
  Proposed fix: Classe de resultado fixada de antemão: <b>o gradiente se mantém após o ajuste pela estrutura das transações</b>.
- **F40** (major, segment 265): “Cada um é gasto” points grammatically to “tamanhos,” as if a size were spent. The heading also leaves “moedas” unidentified as bitcoin pieces.  
  Proposed fix: Como medimos: moedas de bitcoin, tamanhos e frequência de gasto por tamanho
- **F41** (major, segment 266): “Quanto bitcoin cada faixa detinha” makes the size band a holder. The calculation gives the amount of bitcoin contained in the band’s coins.  
  Proposed fix: Uma moeda nunca muda de faixa. Assim, somando o bitcoin das moedas criadas e subtraindo o bitcoin das moedas gastas desde o primeiro bloco, sabemos quanto bitcoin havia em cada faixa a cada dia.
- **F42** (critical, segment 267): “Cada tamanho é gasto,” “o que ele guarda,” “a faixa detinha” and “a faixa gastou” turn the category into a holder or spender. The definition must distinguish an annual flow of bitcoin from the average stock in that category.  
  Proposed fix: Medimos a frequência de gasto por tamanho em relação à quantidade de bitcoin contida nas moedas daquele tamanho. Dividimos a quantidade de bitcoin gasto a partir das moedas de uma faixa em um ano pela quantidade de bitcoin contida nas moedas dessa faixa em um dia médio. Pesquisadores chamam isso de <b><dfn>rotatividade</dfn></b>. Uma rotatividade de 10 significa que a quantidade de bitcoin gasto a partir das moedas da faixa em um ano foi dez vezes o saldo médio da faixa. Não significa que cada moeda se moveu dez vezes: cada moeda é gasta uma única vez, e muitas nunca se movem.
- **F43** (major, segment 268): “Quantia guardada” suggests purposeful saving in the definition of the rate, and “a idade ao ser gasta” makes age what is spent.  
  Proposed fix: Replace both uses of “em relação à quantia guardada” with “em relação à quantidade de bitcoin contida nas moedas da faixa”; replace “A idade ao ser gasta caiu” with “A idade das moedas no momento do gasto caiu”.
- **F44** (critical, segment 270): “Constatou que” introduces an assertion of verification where the English first states what the check examined and then reports how standardisation changes the measured gap.  
  Proposed fix: Uma verificação separada examinou a idade das moedas ao serem gastas, não a frequência com que eram gastas. Ao aplicar a mesma composição de tipos de transação a todos os tamanhos, a diferença de idade cai de cerca de 14 vezes para cerca de 5. Isso ainda supera o fator de 2 que definimos de antemão como a menor diferença que importa.
- **F45** (major, segment 271): “As moedas grandes” in the standalone chart title can suggest large-denomination currency. It should name the Bitcoin pieces and identify the activity being compared.  
  Proposed fix: As moedas grandes de bitcoin tiveram as maiores taxas de movimentação até 2022
- **F46** (major, segment 273): “Moedas gastas” suggests a count, “células mais escuras são mais rápidas” does not explain the colour encoding, and “se apagam” suggests that the middle groups disappear rather than lighten as turnover falls.  
  Proposed fix: Mapa de calor da taxa anual de movimentação do bitcoin em oito tamanhos de moeda, de 2014 a 2025 e em 2026 até 8 de dezembro (taxa anualizada). Células mais escuras indicam taxas maiores. A faixa de 100 BTC ou mais teve a taxa mais alta em 8 dos 12 anos completos e nunca ficou abaixo do terceiro lugar. A partir de 2020, as células das faixas intermediárias (0,01 a 1 BTC) clareiam, e as das menores faixas escurecem um pouco. Na faixa de 100+ BTC, a taxa atingiu 106,8 em 2022 e ficou entre 12,7 e 19,1 a partir de 2023.
- **F47** (major, segment 282): “Projetado para um ano inteiro” can be read as a prediction instead of annualisation of the observed partial-year rate.  
  Proposed fix: *Dados de 2026 até 8 de dezembro, expressos como taxa anual.
- **F48** (major, segment 283): “Moedas gastas” suggests a count, “células mais escuras são mais rápidas” obscures the colour encoding, and “se apagam” suggests that the middle groups disappear rather than lighten.  
  Proposed fix: Mapa de calor da taxa anual de movimentação do bitcoin em oito tamanhos de moeda, de 2014 a 2025 e em 2026 até 8 de dezembro (taxa anualizada). Células mais escuras indicam taxas maiores. A faixa de 100 BTC ou mais teve a taxa mais alta em 8 dos 12 anos completos e nunca ficou abaixo do terceiro lugar. A partir de 2020, as células das faixas intermediárias (0,01 a 1 BTC) clareiam, e as das menores faixas escurecem um pouco. Na faixa de 100+ BTC, a taxa atingiu 106,8 em 2022 e ficou entre 12,7 e 19,1 a partir de 2023.
- **F49** (major, segment 292): “Projetado para um ano inteiro” can be read as a prediction instead of annualisation of the observed partial-year rate.  
  Proposed fix: *Dados de 2026 até 8 de dezembro, expressos como taxa anual.
- **F50** (major, segment 293): “O mesmo múltiplo de rapidez” does not explain what the shading encodes, and “projetada para um ano inteiro” suggests a forecast.  
  Proposed fix: A cada tom mais escuro, a taxa aumenta por um fator aproximadamente constante. A linha de 2026 usa dados até 8 de dezembro e apresenta a taxa em base anual.
- **F51** (major, segment 310): “As maiores [...] caíram de 44 por ano [...] para 17” leaves it unclear what fell. The figures are turnover rates, not numbers of coins.  
  Proposed fix: Na faixa das maiores moedas, de 100 BTC ou mais, a taxa caiu de 44 vezes por ano em 2014–19 e 74 em 2020–22 para 17.
- **F52** (critical, segment 313): “Mais da metade do gasto das moedas” does not identify the share as a share of bitcoin by value and can imply that the coins themselves were doing the spending.  
  Proposed fix: Em 2020–22, mais da metade do bitcoin movimentado a partir de moedas de 100+ BTC veio de moedas de 10.000+ BTC
- **F53** (major, segment 314): “Proporção do gasto das moedas” leaves the denominator ambiguous between the amount of bitcoin and a count of coins or spends.  
  Proposed fix: Moedas são porções de bitcoin, não pessoas. Parcela do bitcoin movimentado a partir de moedas de 100+ BTC que veio de moedas de 10.000+ BTC
- **F54** (critical, segment 315): “Moedas gastas” and “proporção de todo o gasto das moedas” can make the percentages sound like shares of coins or spending events. The denominator is the amount of bitcoin spent from coins in the larger band.  
  Proposed fix: Gráfico de colunas: do bitcoin movimentado a partir de moedas de 100+ BTC, a parcela que veio de moedas de 10.000 BTC ou mais foi de 5% em 2014-19, 54% em 2020-22 e 14% em 2023-25. A idade média das moedas de 10.000 BTC ou mais no momento da movimentação foi de 31 dias, 0,7 dia e 19 dias, respectivamente.
- **F55** (critical, segment 320): “Moedas gastas” and “proporção de todo o gasto das moedas” can make the percentages sound like shares of coins or spending events rather than shares of bitcoin by value.  
  Proposed fix: Gráfico de colunas: do bitcoin movimentado a partir de moedas de 100+ BTC, a parcela que veio de moedas de 10.000 BTC ou mais foi de 5% em 2014-19, 54% em 2020-22 e 14% em 2023-25. A idade média das moedas de 10.000 BTC ou mais no momento da movimentação foi de 31 dias, 0,7 dia e 19 dias, respectivamente.
- **F56** (major, segment 328): “Parcela do gasto de moedas” does not clearly label the denominator as an amount of bitcoin.  
  Proposed fix: Parcela do bitcoin movimentado a partir de moedas de 100+ BTC que veio de moedas de 10.000+ BTC
- **F57** (major, segment 334): “O gasto delas,” “o bitcoin que detinham” and “o próprio saldo delas” make the coins spenders or holders. The counterfactual removes both the flow from those coins and the amount of bitcoin they contained.  
  Proposed fix: Exclua essas moedas do cálculo, retirando tanto o bitcoin gasto a partir delas quanto o bitcoin contido nelas. [...] Nossos registros também não permitem determinar um limite mínimo para a redução: quando moedas são gastas poucas horas depois de criadas, é difícil estimar quanto bitcoin elas representam no estoque com registros datados por semana e por mês.
- **F58** (critical, segment 336): “Os tamanhos de moeda se aproximaram uns dos outros” says that sizes converged. The result is about convergence in movement rates across sizes.  
  Proposed fix: Depois de 2022, as taxas de movimentação do bitcoin se aproximaram entre as faixas de tamanho, e isso não se limitou às maiores moedas.
- **F59** (critical, segment 337): “Velocidades mais próximas” makes the standalone title sound like a finding about transfer speed. The chart compares how often bitcoin moved across size bands.  
  Proposed fix: As taxas de movimentação das moedas grandes e pequenas de bitcoin ficaram mais próximas em 2023–25
- **F60** (major, segment 339): “Moedas gastas,” “as moedas [...] vão de” and “três eras” leave a standalone reader guessing what the numbers measure and what “eras” means.  
  Proposed fix: Gráfico de linhas em escala logarítmica da taxa anual de movimentação do bitcoin por tamanho de moeda em três períodos. Nas moedas de 100 BTC ou mais, as taxas foram de 43,7, 74,4 e 16,8 vezes por ano; nas menores, de 0,66, 0,65 e 1,95. As linhas se aproximam em 2023-25: a razão ajustada entre as taxas das maiores e das menores moedas foi de 54 vezes, 38 vezes e, por fim, 6,5 vezes.
- **F61** (major, segment 349): “Moedas gastas,” “as moedas [...] vão de” and “três eras” leave the unit and the subject of the plotted numbers unclear on their own.  
  Proposed fix: Gráfico de linhas em escala logarítmica da taxa anual de movimentação do bitcoin por tamanho de moeda em três períodos. Nas moedas de 100 BTC ou mais, as taxas foram de 43,7, 74,4 e 16,8 vezes por ano; nas menores, de 0,66, 0,65 e 1,95. As linhas se aproximam em 2023-25: a razão ajustada entre as taxas das maiores e das menores moedas foi de 54 vezes, 38 vezes e, por fim, 6,5 vezes.
- **F62** (major, segment 359): “Os tamanhos se comportam de forma mais parecida” leaves the reader to infer that it is the rates that converge. “Cada passo na escala multiplica” is incomplete in Portuguese and does not explain how to read the scale.  
  Proposed fix: Quando as linhas se aproximam, as taxas de movimentação de diferentes tamanhos ficam mais parecidas. A cada passo na escala, o valor é multiplicado pelo mesmo fator.
- **F63** (major, segment 372): “Mudança de cada tamanho,” “bitcoin guardado” and “a quantia que guardavam” obscure the accounting decomposition and suggest that coins save bitcoin. The comparison is between changes in spent value and in the amount contained in each band.  
  Proposed fix: Separamos a mudança na taxa de cada faixa entre dois anos específicos, 2016 e 2025, em duas partes: a mudança na quantidade de bitcoin gasto e a mudança na quantidade de bitcoin contido nas moedas da faixa. [...] Nas moedas de 0,001 a 1 BTC, a quantidade de bitcoin contida nelas cresceu entre cerca de 2,7 e 4,6 vezes. [...] A taxa das menores moedas subiu porque a quantidade de bitcoin gasto a partir delas cresceu mais rápido do que a quantidade de bitcoin contida nelas.
- **F64** (critical, segment 376): “A diferença de tamanho diminuiu” states that coin sizes became more alike. “Esse tamanho mudou muito” repeats the error in the explanation of the dots.  
  Proposed fix: <b>A diferença na frequência de movimentação do bitcoin entre os tamanhos de moeda diminuiu depois de 2022.</b> Cada linha representa um tamanho de moeda, e cada ponto mostra a taxa de movimentação daquele tamanho em um período. Pontos distantes na mesma linha indicam que a taxa mudou muito. A escala avança por multiplicação: 1, 3, 10, 30, 100. Em 2023–25 (pontos escuros), as taxas dos diferentes tamanhos ficaram bem mais próximas do que antes.
- **F65** (major, segment 377): “Se ele caía para metade” can refer to the dot or the year rather than the rate, obscuring what the pre-set threshold tests.  
  Proposed fix: A verificação definida de antemão era se a taxa de 2026 ficava na metade do nível de 2020–22 ou abaixo.
- **F66** (major, segment 379): “Ficar guardado” introduces a saving connotation into a hypothesis about more bitcoin being present in middle-sized coins, without requiring anyone’s spending habits to change.  
  Proposed fix: Ou pode ter passado a haver mais bitcoin em moedas de tamanho intermediário, sem nenhuma mudança na frequência com que alguém gasta.
- **F67** (major, segment 380): “Quantia guardada” suggests intentional saving. Here the alternatives can change the measured flow, the measured stock, or both.  
  Proposed fix: Alguns desses fatores mudam a quantidade de bitcoin gasto, outros a quantidade de bitcoin contido nas moedas, outros as duas, e nenhum é testado aqui.
- **F68** (major, segment 386): “Verificação de construção” does not identify the transaction-structure check, which matters here because it tested age rather than turnover.  
  Proposed fix: Testada para a idade das moedas no momento do gasto (verificação da estrutura das transações): a diferença diminui de 13,9 para 4,78 vezes, mas permanece
- **F69** (major, segment 390): “Gasto das maiores moedas” can imply that the coins are spending. The table refers to bitcoin spent from coins of that size.  
  Proposed fix: Bitcoin gasto a partir das maiores moedas
- **F70** (major, segment 393): “Gasto das menores moedas” can imply that the coins are spending. The table refers to bitcoin spent from coins of that size.  
  Proposed fix: Bitcoin gasto a partir das menores moedas
- **F71** (major, segment 394): “Padrões de seleção de moedas e de troco” can mean observed patterns. The proposed mechanism is the wallets’ default settings.  
  Proposed fix: Configurações padrão das carteiras para seleção de moedas e troco
- **F72** (major, segment 405): “Cédulas grandes” can mean physically larger notes, and “qual dos dois uma moeda é” treats saving and spending as types of coin rather than uses the record cannot distinguish.  
  Proposed fix: Com as cédulas de euro, o <a href="https://www.ecb.europa.eu/pub/economic-bulletin/articles/2021/html/ecb.ebart202102_03~58cc4e1b97.en.html">Banco Central Europeu</a> estimou que as de maior valor nominal eram amplamente guardadas como poupança. No Bitcoin, o registro não mostra se uma moeda está sendo poupada ou gasta, e a ligação entre tamanho e gasto mudou com o tempo.
- **F73** (major, segment 413): “Cada tamanho de moeda é gasto, em relação ao que guarda” gives the size itself the roles of both the object spent and the holder. The measure is a rate for each size group relative to its bitcoin stock.  
  Proposed fix: <b>O que este estudo acrescenta:</b> entre os trabalhos que revisamos, não encontramos nenhuma medição, ao longo da história do Bitcoin, da frequência de gasto do bitcoin em cada tamanho de moeda em relação à quantidade de bitcoin contida nas moedas daquele tamanho.
- **F74** (major, segment 425): “Verificação de construção” leaves one of the three listed protocols unidentified by subject.  
  Proposed fix: a verificação da estrutura das transações (P009b)
- **F75** (major, segment 426): “Verificação de construção” leaves it unclear which check was frozen and timestamped under the stated conditions.  
  Proposed fix: A verificação da estrutura das transações foi congelada por um commit interno antes de seus dados serem coletados e recebeu um carimbo de tempo antes de seus resultados serem abertos.
- **F76** (major, segment 432): “Verificação de construção” does not identify the check whose data collection and timestamp order are being documented.  
  Proposed fix: Verificação da estrutura das transações congelada por commit (um registro interno) antes da coleta dos dados de confirmação, com carimbo de tempo no Bitcoin enquanto a execução ainda coletava os dados e antes de os resultados serem abertos; executada uma vez
- **F77** (major, segment 433): “O gradiente sobrevive à construção” does not state intelligibly what the result is robust to.  
  Proposed fix: Feito (12 de dezembro de 2026): o gradiente se mantém após o ajuste pela estrutura das transações

## Could not verify

- The rendered charts and page were not supplied, so I could not check which markers are visually boldest, how the duplicate chart texts are displayed, or whether labels are clipped.
- I could compare the supplied link text and destinations but could not verify headings, glossary usage or disclosures on linked pages that were not supplied.

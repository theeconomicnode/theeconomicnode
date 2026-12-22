# Translation review: /pt/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4a58320cb8d15c75e1ada1625775f78748f565f3a09117ba432fe67355067ef3`; 50542 tokens in, 14782 out; about $0.12.

## Verdict

Only after the fixes below. Several titles and chart texts confuse spending frequency with the amount spent or with differences in coin size itself. The translation also changes some methodological details, notably the baseline for the 2020–22 increase and the distinction between annualizing observed data and forecasting.

## Findings

- **F1** (critical, segment 1): “Mais gastas” does not say that the coins were spent more often; it can suggest that more bitcoin was spent.  
  Proposed fix: Moedas grandes de bitcoin são gastas com mais frequência, mas a diferença diminuiu
- **F2** (critical, segment 2): “Quanto ela se move” asks how much a coin moves, not how often. “As grandes giraram bem mais” leaves the same ambiguity in the answer and introduces unexplained jargon into the standalone description.  
  Proposed fix: No Bitcoin, o tamanho de uma moeda permite prever com que frequência ela se move? De 2014 a 2025, as moedas grandes se moveram com muito mais frequência que as pequenas, mas a razão entre essas frequências caiu de cerca de 54 vezes para 6,5 vezes em 2023–25.
- **F3** (critical, segment 4): “São gastas mais” can refer to a larger quantity spent rather than a higher frequency.  
  Proposed fix: As moedas grandes de bitcoin são gastas com mais frequência, mas a diferença diminuiu
- **F4** (major, segment 5): “O tamanho de uma cédula” and “cédulas grandes de euro” point to physical dimensions rather than denomination. The same ambiguity recurs in segments 7, 23 and 426.  
  Proposed fix: Use “o valor nominal de uma cédula” for the size of a banknote and “cédulas de maior valor nominal” for large banknotes. In segment 5, use “as cédulas de euro de maior valor nominal eram amplamente guardadas como poupança”.
- **F5** (major, segment 6): “Uma moeda é bitcoin” omits the required first-use gloss that a coin is one separate piece of bitcoin. The first use of “gasto” also precedes its movement-not-payment gloss in segment 8.  
  Proposed fix: Uma moeda é uma parte separada de bitcoin que ainda não foi gasta (isto é, movimentada, não necessariamente usada para pagar alguém): uma transação a cria e outra, mais adiante, a consome por inteiro.
- **F6** (major, segment 14): “Bitcoin por bitcoin” does not explain the equal-amount comparison and can sound like a coin-by-coin comparison. The standalone lead also names only “moedas grandes”.  
  Proposed fix: <b>As moedas grandes de bitcoin foram gastas com muito mais frequência.</b> Uma moeda é uma parte separada de bitcoin ainda não gasto. Para quantidades iguais de bitcoin, a frequência de gasto das maiores moedas foi 39 vezes a das menores.
- **F7** (major, segment 16): “Bitcoin por bitcoin” obscures what the annual rate of 18 is relative to; it is not a count of moves per individual coin.  
  Proposed fix: As moedas grandes de bitcoin se movem menos agora. Até o início de dezembro de 2026, sua taxa de gasto foi de cerca de 18 vezes por ano em relação à quantidade de bitcoin contida nelas, como nos últimos anos.
- **F8** (critical, segment 24): “Foram gastas mais” can refer to a larger amount rather than a higher frequency. The standalone chart title also leaves “moedas” unqualified.  
  Proposed fix: Moedas grandes de bitcoin foram gastas com mais frequência, mas a diferença diminuiu
- **F9** (major, segment 25): “Quantas vezes mais ... foram gastas” leaves frequency versus amount unclear, and “estimado em oito tamanhos” does not say clearly that the eight sizes are the basis of the estimate.  
  Proposed fix: A frequência de gasto das maiores moedas de bitcoin em relação à das menores, expressa em vezes e estimada com base em oito tamanhos
- **F10** (major, segment 26): The standalone alt text leaves “diferença ajustada” unexplained and says that “os anos de 2020–22” depend on the method, rather than the estimated gap.  
  Proposed fix: Duas barras comparam a frequência de movimentação das maiores e das menores moedas de bitcoin. Com base em oito tamanhos, a frequência das maiores foi cerca de 54 vezes a das menores em 2014–19 e 6,5 vezes em 2023–25. Para 2020–22, o resultado depende de como a diferença é medida.
- **F11** (major, segment 29): The repeated alt text leaves “diferença ajustada” unexplained and says that the years themselves depend on how the gap is measured.  
  Proposed fix: Duas barras comparam a frequência de movimentação das maiores e das menores moedas de bitcoin. Com base em oito tamanhos, a frequência das maiores foi cerca de 54 vezes a das menores em 2014–19 e 6,5 vezes em 2023–25. Para 2020–22, o resultado depende de como a diferença é medida.
- **F12** (critical, segment 32): “O bitcoin ... foi gasto cerca de 54 vezes mais” can be read as 54 times the amount spent. The multiplier compares frequencies.  
  Proposed fix: Em 2014–19, a frequência de gasto do bitcoin nas maiores moedas foi cerca de 54 vezes a do bitcoin nas menores; em 2023–25, cerca de 6,5 vezes. Essas estimativas vêm de uma reta ajustada aos dados dos oito tamanhos, não apenas aos dos dois extremos.
- **F13** (critical, segment 38): “Os tamanhos de moeda se aproximaram” says that coin sizes converged, rather than that spending rates converged across size groups. The same wording recurs in segment 382.  
  Proposed fix: Depois de 2022, as frequências de gasto das moedas das diferentes faixas de tamanho se aproximaram, e não foi só a frequência das maiores que mudou.
- **F14** (critical, segment 43): “A mesma frequência” asserts equality. The annualized 2026 rate was close to the recent rate, and the study did not test equivalence. The standalone chart title also omits “bitcoin”.  
  Proposed fix: Até 8 de dezembro de 2026, as moedas grandes de bitcoin foram gastas com frequência semelhante à dos últimos anos
- **F15** (major, segment 45): “2026 até 8 de dezembro é 18,0” obscures what the number measures. “Reservamos 2026” does not make clear that it was the data that were held back.  
  Proposed fix: O gráfico compara a frequência anual de gasto das maiores moedas de bitcoin (100 ou mais bitcoin), para quantidades iguais de bitcoin. A taxa anual até 8 de dezembro de 2026 foi de 18,0, próxima da taxa de 16,8 em 2023–25. Deixamos os dados de 2026 reservados até a etapa final do trabalho.
- **F16** (critical, segment 47): “Projetado para um ano inteiro” can be read as a forecast for the rest of 2026. The source describes an annualized rate based on observations through December 8. The same wording recurs in segments 50, 51, 55, 331, 341, 342 and 423.  
  Proposed fix: Here: “Dados de 2026 até 8 de dezembro, expressos como taxa anual; não examinados antes do teste.” In segments 50, 55, 331 and 341, use “2026 até 8 de dezembro, em taxa anual”, retaining the original parentheses or asterisk where present. In 51 and 423, use “O ponto vazado representa a taxa anual calculada com os dados de 2026 até 8 de dezembro.” In 342, use “A linha de 2026 apresenta, em taxa anual, os dados até 8 de dezembro.” Retain the other statements in each segment.
- **F17** (major, segment 48): The repeated alt text says “2026 ... é 18,0” without identifying 18,0 as a rate, and “Reservamos 2026” obscures what was withheld.  
  Proposed fix: O gráfico compara a frequência anual de gasto das maiores moedas de bitcoin (100 ou mais bitcoin), para quantidades iguais de bitcoin. A taxa anual até 8 de dezembro de 2026 foi de 18,0, próxima da taxa de 16,8 em 2023–25. Deixamos os dados de 2026 reservados até a etapa final do trabalho.
- **F18** (critical, segment 54): “Quantia guardada” suggests savings rather than the bitcoin stock used as the denominator. The same savings implication appears in “bitcoin guardado” in segment 62 and “quantia guardada” in segments 145 and 292.  
  Proposed fix: Here: “Quantas vezes por ano as moedas de 100 BTC ou mais foram gastas, em relação à quantidade de bitcoin contida nelas”. In 62, use “Dividimos pela quantidade de bitcoin contida nas moedas desse tamanho em um dia médio.” In 145, use “em relação à quantidade de bitcoin contida na faixa” for both occurrences. In 292, use “a quantidade de bitcoin contida nas moedas”.
- **F19** (major, segment 67): “Quem detém uma faixa de tamanho” and “por que ela se move” make the size category, rather than the coins in it, the thing owned and moved.  
  Proposed fix: Não podemos dizer quem detém as moedas de cada faixa de tamanho nem por que elas se movem, e não tentamos identificar ninguém.
- **F20** (major, segment 69): “Fora da cadeia” introduces “cadeia” without identifying it as Bitcoin’s public record, despite the required first-use gloss.  
  Proposed fix: Pagamentos feitos fora do registro principal do Bitcoin (a cadeia), como na Lightning Network (rede de pagamentos fora da cadeia), não aparecem um a um; só podem aparecer as transações que os financiam ou liquidam.
- **F21** (major, segment 74): “As menores moedas aceleraram” can refer to how fast a transfer happened. The question is about whether the smallest coins moved more frequently.  
  Proposed fix: As menores moedas passaram a ser gastas com mais frequência depois de 2022 porque as condições de taxas permitiram movimentá-las ou por causa da forma como foram criadas?
- **F22** (major, segment 76): The heading “O que é uma moeda aqui?” relies on “aqui” to distinguish a piece of bitcoin from a currency.  
  Proposed fix: O que o estudo chama de moeda de bitcoin?
- **F23** (critical, segment 103): “Quanto da alta em 2014–19” puts the increase in the baseline period. The source refers to an increase relative to that period.  
  Proposed fix: isso limita a queda no nível de 2020–22, não a parcela da alta em relação a 2014–19 atribuível a essas moedas
- **F24** (major, segment 105): “A saída da varredura 2” can be mistaken for a transaction output in a study that uses “saída” for that unit. The disclosure is about when the scan results were opened.  
  Proposed fix: O P09 foi congelado antes de os resultados da segunda varredura serem abertos.
- **F25** (critical, segment 107): “Nove hipóteses em três protocolos (dois, três e quatro)” grammatically attaches the numbers to the protocols. They are counts of hypotheses per protocol.  
  Proposed fix: Testes múltiplos: nove hipóteses em três protocolos (duas no primeiro, três no segundo e quatro no terceiro), mais uma verificação secundária.
- **F26** (critical, segment 108): “Cada saída criada e gasta” can imply that only outputs satisfying both conditions were included in the stock reconstruction, excluding outputs not yet spent.  
  Proposed fix: Estoque reconstruído contabilizando todas as criações e todos os gastos de saídas do bloco 0 ao 979.414 (9 de dezembro de 2026)
- **F27** (critical, segment 123): “Valor gasto em moedas” can mean money spent to buy coins, rather than bitcoin spent from those coins. “Alta em 2014–19” also puts the increase in the baseline period instead of comparing it with that period.  
  Proposed fix: Use “responderam por 54% do valor em bitcoin gasto a partir de moedas de 100 BTC ou mais em 2020–22” and “(um limite para esse nível, não para a parcela da alta em relação a 2014–19 atribuível a essas moedas)”.
- **F28** (critical, segment 127): “Preço de fechamento médio diário de cada ano” does not clearly identify the statistic as the annual average of the daily closing prices.  
  Proposed fix: Pela média dos preços diários de fechamento de cada ano, 1.000–10.000 sats valiam cerca de meio centavo de dólar a cinco centavos de dólar em 2014 e cerca de US$ 1 a US$ 10 em 2025.
- **F29** (major, segment 131): “Incluindo a coinbase” leaves the required first-use gloss of “coinbase” out of the definition.  
  Proposed fix: <b>Moeda:</b> uma saída de transação gastável de 1.000 sats ou mais, de qualquer transação, incluindo a coinbase (a transação que atribui a recompensa do bloco).
- **F30** (major, segment 137): “Data ... o gasto em um mês” can be read as saying the coin was spent within a month. The source specifies the time resolution of the records, not a time-to-spending limit.  
  Proposed fix: Os limites para moedas criadas com 10.000 BTC ou mais vêm de uma passagem separada por toda a cadeia (até o bloco 979.718) que registra a criação por intervalo de 1.000 blocos e o gasto por mês.
- **F31** (major, segment 142): “Cada um é gasto” makes “tamanho” the thing spent and leaves “moedas” unqualified in the heading.  
  Proposed fix: Como medimos a frequência de gasto das moedas de bitcoin por tamanho
- **F32** (major, segment 143): “Cada faixa detinha” makes a size category the holder of bitcoin. The calculation measures the amount in the category, not anyone’s holdings.  
  Proposed fix: sabemos quanto bitcoin estava contido nas moedas de cada faixa em cada dia
- **F33** (major, segment 144): “A faixa gastou dez vezes o seu estoque médio” makes a size category an economic actor and obscures the definition of the rate.  
  Proposed fix: Uma rotatividade de 10 significa que a quantidade de bitcoin gasta a partir das moedas da faixa em um ano foi dez vezes o estoque médio da faixa.
- **F34** (critical, segment 169): “Diminuiu em 2023–25” places the decline within that period; “narrowed by 2023–25” says the gap was already smaller by the period observed. The standalone title also uses bare “moedas”.  
  Proposed fix: Em 2023–25, já era menor a diferença na frequência de gasto entre moedas grandes e pequenas de bitcoin
- **F35** (major, segment 171): “Cada um de oito tamanhos ... foi gasto” makes the size itself the thing spent, and “moedas ... ficam muito mais próximas” does not say which measured quantities converge. The alt text does not identify Bitcoin.  
  Proposed fix: Gráfico de pontos com as frequências anuais de gasto das moedas de bitcoin de oito tamanhos em três períodos. Em 2023–25, as frequências das moedas grandes e pequenas ficaram bem mais próximas.
- **F36** (major, segment 181): The repeated alt text says sizes were spent and coins came closer, rather than identifying Bitcoin and the convergence of spending frequencies.  
  Proposed fix: Gráfico de pontos com as frequências anuais de gasto das moedas de bitcoin de oito tamanhos em três períodos. Em 2023–25, as frequências das moedas grandes e pequenas ficaram bem mais próximas.
- **F37** (major, segment 191): “Os oito tamanhos ficam bem mais próximos” describes convergence of the sizes themselves. The chart shows convergence of their spending frequencies.  
  Proposed fix: <b>Como ler:</b> em 2023–25 (os pontos mais destacados), as frequências de gasto das oito faixas de tamanho ficaram bem mais próximas do que antes.
- **F38** (critical, segment 218): “Limite inferior de 95% da rotatividade” can read as 95% of the turnover ratio, rather than the lower bound of its 95% interval. The same attachment problem occurs in segments 221, 280, 283 and 286.  
  Proposed fix: Here, use “limite inferior do intervalo de 95% para a razão de rotatividade b8 ÷ b1”. In 221, use “limite inferior do intervalo de 95% para máx ÷ mín”; in 280, “limite inferior do intervalo de 95% para R padronizado”; in 283, “limite inferior do intervalo de 95%”; and in 286, “limite superior do intervalo de 95%”.
- **F39** (critical, segment 239): “Da emissão no bloco 979.414” can mean the bitcoin issued in that block alone. The denominator is cumulative issuance through that block.  
  Proposed fix: T0: estoque reconstruído entre 99,9% e 100% do total de bitcoin emitido até o bloco 979.414
- **F40** (critical, segment 273): “A diferença de tamanho não é uma característica fixa” substitutes a difference in coin sizes for the measured difference in spending frequency.  
  Proposed fix: Mas a diferença na frequência de gasto entre moedas de tamanhos distintos variou muito; portanto, essa diferença não é uma característica fixa do sistema.
- **F41** (major, segment 274): “Verificação de construção” does not identify what is being checked and can suggest a check on data or model construction. Segment 233 already uses “verificação da estrutura das transações” for the same check.  
  Proposed fix: Use “Verificação da estrutura das transações” here and the same term in segments 137, 138, 140, 298, 453, 454 and 460. In the test summaries in 103 and 105, use “estrutura das transações” where “construção” labels this check.
- **F42** (major, segment 276): “Simples de várias entradas” silently joins “simple, multi-input” into one category. The comma-separated English list does not make that grouping unambiguous.  
  Proposed fix: Preserve the source list pending verification against the protocol: “simples de uma entrada, isto é, uma entrada e uma ou duas saídas; simples, de várias entradas, lote, consolidação, inscrição, outros”.
- **F43** (major, segment 289): “O gradiente sobrevive à construção” does not tell the reader what the gradient persists after. The same opaque result label recurs in 461.  
  Proposed fix: Use “o gradiente se mantém após o ajuste pela estrutura das transações” in both segments, retaining the bold tags in 289.
- **F44** (major, segment 293): “Os tamanhos intermediários ficaram mais lentos” obscures which rate fell. “De modo que se a mudança ... continua em aberto” can then be read as an unfinished conditional instead of the study’s open question.  
  Proposed fix: Nossa decomposição ajuda um pouco: nas faixas intermediárias, a frequência de gasto caiu em grande parte porque as moedas passaram a conter mais bitcoin; nas faixas superiores, sobretudo porque menos bitcoin foi gasto. A decomposição compara dois anos, por isso não permite datar a mudança nem dizer quem fez uma coisa ou outra. Continua em aberto a questão de saber se a mudança reflete o comportamento de detentores individuais.
- **F45** (major, segment 306): “Padrões de seleção ... e de troco” can mean patterns observed in wallet activity rather than the wallets’ default settings.  
  Proposed fix: Configurações padrão das carteiras para a seleção de moedas e o troco
- **F46** (critical, segment 316): “A diferença de tamanho diminuiu” says the coins became more similar in size. The finding concerns the frequency gap between size groups.  
  Proposed fix: O estudo mostra que a diferença na frequência de gasto entre moedas grandes e pequenas diminuiu acentuadamente em 2023–25.
- **F47** (critical, segment 319): “Foram as que menos se moveram” can mean the smallest coins accounted for the least movement in absolute terms. The comparison is of turnover, which is relative to the bitcoin in each band.  
  Proposed fix: A direção se manteve em todos os anos: de 2014 a 2025, as menores moedas tiveram, em cada ano, a menor frequência de gasto em relação à quantidade de bitcoin contida na faixa.
- **F48** (major, segment 320): The standalone chart title says “moedas grandes” without identifying them as pieces of bitcoin.  
  Proposed fix: Moedas grandes de bitcoin tiveram a maior frequência de gasto em 8 de 12 anos
- **F49** (major, segment 342): “O mesmo múltiplo de rapidez” can suggest faster transfers. The color steps represent roughly equal multipliers of spending frequency.  
  Proposed fix: A cada tom mais escuro, a frequência de gasto aumenta aproximadamente pelo mesmo fator.
- **F50** (major, segment 359): “Gasto das moedas grandes” leaves unclear whether the share refers to a number of spends or to the quantity of bitcoin spent.  
  Proposed fix: Em 2020–22, mais da metade do bitcoin gasto a partir de moedas grandes veio das maiores moedas de bitcoin
- **F51** (major, segment 360): “Tudo o que as moedas grandes gastaram” makes coins the spenders. Together with “contando moedas”, it can make the share sound like a share of the coin count rather than of bitcoin spent.  
  Proposed fix: Quanto do bitcoin gasto a partir de moedas grandes veio das maiores moedas de bitcoin. Os dados se referem a moedas, não a pessoas.
- **F52** (major, segment 361): “Todo o gasto das moedas grandes” leaves the quantity underlying the share unclear, and the standalone alt text does not identify Bitcoin.  
  Proposed fix: Três colunas comparam períodos. As maiores moedas de bitcoin responderam por mais da metade da quantidade de bitcoin gasta a partir de moedas grandes em 2020–22 e por uma parcela bem menor nos outros dois períodos. Os dados se referem a moedas, não a pessoas.
- **F53** (major, segment 366): The repeated alt text leaves unclear that the share is of the amount of bitcoin spent, not a count of spends or coins.  
  Proposed fix: Três colunas comparam períodos. As maiores moedas de bitcoin responderam por mais da metade da quantidade de bitcoin gasta a partir de moedas grandes em 2020–22 e por uma parcela bem menor nos outros dois períodos. Os dados se referem a moedas, não a pessoas.
- **F54** (major, segment 374): “Parcela do gasto de moedas” does not tell the table reader whether the denominator is a count or an amount of bitcoin.  
  Proposed fix: Parcela do bitcoin gasto a partir de moedas de 100+ BTC que veio de moedas de 10.000+ BTC
- **F55** (major, segment 380): “O bitcoin que detinham” and “o próprio saldo delas” make the coins sound like holders. The exclusion removes both the bitcoin spent from those coins and the bitcoin contained in them.  
  Proposed fix: Use “Ao excluir essas moedas, tanto o bitcoin gasto a partir delas quanto o bitcoin nelas contido, a taxa de gasto das moedas de 100 BTC ou mais em 2020–22 cai no máximo 47%, de 74 para no mínimo 39.” Later, use “Quando as moedas são gastas novamente em poucas horas, é difícil determinar quanto bitcoin elas continham com base em registros datados por semana e por mês.”
- **F56** (major, segment 385): “Gráfico de inclinação das vezes por ano” is not a clear standalone description in Brazilian Portuguese; it can suggest that the chart measures slope rather than comparing annual spending rates.  
  Proposed fix: Gráfico de linhas que compara, em três períodos, a frequência anual de gasto das moedas de bitcoin de cada tamanho, por bitcoin contido nessas moedas. Moedas de 100 ou mais bitcoin: 43,7, 74,4 e 16,8. Menores moedas: 0,66, 0,65 e 1,95. As linhas se aproximam em 2023–25.
- **F57** (major, segment 395): The repeated alt text uses “gráfico de inclinação das vezes por ano”, which does not clearly name the measured annual frequencies.  
  Proposed fix: Gráfico de linhas que compara, em três períodos, a frequência anual de gasto das moedas de bitcoin de cada tamanho, por bitcoin contido nessas moedas. Moedas de 100 ou mais bitcoin: 43,7, 74,4 e 16,8. Menores moedas: 0,66, 0,65 e 1,95. As linhas se aproximam em 2023–25.
- **F58** (major, segment 418): “Bitcoin guardado”, “quantia guardada” and “quantia que guardavam” turn an accounting measure of stock into apparent saving or custody by the coins.  
  Proposed fix: Use “o bitcoin gasto e o bitcoin contido nas moedas” for the two components, “a quantidade de bitcoin contida nessas moedas cresceu entre cerca de 2,7 e 4,6 vezes” for the middle sizes, and “o bitcoin gasto a partir das menores moedas cresceu mais rapidamente que a quantidade de bitcoin nelas contida” for the smallest size.
- **F59** (critical, segment 422): “A diferença de tamanho diminuiu”, “esse tamanho mudou” and “os tamanhos ficam bem mais próximos” describe changes in the sizes, not in the plotted spending rates.  
  Proposed fix: <b>A diferença na frequência de gasto entre moedas de bitcoin de tamanhos distintos diminuiu depois de 2022.</b> Cada linha representa um tamanho de moeda, e cada ponto mostra a frequência de gasto em um período. Pontos distantes na mesma linha indicam que a frequência mudou muito. A escala é multiplicativa: 1, 3, 10, 30, 100. Em 2023–25 (pontos escuros), as frequências das diferentes faixas ficaram bem mais próximas do que antes.
- **F60** (major, segment 426): “O registro não mostra qual das duas coisas uma moeda é” makes saving and spending sound like categories of coin, rather than things the record cannot distinguish about its use.  
  Proposed fix: No Bitcoin, o registro não mostra se uma moeda está sendo poupada ou gasta, e a relação entre tamanho e frequência de gasto mudou com o tempo.
- **F61** (critical, segment 428): “Relatamos a diferença de tamanho como um único número” misidentifies the original reported figure as a difference in size rather than a frequency gap by size.  
  Proposed fix: Primeiro apresentamos um único número para a diferença na frequência de gasto entre moedas de tamanhos distintos de 2014 a 2025.
- **F62** (critical, segment 429): “A diferença de tamanho diminuiu acentuadamente” changes the finding from a narrowing frequency gap to a narrowing size gap. The opening also replaces the source’s plain explanation of the measure with “rotatividade ... em relação ao estoque”.  
  Proposed fix: <b>O que este estudo acrescenta:</b> Entre os trabalhos que revisamos, não encontramos nenhuma medição da frequência de gasto das moedas de cada tamanho em relação à quantidade de bitcoin nelas contida, de 2014 a 2025. Este estudo acrescenta essa medição para o período. Ele mostra que a diferença na frequência de gasto entre moedas grandes e pequenas diminuiu acentuadamente em 2023–25. Também delimita o quanto do pico de 2020–22 depende das maiores moedas.

## Could not verify

- Whether “simple, multi-input” in segment 276 denotes one transaction category or two in protocol P009b.
- The exact translated headings on linked pages, and the rendering of chart text and tables, were not supplied.

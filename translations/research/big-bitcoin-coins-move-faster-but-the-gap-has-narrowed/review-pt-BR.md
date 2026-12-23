# Translation review: /pt/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `67b6d9b836f508523b5447b983bfc494b04f607539af24aeacc52b67a6b63aef`; 18028 tokens in, 8084 out; about $0.12.

Segments reviewed this round: [1, 2, 4, 14, 15, 18, 26, 29, 32, 35, 59, 73, 103, 105, 120, 127, 129, 146, 191, 231, 234, 239, 276, 291, 292, 293, 360, 380, 384, 418, 426, 461] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation changes the time framing in the title, obscures what several turnover figures are normalized by, and blurs the distinction between a coin’s value and its contribution to the measured stock.

## Findings

- **F1** (critical, segment 1): “Mais gastas” can refer to a larger amount spent rather than more frequent spending. “Diferença cai” also turns a narrowing observed in the later years of the study into a present-tense trend.  
  Proposed fix: Em 2014–25, moedas grandes de bitcoin foram gastas com mais frequência, mas a diferença diminuiu nos últimos anos
- **F2** (major, segment 2): “É gasta” can suggest a purchase where the question asks how often a coin moves. The standalone fragment “As grandes, muito mais” leaves the comparison implicit, and “de cerca de 54 para 6,5” does not explicitly say that the figures are multiples of the smaller coins’ movement frequency.  
  Proposed fix: O tamanho de uma moeda de bitcoin prevê com que frequência ela se move? Em 2014–2025, as moedas grandes de bitcoin se moveram com muito mais frequência que as pequenas. A frequência das grandes caiu de cerca de 54 vezes a das pequenas para 6,5 vezes em 2023–25.
- **F3** (major, segment 14): The definition of “moeda” does not explain “gastou” or “gasta” in the study’s sense. Without that gloss, the bold finding and the 39-fold comparison can be read as counts of purchases rather than movement on Bitcoin.  
  Proposed fix: Uma moeda é uma parte separada de bitcoin ainda não gasto. Aqui, dizer que uma moeda foi gasta significa que ela foi movimentada, não necessariamente usada em um pagamento.
- **F4** (major, segment 26): The standalone alt text adds “por uma reta ajustada aos oito tamanhos de moeda,” a technical aside that makes it sound as if the line was fitted to the sizes themselves rather than to the spending data for those sizes. The text should state directly what the two bars compare.  
  Proposed fix: Duas barras mostram uma estimativa baseada nos dados de oito tamanhos de moeda de bitcoin: as maiores foram gastas com cerca de 54 vezes a frequência das menores em 2014–19 e com 6,5 vezes essa frequência em 2023–25. Em 2020–22, o resultado depende de como se conta essa diferença.
- **F5** (major, segment 29): The standalone alt text adds “por uma reta ajustada aos oito tamanhos de moeda,” a technical aside that makes it sound as if the line was fitted to the sizes themselves rather than to the spending data for those sizes. The text should state directly what the two bars compare.  
  Proposed fix: Duas barras mostram uma estimativa baseada nos dados de oito tamanhos de moeda de bitcoin: as maiores foram gastas com cerca de 54 vezes a frequência das menores em 2014–19 e com 6,5 vezes essa frequência em 2023–25. Em 2020–22, o resultado depende de como se conta essa diferença.
- **F6** (critical, segment 35): “Para quantidades iguais de bitcoin” can imply that the two groups contained equal amounts or were matched on holdings. The comparison instead normalizes each group’s spending by the amount of bitcoin in that group’s stock.  
  Proposed fix: Razão ajustada entre as frequências de gasto das maiores e das menores moedas de bitcoin (gasto por bitcoin em estoque em cada faixa)
- **F7** (major, segment 59): “A quantidade de bitcoin contida em moedas de tamanho intermediário pode ter aumentado” drops “that are held.” The hypothesis is specifically that more bitcoin accumulated in the stock of middle-sized coins, not simply that more bitcoin passed through coins of those sizes.  
  Proposed fix: Ou mais bitcoin pode ter se acumulado no estoque de moedas de tamanho intermediário, sem nenhuma mudança na frequência com que alguém gasta.
- **F8** (critical, segment 103): In “as contagens diárias e os valores,” only the counts are explicitly daily. The denominator “a soma do estoque de fim de dia no período” also fails to specify that the sum includes a separate end-of-day stock for each day in the period.  
  Proposed fix: A partir da segunda varredura completa (blocos 0 a 979.414), as contagens e os valores das saídas criadas e gastas são tabulados diariamente por faixa de tamanho (b1 1.000–9.999 sats … b8 100 BTC ou mais); o estoque de cada faixa é a criação acumulada menos o gasto desde o bloco gênese. Rotatividade em valor = 365,25 × sats gastos em um período ÷ a soma dos estoques ao fim de cada dia do período.
- **F9** (major, segment 105): “Estrutura das transações” makes the shorthand “construction” sound like a finding about how transactions are built. The supplied methods describe a narrower check: standardizing the mix of transaction types across size bands.  
  Proposed fix: P009b (padronização da composição por tipo de transação, o gradiente se mantém)
- **F10** (major, segment 129): “Eleva a taxa quando” turns the English “raises the rate for coins that are re-spent quickly” into a condition under which the rate in general rises. The English identifies which coins’ rate is affected.  
  Proposed fix: Moedas criadas e gastas no mesmo dia entram no total gasto, mas nunca no estoque de fim de dia, o que eleva a taxa de gasto das moedas gastas logo após a criação.
- **F11** (critical, segment 191): “Ajustada entre os oito tamanhos, a frequência de gasto das maiores moedas” makes the spending frequency of the largest coins the fitted quantity. The reported 54-fold and 6.5-fold figures are fitted ratios between the two ends, estimated using all eight sizes.  
  Proposed fix: Com base em um ajuste aos dados dos oito tamanhos, a razão entre as frequências de gasto das maiores e das menores moedas passou de cerca de 54 vezes em 2014–19 para 6,5 vezes em 2023–25.
- **F12** (critical, segment 276): “Bootstrap por blocos de meses” can mean resampling blocks that contain several months. In the English, a month is the resampling block.  
  Proposed fix: Incerteza: bootstrap em que cada mês é um bloco, com 1.000 reamostragens.
- **F13** (major, segment 291): “A quantidade de bitcoin contida em moedas de tamanho intermediário pode ter aumentado” omits that these coins are held. The proposed mechanism is a buildup in the stock of middle-sized coins, not merely more bitcoin moving through that size range.  
  Proposed fix: Ou mais bitcoin pode ter se acumulado no estoque de moedas de tamanho intermediário, sem nenhuma mudança na frequência com que alguém gasta.
- **F14** (critical, segment 380): “É difícil determinar quanto bitcoin elas continham” says the weekly and monthly dates make the coins’ face values hard to determine. The limitation concerns how much the briefly existing coins contributed to the measured stock, which is needed to bound the drop in turnover.  
  Proposed fix: Nossos registros também não permitem estabelecer um limite inferior para essa redução. Quando as moedas são gastas poucas horas depois de criadas, os registros com datas por semana e por mês dificultam estimar a contribuição dessas moedas para o estoque.
- **F15** (critical, segment 384): “Para a mesma quantidade de bitcoin” omits the denominator “per bitcoin held” and can suggest that the groups were compared at equal holdings. The rate is annual spending per bitcoin in the stock of each size group.  
  Proposed fix: Quantas vezes por ano as moedas de bitcoin de cada tamanho foram gastas, por bitcoin em estoque, em três períodos
- **F16** (major, segment 418): “Desaceleraram o meio e o topo” and “a mudança de cada tamanho” leave the quantity being decomposed unclear: the size itself is not changing. The decomposition is of the change in turnover within each size band.  
  Proposed fix: Dois fatores diferentes reduziram a rotatividade nas faixas intermediárias e nas maiores. Para cada faixa de tamanho, decompusemos a mudança na rotatividade entre dois anos específicos, 2016 e 2025, em dois componentes: o bitcoin gasto e o bitcoin em estoque.
- **F17** (major, segment 426): In the general question about money, “o tamanho de uma moeda” can read as the physical size of a coin. The comparison with euro banknotes is about monetary value, not physical dimensions.  
  Proposed fix: Por trás disso há uma pergunta que vale para qualquer forma de dinheiro: o valor de uma moeda indica se ela está sendo guardada como poupança ou gasta?
- **F18** (major, segment 461): “Após o ajuste pela estrutura das transações” suggests an adjustment for transaction structure generally. The supplied method standardizes the composition by transaction type; that is the specific check the gradient survived.  
  Proposed fix: Feito (12 de dezembro de 2026): o gradiente se mantém após a padronização da composição por tipo de transação
- **F33@r1** (major, segment 450): “Resultados” traduz “outputs” como um substantivo genérico, o que dificulta localizar o destino se “outputs” for o rótulo da seção ou da pasta indicada no link.  
  Proposed fix: <b>Código (MIT):</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#code">os scripts de análise congelados</a> e os scripts de reconstrução de cada tabela e gráfico em <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#outputs">outputs</a>.

## Could not verify

- Whether the required first-use glosses for sats, coinbase and cadeia appear in omitted segments.
- Whether the dots described as “boldest” in segment 191 are distinguished by darkness, as “mais escuros” says; the chart was not supplied.
- Whether “construction” in segments 105 and 461 is a formal label with a broader definition elsewhere. The fixes describe the P009b check shown in the supplied text.

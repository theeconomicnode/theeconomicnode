# Translation review: /pt/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6d5698560b18e221a9d2849659bfbc85fa5bef096df6dc5b63dbabdea9d0850e`; 15662 tokens in, 6409 out; about $0.10.

Segments reviewed this round: [1, 2, 14, 26, 29, 35, 59, 103, 105, 129, 191, 276, 291, 380, 384, 418, 426, 461] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The title and description change or weaken the main finding, and several chart and methods segments need to identify the comparisons, units or data more precisely.

## Findings

- **F1** (critical, segment 1): “Se movem mais” turns a past finding about how often coins were spent into a present-tense claim about movement. “Menos hoje” can mean that large coins now move less, rather than that the gap between sizes narrowed late in the period studied.  
  Proposed fix: Em 2014–25, as moedas grandes de bitcoin foram gastas com mais frequência, mas a diferença diminuiu no fim do período
- **F2** (major, segment 2): “O tamanho de uma moeda” drops the Bitcoin context, leaving the standalone description open to a reading about ordinary coins. “As grandes giraram mais” uses unexplained jargon and loses both the frequency comparison and the strength of “far faster.”  
  Proposed fix: No Bitcoin, o tamanho de uma moeda prevê com que frequência ela se movimenta? De 2014 a 2025, as moedas grandes se movimentaram com muito mais frequência, mas a diferença caiu de cerca de 54 vezes para 6,5 vezes em 2023–25.
- **F3** (critical, segment 14): “As minúsculas” denotes very small coins, not necessarily the smallest coins. The 39-fold comparison is specifically against the smallest size group.  
  Proposed fix: Por bitcoin em estoque, as maiores moedas foram gastas com uma frequência 39 vezes a das menores.
- **F4** (major, segment 26): “Diferença estimada, com base nos dados de oito tamanhos” does not distinguish a ratio obtained by fitting across all eight sizes from a direct comparison of the observed frequencies for the two extreme sizes.  
  Proposed fix: Gasto de moedas no Bitcoin, por tamanho: duas barras mostram a razão entre as frequências de gasto das maiores e das menores moedas, estimada por um ajuste aos dados dos oito tamanhos: cerca de 54 vezes em 2014–19 e 6,5 vezes em 2023–25. Para 2020–22, o resultado depende de como essa razão é calculada.
- **F5** (major, segment 29): “Diferença estimada, com base nos dados de oito tamanhos” does not distinguish a ratio obtained by fitting across all eight sizes from a direct comparison of the observed frequencies for the two extreme sizes.  
  Proposed fix: Gasto de moedas no Bitcoin, por tamanho: duas barras mostram a razão entre as frequências de gasto das maiores e das menores moedas, estimada por um ajuste aos dados dos oito tamanhos: cerca de 54 vezes em 2014–19 e 6,5 vezes em 2023–25. Para 2020–22, o resultado depende de como essa razão é calculada.
- **F6** (critical, segment 35): “Gasto por bitcoin em estoque em cada faixa” gives the denominator of each underlying rate but drops the plotted unit, “times as often.” The values are multiples comparing the two rates, not spending rates for the individual bands.  
  Proposed fix: Razão ajustada entre as frequências de gasto das maiores e das menores moedas de bitcoin (múltiplo da frequência de gasto por bitcoin em estoque)
- **F7** (major, segment 103): “São tabulados diariamente” describes how often the tabulation is done. The English says that the counts and values are grouped by day, regardless of when the tabulation was performed.  
  Proposed fix: A partir da segunda varredura completa (blocos 0 a 979.414), as contagens e os valores das saídas criadas e gastas são tabulados por dia e por faixa de tamanho
- **F8** (major, segment 103): “Vaivém no mesmo dia” suggests transfers back and forth. “Same-day churn” also covers successive movements in the same day without any return transfer.  
  Proposed fix: Os estoques são totais de fim de dia, então movimentações sucessivas no mesmo dia aumentam a rotatividade e moedas paradas há muito tempo a diminuem.
- **F9** (critical, segment 191): “Em relação ao bitcoin contido” can be read as normalization by the amount in an individual coin. The comparison is normalized by the bitcoin held in each size band.  
  Proposed fix: Cada linha representa um tamanho de moeda e cada ponto representa um período; quanto mais à direita, maior a frequência de gasto por bitcoin em estoque na respectiva faixa de tamanho.
- **F10** (major, segment 276): “Antes de sua saída ser aberta” uses the glossary term for a transaction output where the English refers to the data produced by the run. That distinction matters because transaction outputs are discussed in the same segment.  
  Proposed fix: antes de serem abertos os dados gerados pela execução
- **F11** (major, segment 418): “Os tamanhos intermediários tinham em média de 39 a 45 dias ao serem gastos” attributes the measured age and the spending to sizes rather than to coins in those size bands.  
  Proposed fix: As moedas também estavam mais velhas ao serem gastas: em 2023–25, as moedas das faixas intermediárias tinham em média de 39 a 45 dias quando foram gastas, contra 10 a 25 dias em 2014–19.
- **F33@r1@r2** (major, segment 450): “Resultados” traduz “outputs” como um substantivo genérico, o que dificulta localizar o destino se “outputs” for o rótulo da seção ou da pasta indicada no link.  
  Proposed fix: <b>Código (MIT):</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#code">os scripts de análise congelados</a> e os scripts de reconstrução de cada tabela e gráfico em <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#outputs">outputs</a>.

## Could not verify

- The chart image was not supplied, so I could not verify whether the markers called “the boldest dots” in segment 191 are specifically the darkest dots (“os pontos mais escuros”).
- The excerpts do not establish where loanwords such as “sats” and “coinbase” first occur on the full page, so I could not verify the first-use glosses.

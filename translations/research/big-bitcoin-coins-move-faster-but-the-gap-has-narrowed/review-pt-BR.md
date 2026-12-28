# Translation review: /pt/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8bd6f3bff1a578b94fb8862d27759fbd96aabfce9419266fe6613c19ff8650c1`; 13918 tokens in, 4990 out; about $0.08.

Segments reviewed this round: [1, 2, 14, 26, 29, 35, 103, 191, 276, 418] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The title and description do not clearly preserve the comparison in spending frequency, and the methods and results passages need more precise wording about when a check was performed and what increased for the smallest coins.

## Findings

- **F1** (critical, segment 1): “Gastas mais” can mean a greater amount of bitcoin was spent, rather than that large coins were spent more often. “Diferença cai” turns a narrowing observed late in the study period into an ongoing decline.  
  Proposed fix: 2014–25: moedas grandes de bitcoin foram gastas com mais frequência, mas a diferença diminuiu no fim do período
- **F2** (critical, segment 2): “As grandes foram gastas bem mais” can refer to a larger amount spent rather than a much higher rate of movement. The standalone description then gives “54” and “6,5” without making clear that they are multiples of the smaller coins’ rate.  
  Proposed fix: No Bitcoin, o tamanho de uma moeda prevê com que frequência ela é movimentada? Em 2014–2025, as moedas grandes de bitcoin foram movimentadas com muito mais frequência do que as pequenas, mas a razão entre essas frequências caiu de cerca de 54 vezes para 6,5 vezes em 2023–25.
- **F3** (major, segment 103): “Uma verificação posterior” does not say what the check came after. The English explicitly places the 47.2% check after the test run, distinguishing it from the checks fixed in advance.  
  Proposed fix: uma verificação feita após a execução do teste, na grade diária, dá 47,2%
- **F4** (major, segment 418): “As menores moedas aceleraram” can be read as saying that individual coins moved faster. The measured increase was in turnover for the smallest size band: the amount spent grew faster than that band’s bitcoin stock.  
  Proposed fix: A rotatividade das menores moedas aumentou porque a quantidade de bitcoin gasta nessa faixa cresceu mais rápido do que a quantidade de bitcoin em estoque na mesma faixa.
- **F33@r1@r2@r3** (major, segment 450): “Resultados” traduz “outputs” como um substantivo genérico, o que dificulta localizar o destino se “outputs” for o rótulo da seção ou da pasta indicada no link.  
  Proposed fix: <b>Código (MIT):</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#code">os scripts de análise congelados</a> e os scripts de reconstrução de cada tabela e gráfico em <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#outputs">outputs</a>.

## Could not verify

- Whether the chart in segment 191 distinguishes the 2023–25 dots by darkness, as “os pontos mais escuros” specifies, or by another form of visual emphasis.
- Whether the page provides the required glosses at the first occurrences of “sats” and “coinbase”; the intervening segments were not supplied.

## Minimal-diff review, 2026-12-28

Segments [98, 103] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation should specify which addresses the privacy promise covers and clarify what was fitted, which coins were excluded, and what kind of evidence supports H4.

- **F6** (major, segment 98): “Nunca vendemos endereços” leaves the type of address unclear. The promise concerns subscribers’ email addresses, not Bitcoin addresses.  
  Proposed fix: Nunca vendemos endereços de e-mail.
- **F7** (major, segment 103): “A razão ajustada do topo à base” can be read as a ratio adjusted for the transaction mix just mentioned in P009b. H2 reports the ratio between the largest and smallest size bands estimated from the fitted slope.  
  Proposed fix: H2 a razão estimada pelo modelo entre a maior e a menor faixa de tamanho (exp(7 × a inclinação do ajuste de ln da rotatividade às faixas b1–b8))
- **F8** (critical, segment 103): “Moedas criadas com 10.000 BTC ou mais” can imply that 10.000 BTC or more was used to create the coins. The threshold applies to the amount of each coin at creation.  
  Proposed fix: H3 excluir da análise as moedas cujo valor na criação era de 10.000 BTC ou mais
- **F9** (critical, segment 103): In H4, “sustentada (descritiva)” can make “descritiva” qualify the hypothesis rather than the basis for its support. The English limits the support to a descriptive comparison.  
  Proposed fix: sustentada com base em uma comparação descritiva

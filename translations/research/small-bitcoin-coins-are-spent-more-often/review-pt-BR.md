# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `bb31734c45fee7940b0f90049fb8b0abd74b3cb63589650a969a2e96b5632536`; 19935 tokens in, 8695 out; about $0.13.

Segments reviewed this round: [2, 5, 12, 16, 22, 23, 24, 25, 30, 42, 49, 54, 69, 78, 84, 87, 89, 101, 105, 118, 120, 121, 133, 138, 184, 185, 192, 194, 195, 197, 198, 204, 206, 214, 241, 246, 247, 252, 266, 267, 268, 269, 270, 278, 296, 299] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description drops the recent-period qualifier, and several passages change what is being compared or what the review could verify.

## Findings

- **F1** (critical, segment 2): The opening drops “Lately,” leaving only the comparison period, 2013–16. “Não se sabe” also reads as a lack of knowledge rather than an estimate whose contribution is not yet settled.  
  Proposed fix: Recentemente, moedas pequenas de bitcoin foram gastas com mais frequência do que moedas da mesma idade em 2013–16. Menos bitcoin foi gasto; ainda não está estabelecido quanto a idade explica.
- **F2** (major, segment 22): “Dinheiro da sua carteira” loses the distinction that the wallet contains cash, while “poupança antiga” can sound like a longstanding savings account rather than money left untouched for years.  
  Proposed fix: Pense no seu próprio dinheiro. O dinheiro em espécie que você leva na carteira circula o tempo todo. Já as economias que você não movimenta há anos ficam paradas. Se uma proporção maior do seu dinheiro passasse a ficar anos parada nessas economias, seu dinheiro como um todo circularia mais devagar, mesmo que você continuasse gastando o dinheiro em espécie da carteira exatamente como antes.
- **F3** (critical, segment 69): “Ao fato de moedas semelhantes serem gastas mais depressa” treats faster spending of comparable coins as a fact. The English presents it as an alternative explanation, not an established fact.  
  Proposed fix: O resultado para as moedas pequenas poderia se dever aos tipos de moedas pequenas que estão sendo criadas, sem que moedas semelhantes estejam sendo gastas mais depressa.
- **F4** (major, segment 89): “A rapidez das transferências” can mean how quickly an individual transfer is processed. The definition is about how often bitcoin passes from one holder to another.  
  Proposed fix: É o mesmo que os números de <dfn>velocidade</dfn> (com que frequência o bitcoin é transferido de um detentor para outro) que vejo por aí?
- **F5** (major, segment 118): “Uma previsão só de envelhecimento M” can read as a prediction of aging itself. M predicts velocity using the current age mix and the reference rates.  
  Proposed fix: uma previsão M baseada apenas na mudança da composição por idade (composição de idades deste trimestre × H)
- **F6** (critical, segment 118): “Todo estoque publicado a partir de 2010” attaches the date to publication rather than to the stock estimates. “Descontou os gastos feitos em 2009” can also read as deducting expenditures rather than removing already-spent outputs from the stock.  
  Proposed fix: Versão 2.1: o carregador congelado nunca retirou do estoque as saídas gastas em 2009. Por isso, todos os valores publicados para o estoque de 2010 em diante incluem 352.633 BTC já gastos e excedem a emissão programada; uma versão complementar usa o carregador corrigido, que deduz essas saídas, e apresenta H1 0,542 (0,389–0,955), H2 0,815 (0,673–0,986), H3(a) +0,128 (0,052–0,213), sem mudança em nenhum veredito; o resultado congelado é mantido como publicado.
- **F7** (critical, segment 118): “O maior dos resíduos das outras duas classes de tamanho” makes +0,22 a comparison with the highest residual in exactly two other classes. “The larger of the other sizes” does not clearly establish that the comparison is selected by residual rather than by coin size.  
  Proposed fix: If “larger” refers to coin size, use “diferença em relação à maior das demais classes de tamanho: +0,22 (+0,14 a +0,33)”. If the authors confirm that it refers to the highest residual, use “diferença em relação ao maior resíduo entre as demais classes de tamanho: +0,22 (+0,14 a +0,33)”.
- **F8** (critical, segment 120): “Não às cegas” can mean the researchers did not proceed without guidance. The English discloses a methodological limitation: the test was not blinded.  
  Proposed fix: Um teste congelado (P016c), sem cegamento;
- **F9** (major, segment 184): “Descontava os gastos de 2009” can be read as deducting expenditures. The variant deducts outputs that had already been spent in 2009.  
  Proposed fix: Uma variante identificada que também retirava do estoque as saídas gastas em 2009 não mudou nada de relevante (H1 0,54, H2 0,81).
- **F10** (critical, segment 185): “Todo estoque publicado a partir de 2010” makes 2010 sound like a publication date rather than the first year of the affected stock estimates. “Descontou os gastos feitos em 2009” can also be read as deducting expenditures rather than already-spent outputs.  
  Proposed fix: o carregador congelado nunca retirou do estoque as saídas gastas em 2009, de modo que todos os valores publicados para o estoque de 2010 em diante incluem 352.633 BTC (2.887 saídas) já gastos e excedem a emissão programada.
- **F11** (critical, segment 185): “A qual trimestre cada saída pertence” describes assigning each output to a calendar quarter. The limitation concerns which outputs were in the starting stock of each quarter; the same output can be in more than one quarter's starting stock.  
  Proposed fix: que a verificação com o instantâneo não estabelece quais saídas faziam parte do estoque no início de cada trimestre
- **F12** (major, segment 194): On its own, “Menos gasto” can mean lower expenses. The heading asks whether less bitcoin was spent, not whether people spent less on purchases.  
  Proposed fix: Menos bitcoin gasto ou moedas de bitcoin mais velhas?
- **F13** (major, segment 268): “Ainda é menor” implies that the share spent was also lower than the share for new bitcoin in the earlier period. The English gives the comparison with new bitcoin without making that additional claim.  
  Proposed fix: A proporção gasta do bitcoin que passou anos sem ser gasto aumentou, mas é menor que a do bitcoin novo
- **F14** (major, segment 270): “Moedas sem gasto há quatro a oito anos” sounds like coins with no associated expense. Four to eight years is the period during which the coins themselves had not been spent.  
  Proposed fix: Moedas de bitcoin que passaram de quatro a oito anos sem ser gastas: cerca de 2% ao ano em 2013–16 e 22% em 2022–25.
- **F15** (major, segment 278): “Moedas sem gasto há quatro a oito anos” sounds like coins with no associated expense. Four to eight years is the period during which the coins themselves had not been spent.  
  Proposed fix: Moedas de bitcoin que passaram de quatro a oito anos sem ser gastas: cerca de 2% ao ano em 2013–16 e 22% em 2022–25.

## Could not verify

- Segment 118: whether the +0,22 comparison uses the largest remaining coin-size class or the remaining class with the highest residual.
- Segment 118: whether “Limites da validação” exactly matches the heading it refers to; the heading was not supplied.

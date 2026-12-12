# Translation review: /pt/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `9bc885b2b4f6714f75f5307b29f3c153f3b5dc42fb379be460448bb0425c9d00`; 31670 tokens in, 16758 out; about $0.12.

## Verdict

Only after the fixes below. The translation needs corrections to several measurement definitions and qualifiers, notably the fraction of a bitcoin represented by one sat, the exact-multiple criteria, and the distinction between what the data show and what might explain the results. The glossary and wording fixes should also be applied before publication.

## Findings

- **F1** (major, segment 2): “Cada bloco desde 2010, testando previsões” leaves the subject of “testando” dangling, as if the blocks were testing the predictions.  
  Proposed fix: Foram usados todos os blocos desde 2010 para testar previsões congeladas antes de os dados serem abertos.
- **F2** (minor, segment 3): “Versão 1,0” treats the version identifier as a decimal quantity. Keep the identifier “1.0,” as with “v1.2” in segment 282.  
  Proposed fix: Versão 1.0
- **F3** (critical, segment 6): “Cada vez mais redondos” can describe how round the amounts are, rather than how often they meet the criterion. “Desaparecimento gradual” can also suggest that the amounts have disappeared, rather than become less frequent.  
  Proposed fix: <b>A blockchain dá poucos sinais de que os valores pequenos sejam redondos em bitcoin com frequência cada vez maior.</b> […] A maior parte da mudança de longo prazo se deve à menor frequência de valores redondos em bitcoin.
- **F4** (major, segment 9): “Em bitcoin pelo critério principal de arredondamento” no longer identifies bitcoin's main round units as the comparator. “Por uma medida mais fina em bitcoin” can read as a measure denominated in bitcoin rather than a finer rounding criterion.  
  Proposed fix: <b>Quando as pessoas enviam pequenos valores em bitcoin, esses valores hoje são redondos em dólares com mais frequência do que nas principais unidades redondas do bitcoin, sobretudo porque os valores redondos em bitcoin ficaram muito mais raros do que há dez anos; pelo critério mais fino de arredondamento em bitcoin, o bitcoin ainda está à frente.</b>
- **F5** (minor, segment 11): “No dinheiro em que fazem as contas” is a literal rendering of the currency reference, and “medida de bitcoin redondo” makes “redondo” describe bitcoin rather than the amounts.  
  Proposed fix: Use “na moeda em que fazem as contas” and “Assim, a parcela de valores redondos em dólares hoje supera a parcela de valores redondos em bitcoin pelo critério principal.”
- **F6** (major, segment 13): “A até ±1%” combines two ways of marking the range and obscures the two-sided tolerance.  
  Proposed fix: Um valor é redondo em dólares quando, pelo preço de fechamento diário, fica na faixa de ±1% em torno de 1, 2, 2,5 ou 5 × 10ⁿ USD, descontada uma linha de base do acaso estimada a partir de faixas a 3–5% de distância.
- **F7** (major, segment 13): “Antes de os resultados da segunda varredura serem abertos” can mean the test results, rather than the data produced by the scan and used for testing. “Carimbadas no tempo” is a literal rendering of the glossary verb.  
  Proposed fix: As previsões foram congeladas e receberam um carimbo de tempo antes de os dados gerados pela segunda varredura serem abertos. Elas foram testadas em uma única execução.
- **F8** (critical, segment 18): “Incluindo também os múltiplos de 1.000 sats” can read as adding a separate group to the 10,000-sat multiples. The 5.6% is the share under the finer criterion, which already includes the coarser multiples.  
  Proposed fix: Pelo critério mais fino, que conta todos os múltiplos exatos de 1.000 sats, 5,6% eram redondas em bitcoin.
- **F9** (critical, segment 19): “A parcela redonda em 1.000 sats” does not clearly say that 1,000 sats is the step used to classify outputs, not the amount of the outputs or of the share.  
  Proposed fix: A parcela de saídas com valores que são múltiplos exatos de 1.000 sats teve média de 21,5% em 2015–19 e de 6,7% em 2022–26.
- **F10** (minor, segment 23): “Redondo em dólares fica entre” leaves the subject of the chart description incomplete and does not identify what the percentages measure.  
  Proposed fix: A parcela de saídas redondas em dólares fica entre 1,7% e 5,1%, sem tendência clara.
- **F11** (major, segment 24): “O lado do bitcoin” is unclear about what may be inflated, and “10.000 sats é um valor padrão comum” omits “exactly,” which explains why these outputs pass the exact-multiple test.  
  Proposed fix: A parcela de saídas redondas em bitcoin em 2023 pode estar inflada por saídas de <dfn>inscrições</dfn> (moedas de pequeno valor que carregam dados, como imagens, gravados no Bitcoin), para as quais um valor padrão comum é de exatamente 10.000 sats.
- **F12** (minor, segment 28): “No dinheiro em que fazem as contas” is an unnatural literal rendering of the currency reference.  
  Proposed fix: As pessoas tendem a escolher números redondos na moeda em que fazem as contas.
- **F13** (critical, segment 28): “A cem milionésima parte” is not an unambiguous expression for one hundred-millionth and can be misread as a hundred millionths.  
  Proposed fix: Os valores em bitcoin são contados em <dfn>sats</dfn>: um sat é uma de cem milhões de partes iguais de um bitcoin.
- **F14** (major, segment 29): “Não identifica pagamentos” can sound like a claim about whether payments can be detected. The English says the structural class is not a label assigned to payments or senders.  
  Proposed fix: O formato é uma classificação estrutural, não um rótulo para os pagamentos nem para quem os enviou:
- **F15** (minor, segment 31): “Por tamanho em dólares” makes the caption explicitly say “in dollars,” which the English caption leaves implicit.  
  Proposed fix: Parcela das saídas em transações simples que são redondas em cada moeda, 2025, por faixa de valor no fechamento diário
- **F16** (minor, segment 36): “O último passo” can read as a step in the analysis rather than the last observed change between years. “Em que dinheiro” is an unnatural rendering of which currency people count in.  
  Proposed fix: Use “A última mudança, de 2024 para 2025, veio dos dois lados” and “sobre a moeda em que as pessoas fazem as contas”.
- **F17** (minor, segment 40): “Um pagamento digitado como exatamente US$ 50” attaches “digitado” to the payment rather than to the amount entered and sounds machine-translated.  
  Proposed fix: Quando o bitcoin oscila ao longo do dia, um pagamento cujo valor foi digitado como US$ 50 exatos pode cair fora da nossa faixa de ±1% e não ser contado.
- **F18** (minor, segment 42): “Menos valores […] deixam de ser contados (menos, mas não nenhum)” makes the qualification needlessly hard to parse.  
  Proposed fix: Para a detecção, repetir a comparação em dias calmos, quando o preço varia menos e a contagem deixa escapar menos valores redondos em dólares (embora ainda deixe escapar alguns).
- **F19** (minor, segment 42): “Acompanhe a escala do valor” is a literal rendering that does not clearly express that the test must adjust to the size of the amount.  
  Proposed fix: Para o passo em sats, é preciso um teste de arredondamento em bitcoin que se ajuste ao valor da saída.
- **F20** (minor, segment 46): “Ensaio de defesa do bitcoin” makes the object of advocacy explicit where the English does not. “Algo com que gastam” and “algo em que dão preço às coisas” are unnatural descriptions of the next two monetary stages.  
  Proposed fix: Em um influente ensaio em defesa de sua tese, <a href="https://nakamotoinstitute.org/mempool/the-bullish-case-for-bitcoin/">Vijay Boyapati</a> (2018), com base em <a href="https://mises.org/library/book/origins-money">Menger</a> e <a href="https://mises.org/library/book/theory-money-and-credit">Mises</a>, argumenta que o dinheiro amadurece em estágios: primeiro, serve para guardar economias; depois, para fazer pagamentos; e só então, para expressar preços.
- **F21** (minor, segment 49): “Faixa de fundo” is a literal term that obscures the connection to the bands used elsewhere to estimate chance matches.  
  Proposed fix: O troco pode ser contado como redondo em bitcoin, ficar perto de um valor redondo em dólares ou cair na faixa usada para estimar as coincidências ao acaso, podendo alterar qualquer uma das parcelas.
- **F22** (major, segment 50): “Aqui estão apenas saídas pequenas” sounds like a description of what is displayed, rather than a limit on the observations covered by this passage.  
  Proposed fix: A análise aqui abrange apenas saídas pequenas <i>na cadeia</i>.
- **F23** (major, segment 51): “Dedução da taxa do valor enviado” specifies where the fee is deducted from. This list says only “fee deduction”; segment 246 is where the English specifies deduction from the amount sent.  
  Proposed fix: dedução da taxa e seleção de moedas
- **F24** (minor, segment 52): “Correção do acaso” sounds as though chance itself is being corrected instead of being accounted for in the estimate.  
  Proposed fix: Não temos evidências de que o ajuste para descontar as coincidências ao acaso compense esse efeito, nem de que não o compense.
- **F25** (minor, segment 53): “Data a liderança duradoura em 2025” is an unnatural rendering of the rule that identifies the start of the lasting lead.  
  Proposed fix: Por isso, pela regra que fixamos de antemão, a liderança duradoura começa em 2025.
- **F26** (minor, segment 54): “O momento é compatível com protocolos de tokens” leaves it unclear what timing is compatible with what. The observation is about when the jumps occurred, not about identifying the protocols.  
  Proposed fix: As datas desses saltos são compatíveis com a atividade de protocolos de tokens, mas estes dados não permitem identificar esses protocolos.
- **F27** (minor, segment 55): “Usando divisões que a varredura anterior não tinha” is unclear about what was split. The English refers to breakdowns of the data.  
  Proposed fix: Ela testa previsões fixadas de antemão, usando recortes dos dados que a varredura anterior não usava.
- **F28** (major, segment 58): “A principal parcela redonda em bitcoin” can make “principal” describe the share rather than the criterion, and “o passo final” can be mistaken for a procedural step rather than an observed change.  
  Proposed fix: <b>Agora:</b> podemos dizer que, entre as saídas pequenas na cadeia, a parcela líquida de saídas redondas em dólares supera a parcela de saídas redondas em bitcoin pelo critério principal. Em dez anos, a maior parte da mudança na diferença veio da menor frequência de valores redondos em bitcoin; a última mudança, de 2024 para 2025, veio dos dois lados.
- **F29** (minor, segment 59): “Até onde encontramos” is a machine-like rendering of the limit imposed by the authors' search.  
  Proposed fix: Até onde pudemos verificar, esta é a primeira contagem lado a lado
- **F30** (minor, segment 62): “Acompanhe a escala do valor” makes it unclear that the test adjusts to the amount being tested.  
  Proposed fix: Um teste de arredondamento em bitcoin que se ajuste ao valor da saída conta a mesma história?
- **F31** (minor, segment 65): “Dinheiro do dia a dia em que as pessoas dão preço às coisas” is a literal construction that obscures the specific claim about denominating prices.  
  Proposed fix: Se você ouvir que o bitcoin virou dinheiro do dia a dia e que as pessoas definem preços em bitcoin, o próprio registro contábil do Bitcoin não sustenta essa afirmação.
- **F32** (critical, segment 68): “Ante cerca de 21%” gives the comparator but leaves the decline implicit; “down from” states the direction explicitly.  
  Proposed fix: Contando também os múltiplos de 1.000 sats, a parcela redonda em bitcoin é de 5,6%, abaixo dos cerca de 21% de 2015–19.
- **F33** (major, segment 71): “Dois níveis de bitcoin” could refer to levels of bitcoin's price or to quantities of bitcoin rather than to the two rounding criteria.  
  Proposed fix: Por que apresentar dois níveis de arredondamento em bitcoin?
- **F34** (major, segment 72): “A 1.000 sats” can be read as “at an amount of 1,000 sats.” The result applies to all exact multiples at that level.  
  Proposed fix: Pelo critério de múltiplos de 1.000 sats, o arredondamento em bitcoin ainda lidera.
- **F35** (minor, segment 81): The title “Why Bitcoin fees are more on small transactions” is kept in English, but the required bracketed translation of this internal citation is missing.  
  Proposed fix: <a href="/research/why-bitcoin-fees-weigh-more-on-small-transactions/">Why Bitcoin fees are more on small transactions</a> [Por que as taxas do Bitcoin pesam mais nas transações pequenas]
- **F36** (critical, segment 81): “As taxas levam a maior parcela das transações pequenas” can mean that fees affect most small transactions or take most of their value. The finding is that fees take a larger share of transaction value in the small band than in the other bands.  
  Proposed fix: e constata que é nas transações pequenas que as taxas representam a maior proporção do valor da transação.
- **F37** (critical, segment 81): “A de que pagamentos pequenos saíram da cadeia” presents the migration as a completed event. The English names it as an alternative explanation that the cited study does not test.  
  Proposed fix: Isso ajuda a contextualizar uma das explicações alternativas deste estudo: a possível migração de pagamentos pequenos para fora da cadeia à medida que as taxas subiram. O trabalho citado não testa se essa migração ocorreu.
- **F38** (minor, segment 85): The linked internal reference is translated without keeping the English title and adding the bracketed Portuguese translation.  
  Proposed fix: <b>Ainda não conhece nosso modo de trabalhar?</b> <a href="/methods/notes/why-we-timestamp-protocols/">Why we fix our tests before looking at the results [Por que fixamos nossos testes antes de olhar os resultados].</a>
- **F39** (minor, segment 86): “Cada achado é […] reexecutado” makes a finding sound like executable code. The rerun is a repeat of the analysis that produced the finding.  
  Proposed fix: <b>Veja como a pesquisa é feita.</b> <a href="/methods/">Nossos métodos: como testamos cada achado, repetimos a análise e revisamos o achado.</a>
- **F40** (minor, segment 94): “Enviar as novidades” is less precise about the stated purpose of Buttondown's processing, which is to send updates, including notices of corrections.  
  Proposed fix: A Buttondown os processa exclusivamente em nosso nome para enviar atualizações.
- **F41** (major, segment 101): “Resultados da segunda varredura” can be mistaken for the confirmation test results, rather than the data generated by the scan. “Carimbamos no tempo no Bitcoin” is also a literal rendering of the timestamp wording.  
  Proposed fix: Registramos nossas previsões por escrito e aplicamos a elas um carimbo de tempo no Bitcoin antes de os dados gerados pela segunda varredura serem abertos. Depois, executamos os testes uma única vez.
- **F42** (major, segment 104): “Mas o teste mais fino em bitcoin não” is an incomplete construction that can suggest the finer test did not run or was not retained, rather than that it did not confirm the dollar lead.  
  Proposed fix: <b>Por que “mais restrito”:</b> a tabela de resultados do protocolo dá esse rótulo quando o cruzamento principal e a queda se mantêm, mas a vantagem do dólar não se confirma pelo critério mais fino de arredondamento em bitcoin.
- **F43** (minor, segment 105): “Explicadas abaixo” promises an explanation; “disclosed below” says that the population and rule are disclosed.  
  Proposed fix: (informadas abaixo)
- **F44** (major, segment 107): “Uma classificação ordena os resultados” can mean ranking or putting them in sequence. The definition is about sorting results into categories by preset rules.  
  Proposed fix: uma classificação separa os resultados em categorias segundo regras fixadas de antemão
- **F45** (minor, segment 107): “Uma interpretação lê o que o padrão significa” is a literal construction, and “qualificam […] um achado” is unclear about adding a qualification or caveat rather than validating the finding.  
  Proposed fix: e uma interpretação diz o que o padrão significa. O status só muda quando evidências posteriores reproduzem um achado, acrescentam ressalvas a ele ou o contradizem; este relatório nunca é reescrito.
- **F46** (critical, segment 108): “Redondas em 10.000 sats” does not clearly identify 10,000 sats as the step rather than as the value of those outputs.  
  Proposed fix: e 2,0% tinham valores que eram múltiplos exatos de 10.000 sats.
- **F47** (critical, segment 109): “Contando até 1.000 sats” sounds like an upper limit on amounts counted. The English uses 1,000 sats as the finer rounding step.  
  Proposed fix: Pelo critério de múltiplos exatos de 1.000 sats, 5,6% das mesmas saídas eram redondas em bitcoin, então nesse nível mais fino o arredondamento em bitcoin ainda lidera.
- **F48** (critical, segment 110): “Saídas simples” attaches the classification to the outputs instead of the transactions; “redondas em 1.000 sats” also obscures that 1,000 sats is the exact-multiple step.  
  Proposed fix: Entre as saídas pequenas em transações simples, a parcela com valores que eram múltiplos exatos de 1.000 sats teve média de 21,5% em 2015–19 e de 6,7% em 2022–26.
- **F49** (critical, segment 112): “Redondas em 10.000 sats” does not clearly say that the 10.9% are outputs with values that are exact multiples of 10,000 sats.  
  Proposed fix: 10,9% tinham valores que eram múltiplos exatos de 10.000 sats, contra 0,4% redondas em dólares.
- **F50** (major, segment 116): “Sem resposta” can mean no answer was given, rather than that the interpretation remains unresolved. “Não é evidência de preços” can also be read as no evidence that prices exist, rather than no evidence about pricing.  
  Proposed fix: <span class="fmeta"><a href="#finding-I3">I3</a> · Interpretação · <b>Em aberto</b></span><br>O arredondamento em bitcoin das saídas grandes é compatível com movimentações de custódia, de corretoras e de tesouraria, mas não constitui evidência de como os preços são definidos; os dados não permitem distinguir essas movimentações.
- **F51** (major, segment 125): “Máximas e mínimas diárias da Kraken XBTUSD” leaves the trading pair in an unclear position that can read as part of the source name.  
  Proposed fix: Os dias calmos são classificados com dados de uma segunda fonte: as máximas e mínimas diárias do par XBTUSD na <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a>.
- **F52** (major, segment 127): “A até ±1%” obscures the two-sided interval. “Parcela da faixa próxima” can sound like a fraction of the band itself, rather than the share of outputs that fall in it.  
  Proposed fix: Na faixa de ±1% (simétrica na escala logarítmica) em torno de 1, 2, 2,5 ou 5 × 10ⁿ dólares, a partir de US$ 0,50. A parcela apresentada é a proporção de saídas na faixa próxima menos metade da proporção de saídas nas faixas a 3–5% de distância, cuja largura total é cerca do dobro da largura da faixa próxima.
- **F53** (major, segment 131): “No mesmo formato, tamanho e ano” can make the denominator sound as though it uses outputs of the exact same size. It uses the same size class and transaction-shape class.  
  Proposed fix: Contagem dividida pelo total de saídas contadas na mesma combinação de formato de transação, faixa de valor e ano
- **F54** (minor, segment 134): “Acompanhe a escala do valor” is a literal construction that obscures what the future test will adjust to.  
  Proposed fix: Está previsto para a próxima varredura um teste que se ajuste ao valor da saída e seja aplicado às duas moedas.
- **F55** (minor, segment 135): “Contra o lado do dólar” and “inflam o lado do bitcoin” are literal expressions that make it unclear which measure is disadvantaged or inflated.  
  Proposed fix: <b>Fatores que desfavorecem a medida em dólares na comparação:</b> a volatilidade esconde valores redondos em dólares (efeito testado em dias calmos). As saídas de inscrições inflam a parcela redonda em bitcoin em 2023.
- **F56** (minor, segment 136): “A favor do lado do dólar” is a literal heading. “Carteiras denominadas em sats” can sound as if the wallets themselves, rather than the amounts they use, are denominated in sats.  
  Proposed fix: Use “<b>Fatores que favorecem a medida em dólares na comparação:</b>” and “Carteiras que expressam valores em sats costumam usar valores como 5.000 ou 21.000 sats, que só contam no nível de 1.000 sats.”
- **F57** (critical, segment 137): “Nas duas direções” changes “Either way,” which introduces points that apply in either case. “Ajuste uniforme de acaso” makes the adjustment sound uniform rather than identifying a uniform-chance assumption. “0,01 ponto” and “0,1” replace the stated percentage baselines and leave the units implicit.  
  Proposed fix: <b>Em qualquer caso:</b> uma saída pode contar nas duas unidades quando o preço está perto de um valor redondo em dólares. E a medida em dólares desconta as coincidências esperadas ao acaso, enquanto a medida em bitcoin é bruta. O ajuste do protocolo para os sats, que supõe uma distribuição uniforme ao acaso, subtrai uma parcela esperada de 0,01% no critério de 10.000 sats e de 0,1% no de 1.000 sats. Isso não inverte nenhum resultado, mas reduz para 0,03 ponto percentual a vantagem dos múltiplos de 1.000 sats sobre os valores redondos em dólares em 2026.
- **F58** (minor, segment 140): “Correção do acaso” suggests correcting chance itself, and “0,1 ponto” omits the explicit unit needed for the change in a percentage share.  
  Proposed fix: Use “o ajuste para descontar as coincidências ao acaso” and “reduz a parcela em dólares de cada ano em cerca de 0,1 ponto percentual”.
- **F59** (major, segment 141): “Os intervalos dos dias calmos” can mean intervals of time made up of calm days. The English refers to statistical intervals in the calm-day analysis.  
  Proposed fix: Os intervalos da análise dos dias calmos são calculados por reamostragem de dias. Eles não cobrem erros da fonte de preços, do horário de referência dos preços ou da especificação.
- **F60** (critical, segment 142): “Faixas de acaso de 3–5%” can be read as bands with a 3–5% chance. The numbers specify distance from a round dollar figure, just as ±1% specifies the near band.  
  Proposed fix: <b>Parcelas brutas em dólares.</b> Saídas pequenas em transações simples: parcela na faixa de ±1% em torno de um valor redondo em dólares, parcela nas faixas a 3–5% de distância desse valor, usadas para estimar as coincidências ao acaso, e parcela líquida usada nesta página (a parcela na faixa próxima menos metade da parcela nas faixas de acaso).
- **F61** (major, segment 149): “Resultados da segunda varredura” can be confused with the test results discussed later in the paragraph. The opening condition concerns the data that the scan generated. “Carimbados no tempo no Bitcoin” is also a literal rendering of the glossary term.  
  Proposed fix: O protocolo de confirmação e sua emenda receberam carimbos de tempo no Bitcoin nos blocos 979.441 (9 de dezembro de 2026, 15:59 UTC) e 979.463 (19:38 UTC), antes de os dados gerados pela segunda varredura serem abertos.
- **F62** (minor, segment 155): “As 8 contagens idênticas” reads like a truncated noun phrase. The result states that all eight matched.  
  Proposed fix: Aprovado: todas as 8 contagens são idênticas
- **F63** (major, segment 163): “Saídas pequenas, transações em formato de lote contra simples” makes it unclear whether the comparison is of the transactions or of small outputs within the two transaction classes.  
  Proposed fix: Saídas pequenas: comparação entre as de transações em formato de lote e as de transações simples (resultado apresentado sem classificação de aprovado ou reprovado)
- **F64** (minor, segment 177): “A queda […] não foi um teste congelado” equates a measured change with a test. The limitation is that this decline was not covered by a frozen test.  
  Proposed fix: A queda na parcela de múltiplos de 10.000 sats (16,24% em 2015–19 contra 2,99% em 2022–26) não foi objeto de um teste congelado e é apenas descritiva.
- **F65** (minor, segment 227): “2021 tem poucos dias demais para avaliar” is a machine-like rendering of the insufficient number of very calm days available for judging 2021.  
  Proposed fix: Também é 2025 nos dias muito calmos (amplitude de até 2%); nesse recorte, não há dias suficientes para avaliar 2021, e os dólares estão à frente em 2023.
- **F66** (major, segment 228): “As duas dão” leaves the two populations unclear. “Uma regra de estimativa pontual” can mean a rule for calculating an estimate, rather than a crossover rule that uses point estimates.  
  Proposed fix: Use “As duas populações dão o mesmo resultado: 2025 e classe C1” and “Uma regra baseada em estimativas pontuais também identifica 2025 como o ano de cruzamento nos dias calmos.”
- **F67** (minor, segment 228): “Têm poucos dados” generalizes the thinness of the earliest days. In the context of trade history and the following single-trade caveat, “thin” refers to the scarcity of trades.  
  Proposed fix: Nos primeiros dias da <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> (outubro de 2013), houve poucas negociações; dias com uma única negociação contam como calmos.
- **F68** (major, segment 244): “Os dólares também lideram a 10.000 sats” can sound like the comparison is made at an amount of 10,000 sats rather than under the corresponding rounding criterion.  
  Proposed fix: Agrupando todos os formatos, os dólares também lideram pelo critério de múltiplos de 10.000 sats em 2025 (3,66% contra 2,34%) e em 2026 (2,63% contra 1,65%).
- **F69** (major, segment 246): “Nenhuma das duas alterou o resultado de um teste” can read as referring to the result of one particular test. The disclosure is that neither review changed any test result.  
  Proposed fix: Nenhuma das duas revisões alterou qualquer resultado dos testes.
- **F70** (major, segment 248): “Mediu a precisão decimal” drops the tally by precision, and “escrita até o último satoshi” can sound like including the last satoshi in an amount rather than recording the amount to full satoshi precision.  
  Proposed fix: O estudo fez uma contagem por precisão decimal de cerca de 1,28 bilhão de saídas não nulas até o bloco 613.999. A parcela registrada com precisão de um satoshi subiu de cerca de 40% em 2012 para mais de 70% nos anos recentes (60,1% no conjunto de todos os anos),
- **F71** (major, segment 249): “Kappos e coautores […] um estudo […] partem” makes the authors and the study the same grammatical subject. “Grade de satoshis ajustada para cerca de US$ 1” also leaves it unclear that about US$ 1 is the grid step at that day's price.  
  Proposed fix: Em um estudo sobre métodos de agrupamento de endereços, <a href="https://arxiv.org/abs/2403.00523">Kappos e coautores</a> (2024, arXiv 2403.00523) partem do pressuposto de que “os usuários frequentemente pensam em dólares”: uma de suas regras identifica o pagamento em uma transação como a saída com um valor redondo em uma grade em satoshi cujo passo equivale a cerca de US$ 1 ao preço daquele dia.
- **F72** (major, segment 249): “Transferências avulsas” can mean one-off or nonrecurring transfers. The English contrasts transfers in single-transfer transactions with transfers in multi-transfer transactions.  
  Proposed fix: com valores em dólares inteiros muito mais frequentes nas transações com uma única transferência do que nas transações com várias transferências.
- **F73** (minor, segment 249): “O texto do artigo é pago” sounds machine-translated and does not clearly describe the access restriction.  
  Proposed fix: já que o texto integral do artigo só pode ser acessado mediante pagamento.
- **F74** (major, segment 250): “Uma verificação em dias calmos contra as oscilações” sounds like a check that protects against price swings rather than a check for their effect. “Carimbadas no tempo” is a literal rendering of the timestamp wording.  
  Proposed fix: com previsões fixadas e com carimbo de tempo antes da execução confirmatória, além de uma verificação em dias calmos para avaliar o efeito das oscilações de preço.
- **F75** (minor, segment 250): “Vem de os valores […] terem se tornado menos frequentes, que a BitMEX já tinha visto” leaves the relative clause without a clear antecedent. BitMEX had observed the fall in the frequency of round-bitcoin amounts.  
  Proposed fix: A maior parte da mudança de longo prazo se deve à menor frequência de valores redondos em bitcoin, uma queda que a <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> já havia observado ao analisar os valores em bitcoin.
- **F76** (minor, segment 252): “Protocolos carimbados no tempo” is a literal rendering of “timestamped protocols”; the glossary noun gives natural Portuguese.  
  Proposed fix: protocolos com carimbo de tempo
- **F77** (minor, segment 256): “Uma equipe […] e duas rodadas […] foram respondidas” makes the team itself one of the items answered rather than its review.  
  Proposed fix: Respondemos à revisão da equipe vermelha (red team) de IA e a duas rodadas de revisão externa por IA (revisão por IA, não revisão por pares); cada achado e nossa resposta estão na pasta de revisões.
- **F78** (minor, segment 259): “Carimbados no tempo no Bitcoin” is a literal construction. Use the glossary term “carimbo de tempo” as in the surrounding disclosure.  
  Proposed fix: Protocolo de confirmação e emenda com carimbos de tempo no Bitcoin
- **F79** (major, segment 265): “Código e dados fixados” does not clearly convey that the independent rerun used pinned versions of both inputs.  
  Proposed fix: Reexecução independente das duas execuções com versões fixadas do código e dos dados
- **F80** (minor, segment 280): The prose date range “de 2010-08-16 a 2026-12-09” retains ISO formatting rather than following the glossary's pt-BR date format. It is not inside code or a file name.  
  Proposed fix: de 16 de agosto de 2010 a 9 de dezembro de 2026
- **F81** (minor, segment 283): “A equipe vermelha […] sem edição” makes the team, rather than its report, one of the unedited materials.  
  Proposed fix: <b>Revisões:</b> <a href="/research/does-anyone-price-in-bitcoin/materials/#reviews">a revisão de artefatos, o relatório da equipe vermelha (red team) de IA (25 achados) e as duas revisões externas por IA</a>, sem edição, com nossa resposta a cada achado.
- **F82** (minor, segment 286): The placement of “na nossa página de medidas” in “cada estudo que as usa na nossa página de medidas” can make the page sound like where the studies use the definitions. It is where the definitions and studies are listed.  
  Proposed fix: Na nossa <a href="/methods/measures/">página de medidas</a>, listamos as definições compartilhadas junto com todos os estudos que as usam.
- **F83** (major, segment 305): “Toda fonte citada” is broader than “every named source.” “Para […] abrir os links” says the purpose was to open the links rather than to review whether readers could access them.  
  Proposed fix: Use “toda fonte mencionada pelo nome tem link” and “<span class="muted">Motivo: o fundador revisou a página publicada para verificar a legibilidade e se os links estavam acessíveis.</span>”
- **F84** (minor, segment 308): “Mesmo que este site não esteja” ends with an incomplete predicate in Portuguese; the English ellipsis refers to the site no longer being available.  
  Proposed fix: Na publicação, a página, seus dados e seu código são salvos em arquivos públicos independentes, para que continuem disponíveis mesmo que este site deixe de estar disponível.

## Could not verify

- Segment 113 faithfully translates “first lead in 2025,” but the same sentence reports earlier calm-day leads. Segments 53 and 227 describe 2025 as the start of the lasting lead. The intended scope of “first” in segment 113 needs clarification from the English authors.
- The linked pages themselves were not supplied, so official page titles could not be checked independently of the English link text provided.

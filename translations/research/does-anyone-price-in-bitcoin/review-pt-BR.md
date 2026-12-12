# Translation review: /pt/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `3576a604a346297ebd0bccf1d44f6100590db0cd548eab03748209d676fcf2eb`; 31419 tokens in, 14736 out; about $0.11.

## Verdict

Only after the fixes below. The translation needs to distinguish exact multiples from amounts at or below a threshold, distinguish the second scan’s generated material from the test results, and correct several passages where the wording changes a comparison, a limitation, or a methodological disclosure.

## Findings

- **F1** (major, segment 2): “Cada bloco desde 2010, testando previsões” leaves the blocks as the apparent subject of “testando” and obscures what was tested.  
  Proposed fix: Todos os blocos desde 2010 foram analisados para testar previsões congeladas antes da abertura dos dados.
- **F2** (minor, segment 3): “Versão 1,0” treats a version identifier as a decimal number. The protocol version in segment 279 correctly retains its point.  
  Proposed fix: Versão 1.0
- **F3** (minor, segment 5): “Uma parte reveladora dessa pergunta” sounds as if part of the question’s wording is revealing, rather than as if the study examines an aspect that can shed light on the question.  
  Proposed fix: Este estudo examina um aspecto que ajuda a esclarecer essa questão.
- **F4** (major, segment 9): “Em bitcoin pelo critério principal de arredondamento” replaces the source’s reference to bitcoin’s main round units with a singular criterion.  
  Proposed fix: <b>Quando as pessoas enviam pequenos valores em bitcoin, esses valores hoje são redondos em dólares com mais frequência do que nas principais unidades de arredondamento do bitcoin, sobretudo porque os valores redondos em bitcoin ficaram muito mais raros do que há dez anos; por um critério mais fino de arredondamento em bitcoin, o bitcoin ainda está à frente.</b>
- **F5** (minor, segment 11): “A principal medida de bitcoin redondo” attaches “redondo” to bitcoin itself, not to the amounts classified by the measure.  
  Proposed fix: Assim, a parcela de valores redondos em dólares hoje supera a parcela de valores redondos em bitcoin pelo critério principal.
- **F6** (minor, segment 13): “A até ±1%” combines a one-sided distance construction with a two-sided band.  
  Proposed fix: Redondo em dólares significa estar na faixa de ±1% em torno de 1, 2, 2,5 ou 5 × 10ⁿ USD no fechamento diário, descontada uma linha de base do acaso tirada de faixas a 3–5% de distância.
- **F7** (critical, segment 13): “Resultados da segunda varredura” blurs the disclosure that the predictions were frozen and timestamped before opening what the second scan generated, not merely before viewing the test results. “Carimbadas no tempo” is also a literal calque.  
  Proposed fix: As previsões foram congeladas e receberam carimbo de tempo antes da abertura do material gerado pela segunda varredura, e foram testadas em uma única execução.
- **F8** (major, segment 13): “Ambos pré-registrados” can attach to the months and the period. It is the two checks that were pre-registered.  
  Proposed fix: A parcela continua abaixo da média do período anterior tanto quando se excluem os meses de spam de 2015 quanto quando se inicia a comparação em 2016 (duas verificações pré-registradas), e também em uma análise exploratória de sensibilidade do denominador para saídas de tokens.
- **F9** (critical, segment 18): “Incluindo também os múltiplos de 1.000 sats” can suggest adding a separate group to the 10.000-sat count. The 5,6% is measured using the finer criterion, which already includes multiples of 10.000 sats.  
  Proposed fix: Pelo critério dos múltiplos exatos de 1.000 sats, 5,6% eram redondas em bitcoin.
- **F10** (critical, segment 19): “A parcela redonda em 1.000 sats” can mean the share at the amount of 1.000 sats rather than the share at exact multiples of that amount.  
  Proposed fix: a parcela de saídas com valores que eram múltiplos exatos de 1.000 sats teve média de 21,5% em 2015–19 e de 6,7% em 2022–26.
- **F11** (minor, segment 23): “Redondo em dólares fica” leaves the chart’s measured share implicit in a way that reads like a bare label rather than a sentence.  
  Proposed fix: A parcela de saídas redondas em dólares fica entre 1,7% e 5,1%, sem tendência clara.
- **F12** (minor, segment 24): “O lado do bitcoin” does not clearly name what may be inflated, and “10.000 sats é um valor padrão comum” drops the source’s emphasis on the default being exactly that amount.  
  Proposed fix: A medição em bitcoin em 2023 pode estar inflada por saídas de <dfn>inscrições</dfn> (moedas de pequeno valor que carregam dados, como imagens, gravados no Bitcoin), para as quais um valor padrão comum é de exatamente 10.000 sats.
- **F13** (minor, segment 24): “A escala estica os números pequenos” sounds as if the scale changes the numbers rather than their visual spacing.  
  Proposed fix: A escala dá mais espaço aos valores baixos para que as três linhas continuem visíveis.
- **F14** (critical, segment 28): “A cem milionésima parte” is not a clear expression of the unit and can be misread as one hundred millionths rather than one hundred-millionth.  
  Proposed fix: Os valores em bitcoin são contados em <dfn>sats</dfn>: um sat corresponde a uma de cem milhões de partes iguais de um bitcoin.
- **F15** (minor, segment 29): “Não identifica pagamentos” recasts the limitation as an inability to identify payments. The source says the structural class is not a label for payments or senders.  
  Proposed fix: O formato é uma classificação estrutural, não um rótulo que indique se houve pagamento ou quem fez o envio:
- **F16** (minor, segment 31): “Por tamanho em dólares” adds a denomination not stated in this caption and is unnatural for a classification by output value.  
  Proposed fix: Parcela das saídas em transações simples que são redondas em cada moeda, em 2025, por faixa de valor no fechamento diário
- **F17** (minor, segment 36): “O último passo” reads as a procedural step rather than the most recent change in the two shares. The points in that change should carry the same unit as the long-run comparison.  
  Proposed fix: A mudança mais recente, de 2024 para 2025, veio dos dois lados: a parcela em dólares subiu 2,3 pontos percentuais e a de bitcoin caiu 0,7 ponto percentual.
- **F18** (minor, segment 40): “Um pagamento digitado como exatamente US$ 50” is a calque that makes the payment, rather than its amount, sound like what was typed.  
  Proposed fix: Quando o preço do bitcoin oscila ao longo do dia, um pagamento cujo valor foi digitado como US$ 50 exatos pode ficar fora da nossa faixa de ±1% e não ser contado.
- **F19** (minor, segment 42): “Menos, mas não nenhum” is clearly literal and makes the caveat harder to read.  
  Proposed fix: para a detecção, repetir a comparação em dias calmos, quando o preço varia menos e menos valores redondos em dólares ficam de fora da contagem, embora alguns ainda fiquem.
- **F20** (minor, segment 46): “Ensaio de defesa do bitcoin” supplies an explicit object for the advocacy that the source leaves implicit. “Algo em que dão preço às coisas” is a literal rendering of denomination.  
  Proposed fix: Um influente ensaio de defesa, escrito por <a href="https://nakamotoinstitute.org/mempool/the-bullish-case-for-bitcoin/">Vijay Boyapati</a> (2018) com base em <a href="https://mises.org/library/book/origins-money">Menger</a> e <a href="https://mises.org/library/book/theory-money-and-credit">Mises</a>, argumenta que o dinheiro amadurece em estágios: primeiro as pessoas o usam para poupar, depois para gastar e só então para expressar preços nessa unidade.
- **F21** (major, segment 49): “Faixa de fundo” does not clearly identify the statistical background band used to estimate chance matches.  
  Proposed fix: O troco pode entrar na contagem em bitcoin, ficar perto de um valor redondo em dólares ou cair na faixa usada para estimar as coincidências por acaso, de modo que pode alterar qualquer uma das duas parcelas.
- **F22** (minor, segment 50): “Aqui estão apenas” reads as a description of what is displayed, rather than as a limitation on which outputs these results cover.  
  Proposed fix: A análise abrange apenas saídas pequenas <i>na cadeia</i>.
- **F23** (minor, segment 51): “Um valor redondo de US$ 50 pode ser alguém [...] ou uma carteira” equates the measured amount with a person or a wallet instead of stating the possible explanations.  
  Proposed fix: Um valor redondo de US$ 50 pode resultar da compra de US$ 50 em bitcoin ou do uso de uma carteira que aceita a digitação do valor em dólares, sem representar um preço de US$ 50.
- **F24** (major, segment 51): “Dedução da taxa do valor enviado” adds where the fee is deducted from. The English lists fee deduction without specifying that mechanism here.  
  Proposed fix: dedução de taxas e seleção de moedas.
- **F25** (minor, segment 52): “Não temos evidência sobre se a correção do acaso” is a calque and can be read as if the adjustment corrects chance itself.  
  Proposed fix: Não temos evidências que indiquem se o ajuste pelo acaso compensa esse efeito.
- **F26** (minor, segment 53): “Data a liderança duradoura em 2025” is a literal construction that obscures that 2025 is the start of the lasting lead.  
  Proposed fix: Por isso, a regra que fixamos de antemão situa em 2025 o início da liderança duradoura.
- **F27** (major, segment 58): In “a principal parcela redonda em bitcoin,” “principal” appears to describe a share and “redonda” grammatically describes the share itself. The distinction is between the main and finer measures of round amounts.  
  Proposed fix: podemos dizer que, entre as saídas pequenas na cadeia, a parcela líquida de valores redondos em dólares supera a parcela de valores redondos em bitcoin pelo critério principal.
- **F28** (minor, segment 58): “O passo final de 2024–25” can read as a procedural step within a period, rather than a change from one year to the next.  
  Proposed fix: a mudança final, de 2024 para 2025, veio dos dois lados.
- **F29** (minor, segment 59): “Até onde encontramos” is a literal and awkward rendering of the search-limited novelty qualifier.  
  Proposed fix: Pelo que encontramos, esta é a primeira contagem lado a lado
- **F30** (minor, segment 65): “Dinheiro do dia a dia em que as pessoas dão preço às coisas” is a calque that obscures the claim about the unit in which prices are expressed.  
  Proposed fix: Se você ouvir que o bitcoin virou dinheiro do dia a dia e que as pessoas expressam preços em bitcoin, o próprio registro contábil do bitcoin não sustenta essa afirmação.
- **F31** (critical, segment 68): “Contando também os múltiplos de 1.000 sats” can suggest adding a separate group; “ante cerca de 21%” leaves the decline implicit where the English states it.  
  Proposed fix: Pelo critério dos múltiplos exatos de 1.000 sats, a parcela redonda em bitcoin caiu de cerca de 21% em 2015–19 para 5,6% em 2025.
- **F32** (major, segment 71): “Dois níveis de bitcoin” can mean two levels of the currency itself. The question is about two levels of rounding.  
  Proposed fix: Por que apresentar dois níveis de arredondamento em bitcoin?
- **F33** (critical, segment 72): “A 1.000 sats” can mean at the single amount of 1.000 sats, rather than under the exact-multiple criterion.  
  Proposed fix: Pelo critério dos múltiplos exatos de 1.000 sats, o arredondamento em bitcoin ainda lidera.
- **F34** (major, segment 83): “Cada achado é [...] reexecutado” says a finding is executed again. The rerun is of the analysis or tests used to obtain it.  
  Proposed fix: <b>Veja como a pesquisa é feita.</b> <a href="/methods/">Nossos métodos: como testamos cada achado, repetimos os testes e revisamos o achado.</a>
- **F35** (minor, segment 92): “Pode ser lido sem esta camada” says the article can be read separately, but does not convey that it stands on its own.  
  Proposed fix: Para especialistas; o artigo acima não depende desta camada.
- **F36** (minor, segment 96): “Testado contra previsões” is a literal construction that can make the predictions sound like an opposing claim rather than the criteria for comparison.  
  Proposed fix: Testado por comparação com previsões fixadas antes de os resultados serem examinados.
- **F37** (critical, segment 98): “Antes de os resultados da segunda varredura serem abertos” blurs the distinction between the material generated by the scan and the results of the later tests. “As carimbamos no tempo” also reads as a calque.  
  Proposed fix: Registramos nossas previsões por escrito e elas receberam carimbo de tempo no Bitcoin antes da abertura do material gerado pela segunda varredura. Depois, executamos os testes uma única vez.
- **F38** (minor, segment 99): “(Descritivo, não um teste)” has no clear grammatical referent and can leave unclear what is excluded from the tests.  
  Proposed fix: A parcela de múltiplos de 10.000 sats também caiu (observação descritiva, não resultado de um teste).
- **F39** (major, segment 101): “O teste mais fino em bitcoin não [se mantém]” suggests a problem with the test itself; it is the prediction at the finer level that did not hold.  
  Proposed fix: a tabela de resultados do protocolo dá esse rótulo quando o cruzamento principal e a queda se mantêm, mas a comparação pelo critério mais fino de arredondamento em bitcoin não confirma a previsão.
- **F40** (major, segment 104): “Uma classificação ordena os resultados” suggests ranking, whereas the source describes sorting results into categories by rules set in advance.  
  Proposed fix: uma classificação separa os resultados em categorias segundo regras fixadas de antemão
- **F41** (minor, segment 104): “Uma interpretação lê o que o padrão significa” is a literal construction that makes the distinction between interpretation and direct observation less clear.  
  Proposed fix: uma interpretação propõe uma leitura do significado do padrão.
- **F42** (critical, segment 105): “2,0% eram redondas em 10.000 sats” can be read as saying these outputs were worth 10.000 sats, rather than exact multiples of 10.000 sats.  
  Proposed fix: e 2,0% tinham valores que eram múltiplos exatos de 10.000 sats.
- **F43** (critical, segment 106): “Contando até 1.000 sats” implies a maximum output amount of 1.000 sats, not the finer exact-multiple criterion.  
  Proposed fix: Pelo critério dos múltiplos exatos de 1.000 sats, 5,6% das mesmas saídas eram redondas em bitcoin, de modo que o arredondamento em bitcoin ainda lidera nesse nível mais fino.
- **F44** (critical, segment 107): “Saídas simples pequenas redondas em 1.000 sats” can present simplicity as a property of the outputs instead of their transactions, and can be read as referring to outputs of exactly 1.000 sats.  
  Proposed fix: Entre as saídas pequenas em transações simples, a parcela com valores que eram múltiplos exatos de 1.000 sats teve média de 21,5% em 2015–19 e de 6,7% em 2022–26.
- **F45** (critical, segment 109): “10,9% eram redondas em 10.000 sats” does not clearly identify exact multiples as the basis for the 10,9%.  
  Proposed fix: 10,9% tinham valores que eram múltiplos exatos de 10.000 sats, contra 0,4% redondas em dólares.
- **F46** (major, segment 111): “Arredondamento em 10.000 sats” and “arredondamento em 1.000 sats” can sound like operations that round amounts, rather than criteria that count amounts already at exact multiples.  
  Proposed fix: A vantagem do dólar se mantém na comparação com a parcela de múltiplos exatos de 10.000 sats, mas não com a de múltiplos exatos de 1.000 sats.
- **F47** (major, segment 113): “Não é evidência de preços” shifts the limitation from price-setting to evidence about prices or their existence.  
  Proposed fix: e não constitui evidência sobre a definição de preços; os dados não conseguem distinguir esses tipos de movimentação.
- **F48** (major, segment 122): “Da Kraken XBTUSD” can read as a name for the source. XBTUSD is the trading pair whose daily highs and lows are taken from Kraken.  
  Proposed fix: Os dias calmos são classificados com dados de uma segunda fonte: as máximas e mínimas diárias do par XBTUSD na <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a>
- **F49** (minor, segment 124): “A até ±1%” is an awkward expression for a band on both sides of the reference amount.  
  Proposed fix: Dentro de uma faixa de ±1%, simétrica na escala logarítmica, em torno de 1, 2, 2,5 ou 5 × 10ⁿ dólares, a partir de US$ 0,50.
- **F50** (major, segment 128): “No mesmo [...] tamanho” can be read as restricting the denominator to outputs of exactly the same value. The denominator uses the same size class.  
  Proposed fix: Contagem dividida pelo total de saídas contadas na mesma categoria de formato, na mesma faixa de valor e no mesmo ano
- **F51** (minor, segment 131): “Acima da grade, se um valor é um múltiplo exato depende” is syntactically unclear and obscures that size alone does not determine whether an amount passes above the threshold.  
  Proposed fix: Acima desse limiar, a condição de ser um múltiplo exato depende de como os valores se distribuem, não apenas do tamanho.
- **F52** (minor, segment 132): “Saídas de inscrições inflam o lado do bitcoin” obscures what is inflated: the round-bitcoin measurement.  
  Proposed fix: As saídas de inscrições elevam artificialmente a parcela redonda em bitcoin em 2023.
- **F53** (major, segment 134): “Nas duas direções” makes the paragraph sound as though it describes effects in opposite directions. “Either way” introduces points that apply regardless of the direction of the bias.  
  Proposed fix: <b>Em qualquer caso:</b>
- **F54** (critical, segment 134): “0,01 ponto [...] e 0,1” changes how the chance corrections are expressed in the source, which gives 0.01% and 0.1%. The resulting lead is a difference between shares and should be identified in percentage points.  
  Proposed fix: O ajuste do protocolo, que supõe acaso uniforme para os sats (subtrair 0,01% no critério de 10.000 sats e 0,1% no de 1.000 sats), não inverte nenhum resultado, mas reduz a 0,03 ponto percentual a vantagem dos múltiplos de 1.000 sats sobre os valores redondos em dólares em 2026.
- **F55** (minor, segment 137): “Cerca de 0,1 ponto” leaves the unit implicit. This is an absolute difference between percentage shares.  
  Proposed fix: Usar a razão exata reduz a parcela em dólares de cada ano em cerca de 0,1 ponto percentual
- **F56** (minor, segment 138): “Erros [...] do momento dos preços” sounds like a problem with the prices themselves, rather than with the timing used to value outputs.  
  Proposed fix: Eles não cobrem erros da fonte de preços, do horário de referência dos preços ou de especificação.
- **F57** (critical, segment 139): “Faixas de acaso de 3–5%” can make 3–5% sound like a probability or the width of the bands. It is the distance from the round-dollar reference.  
  Proposed fix: <b>Parcelas brutas em dólares.</b> Saídas pequenas em transações simples: parcela na faixa de ±1% em torno de um valor redondo em dólares, parcela nas faixas de 3–5% de distância desse valor usadas para estimar o acaso e parcela líquida usada nesta página (a parcela da faixa próxima menos metade da parcela nas faixas de acaso).
- **F58** (critical, segment 146): “Antes de os resultados da segunda varredura serem abertos” blurs the distinction between opening the scan’s generated material and looking at test results, which this segment explicitly treats as a separate event.  
  Proposed fix: O protocolo de confirmação e sua emenda receberam carimbos de tempo no Bitcoin nos blocos 979.441 (9 de dezembro de 2026, 15:59 UTC) e 979.463 (19:38 UTC), antes da abertura do material gerado pela segunda varredura.
- **F59** (minor, segment 160): “Saídas pequenas, transações em formato de lote contra simples” leaves the comparison syntactically unclear.  
  Proposed fix: Saídas pequenas: comparação entre transações em formato de lote e transações simples (resultado apresentado sem classificação de aprovado ou reprovado)
- **F60** (major, segment 174): “A queda [...] não foi um teste congelado” compares a measured decline with a test. The methodological point is that no frozen test evaluated that decline.  
  Proposed fix: A queda na parcela de múltiplos de 10.000 sats (16,24% em 2015–19 contra 2,99% em 2022–26) não foi avaliada por um teste congelado e é apenas descritiva.
- **F61** (minor, segment 224): “2021 tem poucos dias demais para avaliar” is a literal construction that obscures the reason no judgment is made for that year.  
  Proposed fix: Também é 2025 nos dias muito calmos (amplitude de até 2%); nesse recorte, há dias de menos para avaliar 2021, e os dólares estão à frente em 2023.
- **F62** (major, segment 225): “Usou as transações simples como principal. [...] As duas dão” leaves the primary population and the two populations being compared unclear.  
  Proposed fix: Nosso código usou as transações simples como população principal. Essa escolha foi incluída em um commit do código e anotada no log antes da execução, mas não está no texto congelado. As duas populações dão 2025 e a classe C1.
- **F63** (major, segment 225): “Têm poucos dados” suggests missing or sparse records without saying why the early days are thin. The source refers to sparse trading, as the single-trade-day clause makes clear.  
  Proposed fix: Nos primeiros dias da <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> (outubro de 2013), houve poucas negociações, e dias com uma única negociação contam como calmos.
- **F64** (critical, segment 241): “Lideram a 10.000 sats” can be read as a result for outputs of exactly 10.000 sats. The comparison is against the share meeting the 10.000-sat rounding criterion.  
  Proposed fix: Agrupando todos os formatos, a parcela redonda em dólares também supera a de múltiplos exatos de 10.000 sats em 2025 (3,66% contra 2,34%) e em 2026 (2,63% contra 1,65%).
- **F65** (minor, segment 243): “Em relação ao protocolo, ao código e aos resultados gerados” does not clearly say that the red team checked the draft against all three, and “resultados gerados” can be mistaken for the conclusions rather than the generated material.  
  Proposed fix: Uma revisão de artefatos técnicos examinou linha por linha o material gerado, e depois uma equipe vermelha (red team) de IA separada conferiu o rascunho da página com base no protocolo, no código e no material gerado.
- **F66** (minor, segment 245): “Mediu a precisão decimal” loses the tally by level of precision. “Escrita até o último satoshi” is unclear about the unit of precision being counted.  
  Proposed fix: O estudo contabilizou cerca de 1,28 bilhão de saídas não nulas até o bloco 613.999, por nível de precisão decimal. A parcela expressa com precisão de um satoshi subiu de cerca de 40% em 2012 para mais de 70% nos anos recentes (60,1% no conjunto de todos os anos)
- **F67** (minor, segment 245): “Uma espécie de fantasia” expresses a kind of fantasy, whereas “somewhat” qualifies the degree of the claim.  
  Proposed fix: "still somewhat of a fantasy" (“ainda, em certa medida, uma fantasia”)
- **F68** (minor, segment 246): “Kappos e coautores [...], um estudo [...], partem” places the study in apposition to the authors. The quoted gloss “pensam em dólares” can also mean thinking about dollars rather than thinking in dollar terms.  
  Proposed fix: Em seu estudo sobre métodos de agrupamento de endereços, <a href="https://arxiv.org/abs/2403.00523">Kappos e coautores</a> (2024, arXiv 2403.00523) partem do pressuposto de que "users frequently think in terms of dollars" (“os usuários frequentemente pensam em termos de dólares”):
- **F69** (major, segment 246): “Transferências avulsas” can mean standalone or one-off transfers. The comparison concerns transfers that are the only transfer in their transaction versus those inside multi-transfer transactions.  
  Proposed fix: com valores em dólares inteiros muito mais frequentes nas transações com uma única transferência do que nas transações com várias transferências.
- **F70** (minor, segment 246): “O texto do artigo é pago” does not state the access limitation as clearly as the source does.  
  Proposed fix: já que o acesso ao texto integral do artigo é pago.
- **F71** (minor, segment 247): “Carimbadas no tempo” is a calque, and “uma verificação [...] contra as oscilações” suggests that the check counteracts the swings rather than testing whether the result holds when the price moves less.  
  Proposed fix: com previsões fixadas e com carimbo de tempo anterior à execução confirmatória, e com uma verificação em dias calmos para avaliar se o resultado se mantém quando o preço varia menos.
- **F72** (minor, segment 247): “Que a BitMEX já tinha visto” has no clear antecedent in the Portuguese. What BitMEX previously observed was the decline in round-bitcoin amounts.  
  Proposed fix: A maior parte da mudança de longo prazo se deve à queda na frequência de valores redondos em bitcoin, uma queda que a <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> já havia observado pelo lado do bitcoin.
- **F73** (minor, segment 249): “Protocolos carimbados no tempo” is a literal calque of the fixed timestamp terminology.  
  Proposed fix: protocolos com carimbo de tempo
- **F74** (minor, segment 253): “Uma equipe [...] e duas rodadas [...] foram respondidas” says the team itself was answered, rather than its review findings. “Cada achado e a nossa resposta” does not clearly give the one-to-one relation.  
  Proposed fix: Respondemos à análise da equipe vermelha (red team) de IA e às duas rodadas de revisão externa por IA (revisão por IA, não revisão por pares). Cada achado e a respectiva resposta estão na pasta de revisões.
- **F75** (minor, segment 256): “Carimbados no tempo no Bitcoin” is a literal calque of the timestamp terminology.  
  Proposed fix: Protocolo de confirmação e emenda com carimbos de tempo no Bitcoin
- **F76** (minor, segment 262): “Código e dados fixados” does not clearly convey that the rerun used specific pinned versions of both inputs.  
  Proposed fix: Reexecução independente das duas execuções a partir de versões fixadas do código e dos dados
- **F77** (minor, segment 277): “De 2010-08-16 a 2026-12-09” keeps the English source’s ISO date format in running prose rather than using the glossary’s Brazilian Portuguese date format.  
  Proposed fix: de 16 de agosto de 2010 a 9 de dezembro de 2026
- **F78** (minor, segment 302): “Toda fonte citada” can cover all cited sources, whereas the source specifically says every named source is linked.  
  Proposed fix: cada fonte mencionada pelo nome tem um link
- **F79** (major, segment 302): “Para facilitar a leitura e abrir os links” recasts what the founder checked as actions taken to improve the page and open the links.  
  Proposed fix: <span class="muted">Motivo: revisão da página publicada pelo fundador para verificar a legibilidade e a acessibilidade dos links.</span>
- **F80** (minor, segment 305): “Mesmo que este site não esteja” is left hanging in Portuguese. The source means even if the site is no longer available.  
  Proposed fix: Na publicação, a página, seus dados e seu código são salvos em arquivos públicos independentes, para que continuem disponíveis mesmo que este site deixe de estar disponível.

## Could not verify

- Whether the link text in segment 82 is the official title of the linked methods note or a descriptive label. If it is the title, the glossary requires the English title followed by its Portuguese translation in square brackets.
- Whether “challenger and edit” in segment 270 names two roles, two review stages, or a role and a stage. The source does not resolve that distinction.
- Whether “first lead” in segment 110 is meant as shorthand for the first year of the lasting lead. The same sentence mentions earlier calm-day leads; segments 53 and 224 explicitly distinguish those earlier leads from the lasting one.
- The underlying datasets, code, review files, rendered charts and table rows not included in the numbered segments, and the contents or availability of linked pages.

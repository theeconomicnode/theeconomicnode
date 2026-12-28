# Translation review: /pt/data/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `deb9306a65b8a930e2fc9ca743719a59b9534b7290a3eb4e73a13270b28f6188`; 26166 tokens in, 10997 out; about $0.08.

## Verdict

Only after the fixes below. One study title is missing its Portuguese translation, and several passages obscure what was measured: the comparison between shares of fees and value, the distinction between a count of outputs and an amount of bitcoin, and the difference between fees and fee rates. The proposed test on 2027 data also needs to read as a future test, not a completed one.

## Findings

- **F1** (major, segment 2): “Pergunta, colunas explicadas” drops the promise that each dataset comes with its own question and that every column is explained.  
  Proposed fix: Conjuntos de dados CC0 gratuitos sobre a economia do Bitcoin para aulas de economia e estatística: cada conjunto traz sua pergunta, uma explicação de todas as colunas e código em Python e R.
- **F2** (critical, segment 8): “Carregam muito mais taxas do que valor” can be read as saying that the fees exceed the value of the coins in absolute terms. The finding compares shares. This is also the first use of “moeda” in the sense of a separate piece of bitcoin, which the translation does not explain.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [A parcela das taxas atribuída às moedas de bitcoin de menor valor é muito maior do que a parcela do valor total que elas representam.] Uma moeda de bitcoin é uma porção separada de bitcoin, de qualquer valor.
- **F3** (major, segment 9): “Mais do que a sua parte das taxas” sounds like a question about a fair share, without stating the benchmark: the share of total value represented by this group.  
  Proposed fix: <strong>A pergunta.</strong> A parcela das taxas atribuída às moedas de bitcoin com valor inferior a 0,01 bitcoin supera a parcela do valor total que essas moedas representam?
- **F4** (major, segment 10): “Saídas de transação gastas” lacks the first-use gloss distinguishing on-chain movement from payment. “A sua transação” also leaves unclear which transaction determines the allocation.  
  Proposed fix: <strong>O que é medido.</strong> Moedas (saídas de transação gastas, ou seja, movimentadas na blockchain, não necessariamente em um pagamento), por faixa de valor; cada taxa é dividida entre as moedas gastas na transação que gerou essa taxa, na proporção do valor de cada moeda; uma razão por ano civil
- **F5** (major, segment 32): In the standalone title, “moedas maiores” does not make clear that size means value, and “têm bloqueios” can suggest that the coins are blocked or frozen rather than protected by a lock.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys?</a> [As moedas de bitcoin de maior valor são protegidas por travas com mais chaves?]
- **F6** (major, segment 33): “Um bloqueio que nomeia várias chaves” does not clearly describe a lock that specifies several keys. The question is about which keys the lock lists, not how many it requires to open.  
  Proposed fix: <strong>A pergunta.</strong> As moedas de bitcoin de maior valor têm, com mais frequência, uma trava que especifica várias chaves?
- **F7** (major, segment 34): “Gastos de uma moeda” can mean expenditures made in one currency. The parenthesis explains that each transaction spends one separate piece of bitcoin.  
  Proposed fix: <strong>O que é medido.</strong> Entradas de transações com uma única entrada (cada transação gasta uma única moeda de bitcoin), por faixa de valor da moeda e período
- **F8** (major, segment 63): “Movidas para bloqueios multisig” can read as movement into a blocked or frozen state, rather than movement into coins protected by multisignature locks.  
  Proposed fix: Depois de um roubo de Bitcoin ou de uma falha de carteira bem divulgados, mais moedas de bitcoin de um determinado valor passam a ser protegidas por travas de múltiplas assinaturas, e a mudança dura?
- **F9** (major, segment 64): “Padrão por tamanho nos bloqueios multisig” leaves it unclear whether size describes the coins or the locks, and “bloqueios” can suggest frozen funds.  
  Proposed fix: Quanto do padrão observado na relação entre o valor das moedas de bitcoin e o uso de travas de múltiplas assinaturas vem de corretoras e outros serviços que mantêm moedas sob custódia para muitas pessoas?
- **F10** (major, segment 87): “Marcam o horário dos seus blocos ou carimbos de tempo” conflates when blocks come out with the times recorded on them. “Reinicialização” suggests a restart rather than a difficulty adjustment.  
  Proposed fix: Perto do reajuste de dificuldade que ocorre a cada duas semanas, há diferenças no momento em que os blocos saem ou nos horários registrados nos carimbos de tempo de cada pool de mineração que a média da rede inteira não revela?
- **F11** (major, segment 92): “Mediana do período da taxa por byte virtual no percentil 10, 50 e 90” does not clearly convey a separate period median for each of the three block-level percentiles. This is also the first use of “sats,” without its required definition.  
  Proposed fix: <strong>O que é medido.</strong> períodos de dificuldade completos de 2.016 blocos; blocos por dia; para cada um dos percentis 10, 50 e 90 da taxa por byte virtual, mediana no período dos valores calculados por bloco, considerando todas as transações (em sats por byte virtual; um sat é um cem milionésimo de bitcoin); variações em log entre períodos consecutivos
- **F12** (major, segment 115): “Da taxa por byte virtual no percentil 10, 50 e 90” obscures that the median is calculated across blocks separately for each percentile, not across the three percentiles.  
  Proposed fix: para cada um dos percentis 10, 50 e 90 da taxa por byte virtual, mediana dos valores desse percentil nos blocos do período com pelo menos duas transações, em sats por byte virtual
- **F13** (major, segment 117): “Da taxa por byte virtual no percentil 10, 50 e 90” obscures that the median is calculated across blocks separately for each percentile, not across the three percentiles.  
  Proposed fix: para cada um dos percentis 10, 50 e 90 da taxa por byte virtual, mediana dos valores desse percentil nos blocos do período com pelo menos duas transações, em sats por byte virtual
- **F14** (major, segment 119): “Da taxa por byte virtual no percentil 10, 50 e 90” obscures that the median is calculated across blocks separately for each percentile, not across the three percentiles.  
  Proposed fix: para cada um dos percentis 10, 50 e 90 da taxa por byte virtual, mediana dos valores desse percentil nos blocos do período com pelo menos duas transações, em sats por byte virtual
- **F15** (critical, segment 121): “Testado nos períodos de 2027” can read as a completed test, although the question proposes a test on data not yet seen. “Os blocos vêm mais devagar” can also be read as slower transmission rather than less frequent arrival.  
  Proposed fix: Se o teste for aplicado aos períodos de 2027, que ninguém viu ainda, as taxas ainda sobem quando os blocos chegam com menos frequência?
- **F16** (major, segment 122): “A menor taxa vista” can mean the lowest total fee rather than the lowest fee rate. “Transações acima dele” does not say what puts those transactions above the floor.  
  Proposed fix: Quando a taxa por byte virtual fica no piso (a menor taxa por byte virtual observada), quanto espaço de bloco fica sem uso e o que oferecem as transações cuja taxa por byte virtual está acima desse piso?
- **F17** (critical, segment 124): The title “In 2014–25, big coins were spent more, but less so lately” has no Portuguese translation. The study finding and its qualification are therefore missing from the Portuguese title.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [Em 2014–25, as moedas de bitcoin de maior valor foram gastas com mais frequência, mas a diferença diminuiu mais recentemente.]
- **F18** (critical, segment 126): “Giro em valor e em quantidade” does not identify what is counted. “Quantidade” can mean an amount of bitcoin, which would erase the distinction between value turnover and turnover by number of outputs.  
  Proposed fix: giro por valor e por número de saídas; idade média das saídas no momento em que foram gastas
- **F19** (major, segment 141): “Bloco que gasta” and “bloco que cria” make the blocks the agents. The calculation uses the heights of the blocks in which each output was spent and created.  
  Proposed fix: soma, para essas saídas gastas, de (altura do bloco em que cada saída foi gasta − altura do bloco em que foi criada)
- **F20** (major, segment 151): “Quando as moedas pequenas são gastas” can make the second clause a timing condition. The question contrasts less bitcoin spent overall with more frequent spending of small coins.  
  Proposed fix: <strong>A pergunta.</strong> Por que menos bitcoin é gasto a cada ano, embora as moedas de bitcoin de menor valor sejam gastas com mais frequência?
- **F21** (critical, segment 152): “Ponderada por valor (sats) e por quantidade” can be read as a single measure with two weights, and “quantidade” leaves open whether the second weight is an amount of bitcoin or a count of outputs.  
  Proposed fix: velocidade anual de gasto calculada de duas formas: ponderada pelo valor (em sats) e ponderada pelo número de saídas
- **F22** (major, segment 167): “Décadas de sats de 0 a 2” uses the ordinary Portuguese word for periods of ten years where the numbers label value bands by powers of ten.  
  Proposed fix: abaixo de 1.000 sats (0-2: faixas de ordem de grandeza 0 a 2, em sats)
- **F23** (major, segment 177): “Gastos feitos em 2009” reads as expenditures, not on-chain movements deducted from the aggregate. “Corrigido no carregamento” describes when a correction happened rather than identifying it as a correction by the data-loading routine.  
  Proposed fix: <b>Como este arquivo difere:</b> O mesmo agregado, construído a partir dos mesmos arquivos por faixa, com a dedução das movimentações de saídas ocorridas em 2009. As mesmas colunas; 3.499 linhas (uma linha do primeiro trimestre de 2010 existia apenas por causa do erro). Os seus estoques não ultrapassam mais a emissão programada. &quot;Corrigido pela rotina de carregamento&quot; significa só isso: a reconciliação, no nível do nó, dos limites de trimestre, das saídas anteriores e do instantâneo completo (veja Validation) ainda está pendente.
- **F24** (major, segment 190): “Décadas de sats de 0 a 2” uses the ordinary Portuguese word for periods of ten years where the numbers label value bands by powers of ten.  
  Proposed fix: abaixo de 1.000 sats (0-2: faixas de ordem de grandeza 0 a 2, em sats)
- **F25** (major, segment 200): In “quando elas se movem,” the pronoun can point to “transações” or “moedas,” both feminine plural in Portuguese. The English asks about fee conditions when the coins move.  
  Proposed fix: Que tipos de transações gastam moedas de bitcoin de menor valor com mais frequência do que antes, e as condições das taxas mudam quando essas moedas são movimentadas?
- **F26** (critical, segment 205): “Proporção redonda em dólares” makes the proportion itself sound round, and “proporção que são múltiplos” does not identify what is a multiple. Both proportions are based on the values of outputs. The first use of “coinbase” is also left unexplained.  
  Proposed fix: <strong>O que é medido.</strong> saídas de transação de 1.000 sats ou mais (excluídas as saídas OP_RETURN e as da transação coinbase, a primeira transação do bloco, usada para registrar a recompensa da mineração); proporção de saídas com valores redondos em dólares, descontada a parcela esperada por acaso, e proporção de saídas com valores múltiplos de 10.000 ou de 1.000 sats
- **F27** (major, segment 218): “Maior unidade redonda de bitcoin” does not clearly say that the output value must be an exact multiple of the stated unit and of no larger unit in the list.  
  Proposed fix: saídas cujo valor é múltiplo dessa unidade em sats, mas não de nenhuma unidade maior da lista (1.000; 10.000; 100.000; 1.000.000; 10.000.000; 100.000.000). As colunas são mutuamente exclusivas: cada saída é contada uma única vez, na maior unidade da qual seu valor é múltiplo.
- **F28** (major, segment 220): “Maior unidade redonda de bitcoin” does not clearly say that the output value must be an exact multiple of the stated unit and of no larger unit in the list.  
  Proposed fix: saídas cujo valor é múltiplo dessa unidade em sats, mas não de nenhuma unidade maior da lista (1.000; 10.000; 100.000; 1.000.000; 10.000.000; 100.000.000). As colunas são mutuamente exclusivas: cada saída é contada uma única vez, na maior unidade da qual seu valor é múltiplo.
- **F29** (major, segment 222): “Maior unidade redonda de bitcoin” does not clearly say that the output value must be an exact multiple of the stated unit and of no larger unit in the list.  
  Proposed fix: saídas cujo valor é múltiplo dessa unidade em sats, mas não de nenhuma unidade maior da lista (1.000; 10.000; 100.000; 1.000.000; 10.000.000; 100.000.000). As colunas são mutuamente exclusivas: cada saída é contada uma única vez, na maior unidade da qual seu valor é múltiplo.
- **F30** (major, segment 224): “Maior unidade redonda de bitcoin” does not clearly say that the output value must be an exact multiple of the stated unit and of no larger unit in the list.  
  Proposed fix: saídas cujo valor é múltiplo dessa unidade em sats, mas não de nenhuma unidade maior da lista (1.000; 10.000; 100.000; 1.000.000; 10.000.000; 100.000.000). As colunas são mutuamente exclusivas: cada saída é contada uma única vez, na maior unidade da qual seu valor é múltiplo.
- **F31** (major, segment 226): “Maior unidade redonda de bitcoin” does not clearly say that the output value must be an exact multiple of the stated unit and of no larger unit in the list.  
  Proposed fix: saídas cujo valor é múltiplo dessa unidade em sats, mas não de nenhuma unidade maior da lista (1.000; 10.000; 100.000; 1.000.000; 10.000.000; 100.000.000). As colunas são mutuamente exclusivas: cada saída é contada uma única vez, na maior unidade da qual seu valor é múltiplo.
- **F32** (major, segment 228): “Maior unidade redonda de bitcoin” does not clearly say that the output value must be an exact multiple of the stated unit and of no larger unit in the list.  
  Proposed fix: saídas cujo valor é múltiplo dessa unidade em sats, mas não de nenhuma unidade maior da lista (1.000; 10.000; 100.000; 1.000.000; 10.000.000; 100.000.000). As colunas são mutuamente exclusivas: cada saída é contada uma única vez, na maior unidade da qual seu valor é múltiplo.
- **F33** (critical, segment 232): “Proporção líquida em dólares” makes the result sound like a share measured in dollars. The formula gives a chance-adjusted share of outputs near round dollar amounts.  
  Proposed fix: saídas nas faixas de referência a 3–5% de distância desses níveis (cerca de duas vezes mais largas), usadas para descontar a parcela esperada por acaso: proporção corrigida de saídas próximas de valores redondos em dólares = (usd_near − usd_bg / 2) / n
- **F34** (major, segment 236): “Um teste [...] que escala com o valor” is a literal rendering that does not clearly tell students what changes with the amount: the rounding criterion.  
  Proposed fix: Um teste de arredondamento em bitcoin cujo critério varia de acordo com o valor da saída leva à mesma conclusão?

## Could not verify

- Segment 177: The destination heading for “Validation” was not supplied, so I could not verify whether this is the exact heading used in the Portuguese cross-reference.
- Segments 218, 220, 222, 224, 226 and 228: The English ends mid-identifier at “adds bt”. The rest of the rule for multiples of 1,000 sats cannot be checked from the supplied text.

## Minimal-diff review, 2026-12-28

Segments [2, 6, 9, 10, 11, 12, 13, 19, 21, 25, 27, 31, 33, 35, 39, 41, 45, 47, 49, 53, 55, 65, 68, 69, 73, 97, 154, 155, 178, 180, 182, 184, 185, 187, 188, 189, 204, 210, 214, 215, 230, 240, 253, 263, 267, 268, 295] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The changed segments need corrections to a study title and its date range, several measurement definitions, and wording that obscures what is being compared or counted.

- **F35** (major, segment 2): “Dados ... cada um” can make the question sound like it belongs to each data point rather than each dataset. “Colunas explicadas” also drops the explicit promise that every column is explained.  
  Proposed fix: Conjuntos de dados gratuitos sobre a economia do Bitcoin, sob CC0, para aulas de economia e estatística: cada conjunto traz sua pergunta, uma explicação de cada coluna e código em Python e R.
- **F36** (major, segment 9): The linked study title replaces the English title instead of retaining it with a bracketed translation. “Moedas minúsculas” suggests physically tiny coins rather than separate pieces of bitcoin with very low value, and “As novas assinaturas” suggests a specific set of new signatures.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [Novas assinaturas do Bitcoin custariam mais do que o valor contido em moedas de bitcoin de valor muito baixo? Aqui, uma moeda é uma porção individual de bitcoin.]
- **F37** (major, segment 10): “As novas assinaturas” makes the hypothetical signatures sound like a specific set already identified, while “uma moeda pequena” can mean a physically small coin rather than a low-value piece of bitcoin.  
  Proposed fix: <strong>A pergunta.</strong> Novas assinaturas do Bitcoin fariam com que acrescentar uma moeda de bitcoin de baixo valor a uma transação custasse mais do que o valor contido nela?
- **F38** (major, segment 11): “Cada uma avaliada com uma taxa fixa por mais uma entrada” can be read as valuing the coin itself using a fee. The fee is used to price the cost of adding one input. “Não gastas” also needs the on-chain meaning made clear at its first supplied prose use.  
  Proposed fix: <strong>O que é medido.</strong> Moedas (saídas de transação ainda não gastas, ou seja, ainda não usadas como entradas em outra transação) por tipo de saída e faixa de valor, com o custo de acrescentar mais uma entrada calculado para cada moeda com base em uma taxa fixa; valores registrados das saídas por formato e faixa
- **F39** (major, segment 69): “Como um custo único” can suggest a single combined charge. The question asks for a nonrecurring cost calculated separately for each coin.  
  Proposed fix: Quanto custaria migrar as moedas antigas de bitcoin para novas assinaturas, calculando por moeda um custo que não se repete?
- **F40** (major, segment 97): “Faixa de tamanho da moeda” can be read as a size in bytes in a description of transaction inputs. The band is based on the coin’s value.  
  Proposed fix: por faixa de valor da moeda e por período
- **F41** (major, segment 155): “Percentis calculados sobre o peso do bloco” does not make clear that weight is used to calculate percentiles of fee rates within the block, rather than being the quantity whose percentiles are taken.  
  Proposed fix: (sats por byte virtual, percentis ponderados pelo peso das transações no bloco, excluída a transação coinbase)
- **F42** (major, segment 184): “Se testarmos” turns the specified 2027 test into a question conditional on whether the test is run. “Os blocos chegam mais devagar” can also suggest slower propagation rather than longer intervals between blocks.  
  Proposed fix: No teste com os períodos de 2027, que ninguém viu ainda, as taxas ainda sobem quando os blocos chegam com intervalos maiores?
- **F43** (critical, segment 187): The Portuguese title omits “In 2014–25,” so when read on its own it presents the finding without the period it covers.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [Em 2014–25, as moedas grandes de bitcoin foram gastas com mais frequência, mas a diferença diminuiu nos últimos anos]
- **F44** (major, segment 210): “A quantia mantida em moedas” suggests bitcoin being deliberately kept in those coins. The question concerns the quantity of bitcoin those coins contained, not anyone’s holding decision.  
  Proposed fix: Por que a quantidade de bitcoin contida em moedas de 0,001 a 1 BTC cresceu tanto entre 2016 e 2025?
- **F45** (major, segment 214): “Com mais frequência para a sua idade” obscures that the comparison takes the coins’ age into account. “Moedas pequenas” also leaves the reader to infer that size refers to bitcoin value.  
  Proposed fix: <strong>A pergunta.</strong> Gasta-se menos do bitcoin existente do que antes. Então por que as moedas de bitcoin de baixo valor são gastas com mais frequência quando se leva em conta a idade delas?
- **F46** (critical, segment 230): “Potências de dez de sats, de 0 a 2” can be read as the individual values 1, 10 and 100 sats. The codes identify ranges by order of magnitude.  
  Proposed fix: abaixo de 1.000 sats (0-2: faixas por ordem de grandeza em sats, de 0 a 2)
- **F47** (major, segment 240): “Com as saídas gastas em 2009 deduzidas” can imply that the outputs themselves were removed from the aggregate. The correction described in English deducts the spending activity in 2009.  
  Proposed fix: O mesmo agregado, construído a partir dos mesmos arquivos por faixa, mas descontando as movimentações de saídas ocorridas em 2009.
- **F48** (critical, segment 253): “Potências de dez de sats, de 0 a 2” can be read as the individual values 1, 10 and 100 sats. The codes identify ranges by order of magnitude.  
  Proposed fix: abaixo de 1.000 sats (0-2: faixas por ordem de grandeza em sats, de 0 a 2)
- **F49** (major, segment 263): “Condições de taxa” is unclear in Brazilian Portuguese, and “essas moedas se movem” obscures that the question refers to coins being moved in transactions.  
  Proposed fix: Que tipos de transações gastam moedas de bitcoin de baixo valor com mais frequência do que antes, e o cenário das taxas muda quando essas moedas são movidas?
- **F50** (critical, segment 268): “Não coinbase” leaves the sample exclusion unclear: it applies to outputs in a coinbase transaction, not to a separate output type called “coinbase.”  
  Proposed fix: saídas de transação de 1.000 sats ou mais, que não sejam OP_RETURN nem estejam em uma transação coinbase
- **F51** (critical, segment 295): “Cerca de duas vezes mais largas” can be read as 200% wider. The English gives a total width of about twice that of the comparison bands.  
  Proposed fix: saídas nas faixas de referência a 3–5% de distância desses níveis (com cerca do dobro da largura), usadas para descontar o que se esperaria por acaso: proporção líquida de saídas com valor próximo de um valor redondo em dólares = (usd_near − usd_bg / 2) / n

## Minimal-diff review, 2026-12-28

Segments [70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 70 is faithful enough to publish as a labelled translation.

None.

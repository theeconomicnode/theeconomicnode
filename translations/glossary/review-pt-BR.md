# Translation review: /pt/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5d94059c3f87e557a3a70a63c797a21c8bc3e270c583f25b09a65fa1a024b599`; 37689 tokens in, 12717 out; about $0.20.

## Verdict

Publish as a labelled translation only after the fixes below. The translation drops the study period from five linked titles, obscures parts of several measurement definitions, and changes numeric notation inside code that must be preserved.

## Findings

- **F1** (major, segment 2): In this standalone description, “palavras-chave” suggests search or indexing keywords. The English means the key terms the glossary defines.  
  Proposed fix: O que significam as medidas e os principais termos que usamos ao estudar o Bitcoin, em linguagem simples, como fazemos cada contagem, quais são as limitações e como citar cada definição.
- **F2** (major, segment 8): The first visible use of “Gasto” has no gloss, so readers can take the category to mean purchases or payments rather than movements of bitcoin.  
  Proposed fix: Replace the spending button label “Gasto” with “Gasto (movimentação de bitcoin, não necessariamente pagamento)”, preserving the tags and attributes.
- **F3** (major, segment 17): “Coerentes com os dados” replaces the fixed statistical qualifier “compatíveis com os dados”, which expresses compatibility rather than agreement.  
  Proposed fix: Em nossos estudos, é a faixa de valores compatíveis com os dados, obtida por reamostragem de trechos do histórico. Isso não significa que haja 95% de chance de o valor verdadeiro estar nessa faixa.
- **F4** (major, segment 28): “Moedas” first appears without saying that each is a separate piece of bitcoin. “Mais moedas antigas não pareçam menos gasto” also obscures the point: a larger share of older coins can make the spending rate look lower.  
  Proposed fix: Uma forma de comparar o gasto entre anos em condições equivalentes. A proporção de moedas de bitcoin antigas e recentes é mantida constante, para que uma proporção maior de moedas antigas não dê a impressão de uma taxa de gasto menor. Cada moeda é uma porção separada de bitcoin, de qualquer valor.
- **F5** (major, segment 30): “Mistura fixa” gives the same measure a different name from “composição fixa” in segments 193 and 198, obscuring the connection between the entries.  
  Proposed fix: Dividimos as moedas em faixas de idade e usamos 2013–16 como base. «Só envelhecimento» é o gasto que veríamos se cada faixa mantivesse sua taxa de 2013–16 enquanto a composição por idade mudava. «Composição fixa» usa as taxas observadas com a composição por idade de 2013–16. O que sobra é o resíduo.
- **F6** (critical, segment 45): “Datou cada saída no início de sua faixa” can mean the dating happened at the start of the range, rather than that the range’s start was assigned as the date. “Logo depois dele” can refer to the quarter rather than explicitly to its starting boundary.  
  Proposed fix: A primeira varredura &quot;atribuiu a cada saída a data do início da sua faixa de 1.000 blocos (a faixa que abrangia a virada do trimestre incluía no estoque inicial desse trimestre as saídas criadas logo após o início do trimestre)&quot;. Já a versão publicada divide cada faixa exatamente no início de cada trimestre.
- **F7** (major, segment 96): “Uma moeda é consumida por inteiro” can suggest that its bitcoin is destroyed. The English says the whole coin is used, with the remainder returned in a new coin.  
  Proposed fix: A parte de um pagamento que volta para o remetente. Uma moeda é usada por inteiro: se o pagamento for menor que o valor contido na moeda, o restante volta como uma nova moeda.
- **F8** (critical, segment 102): “Ao longo desses anos” omits 2014–25 from the Portuguese title and relies on the English title for the period. “Mas menos recentemente” can refer to how recently the coins were spent rather than to the narrowing difference.  
  Proposed fix: Keep the English link unchanged and replace the bracketed title with “[Em 2014–25, as moedas de bitcoin de maior valor foram gastas com mais frequência que as menores, mas a diferença diminuiu mais recentemente]”.
- **F9** (critical, segment 108): “A resposta saiu no mesmo ano de antes” sounds as if the answer was published in the same year. C1 means the new count identified the same crossover year.  
  Proposed fix: C1 significa que a nova contagem apontou o mesmo ano de cruzamento que a anterior.
- **F10** (critical, segment 110): “À frente em dólares” can mean ahead by an amount measured in dollars. The classification instead hinges on whether the dollar side is ahead. “Mais cedo” and “mais tarde” should also clearly refer to earlier and later crossover years.  
  Proposed fix: Da &quot;Regra para a página&quot; da emenda ao protocolo: &quot;C1: Y_calm é igual a Y_frozen&quot; significa &quot;O ano de cruzamento pode ser apresentado como confirmado na análise dos dias calmos&quot;. Y_frozen é o ano de cruzamento indicado pelos testes congelados; Y_calm é o primeiro ano a partir do qual, nos dias calmos, o dólar fica à frente em todos os anos posteriores. As outras classes são C2 (ano de cruzamento anterior nos dias calmos), C3 (ano posterior ou nenhum cruzamento nos dias calmos) e C4 (ano de cruzamento não identificável).
- **F11** (major, segment 115): The heading “Moeda (saída)” leaves “moeda” open to the everyday reading of a currency or a physical coin.  
  Proposed fix: Moeda de bitcoin (saída)<a class="perm" href="#coin" aria-label="Link to Coin (output)">#</a>
- **F12** (major, segment 116): “Link para Moeda (saída)” repeats the ambiguous bare “Moeda” instead of identifying the Bitcoin term in the link destination.  
  Proposed fix: Link para Moeda de bitcoin (saída)
- **F13** (major, segment 118): “Uma quantidade única de bitcoin” can mean an amount with a unique value. “A single amount” means one distinct piece, not a value no other coin can have.  
  Proposed fix: Uma porção separada de bitcoin criada por uma transação. Essa moeda é gasta por inteiro, nunca em parte. Uma carteira costuma conter várias moedas.
- **F14** (major, segment 120): “A consome” can suggest destruction rather than use of the output. This segment also introduces “sats” without defining the unit.  
  Proposed fix: Replace “sempre que uma transação a consome” with “sempre que uma transação a usa por inteiro”. Replace the last sentence with “Moedas de menos de 1.000 sats ficam de fora de nossos estudos. Um sat é um cem milionésimo de bitcoin.”
- **F15** (major, segment 122): “Medimos moedas sendo consumidas” can be read as measuring bitcoin destroyed, rather than coins used up as outputs.  
  Proposed fix: Moedas não são pessoas. Medimos o uso dessas moedas por inteiro, não as compras ou vendas das pessoas.
- **F16** (major, segment 127): “Classe de tamanho da moeda (dólares)” can be read as a classification of a currency or a dollar denomination. It classifies individual pieces of bitcoin by their dollar value.  
  Proposed fix: Classe de tamanho de uma moeda de bitcoin (em dólares)<a class="perm" href="#size-class-coin" aria-label="Link to Coin size class (dollars)">#</a>
- **F17** (major, segment 128): “Link para Classe de tamanho da moeda (dólares)” carries the same currency ambiguity into the accessible link label.  
  Proposed fix: Link para Classe de tamanho de uma moeda de bitcoin (em dólares)
- **F18** (critical, segment 134): The inline formula changes numeric literals inside code: “100.000.000” and “10.000” replace “100,000,000” and “10,000”. The code must remain verbatim, not use localized separators.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F19** (critical, segment 146): “Ao lado do principal” drops the protocol’s explicit reference to the headline, making it unclear where the qualifying 1,000-sat result must appear.  
  Proposed fix: Replace “o resultado de 1.000 sats é apresentado ao lado do principal” with “o resultado de 1.000 sats é apresentado junto ao título”.
- **F20** (major, segment 148): “A página lê a classe” is a literal calque that obscures how the study treats this classification. This sentence states the distinction between a pre-specified check and a held-out confirmation.  
  Proposed fix: Nesse estudo, os dados já haviam sido explorados. Por isso, a página interpreta a classificação como uma verificação pré-especificada (em dados já explorados), não como uma confirmação com dados reservados.
- **F21** (critical, segment 164): “Ao longo desses anos” omits 2014–25 from the Portuguese title, and “mas menos recentemente” does not clearly say the difference narrowed.  
  Proposed fix: Keep the English link unchanged and replace the bracketed title with “[Em 2014–25, as moedas de bitcoin de maior valor foram gastas com mais frequência que as menores, mas a diferença diminuiu mais recentemente]”.
- **F22** (major, segment 186): “Como uma proporção” can suggest a share of the total. The measure is a fee per unit of block space, for which the glossary specifies “taxa por byte”.  
  Proposed fix: Medimos a taxa por byte: quantos sats foram pagos por cada unidade de espaço de bloco ocupada pela transação (sats por byte virtual).
- **F23** (major, segment 196): In “Com que frequência o bitcoin foi gasto, calculado como se”, the masculine “calculado” makes it unclear that the frequency, not the bitcoin or its amount, is what was calculated.  
  Proposed fix: A frequência com que o bitcoin foi gasto, calculada como se as proporções de moedas antigas e novas tivessem permanecido iguais às de 2013–16.
- **F24** (major, segment 198): “Uma taxa (hazard) é a taxa de gasto” reads as a definition of any rate, while the English defines the particular rate called a hazard. The quoted “taxas” are spending rates by age band, not unspecified rates.  
  Proposed fix: Use “taxas de gasto deste trimestre” and “taxas de gasto do período-base H” in the quoted phrases. End with “Aqui, hazard é a taxa de gasto de uma faixa de idade.”
- **F25** (critical, segment 210): “O plano existia até aquela data” can mean the plan existed until then and possibly stopped existing. The timestamp instead shows the plan was already in existence by that date.  
  Proposed fix: Quando possível, registramos também uma prova do plano no registro público do Bitcoin. Esse carimbo de tempo mostra que, naquela data, o plano já existia.
- **F26** (major, segment 223): “Menos uma reta traçada pelos cinco dias anteriores” reads as subtracting a line rather than the value projected by the line. “O mesmo valor” then leaves the mid-period comparison unclear.  
  Proposed fix: O logaritmo natural do tempo que os últimos 144 blocos levaram, menos o valor projetado por uma reta ajustada aos dados dos cinco dias anteriores. Subtraímos também a diferença calculada da mesma forma para um dia no meio do período, para verificar se o resultado poderia ser fruto do acaso.
- **F27** (major, segment 235): “Quanto mais tarde do que esperaríamos estava o horário do último bloco” is a calque that also leaves room to read this as the block’s actual arrival time. The English refers to the time written on the block.  
  Proposed fix: Em quanto o horário registrado no último bloco de um período de duas semanas era posterior ao que esperaríamos.
- **F28** (major, segment 247): “Nulos com taxa pareada” reads like null results or invalid rates, rather than comparison currencies constructed from proportional exchange rates.  
  Proposed fix: Controles com taxas de câmbio proporcionais (moedas placebo)<a class="perm" href="#matched-rate-nulls" aria-label="Link to Matched-rate nulls (placebo currencies)">#</a>
- **F29** (major, segment 248): “Link para Nulos com taxa pareada” repeats the misleading name in the destination label.  
  Proposed fix: Link para Controles com taxas de câmbio proporcionais (moedas placebo)
- **F30** (major, segment 252): “Nulos”, “a taxa da própria moeda” and “nenhum número redondo caia perto de outro” obscure what the comparison controls are, which rate is multiplied, and that the condition applies after conversion.  
  Proposed fix: Do protocolo: &quot;seus 16 controles com taxas de câmbio proporcionais (a taxa de câmbio da própria moeda × constantes fixas escolhidas para que nenhum número redondo, após a conversão, fique perto de outro número redondo)&quot;. O excesso de valores redondos de uma moeda é comparado com a mesma medida calculada para cada um dos seus 16 controles.
- **F31** (major, segment 256): “Cinquenta dólares” spells out a figure that must stay in digits in the translated title. The unchanged English link does not supply the figure in the Portuguese text when reused on its own.  
  Proposed fix: Keep the English link unchanged and replace the bracketed title with “[Os valores registrados no Bitcoin correspondem a valores redondos em dólares, como US$ 50?]”.
- **F32** (major, segment 262): “Quantos dias [...] as moedas existiam quando foram gastas” does not naturally convey elapsed age at the time of spending.  
  Proposed fix: O número médio de dias entre a criação das moedas e o momento em que foram gastas.
- **F33** (critical, segment 270): “Ao longo desses anos” omits 2014–25 from the Portuguese title, and “mas menos recentemente” does not clearly say the difference narrowed.  
  Proposed fix: Keep the English link unchanged and replace the bracketed title with “[Em 2014–25, as moedas de bitcoin de maior valor foram gastas com mais frequência que as menores, mas a diferença diminuiu mais recentemente]”.
- **F34** (major, segment 278): “Os horários escritos neles, somados entre todos os mineradores” suggests that the timestamps themselves are added together. The point is that the studies measure blocks across all miners as a group.  
  Proposed fix: Vemos os blocos, não as pessoas por trás deles. Para o conjunto de todos os mineradores, nossos estudos de mineração medem o ritmo de chegada dos blocos e analisam os horários registrados neles.
- **F35** (critical, segment 305): The code changes the divisor notation from “1,000” to “1.000”. Inline code must remain verbatim.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F36** (major, segment 307): “Passam [...] no degrau” does not make clear to a Portuguese reader that the comparison is with the criterion based on multiples of 10,000 sats.  
  Proposed fix: Mais moedas atendem a esse critério por acaso do que ao critério de múltiplos de 10.000 sats, e não há correção pelo acaso.
- **F37** (critical, segment 315): “Valor redondo de 10.000 sats” can mean that the coin has exactly 10,000 sats. The denominator for rounding is a step: every exact multiple qualifies.  
  Proposed fix: A proporção de moedas cujo valor é um múltiplo exato de 10.000 sats, como 50.000 ou 120.000 sats. Um sat é um cem milionésimo de bitcoin.
- **F38** (critical, segment 319): The code changes the divisor notation from “10,000” to “10.000”. Inline code must remain verbatim.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F39** (critical, segment 344): “Uma parte em cem milhões de um bitcoin” makes the denominator unclear and omits the glossary’s fixed wording for the unit.  
  Proposed fix: A pequena unidade do bitcoin: um sat é um cem milionésimo de bitcoin.
- **F40** (critical, segment 372): “Ao longo desses anos” omits 2014–25 from the Portuguese title, and “mas menos recentemente” does not clearly say the difference narrowed.  
  Proposed fix: Keep the English link unchanged and replace the bracketed title with “[Em 2014–25, as moedas de bitcoin de maior valor foram gastas com mais frequência que as menores, mas a diferença diminuiu mais recentemente]”.
- **F41** (major, segment 382): “Os declaram o limite” is malformed and obscures the disclosure that some older protocols state the threshold after the fact and acknowledge doing so.  
  Proposed fix: O limite reflete um julgamento sobre o que importa. Alguns protocolos mais antigos declaram o limite depois do fato e deixam isso explícito.
- **F42** (major, segment 387): The heading “moedas existentes” can be read as existing currencies rather than existing pieces of bitcoin.  
  Proposed fix: Taxa de gasto por contagem (moedas de bitcoin existentes)<a class="perm" href="#count-spending-rate" aria-label="Link to Spending rate by count (existing coins)">#</a>
- **F43** (major, segment 388): The accessible label “moedas existentes” repeats the ambiguity in the heading.  
  Proposed fix: Link para Taxa de gasto por contagem (moedas de bitcoin existentes)
- **F44** (major, segment 396): “Moeda inicial, não gastos repetidos” fails to name the starting stock clearly and can make “gastos repetidos” sound like repeated purchases.  
  Proposed fix: Cada moeda só pode ser gasta uma vez. A taxa é calculada por moeda existente no início do trimestre e não mede usos repetidos da mesma moeda. Moedas criadas e gastas dentro do trimestre ficam de fora.
- **F45** (major, segment 401): The heading “moedas existentes” can be read as existing currencies rather than existing pieces of bitcoin.  
  Proposed fix: Taxa de gasto por valor (moedas de bitcoin existentes)<a class="perm" href="#value-spending-rate" aria-label="Link to Spending rate by value (existing coins)">#</a>
- **F46** (major, segment 402): The accessible label “moedas existentes” repeats the ambiguity in the heading.  
  Proposed fix: Link para Taxa de gasto por valor (moedas de bitcoin existentes)
- **F47** (major, segment 415): “Não resolvido” replaces the fixed result label “em aberto”, which readers need to recognize across studies.  
  Proposed fix: Sustentado, em aberto e descartado<a class="perm" href="#supported-unresolved" aria-label="Link to Supported, unresolved and ruled out">#</a>
- **F48** (major, segment 416): “Não resolvido” repeats the wrong result label in the accessible link text.  
  Proposed fix: Link para Sustentado, em aberto e descartado
- **F49** (major, segment 420): “Passou na regra” obscures that the result met a criterion set before the run. “Não resolvido” does not use the glossary’s name for the outcome.  
  Proposed fix: Sustentado: o resultado atendeu à regra que registramos por escrito antes da execução. Em aberto: a faixa era ampla demais ou cruzava o limite, de modo que os dados não permitiram chegar a uma conclusão. Descartado: toda a faixa ficou abaixo do menor efeito que importa.
- **F50** (major, segment 422): “Não resolvido” again replaces “em aberto” in the sentence explaining why that result label does not mean there was no effect.  
  Proposed fix: «Em aberto» não significa «sem efeito». Significa que não foi possível chegar a uma conclusão.
- **F51** (major, segment 433): “Livro-razão” departs from the fixed term “registro contábil”. “Emergência e coordenação” can be read as emergency response, not the emergence of order, and “trade-offs embutidos” leaves the economic constraint unexplained in Portuguese.  
  Proposed fix: Use &quot;O que as moedas, os valores e os horários registrados no registro contábil podem mostrar sobre poupar, gastar e definir preços.&quot; For Restrições econômicas, use &quot;Custos, limites e situações em que ganhar de um lado implica perder de outro, inerentes ao sistema.&quot; Replace “Emergência e coordenação” with “Ordem emergente e coordenação”.
- **F52** (major, segment 440): “Taxa típica por unidade de espaço” could describe a generic space charge. The glossary’s “taxa por byte” identifies the Bitcoin fee measure and its unit in the heading itself.  
  Proposed fix: Taxa típica por byte em um período<a class="perm" href="#fee-rate-percentile" aria-label="Link to Typical fee rate in a period">#</a>
- **F53** (major, segment 441): “Taxa típica por unidade de espaço” repeats the unspecified unit in the accessible link label.  
  Proposed fix: Link para Taxa típica por byte em um período
- **F54** (major, segment 445): “Taxa por unidade de espaço” followed by bare “taxas” blurs the distinction between a fee per byte and a total fee. This is the operational definition of the former.  
  Proposed fix: Para um período de dificuldade e um percentil (10º, 50º ou 90º): a mediana, entre os blocos do período com pelo menos duas transações, das taxas por byte de cada bloco nesse percentil. As taxas por byte são expressas em sats por byte virtual, uma unidade de espaço de bloco.
- **F55** (major, segment 449): “Taxas por unidade de espaço oferecidas” does not use the fixed name for the measure in the sentence distinguishing it from the total paid.  
  Proposed fix: Mostra as taxas por byte oferecidas pelo espaço no bloco, não o valor total pago por um usuário. Os percentis contam transações, não o tamanho delas.
- **F56** (major, segment 458): “Gastou dez vezes o que contém” makes a size band sound like a spender. The example compares an amount moved with the amount of bitcoin in the band.  
  Proposed fix: A quantidade de bitcoin gasta em um ano a partir de moedas de uma faixa de tamanho, dividida pela quantidade de bitcoin contida nessa faixa. Um giro de 10 significa que a quantidade gasta foi dez vezes a quantidade de referência da faixa.
- **F57** (major, segment 460): “A faixa gastou [...] dez vezes suas posses médias” treats a statistical category as an owner that spends. The measure compares the sats moved with the band’s average daily stock.  
  Proposed fix: Os sats gastos em um ano a partir de moedas da faixa, divididos pela quantidade média diária de sats nessa faixa. Um giro de 10 significa que a quantidade gasta foi dez vezes essa média. Isso não significa que cada moeda foi movimentada dez vezes.
- **F58** (critical, segment 466): “Ao longo desses anos” omits 2014–25 from the Portuguese title, and “mas menos recentemente” does not clearly say the difference narrowed.  
  Proposed fix: Keep the English link unchanged and replace the bracketed title with “[Em 2014–25, as moedas de bitcoin de maior valor foram gastas com mais frequência que as menores, mas a diferença diminuiu mais recentemente]”.
- **F59** (major, segment 475): “Os valores que as transações [...] consomem” can suggest that the bitcoin value is destroyed. The record shows coins being used up as outputs, not value disappearing.  
  Proposed fix: As carteiras não aparecem no registro do Bitcoin. Vemos apenas as moedas que as transações criam ou usam por inteiro e os valores dessas moedas.

## Could not verify

- Whether the quoted section heading and result labels in segment 291 match the wording on the Portuguese study pages exactly; those pages were not supplied.
- Whether the separately translated accessibility labels are substituted for the English aria-label values in the rendered HTML.

## Minimal-diff review, 2026-12-28

Segments [11, 193, 194, 195, 196, 198, 200, 202, 204, 206, 312, 313, 314, 315, 317, 319, 321, 323, 325, 326, 327, 328, 329, 331, 333, 335, 339, 393, 394, 395, 396, 398, 400, 402, 404, 406, 410, 419, 420, 421, 422, 424, 426, 428, 430, 432, 445, 446, 447, 448, 450, 452, 454, 458, 527, 533] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The translation needs to distinguish coin counts, bitcoin value, fees, and fee rates more clearly. Several definitions also change a comparison or limitation, and two study references omit the required English titles.

- **F60** (major, segment 193): “Parcela detida” does not identify the denominator as a share of the total bitcoin value, and “tamanho de moeda” can refer to currency or physical size. The heading must identify the coins as pieces of bitcoin.  
  Proposed fix: Razão entre a parcela das taxas e a parcela do total de bitcoin, por faixa de valor das moedas de bitcoin<a class="perm" href="#fee-share-to-held-share-ratio" aria-label="Link to Fee share to held share, by coin size">#</a>
- **F61** (major, segment 194): The link label repeats the unexplained “parcela detida” and “tamanho de moeda” and must match the corrected heading.  
  Proposed fix: Link para Razão entre a parcela das taxas e a parcela do total de bitcoin, por faixa de valor das moedas de bitcoin
- **F62** (critical, segment 196): “Seria de esperar” is stronger than “you might expect.” “1 em cada 100 das taxas” can mean a count of fees, and “100 vezes mais” can be read as an increase rather than as exactly 100 times the expected share.  
  Proposed fix: Se um grupo de moedas de bitcoin contém 1 de cada 100 unidades de bitcoin, poderíamos esperar que a ele correspondesse 1 de cada 100 unidades do valor total das taxas. Este número indica a razão entre a parcela observada e a esperada: 100 significa que a parcela observada foi 100 vezes a esperada.
- **F63** (major, segment 200): The literal inline formula was localized, including “0.01 BTC” as “0,01 BTC.” The formula must be preserved as supplied.  
  Proposed fix: <code class="f">R = (fees assigned to coins under 0.01 BTC ÷ all fees) ÷ (time-weighted value held in coins under 0.01 BTC ÷ all value held)</code>
- **F64** (critical, segment 202): “Conta moedas paradas” explicitly makes the holding side a count of coins, but it measures bitcoin value. “Conta gastos” also suggests expenditures rather than the movements used to assign fees.  
  Proposed fix: Uma moeda de bitcoin não é um proprietário, e a taxa pertence à transação. O lado das taxas considera as movimentações das moedas, enquanto o outro lado considera o valor em bitcoin contido nas moedas ainda não gastas. Por isso, a razão não indica quanto cada pessoa pagou em taxas.
- **F65** (major, segment 204): The citation replaces the study’s English title instead of retaining it with a translation in brackets. “Carregam muito mais taxas do que valor” also obscures that the comparison is between two shares.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [Às moedas de bitcoin de baixo valor corresponde uma parcela muito maior das taxas do que do valor total]
- **F66** (major, segment 312): “Proporção multisig revelada” makes the proportion sound like what was revealed. The revealed object is the rule naming several keys. The heading also leaves “multisig” unexplained and does not identify the coins as bitcoin.  
  Proposed fix: Por faixa de valor das moedas de bitcoin: proporção em que se revelou uma regra de assinatura com várias chaves<a class="perm" href="#revealed-multisig-share" aria-label="Link to Revealed multisig share, by coin size">#</a>
- **F67** (major, segment 313): The link label repeats “Proporção multisig revelada,” which obscures what was revealed and leaves the subject unstated.  
  Proposed fix: Link para Por faixa de valor das moedas de bitcoin: proporção em que se revelou uma regra de assinatura com várias chaves
- **F68** (major, segment 314): The category label “Gasto” reads as an expenditure rather than movement of coins on the blockchain.  
  Proposed fix: Movimentação de moedas de bitcoin · Registro <a href="/methods/measures/#revealed-multisig-share-by-coin-size">versão 1</a>, 29 de dezembro de 2026
- **F69** (major, segment 317): “Gastos de uma única moeda” can be read as expenditures in a single currency. The denominator counts instances in which only one coin was spent in the transaction.  
  Proposed fix: Para cada período e faixa de tamanho: entre as moedas de bitcoin gastas em transações que gastaram uma única moeda, a proporção com regra de gasto revelada que o classificador congelado do estudo classifica como multisig (2 de 2, 2 de 3 ou outro padrão m de n). As faixas são definidas pelo valor da moeda em bitcoin: abaixo de 0,01, de 0,01 a 0,1, de 0,1 a 1, de 1 a 10, de 10 a 100 e 100 ou mais. Cada ocorrência é contada uma vez.
- **F70** (major, segment 319): The inline formula renames the literal identifier “share” to “proporção.” Its replacement for “single-coin spends” can also be read as expenditures in a single currency.  
  Proposed fix: <code class="f">share(b, era) = single-coin spends in band b revealing multisig ÷ single-coin spends in band b</code>
- **F71** (major, segment 321): “Ela lê” does not name the measure and can point back to the proportion. “Uma moeda não é uma posse” makes the limitation sound like a denial that a coin can be owned, rather than a distinction between one observed coin and a holder’s bitcoin holdings.  
  Proposed fix: A medida lê a regra de gasto registrada, não quantas chaves assinaram. O Taproot pode ocultar gastos multisig, sobretudo de 2023 a 2025. Uma moeda de bitcoin não equivale ao total de bitcoin de um detentor, e só se veem as moedas gastas.
- **F72** (major, segment 323): In the standalone title, “moedas maiores” can suggest physical size, and “bloqueios” can suggest frozen funds rather than rules for spending a coin.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys?</a> [As moedas de bitcoin de maior valor têm regras de gasto com mais chaves?]
- **F73** (major, segment 326): “Redondo em uma divisa” does not name what is round, and “divisa” can restrict the measure to foreign currencies. The heading is about a numerical value expressed in a reference currency.  
  Proposed fix: Valor redondo em uma moeda de referência (descontado o acaso)<a class="perm" href="#round-in-currency-net" aria-label="Link to Round in a currency (net of chance)">#</a>
- **F74** (major, segment 327): The link label repeats “Redondo em uma divisa,” leaving the quantity unstated and suggesting a foreign-currency restriction.  
  Proposed fix: Link para Valor redondo em uma moeda de referência (descontado o acaso)
- **F75** (critical, segment 329): “Valem quase um valor redondo” suggests values just below the round figure. “Close to” includes values on either side. The two uses of “moeda” should also distinguish the bitcoin pieces counted from the reference currency.  
  Proposed fix: De cada 100 moedas de bitcoin contadas, quantas têm um valor próximo de um número redondo (como 500 ou 5.000) na moeda de referência, depois de descontar o número esperado apenas pelo acaso.
- **F76** (major, segment 331): “Divisa” can mean a foreign currency, narrowing the scope of “currency.” Use the same reference-currency term as in the definition heading.  
  Proposed fix: Replace “Para uma divisa e faixas de tamanho” with “Para uma moeda de referência e faixas de tamanho” and “Para divisas que não sejam o dólar” with “Para moedas de referência que não sejam o dólar”.
- **F77** (major, segment 333): The literal inline formula was rewritten, including its named terms “near” and “background.” “Perto utilizável” and “largura do fundo” also obscure that these terms refer to parts of the measurement window.  
  Proposed fix: <code class="f">Σ over days and round points (near(±1%) − background(3–5% either side) × usable near ÷ background width) ÷ eligible outputs</code>
- **F78** (major, segment 335): “Os semelhantes do dólar” does not identify what is excluded. It means coins whose dollar value is close to a round figure, not coins that resemble dollars.  
  Proposed fix: Moedas de bitcoin, não pagamentos. Trata-se de um excedente em relação ao esperado pelo acaso, não de uma contagem de moedas identificadas individualmente. Excluir as moedas cujo valor em dólares está próximo de um número redondo elimina parte da faixa analisada em cada moeda de referência, e a estimativa do que ocorreria por acaso leva essa exclusão em conta.
- **F79** (major, segment 393): “Moedas que custam mais para acrescentar” does not say these are bitcoin coins or what they are being added to. A standalone reader could mistake the cost of adding an input to a transaction for the cost of acquiring or creating a coin.  
  Proposed fix: Proporção de moedas de bitcoin cujo custo de inclusão como entrada em uma transação supera o valor que contêm<a class="perm" href="#share-of-coins-costing-more-than-they-hold" aria-label="Link to Share of coins costing more to add than they hold">#</a>
- **F80** (major, segment 394): The link label repeats “moedas que custam mais para acrescentar” without identifying bitcoin or the transaction input.  
  Proposed fix: Link para Proporção de moedas de bitcoin cujo custo de inclusão como entrada em uma transação supera o valor que contêm
- **F81** (critical, segment 396): “Valor de taxa” and “taxa fixa” can mean a total fee rather than a rate per byte. “Passa pela primeira vez dessa linha” adds a temporal first-time claim; the English compares whether a coin meets the threshold across pricing scenarios.  
  Proposed fix: Para cada tipo de assinatura e taxa por byte: a proporção de moedas cujo valor é, no máximo, a taxa para acrescentar uma entrada desse tipo a uma transação (taxa por byte multiplicada pelo tamanho virtual da entrada). A proporção é calculada a partir do conjunto de saídas não gastas em um bloco, com cada moeda avaliada a uma única taxa por byte fixa. A medida também inclui a parcela de todo o bitcoin contida nessas moedas e a proporção de moedas que passam a atender ao critério em relação a cada cenário de referência: avaliar todas como Taproot ou avaliar cada uma segundo seu tipo atual.
- **F82** (critical, segment 398): “Valor de taxa” and “taxa fixa” obscure the rate unit, and “passa pela primeira vez” turns a comparison between pricing scenarios into a claim about a first crossing in time.  
  Proposed fix: Para cada tipo de assinatura e taxa por byte: a proporção de moedas cujo valor é, no máximo, a taxa para acrescentar uma entrada desse tipo a uma transação (taxa por byte multiplicada pelo tamanho virtual da entrada). A proporção é calculada a partir do conjunto de saídas não gastas em um bloco, com cada moeda avaliada a uma única taxa por byte fixa. A medida também inclui a parcela de todo o bitcoin contida nessas moedas e a proporção de moedas que passam a atender ao critério em relação a cada cenário de referência: avaliar todas como Taproot ou avaliar cada uma segundo seu tipo atual.
- **F83** (critical, segment 400): The rewritten inline formula substitutes “taxa” for “fee rate,” suggesting that the input’s virtual size is multiplied by a fee rather than a per-byte rate. It also renames the literal “share” identifier.  
  Proposed fix: <code class="f">share(scheme, fee rate) = #coins with value &lt;= fee rate x input virtual size / #coins at the snapshot (coins inside a value band placed evenly on a log scale)</code>
- **F84** (critical, segment 402): “Um único preço de taxa fixo” can mean that the total fee is fixed. The assumption is one fixed rate per byte; the fee for an input depends on its virtual size.  
  Proposed fix: O custo marginal de acrescentar uma entrada, não o custo de uma transação que gasta apenas uma moeda; uma única taxa por byte, mantida fixa; tamanhos provisórios de assinatura e uma estrutura presumida para a transação de gasto; uma moeda não é um proprietário.
- **F85** (major, segment 404): The citation replaces the required English title. “Moedas minúsculas” can also suggest physically small coins rather than pieces of bitcoin containing very little value.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [Novas assinaturas do Bitcoin custariam mais do que o valor contido nas moedas de bitcoin de valor muito baixo?]
- **F86** (major, segment 419): “Agrupamento em seis confirmações” can suggest an operation that groups confirmations. The entry measures a concentration of coins spent around that point.  
  Proposed fix: Concentração de moedas de bitcoin gastas por volta de seis confirmações<a class="perm" href="#six-confirmation-bunching" aria-label="Link to Six-confirmation bunching">#</a>
- **F87** (major, segment 420): “Agrupamento em seis confirmações” gives the link label the same misleading sense of a grouping operation and does not name what is concentrated.  
  Proposed fix: Link para Concentração de moedas de bitcoin gastas por volta de seis confirmações
- **F88** (major, segment 421): The category label “Gasto” suggests expenditure, whereas this entry counts coins moved on the blockchain.  
  Proposed fix: Movimentação de moedas de bitcoin · Registro <a href="/methods/measures/#six-confirmation-bunching">versão 1</a>, 29 de dezembro de 2026
- **F89** (major, segment 422): “Do que preveem as idades vizinhas” leaves a general reader to infer that the expectation comes from counts of coins spent at the adjacent ages, not from a prediction by the ages themselves.  
  Proposed fix: Em pontos percentuais, quanto a contagem de moedas de bitcoin gastas seis ou sete blocos após a criação superou a contagem esperada com base nas moedas gastas um bloco antes e um bloco depois desse intervalo.
- **F90** (major, segment 424): “Excesso de gastos” can mean excess expenditure. The comparison uses counts of coins spent at specified ages in blocks.  
  Proposed fix: Para cada ano ou mês: o excesso no número de moedas gastas seis ou sete blocos após a criação, em relação ao número esperado com base nas contagens aos cinco e aos oito blocos, menos o mesmo excesso medido nas idades de controle de 4, 9, 10 e 11 blocos. Uma idade de controle (placebo) é aquela em que não se espera concentração de moedas gastas.
- **F91** (major, segment 426): The literal inline formula was changed by replacing the averaging instruction “mean over k in … of” with Portuguese text. The formula must be kept as supplied.  
  Proposed fix: <code class="f">W = 100 × [ (n6 + n7) ÷ (n5^(2/3) n8^(1/3) + n5^(1/3) n8^(2/3)) − 1 ] − mean over k in 4, 9, 10, 11 of 100 × [ n_k ÷ e_k − 1 ]</code>
- **F92** (major, segment 428): “Gastos, não decisões” sounds like a distinction between expenditures and decisions, not between observed coin movements and inferred decisions. “Grande gastador” likewise suggests someone who spends a lot of money, rather than one party whose automated coin movements can produce the concentration.  
  Proposed fix: Contam-se as moedas gastas, não as decisões. O resultado depende da referência usada para calcular a contagem esperada: com uma segunda referência, fica de 3 a 4 pontos percentuais abaixo no período de 2022 a 2025. Um único agente que movimente muitas moedas de forma automatizada pode gerar essa concentração, e o valor da moeda de bitcoin não é o valor do pagamento.
- **F93** (major, segment 452): The literal inline formula was localized, including the separators in the dollar thresholds. This changes the notation of the source formula rather than preserving it.  
  Proposed fix: <code class="f">round amount × close_usd, binned &lt;3,000; 3,000–10,000; 10,000–30,000; ≥30,000 dollars</code>
- **F94** (major, segment 533): “Pontos de corte sobre o espaço do bloco” does not clearly convey that the cutoffs are weighted by the amount of block space transactions occupy, rather than based on an unweighted count of transactions.  
  Proposed fix: Mostra as taxas por byte oferecidas pelo espaço de bloco, não o total que cada usuário pagou. Os limites das faixas mais barata e mais cara são definidos pelo espaço de bloco ocupado pelas transações; por isso, uma transação grande tem mais peso que uma pequena.

## Minimal-diff review, 2026-12-28

Segments [2, 17, 30, 45, 96, 102, 108, 118, 120, 122, 146, 148, 164, 186, 193, 194, 196, 202, 204, 210, 212, 224, 249, 276, 284, 312, 313, 314, 317, 321, 329, 335, 357, 386, 393, 394, 396, 398, 400, 402, 419, 420, 421, 442, 459, 466, 480, 499, 500, 504, 506, 517, 524, 525, 529, 533, 550, 559] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. Five translated study citations omit the period of the finding, one protocol quotation changes where a result must be disclosed, and several measure definitions or labels obscure what is counted or compared.

- **F95** (major, segment 2): In the standalone description, “como as contamos” and “como citar cada uma” refer only to “medidas.” The English does not restrict the citation guidance to measures.  
  Proposed fix: O que significam nossas medidas e nossos termos-chave sobre Bitcoin, em linguagem simples, como fazemos exatamente as contagens, quais são os limites e como citar cada item.
- **F96** (major, segment 30): “O gasto que veríamos” can read as hypothetical expenditure. The counterfactual concerns coins being spent on the blockchain, not money paid out.  
  Proposed fix: «Só envelhecimento» descreve o que observaríamos nas movimentações de moedas se cada faixa mantivesse sua taxa de 2013–16 enquanto a composição por idade mudava.
- **F97** (critical, segment 102): The bracketed title omits “In 2014–25,” leaving the finding undated for Portuguese readers. “Moedas grandes” also fails to say that size means value.  
  Proposed fix: [No período de 2014–25, as moedas de bitcoin de maior valor foram gastas com mais frequência, mas a diferença diminuiu mais recentemente]
- **F98** (major, segment 108): “Ano de cruzamento” adds a specific interpretation and an unexplained technical label. The English says only that the repeated count gave the same year.  
  Proposed fix: C1 significa que a nova contagem indicou o mesmo ano que a contagem anterior.
- **F99** (major, segment 118): “Uma única quantidade” followed by “Ela é gasta inteira” makes the quantity itself the item consumed. The definition is of one distinct coin that a transaction creates and that can only be spent whole.  
  Proposed fix: Uma moeda é uma porção separada de bitcoin criada por uma transação. A moeda é gasta por inteiro, nunca em parte. Uma carteira costuma conter várias moedas.
- **F100** (major, segment 120): “Sempre que uma transação a usa” drops the distinction between using a coin and using it up. This sentence defines when a coin counts as spent.  
  Proposed fix: Uma moeda conta como gasta sempre que uma transação a consome por inteiro, mesmo que o bitcoin vá para a própria carteira do remetente ou volte como troco.
- **F101** (major, segment 122): “Moedas sendo usadas” omits “used up,” so the description no longer specifies that the measure observes coins being consumed, rather than any use of bitcoin.  
  Proposed fix: Moedas não são pessoas. Medimos as moedas que as transações consomem por inteiro, não pessoas comprando ou vendendo.
- **F102** (critical, segment 146): “Ao lado do resultado principal” changes the quoted protocol requirement. The 1,000-sat result must be stated next to the headline, not simply next to the main result.  
  Proposed fix: o resultado de 1.000 sats é apresentado ao lado do título principal.
- **F103** (critical, segment 164): The bracketed title omits “In 2014–25,” leaving the finding undated for Portuguese readers. “Moedas grandes” also fails to say that size means value.  
  Proposed fix: [No período de 2014–25, as moedas de bitcoin de maior valor foram gastas com mais frequência, mas a diferença diminuiu mais recentemente]
- **F104** (major, segment 194): “Parcela detida” does not say what the share is of and can suggest a holder’s share. “Tamanho de moeda” obscures that the groups are defined by coin value. Neither phrase matches the heading the link names.  
  Proposed fix: Link para Razão entre a parcela das taxas e a parcela do total de bitcoin, por faixa de valor das moedas de bitcoin
- **F105** (major, segment 204): In the Portuguese citation, “valor total” leaves the denominator of the second share unnamed. Read alone, the title does not clearly compare the coins’ share of fees with their share of all bitcoin.  
  Proposed fix: [As moedas de bitcoin de baixo valor respondem por uma parcela das taxas muito maior do que a parcela do total de bitcoin que contêm]
- **F106** (major, segment 212): The protocol quotations use only “taxas,” but the explanation defines “hazard (taxa de risco),” a term that no longer appears in those quotations. This can make the spending rates look like a separate risk measure. “Composição de idades-base” also attaches the base qualifier to the ages rather than to their distribution.  
  Proposed fix: Do protocolo: &quot;composição fixa F (composição-base × taxas de gasto deste trimestre)&quot;, ao lado de &quot;real A&quot; e &quot;só envelhecimento M (composição de idades deste trimestre × H)&quot;, com &quot;taxas de gasto H e composição de idades do período-base&quot;. Cada taxa de gasto se refere a uma única faixa de idade.
- **F107** (critical, segment 284): The bracketed title omits “In 2014–25,” leaving the finding undated for Portuguese readers. “Moedas grandes” also fails to say that size means value.  
  Proposed fix: [No período de 2014–25, as moedas de bitcoin de maior valor foram gastas com mais frequência, mas a diferença diminuiu mais recentemente]
- **F108** (major, segment 313): “Proporção multisig revelada” makes it sound as if the proportion is revealed, not the signature rule. It also replaces the heading’s explanation with unexplained jargon and uses “tamanho de moeda” instead of value bands.  
  Proposed fix: Link para Por faixa de valor das moedas de bitcoin: proporção em que se revelou uma regra de assinatura com várias chaves
- **F109** (major, segment 314): As a measure category, “Gasto” reads as an expense. “Spending” here concerns coins used up in transactions, whether or not anyone paid someone else.  
  Proposed fix: Movimentação de moedas · Registro <a href="/methods/measures/#revealed-multisig-share-by-coin-size">versão 1</a>, 22 de dezembro de 2026
- **F110** (critical, segment 317): “Cada ocorrência” does not identify the counting unit. After the list of multisig patterns, it can be read as counting only occurrences of a revealed multisig pattern. The rule applies to each single-coin spend.  
  Proposed fix: Cada gasto de uma única moeda é contado uma vez.
- **F111** (major, segment 394): “Moedas que custam mais para acrescentar do que contêm” does not identify what the coins are added to or clearly name the value being compared with the cost. It does not match the explanatory heading the link names.  
  Proposed fix: Link para Proporção de moedas de bitcoin cujo custo de inclusão como entrada em uma transação supera o valor que contêm
- **F112** (critical, segment 398): “Valor de taxa” and “uma única taxa fixa” can be read as fee amounts rather than a fixed fee rate. “Passa pela primeira vez dessa linha” introduces a first crossing over time, whereas the measure compares which coins meet the criterion under different pricing scenarios at the same snapshot.  
  Proposed fix: Para cada tipo de assinatura e taxa por byte: a proporção de moedas cujo valor é, no máximo, a taxa para acrescentar uma entrada desse tipo a uma transação (taxa por byte multiplicada pelo tamanho virtual da entrada). A proporção é calculada a partir do conjunto de saídas não gastas em um bloco, com cada moeda avaliada a uma única taxa por byte fixa. A medida também inclui a proporção de todo o bitcoin contida nessas moedas e a proporção de moedas que atendem ao critério no cenário avaliado, mas não no cenário de referência, em cada uma das duas comparações: avaliando todas as moedas como Taproot ou avaliando cada moeda segundo seu tipo atual.
- **F113** (major, segment 421): As a measure category, “Gasto” reads as an expense. This measure concerns coins spent on the blockchain, not expenses or payments.  
  Proposed fix: Movimentação de moedas · Registro <a href="/methods/measures/#six-confirmation-bunching">versão 1</a>, 21 de dezembro de 2026
- **F114** (critical, segment 442): The bracketed title omits “In 2014–25,” leaving the finding undated for Portuguese readers. “Moedas grandes” also fails to say that size means value.  
  Proposed fix: [No período de 2014–25, as moedas de bitcoin de maior valor foram gastas com mais frequência, mas a diferença diminuiu mais recentemente]
- **F115** (major, segment 517): “As moedas, os valores e o momento dos registros contábeis” presents the timing as the time of accounting entries and no longer clearly ties the coins and amounts to Bitcoin’s single ledger. The English identifies all three as evidence from that ledger.  
  Proposed fix: &quot;O que as moedas, os valores e os dados de tempo que constam do registro contábil podem mostrar sobre poupar, gastar e precificar.&quot;
- **F116** (major, segment 529): “As taxas são em sats por byte virtual” uses the word for total fees where the English specifies the unit of fee rates. A fee is in sats; the rate is in sats per virtual byte.  
  Proposed fix: As taxas por byte são expressas em sats por byte virtual, uma unidade de espaço de bloco.
- **F117** (major, segment 533): “Taxas por byte oferecidas” drops what the rates are offered for, and “pontos de corte sobre o espaço do bloco” obscures that the cutoffs are weighted by space occupied, not by the number of transactions.  
  Proposed fix: Mostra as taxas por byte oferecidas por espaço de bloco, não o total que cada usuário pagou. Os pontos de corte nas extremidades de taxas mais baixas e mais altas são definidos com base no espaço de bloco ocupado, de modo que uma transação grande tem mais peso do que uma pequena.
- **F118** (critical, segment 550): The bracketed title omits “In 2014–25,” leaving the finding undated for Portuguese readers. “Moedas grandes” also fails to say that size means value.  
  Proposed fix: [No período de 2014–25, as moedas de bitcoin de maior valor foram gastas com mais frequência, mas a diferença diminuiu mais recentemente]
- **F119** (major, segment 559): “Criam e usam” drops “use up.” The limitation is that the record shows the coins transactions create and consume, not every way coins might be used.  
  Proposed fix: Vemos apenas as moedas que as transações criam e consomem por inteiro, e os valores dessas moedas.

## Minimal-diff review, 2026-12-29

Segments [11, 180, 181, 182, 183, 185, 187, 189, 191, 193, 207, 208, 335] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The revised segments need to preserve when the repeated amounts were compared, what the percentages measure, and the distinction between bitcoin held and bitcoin overall.

- **F120** (critical, segment 180): “Após oscilações de preço” places the comparison after the swings rather than across them. “Excesso de valores repetidos” also leaves unclear that the excess is measured against what would be expected by chance.  
  Proposed fix: Excesso em relação ao esperado ao acaso nas proporções de valores repetidos que pouco variam em dólares ou em bitcoin durante oscilações de preço
- **F121** (critical, segment 181): The standalone link label repeats “após oscilações de preço,” changing the timing of the comparison, and does not identify what the excess is measured against.  
  Proposed fix: Link para «Excesso em relação ao esperado ao acaso nas proporções de valores repetidos que pouco variam em dólares ou em bitcoin durante oscilações de preço»
- **F122** (major, segment 183): “Séries recorrentes de um mesmo script de recebimento” can imply that all the series share one script. The outputs share a receiving script within each series.  
  Proposed fix: Para cada série recorrente de saídas de um mesmo script de recebimento
- **F123** (major, segment 185): “Séries recorrentes de um mesmo script de recebimento” can imply that all the series share one script rather than that the outputs within each series share a script.  
  Proposed fix: Para cada série recorrente de saídas de um mesmo script de recebimento
- **F124** (critical, segment 185): “Ficou dentro de 0,5%” and “ficou dentro de 2%” do not make clear that these are limits on the change between the two outputs, not limits on the amounts themselves.  
  Proposed fix: Lado do bitcoin: a proporção desses pares em que o valor em sats variou no máximo 0,5%; lado do dólar: entre os pares restantes, a proporção em que o valor em USD variou no máximo 2%.
- **F125** (major, segment 185): After “todas as oscilações desse tamanho ficam em uma única faixa,” the phrase “é o nível do acaso” can refer to the grouping instead of the shuffled mean. “Pontos percentuais dos pares de oscilação” does not clearly identify the pairs to which the differences refer.  
  Proposed fix: De cada proporção subtrai-se a média obtida em 100 permutações, nas quais as variações de preço são embaralhadas entre pares do mesmo estrato de ano-calendário, idade da série, intervalo e faixa de oscilação. Todas as oscilações desse tamanho ficam em uma única faixa. A média das permutações é o nível esperado ao acaso. As diferenças são expressas em pontos percentuais e se referem aos pares com as oscilações de preço definidas acima.
- **F126** (major, segment 187): The inline code was translated, including “share,” “mean_perm,” and “price.” The contents of the code element must remain unchanged.  
  Proposed fix: <code class="f">share(|ΔUSD| ≤ 2%) − mean_perm share(|ΔUSD| ≤ 2%); share(|Δsats| ≤ 0.5%) − mean_perm share(|Δsats| ≤ 0.5%), over pairs with |Δlog price| ≥ log 1.2 (sats band checked first)</code>
- **F127** (major, segment 189): “Valores que nada alterou” is an opaque calque. The limitation is that the bitcoin-side measure also counts amounts in sats that did not change.  
  Proposed fix: O fato de o valor em dólares permanecer estável não mostra que alguém pense em dólares, e o lado do bitcoin inclui valores em sats que não mudaram.
- **F128** (major, segment 207): “Total de bitcoin mantido em moedas” can make bitcoin kept in coins sound like a separate category. The comparison is between each size band's share of fees and its share of all bitcoin held.  
  Proposed fix: Razão entre a parcela das taxas e a parcela do total de bitcoin detido, por faixa de valor das moedas de bitcoin
- **F129** (major, segment 208): “Parcela do total de bitcoin” omits “held” from the denominator and does not match the corrected heading.  
  Proposed fix: Link para «Razão entre a parcela das taxas e a parcela do total de bitcoin detido, por faixa de valor das moedas de bitcoin»
- **F130** (critical, segment 335): “Sobretudo de 2023 a 2025” indicates concentration in that period but does not preserve “most,” which says a majority.  
  Proposed fix: O Taproot pode ocultar gastos com múltiplas assinaturas (multisig), a maioria deles de 2023 a 2025.

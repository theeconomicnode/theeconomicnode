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

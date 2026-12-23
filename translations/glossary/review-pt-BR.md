# Translation review: /pt/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6b1996bcdac8d12e0b7c6a395bab74489ad461fa8387c5acd942f7ff803d0779`; 37637 tokens in, 10334 out; about $0.18.

## Verdict

Only after the fixes below. Several glossary entries change what a measure counts or what a result label means, and five translated study titles lose the period they describe. The first-use definitions and formula text also need correction before publication as a labelled translation.

## Findings

- **F1** (major, segment 8): The first use of “Gasto” reads as expenditure. The category covers bitcoin movements, including those that are not payments, and the required first-use gloss is missing.  
  Proposed fix: Replace the button text “Gasto” with “Gasto (movimentação de bitcoin, não necessariamente um pagamento)”, keeping the tags unchanged.
- **F2** (critical, segment 28): “Mantém igual a proporção de moedas antigas e jovens” can mean that old and young coins are given equal shares. The measure keeps the shares constant across years. This is also the first use of “moedas”, without the required explanation that these are separate pieces of bitcoin.  
  Proposed fix: Uma forma de comparar o gasto entre anos em condições equivalentes. A proporção de moedas de bitcoin em cada faixa de idade é mantida constante de um ano para outro. Cada moeda é uma porção separada de bitcoin, de qualquer valor. Assim, a presença de mais moedas antigas não dá a impressão de que houve menos gasto.
- **F3** (major, segment 30): “Mistura fixa” is the same measure called “composição fixa” in segments 193 and 198. The different label makes the definition look like a separate measure, and “taxas reais” can suggest inflation-adjusted rather than observed rates.  
  Proposed fix: Dividimos as moedas em faixas de idade e usamos 2013–16 como base. “Só envelhecimento” é o gasto que veríamos se cada faixa mantivesse a taxa de 2013–16 enquanto a composição por idade mudasse. “Composição fixa” usa as taxas observadas com a composição por idade de 2013–16. O que sobra é o resíduo.
- **F4** (major, segment 43): In “moedas que nosso estudo sobre gasto usou primeiro e depois substituiu”, the relative clause can attach to “moedas”. The study used and replaced the dating shortcut, not the coins.  
  Proposed fix: Nosso estudo sobre gasto usou inicialmente este atalho para datar as moedas e depois o substituiu.
- **F5** (major, segment 45): “Datou cada saída no início de sua faixa” can describe when the dating was performed. The method assigned the start of the range as the date of each output.  
  Proposed fix: A primeira varredura &quot;atribuiu a cada saída a data do início de sua faixa de 1.000 blocos (a faixa que abrangia o início de um trimestre incluía no estoque inicial desse trimestre as saídas criadas logo após o início do trimestre)&quot;. Já a versão publicada divide cada faixa exatamente no início de cada trimestre.
- **F6** (critical, segment 102): “Ao longo desses anos” drops the explicit 2014–25 period and depends on context. “Foram gastas mais, mas menos recentemente” leaves it unclear whether spending fell or the difference between sizes narrowed.  
  Proposed fix: Keep the English link unchanged and use: [Em 2014–25, as moedas que continham mais bitcoin foram gastas com mais frequência, mas a diferença foi menor nos anos mais recentes]
- **F7** (critical, segment 108): “A resposta saiu no mesmo ano de antes” says when the answer came out. C1 means the new count identified the same crossover year as the previous count.  
  Proposed fix: C1 significa que a nova contagem apontou o mesmo ano de cruzamento que a contagem anterior.
- **F8** (critical, segment 110): “À frente em dólares” describes a lead expressed in dollars, not dollars being ahead in the comparison. That changes the condition defining Y_calm.  
  Proposed fix: Y_calm é o primeiro ano a partir do qual, considerando apenas os dias calmos, em todos os anos seguintes &quot;os dólares ficam à frente&quot;.
- **F9** (major, segment 115): “Moeda (saída)” can read as a currency or a physical coin. The glossary requires a heading that uses “moeda” in this sense to name bitcoin.  
  Proposed fix: Replace the visible heading with “Moeda de bitcoin (saída)”, keeping the link tag unchanged.
- **F10** (major, segment 116): “Link para Moeda (saída)” repeats the ambiguous bare “Moeda” in the accessible heading label.  
  Proposed fix: Link para Moeda de bitcoin (saída)
- **F11** (major, segment 118): “Uma quantidade única” suggests that the amount itself is unique. The definition is of one separate amount created by a transaction, even if other coins have the same amount.  
  Proposed fix: Uma quantia separada de bitcoin, criada por uma transação. Ela é gasta por inteiro, nunca em parte. Uma carteira costuma conter várias moedas.
- **F12** (major, segment 120): The exclusion threshold “1.000 sats” is the first use of “sats” on the page, but the unit is not explained there.  
  Proposed fix: Moedas de menos de 1.000 sats ficam de fora de nossos estudos. Um sat é um cem milionésimo de um bitcoin.
- **F13** (major, segment 127): “Classe de tamanho da moeda (dólares)” can suggest the size of a currency or physical coin. The heading should identify a bitcoin coin and make clear that its size class is based on its dollar value.  
  Proposed fix: Replace the visible heading with “Classe de valor da moeda de bitcoin (em dólares)”, keeping the link tag unchanged.
- **F14** (major, segment 128): The accessible label “Classe de tamanho da moeda (dólares)” repeats the ambiguity about what is classified.  
  Proposed fix: Link para Classe de valor da moeda de bitcoin (em dólares)
- **F15** (major, segment 134): The translation changes the number notation inside the protected formula, including “100,000,000” to “100.000.000”. The formula is English inline code and must retain the source notation.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F16** (major, segment 146): “Ao lado do principal” removes the specific disclosure requirement that the 1,000-sat result appear next to the headline.  
  Proposed fix: o resultado de 1.000 sats é apresentado junto ao título
- **F17** (major, segment 162): “Ondas de poeira (dust) e spam o alteram” leaves “poeira” unexplained and can make “o” refer to the coin's value in the preceding sentence. What changes is the turnover measure.  
  Proposed fix: Cada moeda conta uma vez, qualquer que seja seu valor. Ondas de moedas de valor ínfimo (dust) e de spam alteram o giro medido.
- **F18** (critical, segment 164): “Ao longo desses anos” omits 2014–25. “Menos recentemente” does not make clear that the difference between sizes was smaller in the more recent years.  
  Proposed fix: Keep the English link unchanged and use: [Em 2014–25, as moedas que continham mais bitcoin foram gastas com mais frequência, mas a diferença foi menor nos anos mais recentes]
- **F19** (major, segment 186): “Medimos as taxas como uma proporção” can suggest a share of a total. The measure is a fee per unit of block space, for which the glossary specifies “taxa por byte”.  
  Proposed fix: Medimos a taxa por byte: quantos sats foram pagos por unidade de espaço de bloco que a transação ocupa (sats por byte virtual).
- **F20** (major, segment 223): “Menos uma reta traçada pelos cinco dias anteriores” says to subtract a line rather than the value estimated from that line for the day being measured. The supplied formula specifies the value at that day.  
  Proposed fix: Do logaritmo natural do tempo que os últimos 144 blocos levaram, subtraímos o valor estimado para esse dia por uma reta ajustada aos cinco dias anteriores. Depois subtraímos a diferença calculada da mesma forma para um dia no meio do período, como verificação contra o acaso.
- **F21** (major, segment 247): “Nulos com taxa pareada” reads as null results with an unspecified rate. These are comparison controls matched to the exchange-rate movements of a real currency, not results classified as null.  
  Proposed fix: Replace the visible heading with “Controles com taxas de câmbio pareadas (moedas placebo)”, keeping the link tag unchanged.
- **F22** (major, segment 248): “Nulos com taxa pareada” gives the same misleading name to the controls in the accessible label.  
  Proposed fix: Link para Controles com taxas de câmbio pareadas (moedas placebo)
- **F23** (major, segment 252): “Seus 16 nulos” makes the comparison controls sound like null results, and “a taxa da própria moeda” leaves out what kind of rate is multiplied.  
  Proposed fix: Do protocolo: &quot;seus 16 controles com taxas de câmbio pareadas (a taxa de câmbio da própria moeda × constantes fixas escolhidas de modo que nenhum número redondo seja convertido em um valor próximo de outro número redondo)&quot;. O excesso de valores redondos de uma moeda é comparado com a mesma medida calculada para cada um de seus 16 controles.
- **F24** (major, segment 256): The translated title spells out “cinquenta dólares” rather than retaining the source's numeric example. The digit check can pass because “$50” is still present in the English link text.  
  Proposed fix: Keep the English link unchanged and use: [Os valores em bitcoin correspondem a valores redondos em dólares, como US$ 50?]
- **F25** (critical, segment 270): “Ao longo desses anos” omits 2014–25. “Menos recentemente” does not make clear that the difference between sizes was smaller in the more recent years.  
  Proposed fix: Keep the English link unchanged and use: [Em 2014–25, as moedas que continham mais bitcoin foram gastas com mais frequência, mas a diferença foi menor nos anos mais recentes]
- **F26** (major, segment 278): “Os horários escritos neles, somados entre todos os mineradores” implies that clock readings are added together. The sentence describes network-wide measurements using blocks from all miners, not a sum of timestamps.  
  Proposed fix: Vemos os blocos, não as pessoas por trás deles. Nossos estudos sobre mineração medem o ritmo dos blocos e os horários registrados neles, considerando em conjunto os blocos de todos os mineradores.
- **F27** (major, segment 305): “1.000” changes the number notation inside protected inline code. The formula must retain the source's “1,000”.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F28** (critical, segment 315): “Com valor redondo de 10.000 sats” can restrict the numerator to coins worth exactly 10,000 sats, contradicting the examples. The rule counts all exact multiples of 10,000 sats.  
  Proposed fix: A proporção de moedas cujo valor é um múltiplo exato de 10.000 sats, como 50.000 ou 120.000. Um sat é um cem milionésimo de um bitcoin.
- **F29** (major, segment 319): “10.000” changes the number notation inside protected inline code. The formula must retain the source's “10,000”.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F30** (major, segment 344): “Uma parte em cem milhões de um bitcoin” makes the fraction hard to parse in the entry defining the unit and does not use the glossary's fixed wording.  
  Proposed fix: Uma pequena unidade do bitcoin: um sat é um cem milionésimo de um bitcoin.
- **F31** (critical, segment 372): “Ao longo desses anos” omits 2014–25. “Menos recentemente” does not make clear that the difference between sizes was smaller in the more recent years.  
  Proposed fix: Keep the English link unchanged and use: [Em 2014–25, as moedas que continham mais bitcoin foram gastas com mais frequência, mas a diferença foi menor nos anos mais recentes]
- **F32** (major, segment 382): “Os declaram o limite depois do fato” garbles the disclosure about older protocols: they state the threshold after the run and explicitly acknowledge that timing.  
  Proposed fix: O limite depende de um julgamento sobre o que importa. Alguns protocolos mais antigos só informam esse limite depois da execução e deixam explícito que o fizeram depois.
- **F33** (major, segment 387): The bare “moedas existentes” in the heading can be read as existing currencies rather than separate pieces of bitcoin being counted.  
  Proposed fix: Replace the visible heading with “Taxa de gasto por contagem (moedas de bitcoin existentes)”, keeping the link tag unchanged.
- **F34** (major, segment 388): “Moedas existentes” repeats the ambiguous reference in the accessible label.  
  Proposed fix: Link para Taxa de gasto por contagem (moedas de bitcoin existentes)
- **F35** (major, segment 396): “Moeda inicial, não gastos repetidos” does not readily convey that the denominator consists of coins already present at the start of the quarter. “Gastos repetidos” can read as recurring expenses rather than repeat uses of the same output.  
  Proposed fix: Cada moeda só pode ser gasta uma vez. A taxa é calculada por moeda que já existia no início do trimestre, e não mede usos repetidos da mesma moeda. Moedas criadas e gastas dentro do trimestre ficam de fora.
- **F36** (major, segment 401): The bare “moedas existentes” in the heading can read as existing currencies. This entry measures the bitcoin contained in existing coins, not the value of different currencies.  
  Proposed fix: Replace the visible heading with “Taxa de gasto por valor (moedas de bitcoin existentes)”, keeping the link tag unchanged.
- **F37** (major, segment 402): “Moedas existentes” repeats the ambiguous reference in the accessible label.  
  Proposed fix: Link para Taxa de gasto por valor (moedas de bitcoin existentes)
- **F38** (major, segment 415): “Não resolvido” substitutes a different label for the fixed result type “em aberto”. In the glossary heading it can sound as if the test is unfinished, rather than completed without settling the question.  
  Proposed fix: Replace the visible heading with “Sustentado, em aberto e descartado”, keeping the link tag unchanged.
- **F39** (major, segment 416): The accessible label also uses “não resolvido” instead of the fixed result label “em aberto”.  
  Proposed fix: Link para Sustentado, em aberto e descartado
- **F40** (major, segment 420): “Não resolvido” names the category differently from the glossary. “Os dados não puderam resolver” also leaves unclear what the data could not resolve: whether the effect met the threshold.  
  Proposed fix: Em aberto: a faixa era ampla demais ou cruzava o limite, de modo que os dados não permitiram chegar a uma conclusão.
- **F41** (major, segment 422): “Não resolvido” repeats the wrong result label in the distinction between an unresolved result and no effect.  
  Proposed fix: Um resultado em aberto não é o mesmo que ausência de efeito. Significa que não foi possível determinar a resposta.
- **F42** (major, segment 433): “Emergência e coordenação” can read as emergency response and coordination. “Emergence” here names the spontaneous formation of order.  
  Proposed fix: Ordem emergente e coordenação: &quot;Ordem que surge sem uma autoridade central.&quot;
- **F43** (major, segment 440): “Taxa típica por unidade de espaço” leaves the kind of space unspecified and replaces the glossary's fixed term for fee rate, “taxa por byte”.  
  Proposed fix: Replace the visible heading with “Taxa típica por byte em um período”, keeping the link tag unchanged.
- **F44** (major, segment 441): “Taxa típica por unidade de espaço” repeats the unspecified unit in the accessible label.  
  Proposed fix: Link para Taxa típica por byte em um período
- **F45** (major, segment 445): After “taxa por unidade de espaço”, the wording “As taxas são em sats por byte virtual” can be read as saying that total fees have units of sats per byte. It is the fee rates, not the fees, that have those units.  
  Proposed fix: Para um período de dificuldade e um percentil (10º, 50º ou 90º): a mediana das taxas por byte nesse percentil, calculadas para cada bloco do período com pelo menos duas transações. As taxas por byte são expressas em sats por byte virtual, uma unidade de espaço de bloco.
- **F46** (major, segment 458): “Gastou dez vezes o que contém” makes the size band the spender. The ratio compares the amount of bitcoin moved from coins in that band with the amount contained in the band.  
  Proposed fix: A quantidade de bitcoin gasta em um ano a partir das moedas de uma faixa de tamanho, dividida pela quantidade de bitcoin contida nessa faixa. Um giro de 10 significa que a quantidade gasta foi dez vezes a quantidade contida na faixa.
- **F47** (major, segment 460): “A faixa gastou” and “suas posses médias” turn a statistical category into an owner that spends. The denominator is the band's average daily stock in sats.  
  Proposed fix: A quantidade de sats gasta em um ano a partir das moedas da faixa, dividida pelo saldo médio diário da faixa, em sats. Um giro de 10 significa que a quantidade gasta equivale a dez vezes esse saldo médio. Isso não significa que cada moeda tenha sido movimentada dez vezes.
- **F48** (critical, segment 466): “Ao longo desses anos” omits 2014–25. “Menos recentemente” does not make clear that the difference between sizes was smaller in the more recent years.  
  Proposed fix: Keep the English link unchanged and use: [Em 2014–25, as moedas que continham mais bitcoin foram gastas com mais frequência, mas a diferença foi menor nos anos mais recentes]

## Could not verify

- Whether the separately supplied Portuguese accessibility labels replace the English aria-label values in the rendered page, or how the letter navigation behaves in the live interface.
- Whether the quoted protocol wording, result labels, and the heading “Métodos e resultados completos” exactly match the published Portuguese documents they refer to; those documents were not supplied.

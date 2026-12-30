# Translation review: /pt/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `426228772ecd8a000d8ebb4cd05185a16122381790381e575d5dbb7fe2493471`; 16400 tokens in, 5474 out; about $0.09.

## Verdict

Only after the fixes below. The Portuguese changes the comparison in the 2025 finding, drops the study period from a translated title, and obscures several distinctions about what the studies measured.

## Findings

- **F1** (major, segment 2): In the standalone description, «gasto» can be read as spending on purchases because the explanation appears only in the page body. «Os estudos» also drops the source's identification of the studies as ours.  
  Proposed fix: Primeira vez por aqui? Comece por uma pergunta simples sobre dinheiro, como «O bitcoin é gasto ou guardado?» («gasto» quer dizer movimentado na rede, não necessariamente pago a alguém), e veja o que nossos estudos encontraram e o que não podem mostrar.
- **F2** (major, segment 9): «Manipular as regras» can mean tampering with the rules themselves. The question is whether miners can take advantage of the rules as they exist.  
  Proposed fix: <a href="#miners">Os mineradores podem se aproveitar das regras do Bitcoin?</a>
- **F3** (major, segment 10): «Divisa» can imply a foreign currency, and «valores registrados na rede do Bitcoin» shifts the question from the currency used to set bitcoin amounts to how values are recorded on the network.  
  Proposed fix: <a href="#dollars">Em que moeda são definidos os valores em bitcoin?</a>
- **F4** (critical, segment 21): «Valores redondos em dólares inteiros» conflates whole-dollar values with round dollar figures. «Eram igualmente redondas em bitcoin» compares how round the amounts were, not how often they were round.  
  Proposed fix: Em 2025, as moedas pequenas (abaixo de US$ 100) muitas vezes tinham valores em dólares inteiros, sem centavos, mas era igualmente frequente que tivessem valores redondos em bitcoin.
- **F5** (critical, segment 24): The bracketed Portuguese title omits «2014–25» and leaves out bitcoin, so «moedas grandes» does not name the subject on its own. «Mas menos nos últimos tempos» can also suggest an absolute decline in spending rather than a narrowing of the difference.  
  Proposed fix: [Em 2014–25, as moedas grandes de bitcoin foram gastas com mais frequência, mas a diferença diminuiu nos últimos tempos]
- **F6** (major, segment 32): «Divisa» can imply a foreign currency, and «valores registrados na rede do Bitcoin» shifts the question from the currency used to set bitcoin amounts to how values are recorded on the network.  
  Proposed fix: Em que moeda são definidos os valores em bitcoin?
- **F7** (major, segment 37): «Cinquenta dólares» preserves the value but removes the displayed example of a round figure from the Portuguese title. Keep the figure in digits.  
  Proposed fix: [Os valores em bitcoin coincidem com números redondos em dólares, como US$ 50?]
- **F8** (major, segment 46): «Taxas por unidade de tamanho» leaves the denominator unspecified instead of using the fixed term for fee rates, «taxas por byte».  
  Proposed fix: <b>Por que está neste roteiro:</b> Mostra que as taxas por byte subiram quando os blocos vinham mais devagar do que o normal, e que o aumento foi maior nas transações mais baratas.
- **F9** (major, segment 47): «Um grupo que o fizesse poderia não aparecer nesses totais» can be read as a limitation on identifying the group. The limitation is that the totals might not reveal that a single group withheld block space.  
  Proposed fix: <b>O que não mostra:</b> O estudo não permite concluir que grupos de mineradores nunca deixem espaço nos blocos sem uso de propósito; se um único grupo fizesse isso, o efeito poderia não aparecer nesses totais.
- **F10** (major, segment 52): «Manipular as regras» can mean tampering with the rules themselves. The question is whether miners can take advantage of the rules as they exist.  
  Proposed fix: Os mineradores podem se aproveitar das regras do Bitcoin?
- **F11** (major, segment 55): «Tempos de bloco» does not tell a general reader that the first measure is the interval between blocks, distinct from the times written on the blocks. The placement of «grande o bastante» also makes it harder to see that the relevance threshold applies to both measures.  
  Proposed fix: Em 235 períodos de duas semanas do Bitcoin, a média da rede como um todo não mostrou nenhum padrão grande o bastante para ser relevante, nem nos intervalos entre blocos nem nos horários registrados nos blocos.
- **F12** (major, segment 56): «Distorcer a regra» suggests changing the rule itself. The study tests whether miners worked together to influence the result of the adjustment under that rule.  
  Proposed fix: <b>Por que está neste roteiro:</b> Testa se os mineradores agiram em conjunto para manipular o resultado do reajuste de dificuldade da mineração que ocorre a cada duas semanas.
- **F13** (major, segment 59): «Taxas por unidade de tamanho» leaves the denominator unspecified instead of using the fixed term for fee rates, «taxas por byte».  
  Proposed fix: <b>Por que está neste roteiro:</b> Examina o ritmo de chegada dos blocos do ponto de vista do usuário: as taxas por byte foram mais altas quando os blocos chegavam mais devagar.

## Could not verify

- Whether the label «O que não mostra» matches the corresponding section headings on the linked Portuguese study pages, which were not supplied.

## Minimal-diff review, 2026-12-28

Segments [12, 15, 21, 29, 32, 33, 34, 35, 42, 44, 49, 50, 51, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. Several summaries obscure what was measured, which periods were compared, or what the study could rule out.

- **F14** (major, segment 21): “Em um tamanho de passo” and “em um passo mais fino” do not tell a standalone reader that the comparison changes when the spacing between amounts counted as round gets smaller.  
  Proposed fix: Em 2025, os valores redondos em dólares foram mais comuns do que os redondos em bitcoin quando se adotou um determinado intervalo entre os valores considerados redondos, mas foram menos comuns quando se adotou um intervalo menor.
- **F15** (major, segment 32): “Bloqueios” can suggest that the coins were blocked rather than that they had locks with keys. The title should also use the glossary form “moedas de bitcoin”.  
  Proposed fix: Replace the bracketed translation with “[As moedas de bitcoin de maior valor têm travas com mais chaves?]”.
- **F16** (critical, segment 33): “Mostraram um bloqueio com várias chaves” does not preserve the measured observation: the lock listed several keys. The wording can instead suggest that several keys were needed. “Gastas sozinhas” also leaves unclear that no other coins were spent in the same transaction.  
  Proposed fix: No Bitcoin, em 2017–25, entre as moedas gastas sem outras moedas na mesma transação, a frequência com que as de valor intermediário apresentaram uma trava que listava várias chaves foi mais de quatro vezes a observada nas de valor muito baixo; algumas travas desse tipo podem estar ocultas.
- **F17** (major, segment 34): “Um bloqueio que cita várias chaves” makes the research question sound as though it concerns a block or restriction imposed on a coin, not a lock that lists keys.  
  Proposed fix: <b>Por que está neste roteiro:</b> O estudo testa esta pergunta: as moedas de bitcoin de maior valor têm, com mais frequência, uma trava que lista várias chaves?
- **F18** (major, segment 35): “O tamanho de uma moeda não é a riqueza de ninguém” can sound as if the coin forms no part of anyone’s wealth. The limitation is that the value of one coin is not a measure of a person’s wealth. “O bloqueio dela” also obscures that the second limitation concerns the coin’s lock.  
  Proposed fix: <b>O que não mostra:</b> O valor de uma moeda não é uma medida da riqueza de ninguém, e sua trava não é uma medida da segurança que a moeda tinha.
- **F19** (major, segment 42): “Caíram em números redondos” can sound like a fall in value, and “atraíram um excesso” leaves the comparison unclear. The finding concerns how frequently round figures occurred relative to nearby figures.  
  Proposed fix: De 2020 a novembro de 2026, os valores em bitcoin abaixo de US$ 10.000 corresponderam com mais frequência a cifras redondas em dólares do que a cifras próximas; em euros, ienes, libras e yuans, a diferença de frequência a favor das cifras redondas foi bem menor.
- **F20** (major, segment 49): “Acrescentou seus lotes de transações mais lentamente” can be read as taking longer to process each batch. The comparison concerns the time between successive batches.  
  Proposed fix: De 2016 a 2024, quando o intervalo entre os lotes de transações registrados pelo Bitcoin foi maior, as taxas tenderam a ser mais altas, e as taxas baixas foram as que mais subiram em termos percentuais.
- **F21** (major, segment 50): “Na ponta barata” does not identify the group that saw the largest percentage rise: the lowest fee rates. “Os blocos vieram mais devagar” also makes the comparison between successive two-week periods less clear.  
  Proposed fix: <b>Por que está neste roteiro:</b> Mostra que, de 2016 a 2024, as taxas por byte tenderam a ser mais altas nos períodos de duas semanas em que o intervalo entre os blocos foi maior do que no período anterior. O maior aumento percentual ocorreu entre as taxas por byte mais baixas.
- **F22** (major, segment 51): “Retém espaço de bloco” can suggest reserving space for later or for the miner’s own use. Here the limitation is that the totals might not reveal a group deliberately leaving available block space unused.  
  Proposed fix: <b>O que não mostra:</b> Não podemos mostrar que nenhum minerador deixa de propósito parte do espaço de bloco sem uso. Se um grupo fizesse isso, esses totais poderiam não mostrar essa prática.
- **F23** (critical, segment 56): “Depois de chegar nos quatro anos a partir de 2015” attaches the four-year period to the coins’ arrival rather than clearly placing the finding in that period. “Desse aumento” can also imply a rise over time rather than an excess over the expected count.  
  Proposed fix: Nos quatro anos a partir de 2015, o número de moedas gastas no Bitcoin cerca de uma hora após chegarem foi maior que o esperado; em 2025, já restava apenas uma pequena parte desse excesso.
- **F24** (major, segment 57): “Para se firmarem” does not clearly convey transaction finality; it can sound like the transactions merely become more reliable.  
  Proposed fix: <b>Por que está neste roteiro:</b> O estudo testa esta pergunta: as transações de Bitcoin ainda precisam de 6 confirmações para se tornarem definitivas?
- **F25** (critical, segment 59): “Carregam muito mais taxas do que valor” can be read as saying that the fees exceed the coins’ value in absolute terms. The English headline compresses the comparison; segment 60 makes clear that it compares the share of fees with the share of bitcoin.  
  Proposed fix: Replace the bracketed translation with “[A parcela das taxas atribuída às moedas de bitcoin de pequeno valor é muito maior do que a parcela do total de bitcoin que elas representam]”.
- **F26** (critical, segment 60): “Em cinco anos testados, 2018–25” can be read as equating the five tested years with the entire range. Five years were analyzed within that range. “A parcela delas no bitcoin detido” also leaves the denominator unclear.  
  Proposed fix: No Bitcoin, nos cinco anos analisados dentro do período de 2018–25, a parcela das taxas atribuída às moedas de menos de 0,01 bitcoin foi de cerca de 60 a 140 vezes a parcela que essas moedas representavam no total de bitcoin mantido.
- **F27** (critical, segment 61): “Carregam mais do que a parcela delas nas taxas” compares a fee burden with the coins’ share of fees rather than comparing that fee share with the coins’ share of the total bitcoin.  
  Proposed fix: <b>Por que está neste roteiro:</b> O estudo testa esta pergunta: no Bitcoin, a parcela das taxas atribuída às moedas de menos de 0,01 bitcoin é maior do que a parcela do total de bitcoin que elas representam?
- **F28** (major, segment 63): The Portuguese replaces the exact English title inside the link, unlike the other citations to the project’s studies. The standalone title also says “moedas minúsculas” without identifying them as “moedas de bitcoin”.  
  Proposed fix: <span class="badge b-study">Estudo</span> <span class="muted">26 de dezembro de 2026</span>
<a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [Usar novas assinaturas no Bitcoin custaria mais do que contêm as moedas de bitcoin de valor muito baixo?]
- **F29** (critical, segment 64): “Um único preço fixo de taxa” can suggest a flat fee, and “faria [...] moedas [...] custar” leaves unclear what incurs the fee. The modeled comparison is between the fee to include each coin in a transaction and the bitcoin it contains.  
  Proposed fix: Em um modelo com um único preço fixo para calcular as taxas, a nova assinatura que ocupa menos espaço faria com que, para quase metade das moedas de bitcoin — todas de valor muito baixo —, a taxa para incluir cada moeda em uma transação superasse o valor contido nela.
- **F30** (critical, segment 73): “Não exclui” and “também não exclui” say only that the study does not rule those possibilities out. The English explicitly says the study cannot rule either out.  
  Proposed fix: <b>O que não mostra:</b> O estudo não permite descartar a ação isolada de um minerador ou de um grupo de mineradores. Também não permite descartar efeitos menores do que a magnitude que definimos de antemão como relevante.

## Minimal-diff review, 2026-12-28

Segments [33, 35, 50, 51, 56, 57, 59, 60, 61, 64, 73] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to preserve the direction of the one-hour spending question, distinguish the cost of spending a coin from a charge for including it in a transaction, and state the study limitations without changing their scope.

- **F31** (major, segment 33): “Trava” renames the on-chain feature called “bloqueio” in the study title and question, making it less clear that the result measures that same feature.  
  Proposed fix: Replace “uma trava que listava várias chaves” with “um bloqueio que listava várias chaves” and “algumas travas desse tipo podem estar ocultas” with “alguns bloqueios desse tipo podem estar ocultos”.
- **F32** (critical, segment 35): “Não é uma medida da riqueza de ninguém” makes the broader claim that a coin’s value is not a measure of wealth. The English says that the value of one coin is not itself anyone’s wealth. “Trava” also departs from “bloqueio” in the title and question.  
  Proposed fix: <b>O que não mostra:</b> O valor de uma moeda não equivale à riqueza de uma pessoa, e seu bloqueio não mede quão segura ela estava.
- **F33** (major, segment 57): “Com frequência incomum” can mean an unusually low or high frequency. “Unusually often” asks specifically whether spending was more frequent than expected.  
  Proposed fix: <b>Por que está neste roteiro:</b> Testa esta pergunta: uma hora depois de chegar, o bitcoin era gasto com frequência maior do que a esperada, e esse padrão persistiu?
- **F34** (major, segment 64): “A taxa para incluir cada moeda em uma transação” can read as a separate inclusion charge for each coin. The model compares what it would cost in fees to spend an existing coin with the value it contains.  
  Proposed fix: Em um modelo com um único preço fixo para calcular as taxas, se fosse usada a nova assinatura que ocupa menos espaço, o custo em taxas para gastar a moeda superaria o valor nela contido para quase metade das moedas de bitcoin, todas de valor muito baixo.
- **F35** (major, segment 73): “Ação isolada” can mean a one-off incident. “Acting alone” is about whether a miner or group acted independently, not how often it acted.  
  Proposed fix: <b>O que não mostra:</b> O estudo não permite descartar que um minerador ou um grupo de mineradores tenha agido por conta própria. Também não permite descartar efeitos menores do que a magnitude que definimos de antemão como relevante.

## Minimal-diff review, 2026-12-29

Segments [36, 37, 38, 39] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 37 shifts the finding from values holding through price swings to values holding after them, and segment 38 adds a condition that the swings be large.

- **F36** (critical, segment 37): “Após oscilações de preço” means after the price swings. The English says the values held through the swings, not that they held afterward.  
  Proposed fix: Em 2024–26, os valores repetidos enviados ao mesmo endereço de Bitcoin mantiveram o valor em dólares apesar das oscilações de preço com mais frequência do que em 2011–15. Já a quantidade de bitcoin se manteve com menos frequência em 2024–26 do que em 2011–15.
- **F37** (critical, segment 38): “Oscila muito” limits the research question to large price swings. The English does not specify how large the swings must be.  
  Proposed fix: <b>Por que está neste roteiro:</b> Testa esta pergunta: quando o preço do bitcoin oscila, os valores repetidos em bitcoin mantêm o mesmo valor em dólares ou a mesma quantidade de bitcoin?

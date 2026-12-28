# Translation review: /pt/work-with-us/sample-standard/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ad429500d69f0fc49c44169aa823821921c24f945fc4bba67e7063ad3442d7f4`; 18773 tokens in, 9858 out; about $0.07.

## Verdict

Only after the fixes below. The translation drops part of the evidence disclosure, repeatedly makes single-coin movements sound like expenditures in one currency, and obscures several comparisons and test criteria.

## Findings

- **F1** (critical, segment 1): “Exemplo padrão” makes the sample itself sound standard rather than naming the investigation tier. “Moedas de bitcoin” also drops “bigger,” the size comparison that defines the subject of the sample.  
  Proposed fix: Exemplo de investigação padrão: moedas de bitcoin maiores e bloqueios de várias chaves
- **F2** (critical, segment 2): “A evidência é nosso estudo” omits that the study was published and that it examined the public blockchain. The standalone description no longer identifies the underlying evidence.  
  Proposed fix: Exemplo de relatório de investigação padrão: um cliente pergunta como as moedas de bitcoin são bloqueadas conforme seu tamanho. A evidência vem de um estudo que publicamos sobre a blockchain pública.
- **F3** (major, segment 6): “Uma moeda” is left undefined in the opening prose. The first-use gloss appears only in segment 8, after readers may already have taken it to mean a currency or one whole bitcoin.  
  Proposed fix: Um relatório de exemplo para um cliente sobre como o tamanho de uma moeda de bitcoin (uma peça separada de bitcoin) se relaciona com o bloqueio que ela mostra ao ser gasta (movida) e como essa relação mudou ao longo do tempo.
- **F4** (critical, segment 8): “Posses totais” and “suas posses” can refer to all of someone’s property. The limitation is about owners’ total bitcoin holdings and how they secure those holdings.  
  Proposed fix: A blockchain registra moedas individuais (peças separadas de bitcoin), não quem é dono delas nem quanto bitcoin cada proprietário tem ao todo. Por isso, este relatório mede as moedas quando são gastas (movidas), não como pessoas ou instituições protegem o bitcoin que têm.
- **F5** (major, segment 9): “Tamanhos de investigação” does not clearly identify the link as a list of commissioned investigation options by scope.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Leia o estudo original</a> · <a href="/work-with-us/#sizes">Veja as opções de investigação por escopo</a>
- **F6** (major, segment 12): The bold finding heading says “Moedas de tamanho médio” without identifying them as bitcoin coins, as required for headings that use “moedas.”  
  Proposed fix: <strong>1. Moedas de bitcoin de tamanho médio mostraram bloqueios de várias chaves com mais frequência.</strong>
- **F7** (major, segment 14): The bold finding heading says “tamanho da moeda” without naming bitcoin, so the subject is not clear when the heading is read on its own.  
  Proposed fix: <strong>3. O padrão depende de como se mede o tamanho das moedas de bitcoin.</strong>
- **F8** (critical, segment 15): “Proporção dos gastos de moeda única” can mean a share of expenditures in a single currency. The denominator is a count of spends in which just one bitcoin coin was moved.  
  Proposed fix: Comparação principal: entre as moedas de bitcoin gastas uma por transação, a proporção das que mostraram um bloqueio de várias chaves. As moedas minúsculas têm menos de 0,01 bitcoin; as de tamanho médio têm de 0,1 a 1 bitcoin.
- **F9** (major, segment 20): “Um bloqueio com várias chaves” drops the distinction that the visible lock names several keys; readers could take it to mean several keys were used.  
  Proposed fix: No Bitcoin, as moedas de tamanho médio mostraram um bloqueio que indicava várias chaves com mais frequência do que as moedas minúsculas, nos três períodos
- **F10** (major, segment 21): “Minúsculas contra tamanho médio” does not state the two groups clearly in a standalone chart subtitle, and “com várias chaves” drops what was observed: the lock listed several keys.  
  Proposed fix: De cada 100 moedas de bitcoin, quantas tinham um bloqueio que indicava várias chaves? Comparação entre moedas minúsculas e de tamanho médio.
- **F11** (major, segment 22): In standalone alt text, “gastas isoladamente” can sound like separate purchases or movements at different times. The sample is coins that were the only coin spent in their transaction.  
  Proposed fix: Gráfico de barras que mostra, entre as moedas de bitcoin gastas (movidas) uma por transação, a proporção das que mostraram um bloqueio de várias chaves.
- **F12** (major, segment 26): “Bloqueio com várias chaves” does not say the lock named the keys, and “gastas isoladamente” leaves the standalone caption’s sample open to a reading about separate purchases.  
  Proposed fix: Moedas minúsculas de bitcoin raramente mostraram um bloqueio que indicava várias chaves. Moedas de tamanho médio mostraram esse tipo de bloqueio com mais frequência, de 2017 a 2025. Um formato mais novo pode ocultar alguns bloqueios em 2023–25. O gráfico conta moedas, não pessoas nem riqueza. Só entram moedas gastas (movidas) uma por transação, até 17 de dezembro de 2025.
- **F13** (major, segment 30): “Pergunta como delimitada” is an unclear calque. The label introduces the version of the client’s question that the investigation actually examined.  
  Proposed fix: Pergunta após a delimitação do escopo
- **F14** (critical, segment 31): “Gastos de moeda única” changes the apparent unit from spends of one coin to expenditures in a single currency.  
  Proposed fix: Entre as moedas gastas uma por transação, como a proporção das que mostraram um bloqueio de várias chaves variou conforme o tamanho da moeda e como mudou de um período para o seguinte?
- **F15** (critical, segment 37): The parenthetical “um gasto de moeda única” makes the defined unit sound like an expense in one currency, rather than an event in which a single coin was spent.  
  Proposed fix: Uma moeda gasta sozinha, ou seja, a única moeda gasta na transação
- **F16** (major, segment 39): “Proporção desses gastos” can be read as a share of spending by value. The measure counts single-coin spends that showed the lock.  
  Proposed fix: Proporção dessas moedas que, ao serem gastas, mostraram um bloqueio de várias chaves (multisig)
- **F17** (major, segment 43): “Sobe mais acima desse tamanho” blurs what increases: the second test asks whether the proportion rises further among coins above the mid-sized range.  
  Proposed fix: O segundo pergunta se a proporção aumenta ainda mais nas faixas acima desse tamanho.
- **F18** (major, segment 46): “Classificamos os gastos de moeda única” reads as classifying expenditures made in a single currency, not classifying one-coin movements by the observed lock.  
  Proposed fix: <strong>Examinamos a blockchain pública e classificamos as moedas gastas uma por transação</strong> por tamanho da moeda, período e tipo de bloqueio que cada uma mostrou.
- **F19** (major, segment 50): “Moedas de tamanho médio mostraram proporções maiores de bloqueios” makes it sound as if each coin showed a proportion. The heading also omits bitcoin.  
  Proposed fix: Bloqueios de várias chaves apareceram com mais frequência nas moedas de bitcoin de tamanho médio
- **F20** (major, segment 51): “O primeiro teste do estudo se sustentou” suggests that the test itself remained valid, rather than that its prediction held in all three periods.  
  Proposed fix: A previsão do primeiro teste do estudo se sustentou em cada um dos três períodos.
- **F21** (critical, segment 52): “Proporção dos gastos de moeda única” misidentifies the chart’s denominator as expenditures in one currency rather than coins spent one per transaction.  
  Proposed fix: Entre as moedas de bitcoin gastas uma por transação, proporção das que mostraram um bloqueio de várias chaves, por tamanho da moeda e período
- **F22** (critical, segment 58): “Grupos maiores” can mean groups with more observations, not size groups containing larger coins. “Tem poucos gastos” can then be read as low expenditure, whereas the limitation is a low count of spends.  
  Proposed fix: Moedas de 1 a 10 bitcoin mostraram proporções próximas às das moedas de tamanho médio, enquanto as faixas de moedas ainda maiores geralmente mostraram proporções menores. Os resultados não estabelecem um aumento adicional consistente com o tamanho da moeda. Há poucas moedas gastas na faixa de 100 bitcoin ou mais, por isso os números dessa faixa pesam pouco.
- **F23** (critical, segment 60): “Um gasto de várias chaves” and “um gasto de uma chave” do not make clear that the distinction is between the locks a spend shows, not the keys actually used. That distinction is why the reported shares are lower bounds.  
  Proposed fix: O Taproot, um formato mais novo de moeda, pode fazer com que uma moeda com bloqueio de várias chaves, ao ser gasta, pareça ter um bloqueio de uma só chave. Por isso, as proporções de 2023–25 são limites inferiores.
- **F24** (critical, segment 63): “Gastos de moeda única” can make the dollar-value table sound as if it is about purchases in one currency. Dollars are used to group the coins, not to identify how the spends were made.  
  Proposed fix: Entre as moedas de bitcoin gastas uma por transação, proporção das que mostraram um bloqueio de várias chaves, por valor da moeda em dólares no dia
- **F25** (critical, segment 72): “4,2 vezes maior” is ambiguous between a ratio and an increase over the reference frequency. The English reports ratios to the tiny-coin frequency.  
  Proposed fix: <strong>Razões.</strong> A frequência com que as moedas de tamanho médio mostraram um bloqueio de várias chaves foi 4,2 vezes a das moedas minúsculas em 2017–19 (intervalo de 95%: 3,4 a 5,0), 5,8 vezes em 2020–22 (5,2 a 6,3) e 23,7 vezes em 2023–25 (20,0 a 28,4).
- **F26** (critical, segment 72): “A proporção minúscula” says the proportion itself is tiny rather than identifying it as the proportion for tiny coins. That group’s falling share is what explains the large ratio.  
  Proposed fix: A razão de 2023–25 é grande só porque a proporção de moedas minúsculas que mostraram um bloqueio de várias chaves caiu para 0,5%.
- **F27** (critical, segment 75): “Esse último número, 0,30” points to the last number in the preceding list, which is 0,79. The interval belongs to the 2020–22 estimate of 0,30 for the last size group.  
  Proposed fix: Para esse último grupo, a razão de 0,30 em 2020–22 teve um intervalo de 0,21 a 0,42.
- **F28** (critical, segment 76): “Gasto de uma chave do Taproot” can be read as an event in which one key actually signed. The what-if applies to spends that appeared to show a one-key lock. “As moedas … chegariam a 18,4%” also leaves unclear that the percentages are shares within each size group.  
  Proposed fix: Se todas as moedas Taproot gastas em 2023–25 que pareciam ter um bloqueio de uma só chave tivessem, na verdade, um bloqueio oculto de várias chaves, a proporção de moedas com esse tipo de bloqueio seria de 18,4% entre as moedas minúsculas e de 15,9% entre as de tamanho médio.
- **F29** (critical, segment 78): “Uma moeda não é uma posse” denies that a coin can be someone’s property. The limitation is that an individual coin does not represent an owner’s total bitcoin holdings.  
  Proposed fix: <strong>Propriedade e total de bitcoin por proprietário.</strong> Uma moeda não representa todo o bitcoin de um proprietário.
- **F30** (major, segment 78): “Gastar moedas para muitas pessoas” can mean making payments to many recipients. The English says a service can spend coins on behalf of many people.  
  Proposed fix: Um mesmo proprietário pode ter muitas moedas, e uma corretora ou um serviço de carteira pode gastar moedas em nome de muitas pessoas.
- **F31** (major, segment 81): The bold limitation heading says “Moedas” without naming bitcoin, contrary to the glossary rule for headings.  
  Proposed fix: <strong>Moedas de bitcoin que nunca foram gastas.</strong>
- **F32** (critical, segment 82): “Um-entre-vários” does not clearly convey that any one of several keys suffices, and “deixa passar” can mean that the classifier accepts the script rather than fails to detect it.  
  Proposed fix: <strong>Nota técnica.</strong> O classificador conta como bloqueios de várias chaves os padrões em que basta uma entre várias chaves e não detecta um tipo de script Taproot.
- **F33** (critical, segment 82): “Tem poucos gastos” can mean low expenditure. The limitation is a low count of observed spends in the size group.  
  Proposed fix: Há poucas moedas gastas na faixa acima de 100 bitcoin, por isso os números dessa faixa, considerados separadamente, pesam pouco.
- **F34** (critical, segment 87): “Proporção minúscula” describes the proportion as tiny rather than naming its group. “Intervalos acima de nenhuma diferença” obscures the threshold the intervals must clear, and “alta … sobre as moedas” compares a proportion with coins rather than with the mid-sized group’s proportion.  
  Proposed fix: <strong>Testes definidos antes da execução.</strong> A proporção de moedas de tamanho médio que mostraram um bloqueio de várias chaves deve ser pelo menos o dobro da proporção entre as moedas minúsculas, com intervalos inteiramente acima do valor que corresponde à ausência de diferença. Em nenhuma faixa acima de 1 bitcoin, a proporção pode superar em 50% ou mais a das moedas de tamanho médio.
- **F35** (major, segment 88): “Os gastos foram contados” can be read as saying that purchases or expenses were counted. The scan counted coin movements on the public blockchain.  
  Proposed fix: <strong>Varredura congelada.</strong> As ocorrências em que moedas foram gastas foram contadas por meio de uma varredura congelada da blockchain pública, de 1º de janeiro de 2013 a 17 de dezembro de 2025, e agrupadas em seis faixas de tamanho da moeda e quatro períodos.
- **F36** (critical, segment 89): “Nos 99 em 100 restantes, com dados reservados” can make the reserved data sound like an additional set. “Os dois resultados possíveis” also adds an interpretation: the English does not specify that it means two hypothetical outcomes.  
  Proposed fix: Os testes foram executados nos 99 de cada 100 que ficaram reservados para essa etapa, e ambos os resultados foram relatados da mesma forma.
- **F37** (major, segment 93): “Os resultados relatados são a nova execução” equates the results with the run that produced them, and “semente do próprio protocolo” omits that this was the random seed.  
  Proposed fix: Os resultados relatados vêm da nova execução do estudo com a semente do gerador de números aleatórios especificada no próprio protocolo.
- **F38** (major, segment 98): “Veja os tamanhos e como funciona um trabalho” gives no clear referent for “tamanhos” and obscures that the link explains how a commissioned investigation works.  
  Proposed fix: Não é aconselhamento de investimento, jurídico, contábil nem de segurança. <a href="/work-with-us/">Veja as opções de investigação por escopo e como funciona a contratação</a>.

## Could not verify

- The rendered page and chart were not supplied, so I could not verify which segments labelled only “text” are displayed or reused independently.

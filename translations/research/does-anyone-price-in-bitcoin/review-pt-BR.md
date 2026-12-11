# Translation review: /pt/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `a6ba09f4b69efd92afbb90784e98db5952af0b1d9b67028873052f5e2b263cee`; 31063 tokens in, 16215 out; about $0.11.

## Verdict

Somente após as correções abaixo. A tradução não está pronta para publicação: algumas passagens deixam ambíguos o critério de múltiplos de sats, a população a que as porcentagens se referem e o que foi aberto depois de as previsões serem congeladas. A redação sobre o início da liderança em 2025 também precisa distinguir a primeira ultrapassagem do início da liderança duradoura.

## Findings

- **F1** (major, segment 2): “Cada bloco desde 2010, testando previsões” deixa o gerúndio sem sujeito claro e pode fazer parecer que os blocos testaram as previsões. O inglês diz que todos os blocos foram incluídos nos testes.  
  Proposed fix: Todos os blocos desde 2010 foram incluídos em testes com previsões congeladas antes de os dados serem abertos.
- **F2** (minor, segment 3): “Versão 1,0” trata um identificador de versão como número decimal, ao contrário de “v1.2” no segmento 276.  
  Proposed fix: Versão 1.0
- **F3** (critical, segment 6): “Desaparecimento gradual” pode sugerir que os valores redondos em bitcoin estão chegando a desaparecer. “Fading” descreve a perda de frequência, sem esse desfecho.  
  Proposed fix: A maior parte da mudança de longo prazo vem da queda na frequência dos valores redondos em bitcoin.
- **F4** (minor, segment 9): “Pelo critério principal de arredondamento” substitui a referência às principais unidades redondas do bitcoin por uma referência genérica a um único critério.  
  Proposed fix: <b>Quando as pessoas enviam pequenos valores em bitcoin, esses valores hoje são redondos em dólares com mais frequência do que nas principais unidades de arredondamento do bitcoin, sobretudo porque os valores redondos em bitcoin ficaram muito mais raros do que há dez anos; pelo critério mais fino de arredondamento em bitcoin, o bitcoin ainda está à frente.</b>
- **F5** (minor, segment 11): “No dinheiro em que fazem as contas” e “medida de bitcoin redondo” são decalques. A segunda expressão pode dar a entender que a medida se refere ao bitcoin em si, não aos valores.  
  Proposed fix: Use “na moeda em que fazem as contas” e “Assim, a parcela de valores redondos em dólares hoje supera a parcela obtida pelo critério principal de arredondamento em bitcoin.”
- **F6** (minor, segment 13): “A até ±1%” combina um limite unilateral com a notação de uma faixa de dois lados.  
  Proposed fix: Redondo em dólares significa estar dentro de uma faixa de ±1% em torno de 1, 2, 2,5 ou 5 × 10ⁿ USD, ao preço de fechamento do dia, descontada uma linha de base do acaso obtida de faixas a 3–5% de distância.
- **F7** (critical, segment 13): “Resultados da segunda varredura” pode ser lido como os resultados dos testes. O marco anterior aos testes é a abertura dos dados produzidos pela varredura.  
  Proposed fix: As previsões foram congeladas e receberam um carimbo de tempo antes que os dados gerados pela segunda varredura fossem abertos. Depois, foram testadas em uma única execução.
- **F8** (major, segment 19): “A parcela redonda em 1.000 sats” não deixa claro que são os valores das saídas que precisam ser múltiplos exatos de 1.000 sats.  
  Proposed fix: A parcela de saídas com valores que eram múltiplos exatos de 1.000 sats teve média de 21,5% em 2015–19 e de 6,7% em 2022–26.
- **F9** (minor, segment 23): “Redondo em dólares fica entre 1,7% e 5,1%” perde o sujeito da comparação: é a parcela que fica nessa faixa.  
  Proposed fix: A parcela de saídas redondas em dólares fica entre 1,7% e 5,1%, sem tendência clara.
- **F10** (minor, segment 24): “O lado do bitcoin em 2023 pode estar inflado” não identifica o que pode estar inflado. A redação também perde a ênfase de “exactly” no valor padrão.  
  Proposed fix: Em 2023, as medidas de arredondamento em bitcoin podem estar infladas por saídas de <dfn>inscrições</dfn> (moedas de pequeno valor que carregam dados, como imagens, gravados no Bitcoin), cujo valor padrão costuma ser de exatamente 10.000 sats.
- **F11** (minor, segment 28): “No dinheiro em que fazem as contas” repete o decalque do segmento 11.  
  Proposed fix: As pessoas tendem a escolher números redondos na moeda em que fazem as contas.
- **F12** (critical, segment 28): “A cem milionésima parte” é uma formulação ambígua para a unidade: o inglês diz uma parte em cem milhões, não cem milionésimos.  
  Proposed fix: Os valores em bitcoin são contados em <dfn>sats</dfn>: um sat equivale a um bitcoin dividido por cem milhões.
- **F13** (minor, segment 31): “Por tamanho em dólares” torna explícito um detalhe que o original deixa para a definição das classes de tamanho. A unidade está correta no estudo, mas não aparece nesta legenda em inglês.  
  Proposed fix: Parcela das saídas em transações simples que são redondas em cada moeda, em 2025, por classe de tamanho no fechamento diário
- **F14** (minor, segment 39): “Podem estar mudando” preserva a hipótese, mas perde a ideia de mudança gradual em “could be drifting”.  
  Proposed fix: <b>O que mais poderia explicar isso:</b> as duas medidas podem estar mudando aos poucos por razões mecânicas, não comportamentais. Dois mecanismos importam mais.
- **F15** (major, segment 42): “Distinguir as duas explicações” explicita um referente que “tell them apart” não nomeia. Já “menos, mas não nenhum” é um decalque que dificulta a leitura da ressalva de que ainda há valores não detectados.  
  Proposed fix: <b>O que permitiria fazer a distinção:</b> para a detecção, repetir a comparação em dias calmos, quando o preço varia menos e menos valores redondos em dólares ficam fora da contagem (embora alguns ainda fiquem de fora).
- **F16** (minor, segment 46): “Algo em que dão preço às coisas” soa calcado do inglês. “Esse relato” pode ser lido como um relato factual, embora a frase esteja apresentando uma explicação hipotética.  
  Proposed fix: Argumenta que o dinheiro amadurece em estágios: primeiro é algo em que as pessoas poupam, depois algo que usam para pagar e só então algo em que expressam preços. Essa explicação é uma hipótese que este estudo não pode testar.
- **F17** (minor, segment 49): “Faixa de fundo” não remete com clareza às “faixas de acaso” que a tradução usa para a mesma referência nos segmentos 136 e 139.  
  Proposed fix: O troco pode ser contado como redondo em bitcoin, ficar perto de um valor redondo em dólares ou cair na faixa de referência para o acaso, de modo que pode alterar qualquer uma das parcelas.
- **F18** (minor, segment 50): “Só as transações que os financiam ou liquidam são” deixa o predicado truncado em português. “Aqui estão apenas” soa como uma indicação de exibição, não como uma delimitação dos dados.  
  Proposed fix: Pagamentos pela Lightning ou dentro de contas custodiais não são visíveis um a um na cadeia; só são visíveis as transações que os financiam ou liquidam. [...] Os dados aqui se limitam a saídas pequenas <i>na cadeia</i>.
- **F19** (minor, segment 51): “Dedução da taxa do valor enviado” especifica de qual valor a taxa é deduzida. Neste trecho, o inglês diz apenas “fee deduction”; o detalhe aparece expressamente no segmento 240.  
  Proposed fix: Dedução de taxas
- **F20** (minor, segment 53): “Data a liderança duradoura em 2025” é um decalque. A regra indica o início do período de liderança duradoura.  
  Proposed fix: Por isso, pela regra que fixamos de antemão, a liderança duradoura começa em 2025.
- **F21** (minor, segment 54): “O momento é compatível com protocolos de tokens” não deixa claro que o que é compatível com a atividade desses protocolos é o momento em que ocorrem os saltos.  
  Proposed fix: O momento em que ocorrem esses saltos é compatível com a atividade de protocolos de tokens, mas estes dados não permitem identificá-los.
- **F22** (minor, segment 55): “Releu o mesmo blockchain que a varredura anterior que as sugeriu” empilha dois “que” e dificulta identificar o que a primeira varredura sugeriu.  
  Proposed fix: A varredura que testou nossas previsões releu a mesma blockchain examinada na varredura anterior, que sugeriu essas previsões. Portanto, não se trata de uma amostra independente.
- **F23** (major, segment 58): “Principal parcela redonda em bitcoin” pode ser entendida como a maior parcela observada, não como a parcela medida pelo critério principal. “Menor frequência” também é menos explícito que “fading” sobre a queda ao longo do período.  
  Proposed fix: Podemos dizer que, entre as saídas pequenas na cadeia, a parcela líquida de valores redondos em dólares supera a parcela de valores redondos em bitcoin pelo critério principal. Ao longo de dez anos, a maior parte da mudança nessa diferença veio da queda na frequência de valores redondos em bitcoin.
- **F24** (minor, segment 59): “Até onde encontramos” é um decalque que deixa incompleto o qualificativo sobre o alcance da busca.  
  Proposed fix: <b>O que este estudo acrescenta:</b> pelo que encontramos na literatura, esta é a primeira contagem lado a lado de valores redondos em dólares e redondos em bitcoin nas mesmas saídas na cadeia, por tamanho, ao longo de toda a história do Bitcoin.
- **F25** (minor, segment 65): “Dinheiro do dia a dia em que as pessoas dão preço às coisas” é um decalque, assim como no segmento 46. A referência é à moeda em que os preços são expressos.  
  Proposed fix: Se você ouvir que o bitcoin virou dinheiro do dia a dia e que as pessoas expressam preços em bitcoin, o próprio registro contábil do Bitcoin não sustenta essa afirmação.
- **F26** (minor, segment 68): “Ante cerca de 21%” deixa a direção da mudança implícita nos números, enquanto “down from” afirma expressamente que houve queda.  
  Proposed fix: Pelo critério mais fino, que conta os múltiplos de 1.000 sats, a parcela redonda em bitcoin chega a 5,6%, abaixo dos cerca de 21% de 2015–19.
- **F27** (major, segment 72): “A 1.000 sats” pode ser lido como “ao preço de 1.000 sats”. O número é o passo do critério de arredondamento.  
  Proposed fix: Pelo critério dos múltiplos de 1.000 sats, a parcela redonda em bitcoin ainda é maior.
- **F28** (minor, segment 88): “Enviar as novidades” restringe “send updates” a novidades, embora as comunicações descritas incluam avisos de correção.  
  Proposed fix: A Buttondown os processa exclusivamente em nosso nome para enviar atualizações.
- **F29** (minor, segment 93): “Testado contra previsões” é um decalque. O resultado foi avaliado por comparação com as previsões.  
  Proposed fix: <span class="label">Resultado da pesquisa</span> <b>Confirmado, mais restrito.</b> Avaliado por comparação com previsões fixadas antes de os resultados serem examinados.
- **F30** (critical, segment 95): “Antes de os resultados da segunda varredura serem abertos” pode remeter aos resultados dos testes, não aos dados gerados pela varredura que seriam usados nos testes.  
  Proposed fix: <b>Resultado: confirmado, mais restrito.</b> Escrevemos nossas previsões e registramos seu carimbo de tempo no Bitcoin antes que os dados gerados pela segunda varredura fossem abertos. Depois, executamos os testes uma única vez.
- **F31** (major, segment 98): “Mas o teste mais fino em bitcoin não” pode sugerir que o teste em si não se sustenta. O que não se confirma é a previsão avaliada pelo teste mais fino.  
  Proposed fix: A tabela de resultados do protocolo usa esse rótulo quando o cruzamento principal e a queda se mantêm, mas a previsão avaliada pelo teste mais fino em bitcoin não se confirma.
- **F32** (major, segment 99): “2023–24 ficaram empatados” pode ser lido como um empate entre os dois anos. O empate é entre as duas medidas, em cada um desses anos.  
  Proposed fix: Nos dias calmos, os dólares também estavam à frente em 2020–22 entre as transações simples, e houve empate entre as duas medidas em 2023–24.
- **F33** (major, segment 101): “Uma classificação ordena os resultados” pode sugerir que ela estabelece um ranking. Aqui a classificação atribui categorias segundo regras prévias. “Uma interpretação lê o que o padrão significa” é um decalque.  
  Proposed fix: Uma classificação separa os resultados em categorias segundo regras fixadas de antemão, uma inferência vai além dos dados contados com uma verificação estatística, e uma interpretação apresenta uma leitura do significado do padrão.
- **F34** (major, segment 102): “Redondas em 10.000 sats” pode ser entendido como um valor de 10.000 sats ou um arredondamento aproximado. A porcentagem se refere a múltiplos exatos.  
  Proposed fix: 3,9% tinham valores redondos em dólares (descontado o acaso) e 2,0% tinham valores que eram múltiplos exatos de 10.000 sats.
- **F35** (critical, segment 103): “Contando até 1.000 sats” soa como um teto para o valor das saídas. Os 1.000 sats são o passo do critério mais fino, não o valor máximo contado.  
  Proposed fix: Pelo critério que conta os múltiplos exatos de 1.000 sats, 5,6% das mesmas saídas eram redondas em bitcoin. Nesse nível mais fino, o arredondamento em bitcoin ainda lidera.
- **F36** (critical, segment 104): “Saídas simples pequenas redondas em 1.000 sats” faz de “simples” uma classe de saída e não explicita o critério de múltiplos. As duas médias se referem a saídas pequenas de transações simples cujo valor é múltiplo exato de 1.000 sats.  
  Proposed fix: Entre as saídas pequenas em transações simples, a parcela com valores que eram múltiplos exatos de 1.000 sats teve média de 21,5% em 2015–19 e de 6,7% em 2022–26.
- **F37** (major, segment 106): “Redondas em 10.000 sats” não transmite de forma inequívoca que a parcela é de múltiplos exatos, como no segmento 102.  
  Proposed fix: 10,9% tinham valores que eram múltiplos exatos de 10.000 sats, contra 0,4% com valores redondos em dólares.
- **F38** (critical, segment 107): “Pela primeira vez em 2025” escolhe a leitura literal de “first lead”, mas entra em conflito com a liderança em 2020–22 mencionada na mesma frase. Os segmentos 53 e 221 indicam que 2025 é o início da liderança duradoura. “Ficaram empatados” também deve indicar empate entre as medidas, não entre os anos.  
  Proposed fix: Se “first lead” se refere à regra de liderança duradoura: “A liderança duradoura dos dólares começa em 2025, tanto considerando todos os dias quanto considerando apenas os dias calmos. Nos dias calmos, os dólares também estiveram à frente em 2020–22, e houve empate entre as duas medidas em 2023–24.”
- **F39** (major, segment 108): “Arredondamento em 10.000 sats” e “em 1.000 sats” não distinguem claramente o passo do critério de um valor específico ou de uma aproximação.  
  Proposed fix: A vantagem do dólar se mantém na comparação com os múltiplos exatos de 10.000 sats, mas não na comparação com os múltiplos exatos de 1.000 sats.
- **F40** (major, segment 110): “Sem resposta” não exprime tão claramente um status ainda em aberto. “Não é evidência de preços” também pode ser lido como uma afirmação sobre a existência de preços, e não sobre a definição de preços em uma moeda.  
  Proposed fix: Use “Em aberto” como rótulo e “O arredondamento em bitcoin das saídas grandes é compatível com movimentações de custódia, de corretoras e de tesouraria, mas não constitui evidência sobre a moeda em que se definem os preços; os dados não permitem distinguir esses tipos de movimentação.”
- **F41** (major, segment 119): Em “as máximas e mínimas diárias da Kraken XBTUSD”, a posição de “XBTUSD” faz com que pareça parte do nome da fonte, em vez de identificar o par negociado.  
  Proposed fix: Os dias calmos são classificados com dados de uma segunda fonte: as máximas e mínimas diárias do par XBTUSD na <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a>
- **F42** (minor, segment 121): “A até ±1% (simétrico na escala logarítmica)” não deixa claro que a simetria se refere à faixa.  
  Proposed fix: Dentro de uma faixa de ±1%, simétrica na escala logarítmica, em torno de 1, 2, 2,5 ou 5 × 10ⁿ dólares, a partir de US$ 0,50.
- **F43** (minor, segment 129): “Contra o lado do dólar” e “inflam o lado do bitcoin” são decalques que não nomeiam o que é favorecido ou inflado na comparação.  
  Proposed fix: <b>Fatores que desfavorecem os dólares na comparação:</b> a volatilidade esconde valores redondos em dólares (testado em dias calmos). As saídas de inscrições inflam as medidas de arredondamento em bitcoin em 2023.
- **F44** (minor, segment 130): “A favor do lado do dólar” repete o decalque do segmento 129. A expressão entre aspas “comprar US$ X de bitcoin” acrescenta “de bitcoin” ao texto citado, que no original é apenas “buy $X”.  
  Proposed fix: Use “<b>Fatores que favorecem os dólares na comparação:</b>” e “saques do tipo ‘comprar US$ X’”.
- **F45** (major, segment 131): “Nas duas direções” sugere que os efeitos a seguir atuam nas duas direções; “Either way” indica que valem em qualquer caso. Além disso, “0,01 ponto” e “0,1” deixam implícita a unidade: o original apresenta as taxas de acaso em porcentagem e a diferença final em pontos percentuais.  
  Proposed fix: <b>Em qualquer caso:</b> uma saída pode contar nas duas unidades quando o preço está perto de um valor redondo em dólares. A parcela em dólares desconta o que se espera por acaso, enquanto a parcela em bitcoin é bruta. O ajuste do protocolo, que supõe uma distribuição uniforme, subtrai uma taxa de acaso de 0,01% da parcela de múltiplos de 10.000 sats e de 0,1% da parcela de múltiplos de 1.000 sats. Isso não inverte nenhum resultado, mas reduz a 0,03 ponto percentual a vantagem dos múltiplos de 1.000 sats sobre os valores redondos em dólares em 2026.
- **F46** (minor, segment 134): “Cerca de 0,1 ponto” não explicita que a redução é uma diferença entre porcentagens.  
  Proposed fix: Usar a razão exata reduz a parcela em dólares de cada ano em cerca de 0,1 ponto percentual (2025: de 3,94% para 3,82%) e não muda o resultado de nenhum teste nem a ordem das medidas.
- **F47** (minor, segment 135): “Erros [...] do momento dos preços” é um decalque que obscurece a limitação: os intervalos não cobrem erros ligados ao momento a que se referem as cotações.  
  Proposed fix: Eles não cobrem erros ligados à fonte de preços, ao momento a que os preços se referem ou à especificação.
- **F48** (major, segment 136): “A até ±1%” não descreve bem uma faixa simétrica, e “faixas de acaso de 3–5%” pode ser interpretado como sua largura. Os 3–5% indicam a distância em relação ao valor redondo.  
  Proposed fix: <b>Parcelas brutas em dólares.</b> Saídas pequenas em transações simples: parcela na faixa de ±1% em torno de um valor redondo em dólares, parcela nas faixas de acaso situadas a 3–5% desse valor e parcela líquida usada nesta página (a parcela da faixa próxima menos metade da parcela nas faixas de acaso).
- **F49** (critical, segment 143): “Antes de os resultados da segunda varredura serem abertos” confunde potencialmente os dados gerados na varredura com os resultados dos testes. A distinção importa porque o trecho seguinte discute separadamente quando os resultados foram consultados.  
  Proposed fix: O protocolo de confirmação e sua emenda receberam carimbos de tempo no Bitcoin nos blocos 979.441 (9 de dezembro de 2026, 15:59 UTC) e 979.463 (19:38 UTC), antes que os dados gerados pela segunda varredura fossem abertos.
- **F50** (minor, segment 221): “2021 tem poucos dias demais para avaliar” é um decalque. “Os dois anos empatados” também pode sugerir empate entre os anos, e não entre as medidas.  
  Proposed fix: Use “nesse recorte, não há dias suficientes para avaliar 2021, e os dólares estão à frente em 2023” e “os dois anos em que houve empate entre as medidas, 2023–24”.
- **F51** (major, segment 222): “Usou as transações simples como principal” não identifica a população principal e pode fazer parecer que a unidade observada era a transação. Trata-se das saídas em transações simples.  
  Proposed fix: Nosso código adotou como população principal as saídas em transações simples.
- **F52** (minor, segment 222): “Têm poucos dados” pode sugerir lacunas na coleta, quando “thin” caracteriza dias com poucas negociações. “Em que o cruzamento poderia cair” é um decalque.  
  Proposed fix: Nos primeiros dias da <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> (outubro de 2013), há poucas negociações registradas, e dias com uma única negociação contam como calmos. Isso não afeta nenhum dos anos a partir de 2014 em que a ultrapassagem poderia ocorrer.
- **F53** (major, segment 238): “Os dólares também lideram a 10.000 sats” pode ser lido como referência a um preço. A liderança é na comparação com a parcela de múltiplos de 10.000 sats.  
  Proposed fix: Agrupando todos os formatos, a parcela redonda em dólares também supera a parcela de múltiplos de 10.000 sats em 2025 (3,66% contra 2,34%) e em 2026 (2,63% contra 1,65%).
- **F54** (major, segment 242): “Saídas não nulas” pode indicar que os registros não estavam ausentes ou marcados como nulos. “Non-zero outputs” exclui saídas de valor zero.  
  Proposed fix: O trabalho mediu a precisão decimal de cerca de 1,28 bilhão de saídas com valor diferente de zero, até o bloco 613.999.
- **F55** (minor, segment 242): “Escrita até o último satoshi” pode sugerir uma referência ao último satoshi da quantidade, em vez da última casa decimal usada. “Uma espécie de fantasia” troca o qualificativo de grau “somewhat” por uma ideia de categoria.  
  Proposed fix: Use “A parcela de saídas com valores expressos até a casa de um satoshi” e mantenha a citação com a tradução “still somewhat of a fantasy” (“ainda um tanto fantasioso”).
- **F56** (major, segment 243): A aposição “Kappos e coautores [...], um estudo” identifica os autores como se fossem o estudo. “Transferências avulsas” também não deixa inequívoco que o contraste é com transações que contêm várias transferências.  
  Proposed fix: Use “Em um estudo sobre métodos de agrupamento de endereços, <a href="https://arxiv.org/abs/2403.00523">Kappos e coautores</a> (2024, arXiv 2403.00523) partem do pressuposto” e “com valores em dólares inteiros muito mais frequentes nas transações com uma única transferência do que nas transações com várias transferências”.
- **F57** (minor, segment 244): “Verificação em dias calmos contra as oscilações” pode sugerir que a verificação combate as oscilações. Em “terem se tornado menos frequentes, que a BitMEX já tinha visto”, o relativo não tem antecedente claro.  
  Proposed fix: Use “com uma verificação em dias calmos para avaliar o efeito das oscilações de preço” e “A maior parte da mudança de longo prazo vem da queda na frequência dos valores redondos em bitcoin, tendência que a <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> já havia observado na sua análise dos valores em bitcoin.”
- **F58** (minor, segment 246): “Protocolos carimbados no tempo” é um decalque. O glossário oferece “carimbo de tempo” para nomear o que acompanha os protocolos.  
  Proposed fix: Os dados, o código, os protocolos com carimbo de tempo, todas as revisões com nossas respostas e instruções para citar este estudo.
- **F59** (minor, segment 250): “Uma equipe [...] e duas rodadas [...] foram respondidas” é uma construção truncada em português. O que recebeu resposta foram os achados da equipe e das revisões.  
  Proposed fix: Respondemos aos achados de uma equipe vermelha (red team) de IA e de duas rodadas de revisão externa por IA (revisão por IA, não revisão por pares); cada achado e nossa resposta estão na pasta de revisões.
- **F60** (minor, segment 253): “Carimbados no tempo no Bitcoin” repete o decalque de “timestamped” e torna a sequência de complementos pouco natural.  
  Proposed fix: Protocolo de confirmação e emenda com carimbo de tempo registrado no Bitcoin
- **F61** (minor, segment 267): “Contestador e edição” deixa incerto se o rótulo descreve uma pessoa e uma ação ou duas funções da rodada. Se forem atividades, “contestação” é o termo do glossário.  
  Proposed fix: Se o par nomeia as atividades da rodada: “Revisão externa por IA, rodada 2 (contestação e edição)”.
- **F62** (minor, segment 274): “De 2010-08-16 a 2026-12-09” mantém a ordem ano–mês–dia na prosa, em vez da ordem dia–mês–ano da localização brasileira. Os meses já estão em algarismos no inglês e devem continuar assim.  
  Proposed fix: De 16/08/2010 a 09/12/2026
- **F63** (minor, segment 277): “A equipe vermelha [...] sem edição” pode fazer parecer que “sem edição” modifica a própria equipe. O link dá acesso ao material produzido pela equipe.  
  Proposed fix: <b>Revisões:</b> <a href="/research/does-anyone-price-in-bitcoin/materials/#reviews">a revisão de artefatos, o relatório da equipe vermelha (red team) de IA (25 achados) e as duas revisões externas por IA</a>, sem edição, com nossa resposta a cada achado.
- **F64** (major, segment 299): “Toda fonte citada tem link” não preserva com exatidão o escopo de “every named source”. “Para [...] abrir os links” descreve o ato de abri-los, enquanto “for [...] open links” indica uma finalidade da revisão ligada ao acesso pelos links.  
  Proposed fix: Use “toda fonte mencionada pelo nome tem link” e “<span class="muted">Motivo: revisão da página publicada pelo fundador para verificar a legibilidade e o acesso pelos links.</span>”
- **F65** (minor, segment 302): “Mesmo que este site não esteja” deixa a condição de disponibilidade truncada em português.  
  Proposed fix: Na publicação, a página, seus dados e seu código são salvos em arquivos públicos independentes, para que continuem disponíveis mesmo se este site sair do ar.

## Could not verify

- Se “first lead” no segmento 107 é intencionalmente uma referência abreviada à liderança duradoura definida nos segmentos 53 e 221.
- Se “challenger” no segmento 267 nomeia um papel formal da revisão ou a atividade de contestação.
- Se “open links” no segmento 299 significa especificamente links funcionais ou links que levam a material de acesso público.
- Se algum texto descritivo de link interno é também o título oficial da página de destino; os títulos das páginas vinculadas não foram fornecidos.

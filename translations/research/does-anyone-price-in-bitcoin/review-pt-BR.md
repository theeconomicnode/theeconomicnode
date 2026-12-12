# Translation review: /pt/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `199219bf2467791bb243d985f55672416c3b22c44f3bd85e5067e0eadc702187`; 31548 tokens in, 17102 out; about $0.12.

## Verdict

Somente após as correções abaixo. Antes da publicação, é preciso distinguir os dados gerados pela segunda varredura dos resultados dos testes, explicitar que os critérios em sats se referem a múltiplos exatos e corrigir as unidades e algumas ressalvas que a tradução deixou ambíguas.

## Findings

- **F1** (major, segment 2): “Cada bloco desde 2010, testando previsões” deixa sem sujeito a ação de testar e não diz claramente que os blocos foram analisados com as previsões já congeladas.  
  Proposed fix: A análise cobre todos os blocos desde 2010 e usa previsões congeladas antes da abertura dos dados.
- **F2** (minor, segment 3): “Versão 1,0” aplica a convenção de números decimais a um identificador de versão. O identificador do original é “1.0”, assim como “v1.2” é preservado no segmento 282.  
  Proposed fix: Versão 1.0
- **F3** (critical, segment 6): “Desaparecimento gradual” pode sugerir que os valores acabaram desaparecendo. “Fading” indica que ficaram menos frequentes.  
  Proposed fix: A maior parte da mudança de longo prazo vem da queda na frequência dos valores redondos em bitcoin.
- **F4** (major, segment 9): “Pelo critério principal de arredondamento” troca a referência às principais unidades redondas do bitcoin por um critério singular, sem explicitar a que moeda ele se aplica.  
  Proposed fix: esses valores hoje são redondos em dólares com mais frequência do que nas principais unidades redondas do bitcoin
- **F5** (minor, segment 11): “No dinheiro em que fazem as contas” é um decalque de “in the money they count in”; “medida de bitcoin redondo” faz parecer que é o bitcoin, e não o valor, que é redondo.  
  Proposed fix: Use “na moeda em que fazem as contas” e “Assim, a parcela de valores redondos em dólares hoje supera a parcela de valores redondos em bitcoin pelo critério principal.”
- **F6** (major, segment 13): “Resultados da segunda varredura” pode ser entendido como os resultados dos testes. O marco temporal se refere à abertura dos dados produzidos pela varredura.  
  Proposed fix: As previsões foram congeladas e receberam carimbo de tempo antes de serem abertos os dados gerados pela segunda varredura. Elas foram testadas em uma única execução.
- **F7** (major, segment 13): Em “os meses de spam de 2015 são removidos ou o período começa em 2016 (ambos pré-registrados)”, “ambos” não tem como antecedente explícito as duas verificações. São elas, não os meses ou o período, que foram pré-registradas.  
  Proposed fix: A parcela continua menor quando se excluem os meses de spam de 2015 ou se inicia o período em 2016 (duas verificações pré-registradas), e também na análise exploratória de sensibilidade do denominador para saídas de tokens.
- **F8** (minor, segment 13): “Estar a até ±1% de” sobrepõe a expressão de limite à notação para a faixa em ambos os sentidos.  
  Proposed fix: Redondo em dólares significa estar dentro de uma faixa de ±1% em torno de 1, 2, 2,5 ou 5 × 10ⁿ USD no fechamento diário
- **F9** (major, segment 18): “Incluindo também os múltiplos de 1.000 sats” pode sugerir somar dois grupos. Os múltiplos de 10.000 sats já fazem parte do conjunto usado para obter 5,6%.  
  Proposed fix: Pelo critério de múltiplos exatos de 1.000 sats, 5,6% eram redondas em bitcoin.
- **F10** (major, segment 19): “A parcela redonda em 1.000 sats” pode ser lida como a parcela de saídas de valor igual a 1.000 sats, em vez da parcela de múltiplos exatos.  
  Proposed fix: a parcela de saídas com valores que são múltiplos exatos de 1.000 sats teve média de 21,5% em 2015–19 e de 6,7% em 2022–26.
- **F11** (minor, segment 23): “Redondo em dólares fica entre” omite o substantivo necessário no texto corrido: o que fica na faixa indicada é a parcela.  
  Proposed fix: A parcela de saídas redondas em dólares fica entre 1,7% e 5,1%, sem tendência clara.
- **F12** (minor, segment 24): “10.000 sats é um valor padrão comum” não preserva a ênfase em “exactly”, relevante porque o teste exige um múltiplo exato.  
  Proposed fix: para as quais um valor padrão comum é de exatamente 10.000 sats.
- **F13** (minor, segment 24): “A escala estica os números pequenos” pode soar como se a escala modificasse os valores, não sua representação no gráfico.  
  Proposed fix: A escala amplia a região dos valores baixos para manter as três linhas visíveis.
- **F14** (minor, segment 28): “No dinheiro em que fazem as contas” e “aparecem na cadeia” são decalques que dificultam a leitura do exemplo.  
  Proposed fix: As pessoas tendem a escolher números redondos na moeda em que fazem as contas. Quem faz as contas em dólares envia US$ 50, e esse valor aparece na cadeia como um valor quebrado, por exemplo 0,00052381 BTC.
- **F15** (critical, segment 28): “A cem milionésima parte” não é uma forma ordinal clara para “a hundred-millionth” e deixa incerta a relação entre sat e bitcoin.  
  Proposed fix: Os valores em bitcoin são contados em <dfn>sats</dfn>: um sat corresponde a um bitcoin dividido por cem milhões.
- **F16** (minor, segment 36): “Subiu 2,3 pontos e a de bitcoin caiu 0,7” deixa a unidade implícita justamente no trecho que compara duas variações em parcelas percentuais.  
  Proposed fix: a parcela em dólares subiu 2,3 pontos percentuais e a de bitcoin caiu 0,7 ponto percentual.
- **F17** (minor, segment 36): “Sobre em que dinheiro as pessoas fazem as contas” é um decalque que dificulta a leitura.  
  Proposed fix: sobre a moeda em que as pessoas fazem as contas
- **F18** (minor, segment 40): “Um pagamento digitado como exatamente US$ 50” soa mecânico e põe a ação de digitar no pagamento, não no valor informado.  
  Proposed fix: um pagamento cujo valor foi digitado como US$ 50 exatos pode ficar fora da nossa faixa de ±1% e não ser contado.
- **F19** (major, segment 42): “Menos, mas não nenhum” é um decalque que torna pouco clara a ressalva de que alguns valores redondos em dólares ainda ficam de fora.  
  Proposed fix: quando o preço oscila menos e menos valores redondos em dólares ficam fora da contagem, embora alguns ainda fiquem.
- **F20** (minor, segment 42): “Um teste de bitcoin que acompanhe a escala do valor” não expressa com clareza que é o critério de arredondamento que deve variar com o valor da saída.  
  Proposed fix: Para avaliar o efeito do passo em sats, é preciso um teste de arredondamento em bitcoin cujo critério varie de acordo com o valor da saída.
- **F21** (minor, segment 44): “Se US$ 50 redondos são um preço ou a compra” equipara o valor observado ao ato da compra, em vez de perguntar o que o valor representa.  
  Proposed fix: e se um valor redondo de US$ 50 corresponde a um preço ou à compra de US$ 50 de bitcoin.
- **F22** (major, segment 46): “Algo com que gastam” pode ser lido como aquilo com que as pessoas gastam dinheiro, não como o meio de pagamento. “Dão preço às coisas” também obscurece a ideia de expressar preços naquela moeda.  
  Proposed fix: primeiro, algo que as pessoas usam para poupar; depois, para pagar; e só então, para expressar preços.
- **F23** (minor, segment 46): “Esse relato” sugere uma narração de fatos, enquanto “that account” retoma a explicação proposta no ensaio.  
  Proposed fix: Essa explicação é uma hipótese que este estudo não pode testar:
- **F24** (major, segment 49): “Faixa de fundo” não identifica a faixa de referência usada para estimar a incidência por acaso, já chamada de “faixa de acaso” na parte técnica.  
  Proposed fix: O troco pode ser contado como redondo em bitcoin, ficar perto de um valor redondo em dólares ou cair na faixa de referência usada para estimar o acaso
- **F25** (minor, segment 50): “Só as transações que os financiam ou liquidam são” deixa a ressalva com uma elipse pouco natural, e “Aqui estão apenas” não enuncia claramente o escopo dos dados.  
  Proposed fix: Use “Na cadeia, só aparecem as transações que financiam ou liquidam esses pagamentos” e “Aqui, os dados se limitam a saídas pequenas <i>na cadeia</i>.”
- **F26** (minor, segment 51): “Um valor redondo de US$ 50 pode ser alguém [...] ou uma carteira” confunde o valor observado com a pessoa ou a ferramenta que pode ter dado origem a ele.  
  Proposed fix: Um valor redondo de US$ 50 pode resultar da compra de US$ 50 de bitcoin ou do uso de uma carteira em que se digita o valor em dólares, em vez de corresponder a um preço de US$ 50.
- **F27** (major, segment 51): “Dedução da taxa do valor enviado” acrescenta uma restrição que não está em “fee deduction”. O original só especifica essa modalidade no segmento 246.  
  Proposed fix: dedução de taxas
- **F28** (minor, segment 53): “Próximas demais para decidir” não explicita o que não foi possível determinar; “data a liderança duradoura em 2025” é um decalque.  
  Proposed fix: em 2023–24, as duas parcelas ficaram próximas demais para determinar qual estava à frente. Por isso, a regra que fixamos de antemão situa em 2025 o início da liderança duradoura dos dólares.
- **F29** (critical, segment 54): Em “estes dados não conseguem identificá-los”, o pronome remete a “protocolos de tokens”. No contexto da análise de sensibilidade, a limitação é não poder identificar as saídas associadas a tokens. O pronome “them” do original admite as duas leituras.  
  Proposed fix: A época desses saltos é compatível com a atividade de protocolos de tokens, mas estes dados não permitem identificar quais saídas estão associadas a tokens.
- **F30** (minor, segment 55): “Divisões que a varredura anterior não tinha” soa como se a varredura em si tivesse partes, em vez de se referir aos recortes usados para analisar os dados.  
  Proposed fix: Ela testa previsões fixadas de antemão, usando recortes que a varredura anterior não oferecia.
- **F31** (minor, segment 59): “Até onde encontramos” é um decalque. A ressalva diz que a afirmação de prioridade se limita ao que a busca encontrou.  
  Proposed fix: <b>O que este estudo acrescenta:</b> entre os trabalhos que encontramos, este é o primeiro a contar lado a lado os valores redondos em dólares e em bitcoin nas mesmas saídas na cadeia, por tamanho, ao longo de toda a história do Bitcoin.
- **F32** (minor, segment 62): “Acompanhe a escala do valor” torna pouco clara a relação entre o valor da saída e o critério do teste.  
  Proposed fix: Um teste de arredondamento em bitcoin cujo critério varie de acordo com o valor da saída conta a mesma história?
- **F33** (minor, segment 65): “Dinheiro do dia a dia em que as pessoas dão preço às coisas” é um decalque que obscurece a denominação dos preços.  
  Proposed fix: Se você ouvir que o bitcoin virou dinheiro do dia a dia e que as pessoas expressam preços em bitcoin, o próprio registro contábil do Bitcoin não sustenta essa afirmação.
- **F34** (major, segment 65): “Não é o que uma loja cobra” deixa o referente de “é” indefinido. A ressalva distingue a forma como os valores aparecem na cadeia dos preços cobrados por lojas.  
  Proposed fix: Isso não mostra quanto uma loja cobra e não diz nada sobre o bitcoin como investimento.
- **F35** (minor, segment 68): “Ante cerca de 21%” dá os números, mas deixa implícita a direção da mudança que “down from” enuncia.  
  Proposed fix: Pelo critério de múltiplos exatos de 1.000 sats, a parcela redonda em bitcoin chega a 5,6%, abaixo dos cerca de 21% em 2015–19.
- **F36** (major, segment 72): “A 1.000 sats” pode ser entendido como referência a um valor específico, não ao critério de múltiplos exatos desse valor.  
  Proposed fix: Pelo critério de múltiplos exatos de 1.000 sats, o arredondamento em bitcoin ainda lidera.
- **F37** (minor, segment 82): Se “Why we fix our tests before looking at the results” for o título da página própria citada, a versão só em português contraria a regra de manter o título em inglês seguido da tradução entre colchetes.  
  Proposed fix: Se for o título, use: <a href="/methods/notes/why-we-timestamp-protocols/">Why we fix our tests before looking at the results [Por que fixamos nossos testes antes de olhar os resultados]</a>.
- **F38** (minor, segment 83): “Cada achado é [...] reexecutado” soa como se o achado em si fosse um procedimento executável.  
  Proposed fix: <a href="/methods/">Nossos métodos: como testamos cada achado, reexecutamos a análise e revisamos o achado.</a>
- **F39** (minor, segment 95): “Pode ser lido sem esta camada” indica que a leitura é possível, mas não transmite com a mesma clareza que o artigo é completo por si só.  
  Proposed fix: Para especialistas; o artigo acima não depende desta camada.
- **F40** (minor, segment 99): “Testado contra previsões” é um decalque que obscurece a comparação entre o resultado e as previsões.  
  Proposed fix: Avaliado por comparação com previsões fixadas antes de os resultados serem examinados.
- **F41** (critical, segment 101): “Antes de os resultados da segunda varredura serem abertos” pode confundir os dados de entrada dos testes com os resultados dos testes. A divulgação dos resultados exploratórios da primeira varredura e a abertura dos dados da segunda são eventos distintos.  
  Proposed fix: <b>Resultado: confirmado, mais restrito.</b> Registramos nossas previsões por escrito e as carimbamos no Bitcoin antes de serem abertos os dados gerados pela segunda varredura. Depois, executamos os testes uma única vez. Os resultados exploratórios da primeira varredura já eram conhecidos e são divulgados no protocolo: a primeira varredura sugeriu as previsões, e a segunda as testou.
- **F42** (major, segment 104): “Mas o teste mais fino em bitcoin não” pode dar a entender que o teste é inválido. O que não se sustenta é a previsão avaliada por esse teste.  
  Proposed fix: quando o cruzamento principal e a queda se mantêm, mas a previsão avaliada pelo critério mais fino de arredondamento em bitcoin não se confirma.
- **F43** (major, segment 105): “2023–24 ficaram empatados” pode ser lido como um empate entre os dois anos, não entre as duas medidas em cada ano.  
  Proposed fix: Nos dias calmos, os dólares também estavam à frente em 2020–22 entre as transações simples, e houve empate entre as duas medidas em 2023 e em 2024.
- **F44** (major, segment 107): “Ordena os resultados” sugere estabelecer uma ordem. “Sorts results by rules” descreve a atribuição de categorias.  
  Proposed fix: uma classificação separa os resultados em categorias segundo regras fixadas de antemão
- **F45** (major, segment 107): “Qualificam [...] um achado” pode ser lido como atribuir uma qualificação ou validar o achado. “Qualifies” significa acrescentar ressalvas.  
  Proposed fix: O status só muda quando evidências posteriores reproduzem um achado, introduzem ressalvas a ele ou o contradizem; este relatório nunca é reescrito.
- **F46** (major, segment 108): “2,0% eram redondas em 10.000 sats” não deixa claro que 10.000 sats é a unidade do critério, não o valor das saídas.  
  Proposed fix: e 2,0% tinham valores que eram múltiplos exatos de 10.000 sats.
- **F47** (critical, segment 109): “Contando até 1.000 sats” soa como um limite máximo para os valores contados, não como o uso do critério de múltiplos de 1.000 sats.  
  Proposed fix: Pelo critério de múltiplos exatos de 1.000 sats, 5,6% das mesmas saídas eram redondas em bitcoin; nesse nível mais fino, o arredondamento em bitcoin ainda lidera.
- **F48** (major, segment 110): “Saídas simples pequenas redondas em 1.000 sats” atribui “simples” às saídas, não às transações, e pode fazer 1.000 sats parecer o valor das saídas, não a unidade do critério.  
  Proposed fix: Entre as saídas pequenas em transações simples, a parcela com valores que eram múltiplos exatos de 1.000 sats teve média de 21,5% em 2015–19 e de 6,7% em 2022–26.
- **F49** (major, segment 112): “10,9% eram redondas em 10.000 sats” pode ser interpretado como a proporção de saídas de 10.000 sats, não de múltiplos exatos desse valor.  
  Proposed fix: 10,9% tinham valores que eram múltiplos exatos de 10.000 sats, contra 0,4% redondas em dólares.
- **F50** (major, segment 113): “2023–24 ficaram empatados” pode sugerir que os anos empataram entre si. O empate é entre as medidas, em cada ano.  
  Proposed fix: nos dias calmos, os dólares também estavam à frente em 2020–22, e houve empate entre as duas medidas em 2023 e em 2024.
- **F51** (major, segment 114): “Arredondamento em 10.000 sats” e “arredondamento em 1.000 sats” podem sugerir arredondar os valores para essas quantias. O teste conta valores que já são múltiplos exatos.  
  Proposed fix: A vantagem do dólar se mantém na comparação com a parcela de múltiplos exatos de 10.000 sats, mas não com a de múltiplos exatos de 1.000 sats.
- **F52** (critical, segment 116): “Não é evidência de preços” troca a limitação sobre “pricing”, a definição dos preços, por uma afirmação imprecisa sobre os preços em si.  
  Proposed fix: O arredondamento em bitcoin das saídas grandes é compatível com movimentações de custódia, de corretoras e de tesouraria, mas não constitui evidência sobre a definição de preços; os dados não permitem distinguir essas movimentações.
- **F53** (major, segment 125): “Máximas e mínimas diárias da Kraken XBTUSD” faz XBTUSD parecer parte do nome da fonte. Trata-se do par negociado na Kraken.  
  Proposed fix: Os dias calmos são classificados com base em uma segunda fonte: as máximas e mínimas diárias do par XBTUSD na <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a>
- **F54** (minor, segment 127): “A até ±1% (simétrico na escala logarítmica) de” combina duas formas de expressar o limite e deixa sem referente claro o adjetivo “simétrico”.  
  Proposed fix: Dentro de uma faixa de ±1%, simétrica na escala logarítmica, em torno de 1, 2, 2,5 ou 5 × 10ⁿ dólares, a partir de US$ 0,50.
- **F55** (minor, segment 134): “Um teste que acompanhe a escala do valor” não deixa claro que o teste muda de acordo com o valor da saída.  
  Proposed fix: Para a próxima varredura, está previsto um teste cujo critério varie de acordo com o valor da saída e que seja aplicado às duas moedas.
- **F56** (minor, segment 136): “Tirado da cadeia usuários” soa como se os usuários tivessem sido removidos, em vez de terem possivelmente transferido sua atividade para fora da cadeia.  
  Proposed fix: A pressão das taxas e a Lightning podem ter levado usuários que fazem as contas em sats a operar fora da cadeia.
- **F57** (major, segment 137): “Nas duas direções” apresenta a dupla classificação como se fosse um viés em ambas as direções. “Either way” introduz uma ressalva que vale independentemente de qual lado seja favorecido.  
  Proposed fix: <b>Independentemente da direção do viés:</b>
- **F58** (critical, segment 137): “0,01 ponto [...] e 0,1” não preserva a notação percentual das duas parcelas subtraídas no original; “0,03 ponto” deixa incompleta a unidade da diferença final.  
  Proposed fix: O ajuste do protocolo para os sats, sob a hipótese de acaso uniforme (subtrair 0,01% no nível de 10.000 sats e 0,1% no de 1.000 sats), não inverte nenhum resultado, mas reduz para 0,03 ponto percentual a vantagem, em 2026, dos múltiplos de 1.000 sats sobre os valores redondos em dólares.
- **F59** (minor, segment 140): “Cerca de 0,1 ponto” deixa implícita a unidade da variação na parcela anual.  
  Proposed fix: cerca de 0,1 ponto percentual
- **F60** (major, segment 142): “Faixas de acaso de 3–5%” pode ser lido como a largura das faixas. Os percentuais indicam a distância em relação ao valor redondo.  
  Proposed fix: <b>Parcelas brutas em dólares.</b> Saídas pequenas em transações simples: parcela dentro da faixa de ±1% em torno de um valor redondo em dólares, parcela nas faixas de acaso situadas a 3–5% desse valor e parcela líquida usada nesta página (a parcela da faixa próxima menos metade da parcela nas faixas de acaso).
- **F61** (major, segment 148): “O que testamos, antes de olhar” pode indicar que os testes foram executados antes de se olhar os dados. A seção trata do que foi definido antes da abertura dos dados da segunda varredura.  
  Proposed fix: O que decidimos testar antes de olhar os dados da segunda varredura
- **F62** (critical, segment 149): “Resultados da segunda varredura” pode confundir os dados gerados pela varredura com os resultados dos testes, que o restante do parágrafo menciona separadamente.  
  Proposed fix: O protocolo de confirmação e sua emenda receberam carimbo de tempo no Bitcoin nos blocos 979.441 (9 de dezembro de 2026, 15:59 UTC) e 979.463 (19:38 UTC), antes de serem abertos os dados gerados pela segunda varredura.
- **F63** (minor, segment 163): “Saídas pequenas, transações em formato de lote contra simples” deixa truncada a relação entre as saídas e os dois grupos de transações.  
  Proposed fix: Saídas pequenas: comparação entre transações em formato de lote e transações simples (resultado apresentado, sem classificação de aprovado ou reprovado)
- **F64** (minor, segment 177): “A queda [...] não foi um teste congelado” trata a queda observada como se fosse um teste. A ressalva diz que ela não foi objeto de um teste congelado.  
  Proposed fix: A queda na parcela de múltiplos de 10.000 sats (16,24% em 2015–19 contra 2,99% em 2022–26) não foi objeto de um teste congelado e é apenas descritiva.
- **F65** (minor, segment 227): “2021 tem poucos dias demais para avaliar e 2023 tem os dólares à frente” é um decalque que torna pouco clara a classificação de cada ano.  
  Proposed fix: Também é 2025 nos dias muito calmos (amplitude de até 2%): nesse recorte, houve dias de menos em 2021 para determinar qual medida ficou à frente, e os dólares ficaram à frente em 2023.
- **F66** (major, segment 227): “Os dois anos empatados” pode sugerir que 2023 e 2024 empataram entre si, em vez de haver empate entre as duas medidas em cada ano.  
  Proposed fix: E 2023 e 2024, anos em que houve empate entre as duas medidas, são justamente os anos em que suspeitamos de distorção.
- **F67** (major, segment 228): “Usou as transações simples como principal” deixa implícito o que era principal, e “as duas” não identifica as populações cujos resultados coincidem. A distinção importa porque o código e a emenda não especificam o mesmo grupo principal.  
  Proposed fix: Nosso código usou as transações simples como população principal. Essa escolha foi incluída em um commit do código e anotada no log antes da execução, mas não está no texto congelado. As duas populações dão 2025 e a classe C1.
- **F68** (major, segment 228): “Têm poucos dados” pode sugerir ausência de dados em geral. No contexto de “single-trade days”, “thin” se refere à escassez de registros de negociação nos primeiros dias.  
  Proposed fix: O histórico da <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> registra poucas negociações nos primeiros dias (outubro de 2013), e os dias com uma única negociação contam como calmos.
- **F69** (minor, segment 244): “Os dólares também lideram a 10.000 sats” faz 10.000 sats parecer um valor em que ocorre a liderança, não a unidade do critério de comparação.  
  Proposed fix: Agrupando todos os formatos, a parcela redonda em dólares também supera a dos múltiplos exatos de 10.000 sats em 2025 (3,66% contra 2,34%) e em 2026 (2,63% contra 1,65%).
- **F70** (major, segment 246): “Em lotes e outros formatos” não diz que lote é uma classificação pelo formato da transação. Isso pode ser lido como identificação de operações de pagamento em lote, algo que o estudo não faz.  
  Proposed fix: Saídas de CoinJoin de denominação fixa provavelmente aparecem sobretudo em transações em formato de lote ou em transações de outros formatos, embora algumas possam aparecer em transações simples.
- **F71** (critical, segment 248): “Os valores em bitcoins inteiros caíram de cerca de 10% das saídas [...] para cerca de 0,6%” atribui a queda aos valores, quando os percentuais se referem à parcela de saídas com valor em bitcoins inteiros.  
  Proposed fix: e a parcela de saídas com valores em bitcoins inteiros caiu de cerca de 10% em 2012 para cerca de 0,6% a partir de 2019.
- **F72** (minor, segment 249): “Kappos e coautores [...], um estudo” põe o estudo em aposição aos autores, como se fossem a mesma coisa.  
  Proposed fix: <a href="https://arxiv.org/abs/2403.00523">Kappos e coautores</a> (2024, arXiv 2403.00523), em um estudo sobre métodos de agrupamento de endereços, partem do pressuposto de que
- **F73** (major, segment 250): “Uma verificação em dias calmos contra as oscilações de preço” pode ser lido como uma medida para neutralizar as oscilações. É uma verificação da comparação em dias com menor oscilação.  
  Proposed fix: e com uma verificação em dias calmos para avaliar se a comparação muda quando o preço oscila menos.
- **F74** (minor, segment 250): Em “vem de os valores [...] terem se tornado menos frequentes, que a BitMEX já tinha visto”, o antecedente de “que” não está claro. O trabalho anterior observou a queda na frequência.  
  Proposed fix: A maior parte da mudança de longo prazo vem da queda na frequência dos valores redondos em bitcoin, algo que a <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> já havia observado na análise dos valores em bitcoin.
- **F75** (minor, segment 252): “Protocolos carimbados no tempo [...] e como citar” combina um decalque com uma enumeração truncada.  
  Proposed fix: <span class="ld">Os dados, o código, os protocolos com carimbo de tempo, todas as revisões acompanhadas das nossas respostas e instruções para citar este estudo.</span>
- **F76** (minor, segment 256): “Uma equipe [...] e duas rodadas [...] foram respondidas” soa como se as respostas fossem à equipe ou às rodadas em si, não às avaliações.  
  Proposed fix: Respondemos à avaliação da equipe vermelha (red team) de IA e às duas rodadas de revisão externa por IA (revisão por IA, não revisão por pares); cada achado e nossa resposta correspondente estão na pasta de revisões.
- **F77** (minor, segment 259): “Carimbados no tempo no Bitcoin” é um decalque. O termo do glossário para o registro é “carimbo de tempo”.  
  Proposed fix: Protocolo de confirmação e emenda com carimbo de tempo no Bitcoin
- **F78** (minor, segment 265): “Código e dados fixados” não explicita que “pinned” diz respeito às versões exatas usadas para reproduzir as execuções.  
  Proposed fix: Reexecução independente das duas execuções com as versões fixadas do código e dos dados
- **F79** (minor, segment 280): “De 2010-08-16 a 2026-12-09” mantém o formato ISO em um intervalo apresentado em prosa, fora do padrão de datas em pt-BR do glossário.  
  Proposed fix: de 16 de agosto de 2010 a 9 de dezembro de 2026
- **F80** (minor, segment 286): Em “cada estudo que as usa na nossa página de medidas”, a posição de “na nossa página de medidas” permite a leitura de que o estudo usa as definições na página, em vez de ser ali listado.  
  Proposed fix: Nossa <a href="/methods/measures/">página de medidas</a> lista as definições compartilhadas e, para cada uma, todos os estudos que a usam.
- **F81** (minor, segment 305): “Toda fonte citada tem link” amplia “every named source” para qualquer fonte citada, mesmo que não seja mencionada nominalmente.  
  Proposed fix: toda fonte mencionada nominalmente tem um link
- **F82** (major, segment 305): “Para facilitar a leitura e abrir os links” transforma “open links” no ato de abrir os links, em vez de indicar a acessibilidade dos links como um critério da revisão.  
  Proposed fix: <span class="muted">Motivo: revisão da página publicada pelo fundador, com foco na legibilidade e na acessibilidade dos links.</span>

## Could not verify

- Se o texto do link no segmento 82 é o título oficial da página vinculada ou apenas um rótulo descritivo.
- Se “first lead” no segmento 113 é abreviação de “primeiro ano da liderança duradoura”, como definido no segmento 227. A leitura literal de “pela primeira vez” não se concilia com os anos anteriores de liderança citados no próprio segmento 113 e no segmento 53.
- Se “challenger” no segmento 273 é o nome de um papel na revisão ou o rótulo de uma etapa de contestação. O trecho fornecido não permite escolher entre essas leituras.
- O conteúdo dos destinos dos links, dos arquivos de pesquisa e dos elementos da página não incluídos nos segmentos fornecidos.

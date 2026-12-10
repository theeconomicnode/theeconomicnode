# Translation review: /pt/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `a832759261f3933107fc649ea0667f59be1a5ddae77e32fce83c44736f6493c3`; 25818 tokens in, 17081 out; about $0.11.

## Verdict

Publicável como tradução identificada somente após as correções abaixo. Antes da publicação, é necessário corrigir sobretudo as passagens que confundem valores exatos com múltiplos de sats, resultados de varredura com saídas de transação e a moeda usada para fazer contas com a moeda que as pessoas têm em mente.

## Findings

- **F1** (major, segment 2): “Cada bloco desde 2010, com previsões congeladas” omite que as previsões foram testadas.  
  Proposed fix: As previsões foram congeladas antes da abertura dos dados e testadas usando todos os blocos desde 2010.
- **F2** (major, segment 8): “As saídas da segunda varredura” confunde os resultados gerados pela varredura com as saídas de transação.  
  Proposed fix: Os testes foram escritos e receberam um carimbo de tempo no Bitcoin antes da abertura dos resultados da segunda varredura. Depois, foram executados uma única vez.
- **F3** (major, segment 8): “2023–24 ficaram empatados” pode ser lido como um empate entre os dois anos, em vez de um empate entre as duas medidas em cada ano.  
  Proposed fix: Nos dias calmos, entre as transações simples, os dólares também estavam à frente em 2020–22, e as duas medidas ficaram empatadas em 2023–24.
- **F4** (minor, segment 8): “Uma equipe [...] e duas rodadas [...] foram respondidas” não identifica naturalmente o que recebeu resposta: os achados.  
  Proposed fix: Respondemos aos achados de uma equipe vermelha (red team) de IA e de duas rodadas de revisão externa por IA (revisão por IA, não revisão por pares); cada achado e a respectiva resposta estão na camada 3.
- **F5** (major, segment 14): “Nas principais unidades redondas do bitcoin” sugere que se trata de denominações distintas, em vez dos múltiplos usados no critério principal.  
  Proposed fix: esses valores hoje são redondos em dólares com mais frequência do que em bitcoin pelo critério principal de arredondamento
- **F6** (major, segment 16): Em “os números redondos em dólares oscilaram [...] entre cerca de 2% e 5%”, o que oscila é a proporção desses valores, não os próprios números redondos.  
  Proposed fix: enquanto a proporção de valores redondos em dólares oscilou em um patamar baixo, entre cerca de 2% e 5% ao ano desde 2014
- **F7** (major, segment 16): “Os dólares redondos hoje superam a principal medida de bitcoin redondo” compara valores a uma medida, sem deixar claro que a comparação é entre proporções.  
  Proposed fix: Assim, a proporção de valores redondos em dólares hoje supera a proporção de valores redondos em bitcoin pelo critério principal.
- **F8** (critical, segment 18): Em “excluindo saídas OP_RETURN e coinbase, em dias com preço”, a condição “em dias com preço” parece restringir as exclusões, quando restringe toda a população analisada.  
  Proposed fix: Usando todos os blocos de 0 a 979.414, classificamos as saídas de 1.000 sats ou mais, em dias com preço, como redondas em dólares ou redondas em bitcoin. Excluímos as saídas OP_RETURN e as saídas de transações coinbase.
- **F9** (major, segment 18): “As saídas da segunda varredura” pode ser lido como referência às saídas de transação, não aos resultados gerados pela varredura.  
  Proposed fix: As previsões foram congeladas e receberam um carimbo de tempo antes da abertura dos resultados da segunda varredura. Foram testadas em uma única execução.
- **F10** (critical, segment 18): “Ela continua baixa” troca a persistência de uma queda entre períodos por um juízo de que o patamar é baixo. “Sob uma sensibilidade exploratória do denominador” também não deixa claro que se trata de uma análise.  
  Proposed fix: A queda se mantém quando se excluem os meses de spam de 2015 ou se inicia o período em 2016 (duas verificações pré-registradas), e também em uma análise exploratória de sensibilidade do denominador para saídas de tokens.
- **F11** (critical, segment 21): “Redondas em 10.000 sats” e, sobretudo, “Contando até 1.000 sats” podem ser entendidos como valores exatos ou como um teto, em vez de critérios de múltiplos.  
  Proposed fix: <b>Saídas pequenas (menos de US$ 100) em transações simples, 2025:</b> 3,9% eram redondas em dólares e 2,0% eram múltiplos exatos de 10.000 sats. Incluindo também os múltiplos de 1.000 sats, 5,6% eram redondas em bitcoin.
- **F12** (major, segment 22): “A parcela redonda em 1.000 sats” não deixa claro que a parcela inclui todos os múltiplos de 1.000 sats; “em uma sensibilidade” não identifica a análise.  
  Proposed fix: <b>Menos do que antes:</b> a parcela de saídas cujo valor era múltiplo exato de 1.000 sats teve média de 21,5% em 2015–19 e de 6,7% em 2022–26. A queda se mantém nas duas verificações pré-registradas e em uma análise exploratória de sensibilidade (tabela na camada 2).
- **F13** (major, segment 26): “Redondo em 1.000 sats cai” e “Redondo em 10.000 sats cai” não identificam claramente o que cai: a parcela de saídas com valores múltiplos de cada passo.  
  Proposed fix: A parcela de saídas com valor múltiplo de 1.000 sats cai de 37% em 2014 para 2,5% em 2026. A parcela com valor múltiplo de 10.000 sats cai de 31% para 0,9%. A parcela redonda em dólares fica entre 1,7% e 5,1%, sem tendência clara.
- **F14** (critical, segment 27): “Cujo padrão mais comum” acrescenta um superlativo e não identifica que o texto se refere a um valor padrão, não apenas a um valor frequente.  
  Proposed fix: para as quais 10.000 sats é um valor padrão comum
- **F15** (minor, segment 27): “Apostas com dados” pode ser lido como apostas feitas com o auxílio de dados, e “moedas pequenas” sugere tamanho físico em vez de valor.  
  Proposed fix: Use “apostas em jogos de dados” e “moedas de pequeno valor que carregam dados”.
- **F16** (critical, segment 31): “Quem pensa em dólares” e “Quem pensa em bitcoin” mudam a moeda usada para fazer contas para a moeda em que se pensa. “Exatos” também perde a ideia de um valor redondo.  
  Proposed fix: Quem faz as contas em dólares envia US$ 50, que aparecem na cadeia como um valor quebrado, por exemplo 0,00052381 BTC. Quem faz as contas em bitcoin envia o valor redondo de 0,001 BTC.
- **F17** (critical, segment 31): “Um centésimo milionésimo” deixa ambígua a fração de bitcoin que corresponde a um sat.  
  Proposed fix: Os valores em bitcoin são contados em <dfn>sats</dfn>: um sat é um centésimo de um milionésimo de bitcoin.
- **F18** (major, segment 32): “Não um rótulo de pagamentos nem de quem os enviou” é obscuro e pode pressupor que houve um pagamento, justamente o que a forma da transação não permite determinar.  
  Proposed fix: O formato é uma classificação estrutural: não identifica pagamentos nem quem fez o envio.
- **F19** (major, segment 34): “Por tamanho no fechamento diário” deixa em aberto se a classificação é pelo valor ou pelo tamanho da saída em outro sentido.  
  Proposed fix: Parcela das saídas em transações simples que são redondas em cada moeda, 2025, por faixa de valor ao preço de fechamento diário
- **F20** (major, segment 35): “O azul é redondo” atribui o arredondamento à cor, e “o laranja sólido é redondo em 10.000 sats” não identifica a barra nem esclarece que a medida conta múltiplos.  
  Proposed fix: <b>Como ler:</b> cada grupo corresponde a uma faixa de valor. A barra azul mostra a parcela redonda em dólares. A barra laranja de cor uniforme mostra a parcela de múltiplos de 10.000 sats, e a barra mais clara inclui também os múltiplos de 1.000 sats.
- **F21** (critical, segment 39): “13 pontos”, “menos de 1”, “2,3 pontos” e “0,7” são diferenças em pontos percentuais entre parcelas, não variações percentuais relativas nem mudanças nos valores das moedas.  
  Proposed fix: Entre 2015–19 e 2022–26, a parcela de múltiplos de 10.000 sats caiu cerca de 13 pontos percentuais, enquanto a parcela redonda em dólares subiu menos de 1 ponto percentual. Na última mudança, de 2024 para 2025, as duas parcelas contribuíram: a de valores redondos em dólares subiu 2,3 pontos percentuais e a de valores redondos em bitcoin caiu 0,7 ponto percentual.
- **F22** (major, segment 41): Em “superam em número a principal medida de bitcoin redondo”, valores são comparados a uma medida, e não aos valores que passam por ela.  
  Proposed fix: e os valores redondos em dólares hoje são mais numerosos do que os valores classificados como redondos em bitcoin pelo critério principal
- **F23** (minor, segment 42): “As duas medidas podem estar se deslocando” é um decalque que não deixa clara a ideia de mudança ao longo do tempo.  
  Proposed fix: As duas medidas podem estar mudando ao longo do tempo por razões mecânicas, e não comportamentais.
- **F24** (major, segment 43): “Detecção do dólar” parece se referir à detecção da moeda, não à detecção de valores redondos nela.  
  Proposed fix: <b>Detecção de valores redondos em dólares.</b>
- **F25** (minor, segment 44): “O teste do bitcoin é um passo fixo” confunde o teste com o passo que ele usa.  
  Proposed fix: O teste de arredondamento em bitcoin usa um passo fixo de 10.000 sats.
- **F26** (major, segment 45): “Distingui-las” não tem um antecedente inequívoco, “menos, não nenhum” é pouco claro, e “Escrevemos essa verificação” não exprime naturalmente que ela foi registrada por escrito de antemão.  
  Proposed fix: <b>O que permitiria distinguir essas explicações:</b> para avaliar a detecção, repetir a comparação em dias calmos, quando o preço varia menos e menos valores redondos em dólares deixam de ser detectados, embora alguns ainda escapem. Registramos essa verificação por escrito e aplicamos um carimbo de tempo ao registro antes de abrir os dados.
- **F27** (critical, segment 46): “Também subiu um pouco nos dias voláteis, de 1,9% para 2,8%” pode ser lido como aumento ao longo do tempo dentro dos dias voláteis. A comparação é entre dias calmos e voláteis.  
  Proposed fix: A parcela redonda em bitcoin também foi um pouco maior nos dias voláteis: 2,8%, ante 1,9% nos dias calmos.
- **F28** (major, segment 47): “Uma compra de US$ 50 em bitcoin” pode significar uma compra paga em bitcoin; o inglês fala em comprar bitcoin no valor de US$ 50.  
  Proposed fix: e se um valor redondo de US$ 50 representa um preço ou a compra de bitcoin no valor de US$ 50
- **F29** (minor, segment 49): “Ensaio de defesa do bitcoin” explicita um objeto de defesa que o inglês não nomeia; “apoiado em Menger e Mises” e “em que dão preço às coisas” são pouco naturais.  
  Proposed fix: Em um ensaio influente em que defende sua posição, Vijay Boyapati (2018) recorre a Menger e Mises para argumentar que o dinheiro amadurece em estágios: primeiro serve para poupar, depois para gastar e só então para expressar preços.
- **F30** (major, segment 50): “Padrões das carteiras” pode significar normas técnicas ou padrões observados, não as configurações predefinidas das carteiras.  
  Proposed fix: como tabelas de preços de lojistas e configurações padrão das carteiras
- **F31** (major, segment 52): “Cair na contagem do bitcoin” e “faixa de fundo” não identificam claramente o critério de arredondamento em bitcoin e a faixa usada para estimar coincidências.  
  Proposed fix: O troco pode ser contado como redondo em bitcoin, ficar perto de um valor redondo em dólares ou cair na faixa usada como referência do acaso; por isso, pode alterar qualquer uma das parcelas.
- **F32** (critical, segment 53): “Quem pensa em sats” troca a unidade usada para fazer contas por um estado mental. “Quando as taxas subiram” também perde a ideia de migração à medida que as taxas aumentavam.  
  Proposed fix: Quem faz as contas em sats pode ter transferido para lá seus pequenos pagamentos à medida que as taxas subiam, o que reduziria a ocorrência de valores redondos em bitcoin na cadeia. Os resultados se referem apenas a saídas pequenas <i>na cadeia</i>.
- **F33** (major, segment 54): “US$ 50 redondos podem ser alguém” soa mecânico, e “comprando US$ 50 em bitcoin” não distingue claramente a compra de bitcoin de uma compra paga em bitcoin.  
  Proposed fix: Um valor redondo de US$ 50 pode refletir uma compra de bitcoin no valor de US$ 50 ou o uso de uma carteira em que se digita o valor em dólares, e não um preço de US$ 50.
- **F34** (major, segment 54): “Padrões das carteiras” não identifica as configurações padrão; “dedução da taxa do valor enviado” acrescenta uma especificação que não está nesta enumeração.  
  Proposed fix: Convenções dos serviços podem alterar qualquer uma das parcelas sem nenhuma mudança na forma de definir preços: saques e pagamentos de corretoras, configurações padrão das carteiras, dedução de taxas e seleção de moedas.
- **F35** (major, segment 56): “2023–24 ficaram próximos demais para decidir” atribui a proximidade aos anos, não às parcelas comparadas dentro de cada ano.  
  Proposed fix: Nos dias calmos, os dólares também estavam à frente em 2020–22; em 2023–24, as parcelas ficaram próximas demais para determinar qual estava à frente.
- **F36** (critical, segment 57): “O momento coincide com protocolos de tokens” é mais categórico do que a compatibilidade temporal indicada por “fits”.  
  Proposed fix: As datas são compatíveis com a atividade de protocolos de tokens, mas estes dados não permitem identificá-los.
- **F37** (critical, segment 57): “Nenhuma saída acima do nível de 2022” pode ser lido como um corte pelo valor individual da saída. A referência é à contagem de saídas em 2022. “Uma sensibilidade sob uma suposição” também obscurece o tipo da verificação.  
  Proposed fix: Se supusermos que nenhuma das saídas que excedem a contagem de 2022 é redonda em bitcoin, a queda ainda se mantém: 21,5% em 2015–19 contra 8,7% em 2022–26. Trata-se de uma análise de sensibilidade baseada em uma única hipótese, não de um limite para o verdadeiro efeito dos tokens (camada 2).
- **F38** (minor, segment 58): “Releu o mesmo blockchain que a varredura exploratória” tem uma elipse pouco natural, e “divisões” não identifica bem os recortes de análise.  
  Proposed fix: A varredura confirmatória releu o mesmo blockchain que a varredura exploratória havia lido, portanto não constitui uma amostra independente. Ela confirma previsões fixadas de antemão usando recortes que a primeira varredura não tinha.
- **F39** (minor, segment 60): “Apontava contra o bitcoin se tornar unidade de conta” é um decalque que dificulta a leitura do sentido probatório.  
  Proposed fix: o que era um indício contrário à ideia de que o bitcoin estivesse se tornando uma unidade de conta
- **F40** (major, segment 61): “O enfraquecimento do arredondamento” pode indicar que os valores ficaram menos redondos, quando o achado é que valores redondos em bitcoin se tornaram menos frequentes.  
  Proposed fix: Ao longo de dez anos, a maior parte da mudança na diferença entre as parcelas veio da menor frequência de valores redondos em bitcoin; na última mudança, de 2024 para 2025, as duas parcelas contribuíram.
- **F41** (critical, segment 62): “Quanto o passo fixo em sats determina o padrão” sugere determinação, mais forte do que a contribuição para o padrão que se quer medir.  
  Proposed fix: <b>Ainda desconhecido:</b> quanto o passo fixo em sats contribui para o padrão, se os valores redondos em dólares são preços ou compras, e o que acontece fora da cadeia.
- **F42** (critical, segment 65): “Não confirma” é mais fraco do que “doesn't back that up”: pode haver respaldo sem confirmação. “E menos do que há dez anos” não deixa explícito que a comparação é de frequência.  
  Proposed fix: Se você ouvir que o bitcoin virou dinheiro do dia a dia e que as pessoas definem preços em bitcoin, o próprio registro contábil do bitcoin não sustenta essa afirmação. Valores pequenos na cadeia raramente são redondos em bitcoin, e isso ocorre com menos frequência do que há dez anos.
- **F43** (critical, segment 68): “Valores de 1.000 sats” indica valores iguais a 1.000 sats, não múltiplos. “Saídas simples pequenas” também pode atribuir a classificação estrutural às saídas, em vez das transações.  
  Proposed fix: Em 2025, 2,0% das saídas pequenas em transações simples eram múltiplos exatos de 10.000 sats, contra 3,9% redondas em dólares. Incluindo também os múltiplos de 1.000 sats, a parcela redonda em bitcoin chega a 5,6%, abaixo dos cerca de 21% de 2015–19.
- **F44** (major, segment 76): “Saídas simples grandes” não deixa claro que “simples” classifica a transação. “Evidência sobre preços, em nenhuma direção” perde a referência à moeda em que os preços são definidos.  
  Proposed fix: Use “Cerca de 11% das saídas grandes em transações simples” e “Por isso, não interpretamos esse resultado como evidência de que os preços sejam definidos em uma moeda ou na outra.”
- **F45** (minor, segment 84): “Como tudo foi verificado” amplia o referente de “this”. “O artigo acima se sustenta sozinho” pode ser lido como uma afirmação sobre a solidez do artigo, e não sobre poder lê-lo separadamente.  
  Proposed fix: trabalhos anteriores e como o estudo foi verificado. Para especialistas; o artigo acima pode ser lido sem esta seção.
- **F46** (minor, segment 89): “Nada as separa” não indica de que as saídas de troco não podem ser separadas.  
  Proposed fix: As saídas de troco estão incluídas: os dados não permitem distingui-las das demais.
- **F47** (critical, segment 97): “Que são cerca de duas vezes mais largas” não explicita a base da comparação nem que a largura é a das faixas de acaso tomadas em conjunto.  
  Proposed fix: A parcela apresentada é a parcela da faixa próxima menos metade da parcela nas faixas a 3–5% de distância, cuja largura total é cerca do dobro da largura da faixa próxima.
- **F48** (minor, segment 105): “O conjunto de valores em dólares é estreito” parece descrever todos os valores em dólares, não o conjunto que passa no teste.  
  Proposed fix: O conjunto de valores aceitos como redondos pelo teste em dólares é restrito (US$ 30, US$ 40 e US$ 75 não contam), enquanto todo múltiplo de 10.000 sats conta.
- **F49** (critical, segment 106): “Usuários que pensam em sats” atribui um estado mental; o inglês descreve usuários que fazem as contas em sats.  
  Proposed fix: A pressão das taxas e a Lightning podem ter levado para fora da cadeia usuários que fazem as contas em sats.
- **F50** (major, segment 106): “Carteiras com entrada em moeda fiduciária” pode sugerir depósitos em moeda fiduciária, em vez de digitação do valor nessa moeda. “Sem preço nenhum” pode sugerir gratuidade.  
  Proposed fix: Carteiras que permitem digitar o valor em moeda fiduciária e saques do tipo “comprar US$ X” geram saídas redondas em dólares sem que esses valores correspondam a um preço.
- **F51** (major, segment 107): “Líquido de um fundo de acaso” é um decalque que obscurece a diferença entre a estimativa ajustada em dólares e a parcela bruta em bitcoin.  
  Proposed fix: A parcela redonda em dólares desconta o que se espera por acaso, enquanto a parcela redonda em bitcoin é bruta.
- **F52** (critical, segment 107): “Ajuste uniforme de acaso” não esclarece que a hipótese de acaso é uniforme. “Valores de 1.000 sats” pode indicar só valores exatos, e “0,03 ponto” não explicita a unidade da diferença.  
  Proposed fix: O ajuste do protocolo para os sats, baseado na hipótese de acaso uniforme (subtrair 0,01% no nível de 10.000 sats e 0,1% no de 1.000 sats), não inverte nenhum resultado, mas reduz a vantagem dos múltiplos de 1.000 sats sobre os valores redondos em dólares em 2026 para 0,03 ponto percentual.
- **F53** (major, segment 110): “A fonte de preços e seu horário” pode sugerir o horário de funcionamento da fonte. A incerteza diz respeito ao momento a que o preço corresponde.  
  Proposed fix: <b>Medição:</b> a fonte dos preços, o momento a que eles se referem e o ajuste para descontar o acaso.
- **F54** (critical, segment 110): “1,933 vez mais largas” pode indicar um acréscimo de 1,933 vez em vez da razão de larguras. “0,1 ponto” não explicita a unidade.  
  Proposed fix: Em termos logarítmicos, a largura total das faixas de acaso é 1,933 vez a largura da faixa próxima, e não exatamente 2 vezes. Usar a razão exata reduz a parcela redonda em dólares de cada ano em cerca de 0,1 ponto percentual (2025: de 3,94% para 3,82%), sem alterar o resultado de nenhum teste nem a ordem das estimativas.
- **F55** (major, segment 111): “A que os números se generalizam” é um decalque. “Os intervalos dos dias calmos reamostram dias” atribui o procedimento aos intervalos, em vez de explicar como foram calculados.  
  Proposed fix: Use “<b>Até onde se podem generalizar os números.</b>” e “Os intervalos da análise dos dias calmos são calculados por reamostragem de dias.”
- **F56** (major, segment 112): “Próxima menos metade do fundo” não identifica claramente as duas parcelas usadas para calcular a estimativa líquida.  
  Proposed fix: (a parcela da faixa próxima menos metade da parcela nas faixas de acaso)
- **F57** (minor, segment 117): “Até 9 dez.” não segue o formato de data em pt-BR do glossário.  
  Proposed fix: 2026 (até 9 de dezembro)
- **F58** (major, segment 119): “As saídas da segunda varredura” confunde os resultados gerados pela varredura com as saídas de transação; a distinção importa para a condição de pré-especificação.  
  Proposed fix: O protocolo de confirmação e sua emenda receberam carimbos de tempo no Bitcoin nos blocos 979.441 (9 de dezembro de 2026, 15:59 UTC) e 979.463 (19:38 UTC), antes da abertura dos resultados da segunda varredura.
- **F59** (major, segment 127): “Saídas simples pequenas” pode atribuir a classe à saída, e “bitcoin a 10.000 sats” pode ser lido como um preço ou um valor exato, não como o passo da medida.  
  Proposed fix: Saídas pequenas em transações simples: a parcela redonda em dólares supera a parcela de múltiplos de 10.000 sats em 2025 e 2026
- **F60** (major, segment 133): “Sem critério de aprovação” afirma que não há critério; o inglês especifica que o resultado é apresentado sem classificação de aprovado ou reprovado.  
  Proposed fix: Saídas pequenas: comparação entre transações em formato de lote e transações simples (resultado apresentado, sem classificação de aprovado ou reprovado)
- **F61** (critical, segment 136): “Parcela de 1.000 sats” pode indicar a parcela de saídas com exatamente 1.000 sats, em vez da parcela de múltiplos.  
  Proposed fix: Parcela de saídas com valor múltiplo de 1.000 sats menor em 2022–26 do que em 2015–19
- **F62** (major, segment 139): “Sem os meses de apostas e spam de 2015, e a partir de 2016” pode ser lido como uma única verificação com duas restrições, em vez de duas verificações distintas.  
  Proposed fix: T5 continua valendo tanto ao excluir os meses de apostas e spam de 2015 quanto ao iniciar o período em 2016
- **F63** (major, segment 142): “Saídas simples grandes” pode atribuir às saídas uma classe que é definida pelo formato das transações.  
  Proposed fix: Saídas grandes em transações simples: bitcoin à frente dos dólares
- **F64** (critical, segment 146): “2025 em todos os dias” pode ser entendido como um resultado verificado em cada dia, em vez de um resultado obtido considerando todos os dias em conjunto.  
  Proposed fix: Classe C1: 2025 nas três análises — considerando todos os dias, apenas os dias calmos e apenas os dias muito calmos
- **F65** (critical, segment 147): “Contado a 10.000 sats ou mais” pode parecer um piso de valor das saídas. “A queda de 10.000 sats” faz 10.000 sats parecer a magnitude da queda, não o passo do critério.  
  Proposed fix: Use “A vantagem do dólar só se mantém quando o critério de arredondamento em bitcoin usa um passo de 10.000 sats ou mais” e “A queda na parcela de múltiplos de 10.000 sats (16,24% em 2015–19 contra 2,99% em 2022–26) não foi objeto de um teste congelado e é apenas descritiva.”
- **F66** (major, segment 149): “Saídas simples pequenas” pode atribuir a classe à saída. “Intervalo bootstrap por dias de 95% da diferença” não deixa clara a relação entre o nível de 95%, a diferença e a unidade de reamostragem.  
  Proposed fix: Use “a comparação das saídas pequenas em transações simples, considerando apenas os dias calmos” e ““Empate” significa que o intervalo de 95% para a diferença, calculado por bootstrap de dias, inclui zero (10.000 sorteios, semente fixa); não significa que as parcelas sejam iguais.”
- **F67** (critical, segment 149): “28 pontos” não identifica a unidade. Em “anos ficasse fora de 0,8–1,25”, o que pode ficar fora do intervalo é a razão entre as parcelas, não o ano.  
  Proposed fix: Use “cerca de 28 pontos percentuais” e “A última coluna mostra a razão entre a parcela redonda em bitcoin nos dias calmos e a parcela calculada considerando todos os dias. O alerta de composição da emenda seria acionado se essa razão ficasse fora de 0,8–1,25 em mais de um terço dos anos. Isso não ocorre em nenhum ano.”
- **F68** (major, segment 153): “Redondo em 10.000 sats” não explicita que a coluna corresponde ao teste dos múltiplos.  
  Proposed fix: Múltiplos de 10.000 sats
- **F69** (critical, segment 154): “Pontos” deixa implícita a unidade dos limites do intervalo: a diferença entre as duas parcelas é em pontos percentuais.  
  Proposed fix: Intervalo de 95%, dólares menos bitcoin (pontos percentuais)
- **F70** (minor, segment 156): “Parcela do bitcoin, calmos / todos os dias” não identifica com clareza a parcela de valores redondos nem o referente de “calmos”.  
  Proposed fix: Parcela redonda em bitcoin: dias calmos / todos os dias
- **F71** (minor, segment 193): “Até 8 dez.” não segue o formato de data em pt-BR do glossário.  
  Proposed fix: 2026 (até 8 de dezembro)
- **F72** (critical, segment 197): “O mesmo de todos os dias” e “em todos os dias, lidera o bitcoin” podem ser lidos como afirmações sobre cada dia, não sobre a análise agregada de todos os dias.  
  Proposed fix: Use “o mesmo ano que se obtém considerando todos os dias (classe C1 da emenda)” e “Considerando apenas os dias calmos, os dólares lideram em 2020; considerando todos os dias, o bitcoin lidera.”
- **F73** (major, segment 197): “2021 tem dias de menos para avaliar” não identifica claramente o subconjunto nem o que se avalia. “Os que suspeitamos estarem distorcidos” atribui a distorção aos anos, não aos resultados.  
  Proposed fix: Use “nessa análise, não há dias muito calmos suficientes em 2021 para determinar qual medida ficou à frente, e em 2023 os dólares ficam à frente” e “Os dois anos classificados como empate, 2023–24, são justamente aqueles em que suspeitamos haver distorção nos resultados.”
- **F74** (critical, segment 198): “Registrada no código e no log” omite que a escolha foi incluída em um commit. “Status do bootstrap” pode indicar o estado do procedimento, não a classificação que ele produziu.  
  Proposed fix: Use “Essa escolha foi incluída em um commit e anotada no log antes da execução, mas não consta do texto congelado” e “O ano de cruzamento calculado considerando todos os dias usa estimativas pontuais; o calculado considerando apenas os dias calmos usa a classificação obtida pelo bootstrap.”
- **F75** (critical, segment 198): “Tanto em todos os dias [...] quanto nos dias calmos” pode fazer uma comparação entre dois conjuntos de dias parecer uma afirmação sobre cada dia.  
  Proposed fix: Com todos os formatos exceto as consolidações, 2025 é o primeiro ano a partir do qual os dólares mantêm a liderança, tanto na análise de todos os dias (3,66% contra 2,34%) quanto na análise restrita aos dias calmos (4,74% contra 2,30%), e nenhum alerta de composição é acionado.
- **F76** (critical, segment 200): “Saídas pequenas redondas em 1.000 sats” pode ser interpretado como saídas no valor de 1.000 sats, e não de qualquer múltiplo de 1.000 sats.  
  Proposed fix: Cada linha compara a parcela de saídas pequenas com valor múltiplo de 1.000 sats em um período inicial com a mesma parcela em 2022–26.
- **F77** (minor, segment 209): “Apostas com dados” pode ser lido como apostas feitas com o auxílio de dados, não jogos com dados.  
  Proposed fix: O período inicial começa em 2016, depois dos anos de apostas em jogos de dados e de spam
- **F78** (minor, segment 210): “Sensibilidade a tokens” pode parecer uma propriedade medida, e não o nome de uma análise.  
  Proposed fix: Análise de sensibilidade para tokens (exploratória)
- **F79** (major, segment 211): “Saídas simples pequenas” pode atribuir a classe às saídas. “Toda saída acima disso” pode ser lido como um corte pelo valor individual em vez de um excedente em relação à contagem de 2022.  
  Proposed fix: A contagem de saídas pequenas em transações simples em 2022–26 é limitada ao nível de 2022 (60,0 milhões por ano, com ajuste proporcional para 343 dias em 2026), e cada saída que excede essa contagem é tratada como não redonda em bitcoin.
- **F80** (minor, segment 212): Em “Todos os formatos (exploratória)”, a palavra no feminino não tem referente expresso.  
  Proposed fix: Todos os formatos (análise exploratória)
- **F81** (critical, segment 214): “Todo o crescimento das saídas pequenas” pode indicar aumento dos valores ou do tamanho das saídas, quando a hipótese se refere ao aumento da contagem.  
  Proposed fix: A linha sobre tokens supõe que nenhuma das saídas pequenas que excedem a contagem de 2022 seja redonda em bitcoin.
- **F82** (major, segment 216): “Examinou as saídas” e “ao código e às saídas” podem sugerir inspeção de saídas de transação, em vez dos resultados gerados. “Equipe vermelha de IA” também omite “(red team)”, que faz parte do termo fixo.  
  Proposed fix: Uma revisão de artefatos técnicos examinou os resultados gerados linha por linha. Em seguida, uma equipe vermelha (red team) de IA fez uma revisão separada do rascunho da página, comparando-o com o protocolo, o código e os resultados gerados.
- **F83** (minor, segment 216): “Sensibilidade a tokens” pode ser lido como uma propriedade, em vez de identificar a análise acrescentada à página.  
  Proposed fix: a análise de sensibilidade para tokens
- **F84** (minor, segment 218): “Contou a precisão decimal” não descreve naturalmente a medição; “as primeiras anomalias” sugere uma ordem entre anomalias em vez de situá-las no início da série. “Apostas com dados” é ambíguo neste contexto.  
  Proposed fix: Use “O estudo mediu a precisão decimal de cerca de 1,28 bilhão de saídas não nulas até o bloco 613.999” e “Atribuiu as anomalias do início da série às recompensas coinbase, às apostas em jogos de dados e ao ataque de inundação de julho de 2015”.
- **F85** (minor, segment 218): “A queda que encontramos [...] concorda com ele” não identifica naturalmente o resultado anterior com o qual a queda concorda.  
  Proposed fix: A queda que encontramos nos valores redondos em bitcoin está de acordo com o resultado desse trabalho.
- **F86** (minor, segment 219): “Grade de satoshis” flexiona “satoshi”, que o glossário manda manter inalterado.  
  Proposed fix: uma grade em unidades de satoshi ajustada para cerca de US$ 1 ao preço daquele dia
- **F87** (major, segment 219): “Transferências avulsas muito mais frequentemente inteiras” atribui a condição de inteiro às transferências, em vez de aos valores em dólares.  
  Proposed fix: com valores em dólares inteiros muito mais frequentes nas transferências avulsas do que nas transferências dentro de transações com várias transferências
- **F88** (minor, segment 219): “Resultados de dados” é um decalque pouco inteligível, e “o texto do artigo é pago” não exprime claramente a restrição de acesso.  
  Proposed fix: Trabalhamos a partir do resumo e do pacote público completo de replicação (código, dados gerados e resultados da revisão), já que o texto integral do artigo só está acessível mediante pagamento.
- **F89** (major, segment 220): “Nós fazemos isso: descontado o acaso no lado do dólar, divididas por formato de transação e tamanho” deixa “divididas” sem um referente claro; “verificação [...] contra as oscilações” é um decalque.  
  Proposed fix: Fazemos essa comparação descontando o acaso na medida em dólares e separando as saídas por formato de transação e faixa de valor, em todos os blocos desde 2010. As previsões foram fixadas e receberam carimbo de tempo antes da execução confirmatória, e fizemos uma verificação em dias calmos para avaliar a influência das oscilações de preço.
- **F90** (critical, segment 220): “Em todos os dias e nos dias calmos” pode soar como um resultado diário. “Enfraquecimento dos valores redondos” pode sugerir que os valores diminuíram, em vez de se tornarem menos frequentes.  
  Proposed fix: Use “tanto na análise de todos os dias quanto na análise restrita aos dias calmos” e “A maior parte da mudança de longo prazo se deve ao fato de os valores redondos em bitcoin terem se tornado menos frequentes, algo que a BitMEX já havia observado pelo lado do bitcoin.”
- **F91** (minor, segment 239): “Contestador e edição” mistura um agente e uma atividade sem indicar o papel desse agente na revisão. A formulação inglesa é abreviada e não explicita a divisão das funções.  
  Proposed fix: Revisão externa por IA, rodada 2 (revisor encarregado da contestação e edição)
- **F92** (major, segment 249): “Saída congelada da verificação” pode ser confundida com uma saída de transação; aqui se trata do resultado gerado pela verificação.  
  Proposed fix: e o resultado congelado da verificação em dias calmos
- **F93** (minor, segment 251): “Registro de protocolos” não usa a tradução fixa de “ledger” indicada no glossário.  
  Proposed fix: <a href="https://github.com/theeconomicnode/theeconomicnode/tree/main/protocol-ledger">registro contábil de protocolos</a>
- **F94** (minor, segment 252): “Equipe vermelha de IA” omite “(red team)”, que faz parte do termo fixo do glossário.  
  Proposed fix: a equipe vermelha (red team) de IA (25 achados)

## Could not verify

- O conteúdo dos gráficos renderizados, das tabelas completas e dos materiais vinculados não foi fornecido integralmente nos segmentos; a revisão se limita ao texto apresentado.
- O segmento 239 não esclarece se “challenger and edit” designa duas etapas, duas funções ou uma revisão seguida de edição.

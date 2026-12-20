# Translation review: /pt/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `3374751ef82c8dbf72cd0b42a458986daa88a7468bc916decb27e23edf948910`; 38359 tokens in, 8463 out; about $0.08.

## Verdict

Publicável como tradução identificada somente após os ajustes abaixo. O título e a descrição precisam distinguir frequência de movimentação de volume movimentado, e algumas passagens precisam esclarecer o cálculo dos saldos, as comparações entre períodos e as limitações dos dados.

## Findings

- **F1** (major, segment 1): No título isolado, “se movem mais” pode indicar um volume maior de bitcoin movimentado. O achado diz respeito à frequência.  
  Proposed fix: Moedas grandes de bitcoin se movimentam com mais frequência, mas a diferença diminuiu
- **F2** (critical, segment 2): “Prevê quanto ela é gasta” e “foram gastas bem mais” deslocam a pergunta e o achado da frequência de movimentação para a quantidade gasta.  
  Proposed fix: O tamanho de uma moeda de bitcoin permite prever com que frequência ela se movimenta? Em 2014–2025, as moedas grandes se movimentaram com muito mais frequência que as pequenas, mas a razão entre essas frequências caiu de cerca de 54 para 6,5 em 2023–25.
- **F3** (major, segment 5): Na abertura, “Na cadeia” não identifica o registro do Bitcoin e, para um leitor brasileiro sem familiaridade com o assunto, pode evocar prisão.  
  Proposed fix: No registro público de transações do Bitcoin, ocorreu o contrário, por uma ampla margem.
- **F4** (major, segment 13): “Retorno ao nível anterior” sugere o nível do período imediatamente anterior, 2023–25, ao qual o resultado de 2026 de fato se aproxima. O retorno em questão é ao nível do período mais ativo.  
  Proposed fix: <b>Sem retorno ao nível do período mais ativo até agora:</b>
- **F5** (major, segment 14): No resumo reutilizável, “A cadeia” não permite a um leitor que chega por esse trecho identificar qual registro não revela a identidade dos detentores nem o motivo da movimentação.  
  Proposed fix: O registro público de transações do Bitcoin não permite saber quem detém essas moedas nem por que elas se movimentam.
- **F6** (major, segment 18): “Somando cada moeda criada e gasta” sugere somar os gastos ou contar apenas as moedas que já foram gastas. A reconstrução do saldo acrescenta o valor das moedas criadas e deduz o das moedas gastas.  
  Proposed fix: Uma moeda nunca muda de faixa. Assim, somando o valor das moedas criadas e subtraindo o das moedas gastas desde o primeiro bloco, sabemos quanto bitcoin havia em cada faixa em cada dia.
- **F7** (major, segment 24): “Maior rotatividade” introduz na legenda isolada um termo técnico que o inglês evita. A cor mais escura indica um valor maior na medida que a própria legenda descreve.  
  Proposed fix: Quantas vezes por ano cada tamanho de moeda foi gasto, em relação à quantia guardada, de 2014 a 2025 e em 2026 até 8 de dezembro; quanto mais escura a célula, maior a frequência de gasto em relação ao saldo.
- **F8** (major, segment 53): Em “os dois períodos anteriores trocam de ordem, mas, nos dois casos”, o antecedente mais próximo de “nos dois casos” são os dois períodos anteriores. O inglês se refere aos dois métodos de comparação.  
  Proposed fix: Os dois períodos anteriores trocam de ordem, mas a diferença é bem menor em 2023–25 pelos dois métodos de comparação.
- **F9** (major, segment 93): “Moedas regastas em poucas horas” pode sugerir que a mesma moeda foi gasta mais de uma vez, e “o próprio saldo delas” pode ser lido como o valor de cada moeda. A limitação é estimar o saldo conjunto dessas moedas quando elas são gastas poucas horas após a criação.  
  Proposed fix: Nossos registros também não permitem estabelecer um limite inferior para a redução: quando essas moedas são gastas poucas horas após a criação, é difícil determinar o saldo que elas compunham com base em registros datados por semana e por mês.
- **F10** (major, segment 95): “Os tamanhos de moeda se aproximaram uns dos outros” sugere que os valores das moedas ficaram mais parecidos. O que se aproximou foram as taxas de gasto das faixas de tamanho.  
  Proposed fix: Depois de 2022, as taxas de gasto das diferentes faixas de tamanho se aproximaram, e não só entre as faixas de maior valor.
- **F11** (major, segment 138): “Moedas que são regastas rapidamente” pode dar a entender que uma mesma moeda é gasta duas vezes, quando a passagem trata de moedas gastas pouco depois de serem criadas.  
  Proposed fix: As moedas criadas e gastas no mesmo dia entram no total gasto, mas nunca no saldo de fim de dia, o que eleva a taxa de gasto calculada para moedas gastas logo após a criação.
- **F12** (major, segment 186): “Os períodos [...] são relatados como diferenças observadas” faz dos próprios períodos as diferenças. A ressalva estatística diz que as diferenças entre os períodos são relatadas como observadas, e que os períodos não são amostras independentes.  
  Proposed fix: Os períodos são trechos históricos, não amostras independentes, e as diferenças entre eles são relatadas como diferenças observadas.
- **F13** (major, segment 243): “Regastas dentro de uma faixa” pode ser lido como gastos repetidos dentro de uma faixa de tamanho. A condição que explica a distorção do saldo é a criação e o gasto da moeda no mesmo intervalo de blocos.  
  Proposed fix: Esses registros atribuem a criação de cada moeda ao início do respectivo intervalo de 1.000 blocos. Assim, moedas criadas e gastas no mesmo intervalo de blocos parecem permanecer no estoque por até cerca de uma semana.
- **F14** (major, segment 247): A sequência “Três saídas coinbase antigas [...], a saída gênese e duas saídas coinbase duplicadas” pode ser lida como uma lista de seis saídas. A saída do bloco gênese e as duas duplicadas são as três saídas mencionadas.  
  Proposed fix: Três saídas coinbase antigas que nunca podem ser gastas — a saída do bloco gênese e duas saídas coinbase duplicadas de 2010 (150 BTC no total) — permanecem no estoque da faixa de 10–100 BTC, onde representam 0,003% do estoque e não alteram nenhum resultado.

## Could not verify

- No segmento 241, não é possível determinar pelo material fornecido se “outside review” significa que a verificação ocorreu no contexto de uma revisão externa ou que ficou fora da revisão. “Revisão externa” adota a primeira leitura.

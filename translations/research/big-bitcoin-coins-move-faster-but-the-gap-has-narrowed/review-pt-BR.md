# Translation review: /pt/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `b3f2796c230623d3fe30d2b108a33179a654369420c4da295b1db7936818c47a`; 32810 tokens in, 8915 out; about $0.08.

## Verdict

Somente após as correções abaixo. A resposta sobre a importância das moedas de 10.000 BTC ou mais inverte o sentido do inglês, e outros trechos precisam preservar com mais precisão os grupos comparados, os limites e as definições das medidas.

## Findings

- **F1** (major, segment 1): «Mais rápidas» pode sugerir que as moedas são processadas mais depressa. O título inglês diz que elas se movimentam mais, como explicita a tradução do segmento 4.  
  Proposed fix: Moedas grandes de bitcoin se movem mais rápido, mas a diferença diminuiu
- **F2** (critical, segment 2): «Giraram bem mais» pode indicar maior volume movimentado, não maior rotatividade. Em «de uns 54 para 6,5×», o primeiro valor também fica sem indicação explícita de que é um múltiplo.  
  Proposed fix: De 2014 a 2025, as moedas grandes tiveram rotatividade muito maior, mas a diferença caiu de cerca de 54 vezes para 6,5 vezes em 2023–25.
- **F3** (major, segment 17): «E o troco volta» pode dar a entender que toda transação devolve troco. «Any change» se refere ao troco quando houver.  
  Proposed fix: Cada uma é criada por uma transação e consumida inteira por outra posterior, e, se houver troco, ele volta ao remetente como uma moeda nova.
- **F4** (critical, segment 19): «As moedas grandes seriam as paradas» pode significar que elas não se moveriam. A previsão era de menor atividade relativa, não de ausência de movimentação.  
  Proposed fix: O dinheiro em espécie sugere que as moedas grandes seriam as menos ativas. Por essa medida, não são.
- **F5** (critical, segment 21): «Já não eram as mais velhas» transforma a comparação entre moedas pequenas e grandes em um superlativo. As pequenas poderiam deixar de ser as mais velhas de todas e ainda assim ser mais velhas do que as grandes.  
  Proposed fix: Em 2023–25, nos envios mais simples, com uma única moeda de entrada, as moedas pequenas deixaram de ter idade maior do que as grandes no momento do gasto.
- **F6** (major, segment 52): «A diferença entre o período mais alto e o mais baixo» não deixa claro que o intervalo de 6 a 11 vezes compara a maior e a menor diferença por tamanho estimadas pelo ajuste, e não as taxas de gasto de dois períodos.  
  Proposed fix: Mesmo levando em conta o quanto meses específicos podem alterar esses números, a maior diferença por tamanho estimada pelo ajuste continua sendo cerca de 6 a 11 vezes a menor.
- **F7** (critical, segment 77): «Em menos de um dia» exclui as moedas gastas exatamente um dia depois de criadas; «within a day» inclui esse limite.  
  Proposed fix: isso não diz quantas foram gastas em até um dia após a criação.
- **F8** (major, segment 78): «As maiores moedas» pode remeter a toda a faixa de 100 BTC ou mais. «The very largest coins» distingue o subconjunto extremo mostrado no gráfico.  
  Proposed fix: Moedas de tamanho extremo: um breve aumento nos gastos logo após a criação
- **F9** (major, segment 138): «Entidades estimadas que detinham mais moedas» não deixa claro que as próprias entidades foram inferidas, e não diretamente observadas.  
  Proposed fix: constatou que, entre as entidades inferidas, as que detinham mais moedas as movimentavam mais rápido.
- **F10** (major, segment 141): «Depende das maiores moedas» pode remeter à faixa inteira de 100 BTC ou mais. O inglês atribui a análise ao subconjunto de tamanho extremo dentro dessa faixa.  
  Proposed fix: e delimita quanto do pico de 2020–22 depende das moedas de tamanho extremo.
- **F11** (critical, segment 155): «Eram, sim» confirma que as moedas não eram importantes. «No» rejeita essa premissa, como mostra a frase seguinte: elas responderam por mais da metade do valor gasto no grupo.  
  Proposed fix: Não. Elas responderam por mais da metade do bitcoin gasto a partir de moedas de 100 BTC ou mais em 2020–22.
- **F12** (critical, segment 177): «Exp de 7 × a inclinação» pode ser lido como exp(7) multiplicado pela inclinação. Na medida testada, a exponencial se aplica ao produto inteiro.  
  Proposed fix: exp(7 × a inclinação do ajuste do ln da rotatividade às faixas de b1 a b8)
- **F13** (critical, segment 225): «Exp de 7 × a inclinação» deixa ambíguo se a inclinação está dentro ou fora do argumento da exponencial, o que muda a estatística do teste.  
  Proposed fix: exp(7 × a inclinação do ajuste do ln da rotatividade às faixas de b1 a b8)
- **F14** (critical, segment 235): «Em menos de um dia» muda o limite de «within a day» na descrição do erro de código, excluindo o caso de exatamente um dia.  
  Proposed fix: para moedas gastas novamente em até um dia após a criação
- **F15** (major, segment 237): «Verificação de construção» não identifica o que foi verificado e pode ser confundido com a reconstrução dos dados mencionada no restante da nota. O rótulo se refere à estrutura das transações, como no segmento 276.  
  Proposed fix: verificação da estrutura das transações: blocos 276.000–931.000 (2014–2025)
- **F16** (critical, segment 244): «Da emissão no bloco 979.414» pode indicar apenas o bitcoin emitido naquele bloco. O teste compara o estoque reconstruído com a emissão acumulada até aquela altura de bloco.  
  Proposed fix: T0: estoque reconstruído entre 99,9% e 100% da emissão acumulada até o bloco 979.414
- **F17** (major, segment 277): Em «idade média ao ser gasta ponderada por valor (dias)», «ao ser gasta» parece retomar «idade» e «(dias)» aparece junto de «valor». A definição precisa identificar o que é gasto, o que é ponderado e a unidade da idade.  
  Proposed fix: Medida: idade média das moedas no momento do gasto, em dias, ponderada pelo valor das moedas em cada faixa de tamanho
- **F18** (major, segment 292): «Depende das maiores moedas» não distingue o subconjunto de tamanho extremo da faixa inteira de 100 BTC ou mais, embora essa distinção delimite a contribuição do estudo.  
  Proposed fix: e delimita quanto do pico de 2020–22 depende das moedas de tamanho extremo.
- **F19** (major, segment 293): «Séries abertas de nó completo» não deixa claro que são séries de dados obtidas de um nó completo, e não séries de nós.  
  Proposed fix: publicou séries de dados abertas, obtidas de um nó completo, sobre dormência e idade das moedas, sem divisão por faixa de tamanho.
- **F20** (major, segment 293): «Agentes agrupados mais ricos têm velocidade maior» sugere que os agentes foram reunidos em grupos e não diz o que circula mais depressa. O trabalho citado trata de agentes identificados por agrupamento e da velocidade de circulação das moedas.  
  Proposed fix: constataram, em outras quatro blockchains, que os agentes com maior riqueza, identificados por agrupamento, apresentam maior velocidade de circulação das moedas.

## Could not verify

- A apresentação final dos gráficos e das tabelas, inclusive elementos visuais e células não incluídos nos segmentos.
- Se «outputs» no segmento 317 é o nome de uma pasta que deve ser mantido em inglês ou apenas o rótulo da seção vinculada.

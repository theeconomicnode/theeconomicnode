# Translation review: /pt/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `73c98192d7c4e479e12f2b08149f4d8b4476d3c0202c9ea26c8b5f22df9637c6`; 30221 tokens in, 10294 out; about $0.08.

## Verdict

Somente após as correções abaixo. A tradução omite o Bitcoin no título, confunde taxas por byte com taxas em geral em vários textos reutilizáveis e deixa ambíguas algumas referências a estimativas e critérios de exclusão.

## Findings

- **F1** (major, segment 1): “Com blocos mais lentos” omite o Bitcoin e pode sugerir que os blocos em si eram mais lentos, em vez de chegarem com menos frequência. O título perde seu assunto quando lido isoladamente.  
  Proposed fix: Quando os blocos do Bitcoin chegavam com menos frequência, as taxas eram mais altas
- **F2** (critical, segment 2): “As taxas do Bitcoin” não identifica a taxa por byte, que foi a medida do estudo. “Caíram com mais frequentes, mais as baixas” deixa obscuro que as taxas por byte mais baixas foram as que mais variaram. “Ocupação e concentração de pools” também não explica, em uma descrição isolada, o que estava em aberto.  
  Proposed fix: Entre 2016 e 2024, as taxas por byte do Bitcoin subiram quando os blocos chegaram com menos frequência e caíram quando chegaram com mais frequência. As taxas mais baixas foram as que mais variaram. Ficou em aberto se a ocupação dos blocos ou a concentração da mineração em poucos grupos alterava essa resposta.
- **F3** (major, segment 4): “Com blocos mais lentos” omite o Bitcoin e não deixa claro que a comparação é entre frequências de chegada dos blocos.  
  Proposed fix: Quando os blocos do Bitcoin chegavam com menos frequência, as taxas eram mais altas
- **F4** (major, segment 8): “Foram as que mais variaram” pode ser lido como um achado sobre volatilidade geral, em vez da maior alta associada à redução na frequência dos blocos.  
  Proposed fix: <b>De 2016 a 2024, quando os blocos chegaram com uma frequência 10% menor, a taxa por byte típica foi cerca de 36% mais alta, e o maior aumento ocorreu nas transações mais baratas.</b>
- **F5** (major, segment 20): “Quando mineradores se desligam” sugere que os próprios mineradores se desligam. O inglês se refere à interrupção da atividade de mineração, com a retirada de poder computacional.  
  Proposed fix: quando mineradores desligam seus equipamentos, os blocos chegam com menos frequência
- **F6** (critical, segment 23): “Taxas” substitui a medida específica, “fee rates”. Além disso, em “os períodos variam”, são os períodos, e não a quantidade de blocos por dia em cada período, que aparecem como referente da faixa.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de linhas do número de blocos por dia em cada período de dificuldade de duas semanas, de 2016 a 2024, em comparação com a meta de 144 blocos por dia. O número diário de blocos variou de cerca de 104 a 175 entre os períodos.
- **F7** (critical, segment 25): “Taxas” substitui a medida específica, “fee rates”, e “os períodos variam” atribui a faixa aos períodos, não ao número de blocos por dia em cada período.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de linhas do número de blocos por dia em cada período de dificuldade de duas semanas, de 2016 a 2024, em comparação com a meta de 144 blocos por dia. O número diário de blocos variou de cerca de 104 a 175 entre os períodos.
- **F8** (major, segment 32): No título isolado do gráfico, “Blocos mais lentos” pode ser entendido como processamento mais lento de cada bloco, não como a chegada de menos blocos por dia.  
  Proposed fix: Blocos menos frequentes, taxas mais altas
- **F9** (major, segment 34): “Menos blocos (mais lentos)” atribui a lentidão aos blocos em si, e “os pontos sobem para a direita” não deixa claro que quem tem inclinação ascendente é o conjunto dos pontos.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de dispersão de 241 pares de períodos de dificuldade consecutivos, de 2016 a 2024. O eixo horizontal mostra a variação no número de blocos por dia, com reduções à direita; o vertical, a variação na taxa por byte mediana. O conjunto dos pontos tem inclinação ascendente da esquerda para a direita: quando os blocos chegaram com menos frequência, a taxa por byte mediana subiu.
- **F10** (major, segment 40): “Menos blocos (mais lentos)” atribui a lentidão aos blocos em si, e “os pontos sobem para a direita” não deixa claro que quem tem inclinação ascendente é o conjunto dos pontos.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de dispersão de 241 pares de períodos de dificuldade consecutivos, de 2016 a 2024. O eixo horizontal mostra a variação no número de blocos por dia, com reduções à direita; o vertical, a variação na taxa por byte mediana. O conjunto dos pontos tem inclinação ascendente da esquerda para a direita: quando os blocos chegaram com menos frequência, a taxa por byte mediana subiu.
- **F11** (major, segment 46): “Os pontos se inclinam” descreve os pontos individuais como se tivessem inclinação. O inglês descreve a tendência do conjunto. “Blocos mais lentos” também obscurece que a comparação é de frequência.  
  Proposed fix: Os pontos formam uma tendência ascendente do canto inferior esquerdo ao superior direito: taxas mais altas coincidiram com a chegada de blocos menos frequentes.
- **F12** (major, segment 49): “Foram as que mais variaram” pode ser lido como uma comparação da volatilidade das taxas em geral. O título se refere à resposta à redução na frequência dos blocos.  
  Proposed fix: As taxas por byte das transações mais baratas foram as que mais subiram quando os blocos chegaram com menos frequência
- **F13** (critical, segment 51): “Com blocos 10% mais lentos” atribui os 10% à velocidade dos blocos em si, não à redução na frequência com que chegaram.  
  Proposed fix: Quando a frequência de chegada dos blocos foi 10% menor, as taxas na ponta barata ficaram cerca de 79% mais altas (faixa de 46% a 104%); no meio, cerca de 36%; na ponta cara, cerca de 16% (faixa de 8% a 24%).
- **F14** (major, segment 54): “Intervalos de 95% de quanto mais alta ficou a taxa” permite ler 95% como uma fração do aumento, em vez do nível dos intervalos que acompanham as estimativas.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de pontos que mostra quanto a taxa por byte subiu quando os blocos chegaram com uma frequência 10% menor. Estimativas e intervalos de 95%: décima parte mais barata +79% (46% a 104%), mediana +36% (21% a 46%), décima parte mais cara +16% (8% a 24%).
- **F15** (major, segment 58): “Intervalos de 95% de quanto mais alta ficou a taxa” permite ler 95% como uma fração do aumento, em vez do nível dos intervalos que acompanham as estimativas.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de pontos que mostra quanto a taxa por byte subiu quando os blocos chegaram com uma frequência 10% menor. Estimativas e intervalos de 95%: décima parte mais barata +79% (46% a 104%), mediana +36% (21% a 46%), décima parte mais cara +16% (8% a 24%).
- **F16** (major, segment 69): “Ocupação e concentração” não identifica o que está ocupado nem o que se concentra. Em português, “ocupação” sem complemento também pode ser entendida como emprego ou profissão.  
  Proposed fix: Ocupação dos blocos e concentração da mineração: duas perguntas em aberto
- **F17** (critical, segment 71): “Taxas” omite que o gráfico trata de taxas por byte. A posição de “como fração da resposta habitual” também deixa obscuro que essa é a escala das estimativas de mudança na resposta.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de pontos com intervalos de 95%. As mudanças estimadas são expressas como frações da resposta habitual da taxa por byte, com uma faixa sombreada de -25% a +25%. O gráfico mostra blocos mais cheios e os cenários de limite inferior e superior da concentração da mineração. Nenhum intervalo permite responder à pergunta correspondente.
- **F18** (critical, segment 77): “Taxas” omite que o gráfico trata de taxas por byte. A posição de “como fração da resposta habitual” também deixa obscuro que essa é a escala das estimativas de mudança na resposta.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de pontos com intervalos de 95%. As mudanças estimadas são expressas como frações da resposta habitual da taxa por byte, com uma faixa sombreada de -25% a +25%. O gráfico mostra blocos mais cheios e os cenários de limite inferior e superior da concentração da mineração. Nenhum intervalo permite responder à pergunta correspondente.
- **F19** (major, segment 139): “Intervalos de barato menos caro e de ocupação relativa” pode ser lido como uma diferença entre preços e como uma medida da própria ocupação. Os intervalos são de contrastes entre inclinações.  
  Proposed fix: O que houve de novo na execução foram os intervalos bootstrap, a divisão fixa por ocupação, os intervalos para a diferença entre as inclinações nas pontas barata e cara e para a diferença relativa entre as inclinações dos grupos de maior e menor ocupação, além das análises de sensibilidade.
- **F20** (major, segment 144): “Agrupamento de pagamentos” restringe “exchange batching” a pagamentos, e “aumento da taxa oferecida para transações pendentes” pode excluir mecanismos de fee-bumping que aumentam a taxa efetiva de um pacote sem alterar a taxa da transação original.  
  Proposed fix: <b>Alternativas não testadas:</b> taxas padrão e reajustes de taxas nas carteiras, agrupamento de operações em transações por corretoras e demanda por serviços, mecanismos de aumento da taxa efetiva para acelerar a confirmação (fee-bumping) e seleção de pacotes, e mudanças de protocolo como o SegWit podem alterar a composição das taxas por byte das transações confirmadas ou o quanto cabe em um bloco. Alguns desses fatores podem atuar sobretudo na ponta barata.
- **F21** (major, segment 170): Em “Comprimento de bloco do bootstrap de 4 e 16 pares”, os tamanhos podem ser lidos como referentes ao bootstrap inteiro, não aos blocos de reamostragem.  
  Proposed fix: <b>Bootstrap com blocos de 4 e de 16 pares:</b> nenhuma decisão mudou.
- **F22** (major, segment 171): “Diferença por ocupação ... (absoluta)” pode ser lido como valor absoluto da diferença, incompatível com o limite negativo. O inglês distingue a diferença em unidades da inclinação da diferença expressa como fração de outra inclinação.  
  Proposed fix: diferença entre as inclinações dos grupos de maior e menor ocupação de -2,82 a 0,01 (em unidades da inclinação, sem normalização)
- **F23** (critical, segment 174): “Barato menos caro” não identifica a diferença entre inclinações, e “fração por ocupação” parece indicar uma fração de blocos ocupados. As faixas dizem respeito aos contrastes de resposta.  
  Proposed fix: diferença entre as inclinações nas pontas barata e cara de -3,55 a -4,41; diferença entre as inclinações dos grupos de maior e menor ocupação, como fração da magnitude da inclinação da mediana, de -29% a -68%
- **F24** (critical, segment 179): “Pares sem retorno de preço” pode incluir pares cujo retorno foi zero. O critério em inglês exclui pares para os quais falta o dado de retorno, não pares em que o preço ficou estável.  
  Proposed fix: São descartados os pares para os quais falta o dado de retorno do preço ou em que um percentil da taxa por byte é igual a zero.

## Could not verify

- Os segmentos não informam quais gráficos estão marcados como exclusivos da página (page_only).

# Translation review: /pt/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c1c7ffe0f6d0aa764ef839a787d3d3a6d4e25d3c58e2da8360edecaf0bac8e07`; 50923 tokens in, 10886 out; about $0.21.

## Verdict

Publicável como tradução identificada somente após as correções abaixo. O título e a descrição precisam distinguir a frequência de gasto da quantidade gasta, e o texto precisa preservar a diferença entre o que o registro mede e o que ele não permite concluir sobre poupança.

## Findings

- **F1** (critical, segment 1): “Mais gastas, hoje menos” pode indicar uma queda no gasto das moedas grandes, quando o resultado é que diminuiu a diferença de frequência entre as grandes e as pequenas. “Hoje” também restringe “lately” ao presente.  
  Proposed fix: Em 2014–25, as moedas grandes de bitcoin foram gastas com mais frequência que as pequenas, mas a diferença diminuiu nos últimos anos
- **F2** (critical, segment 2): “As grandes, mais vezes” omite tanto a intensidade de “far faster” quanto o grupo de comparação. Fora da página, também não fica claro que “54” e “6,5” são razões entre as frequências das moedas grandes e pequenas.  
  Proposed fix: No Bitcoin, o tamanho de uma moeda prevê com que frequência ela se move? Em 2014–2025, as moedas grandes de bitcoin se moveram com muito mais frequência que as pequenas, mas a frequência das grandes passou de cerca de 54 vezes a das pequenas para 6,5 vezes em 2023–25.
- **F3** (critical, segment 4): “Foram gastas mais, mas menos recentemente” pode ser lido como uma afirmação sobre quantidade gasta ou sobre quando ocorreu o gasto. O original compara frequências por tamanho e diz que a diferença diminuiu no período recente. O título também precisa identificar as moedas como moedas de bitcoin.  
  Proposed fix: Em 2014–25, as moedas grandes de bitcoin foram gastas com mais frequência que as pequenas, mas a diferença diminuiu nos últimos anos
- **F4** (major, segment 14): “Uma frequência 39 vezes maior” pode ser lido como um aumento de 39 vezes sobre a referência. O original dá a razão entre as duas frequências.  
  Proposed fix: Para quantidades iguais de bitcoin, a frequência de gasto das maiores moedas foi 39 vezes a das menores.
- **F5** (major, segment 15): “Uma frequência 54 vezes maior” pode ser lido como um aumento de 54 vezes, em vez da razão de 54 para 1 entre as frequências.  
  Proposed fix: No início, a frequência de gasto das moedas grandes era 54 vezes a das pequenas. No período recente, era 6,5 vezes a das pequenas.
- **F6** (major, segment 18): “Pelos dois lados” seguido de “duas formas de contá-la” pode confundir duas coisas: as frequências nas duas pontas se aproximaram, e a diferença foi medida de duas formas.  
  Proposed fix: A seguir: como a queda na frequência de gasto das maiores moedas e o aumento na das menores reduziram a diferença (<a href="#gap-two-ways">as duas formas de medir essa diferença</a>) e o que isso não nos diz sobre os detentores.
- **F7** (critical, segment 26): “A estimativa depende de como a diferença é contada” parece referir-se à estimativa específica da reta, mencionada logo antes. A ressalva é que o resultado para 2020–22 depende da medida escolhida. O texto alternativo também pode dizer diretamente quais frequências os números comparam.  
  Proposed fix: Duas barras com estimativas baseadas em oito tamanhos de moeda de bitcoin: a frequência de gasto das maiores moedas foi cerca de 54 vezes a das menores em 2014–19 e 6,5 vezes em 2023–25. Para 2020–22, o resultado depende de como se mede essa diferença.
- **F8** (critical, segment 29): “A estimativa depende de como a diferença é contada” pode ser entendido como uma ressalva sobre a própria estimativa da reta. O original diz que o resultado para 2020–22 depende da forma de medir a diferença.  
  Proposed fix: Duas barras com estimativas baseadas em oito tamanhos de moeda de bitcoin: a frequência de gasto das maiores moedas foi cerca de 54 vezes a das menores em 2014–19 e 6,5 vezes em 2023–25. Para 2020–22, o resultado depende de como se mede essa diferença.
- **F9** (major, segment 32): “Uma linha traçada pelos oito tamanhos” pode sugerir que a linha passa por cada ponto observado. Trata-se de uma reta ajustada aos dados de todos os oito tamanhos.  
  Proposed fix: As estimativas vêm de uma reta ajustada aos dados dos oito tamanhos de moeda, não só aos dados dos dois extremos.
- **F10** (major, segment 35): “Diferença ajustada” e “vezes mais frequente” não identificam com clareza a operação nem o denominador. A tabela apresenta a razão ajustada entre as frequências de gasto das maiores e das menores moedas, comparadas para quantidades iguais de bitcoin.  
  Proposed fix: Razão ajustada entre as frequências de gasto das maiores e das menores moedas, para quantidades iguais de bitcoin
- **F11** (major, segment 59): “Ficar guardado” sugere que alguém passou a guardar bitcoin, justamente quando o parágrafo distingue mudanças no estoque das faixas de mudanças nos hábitos dos detentores.  
  Proposed fix: Ou a quantidade de bitcoin contida nas moedas de tamanho intermediário pode ter aumentado, sem nenhuma mudança na frequência com que alguém gasta.
- **F12** (major, segment 73): “Tanto mais bitcoin se acomodou” não deixa claro que a pergunta é sobre o aumento da quantidade de bitcoin contida nas moedas dessa faixa.  
  Proposed fix: Por que a quantidade de bitcoin contida em moedas de 0,001 a 1 BTC aumentou tanto depois de 2020?
- **F13** (critical, segment 103): “Exp de 7 × a inclinação” não deixa claro se a inclinação entra no expoente ou multiplica exp(7). O teste H2, explicitado no segmento 221, usa o produto inteiro como expoente.  
  Proposed fix: H2 a razão ajustada do topo à base (exp(7 × a inclinação do ajuste de ln da rotatividade às faixas b1–b8))
- **F14** (major, segment 103): “A previsão das cédulas” pode ser lido como uma previsão sobre as próprias cédulas. Era uma previsão sobre as moedas de bitcoin, feita por analogia com o padrão das cédulas.  
  Proposed fix: o oposto da previsão baseada no padrão das cédulas
- **F15** (major, segment 105): “Previsão das cédulas” não deixa claro que o teste avaliou uma previsão sobre bitcoin, derivada do padrão observado nas cédulas.  
  Proposed fix: P09 (previsão baseada no padrão das cédulas, não sustentada, sinais opostos)
- **F16** (major, segment 120): “Transferências de serviços” pode significar que os próprios serviços são transferidos. O mecanismo proposto são transferências feitas por serviços que movimentam bitcoin.  
  Proposed fix: Transferências feitas por serviços, troco, seleção de moedas e taxas são mecanismos possíveis, mas nenhum foi testado para a rotatividade.
- **F17** (critical, segment 127): “Meio centavo a cinco centavos” pode ser lido no Brasil como centavos de real, sobretudo porque os valores de 2025 vêm explicitamente marcados em US$. Os valores dos dois anos estão em dólares dos EUA.  
  Proposed fix: Pela média anual dos preços diários de fechamento, 1.000–10.000 sats valiam cerca de meio centavo de dólar a cinco centavos de dólar em 2014 e cerca de US$ 1 a US$ 10 em 2025.
- **F18** (major, segment 129): “Moedas que voltam a ser gastas logo” sugere que a mesma moeda é gasta duas vezes. O original usa “re-spent” como abreviação para a rápida movimentação do bitcoin em moedas recém-criadas, não para um segundo gasto da mesma saída.  
  Proposed fix: Moedas criadas e gastas no mesmo dia aumentam o total gasto, mas nunca entram no estoque de fim de dia. Isso eleva a taxa quando o bitcoin volta a se mover rapidamente em moedas recém-criadas.
- **F19** (major, segment 146): “Giro por período” introduz outro nome para a mesma medida que o texto define e apresenta nas tabelas como “rotatividade”. O título pode parecer anunciar uma medida diferente.  
  Proposed fix: Rotatividade por período
- **F20** (major, segment 191): “Pontos mais fortes” não diz se o destaque é visual ou se os pontos representam valores maiores. A legenda também precisa nomear o bitcoin e explicar quais frequências formam a razão.  
  Proposed fix: <b>Como ler:</b> em 2023–25 (pontos mais escuros), as frequências de gasto das moedas de bitcoin dos oito tamanhos ficaram bem mais próximas do que antes. Cada linha representa um tamanho de moeda, e cada ponto, um período. Quanto mais à direita, maior a frequência de gasto para a mesma quantidade de bitcoin. Pelo ajuste que leva em conta os oito tamanhos, a frequência das maiores moedas passou de cerca de 54 vezes a das menores em 2014–19 para 6,5 vezes em 2023–25.
- **F21** (major, segment 231): “Moedas gastas novamente em até um dia após a criação” sugere que a mesma saída foi gasta mais de uma vez. O caso descrito é o de moedas recém-criadas que são gastas em até um dia.  
  Proposed fix: para as moedas gastas em até um dia após a criação, o limite superior do estoque excede todo o estoque de moedas de 100 BTC ou mais
- **F22** (major, segment 234): “Moedas criadas e regastas dentro de uma faixa” sugere que a mesma moeda foi gasta duas vezes. “Faixa” também pode ser confundida com uma faixa de tamanho, quando o trecho se refere a um intervalo de blocos.  
  Proposed fix: Esses registros situam a criação de cada moeda no início do intervalo de 1.000 blocos em que ela foi criada. Assim, moedas criadas e gastas no mesmo intervalo parecem permanecer no estoque por até cerca de uma semana, o que infla o estoque e reduz a rotatividade sobretudo nas moedas que se movem mais rápido.
- **F23** (major, segment 239): “O oposto da previsão das cédulas” pode dar a entender que os testes fizeram uma previsão sobre cédulas, e não sobre moedas de bitcoin por analogia com cédulas.  
  Proposed fix: o oposto da previsão baseada no padrão das cédulas
- **F24** (major, segment 276): “Idade média ponderada pelo valor no momento do gasto” pode fazer “no momento do gasto” qualificar o valor usado como peso, em vez da idade medida. “Mistura agrupada” não deixa claro que a composição de referência foi calculada para o período inteiro.  
  Proposed fix: Medida: para cada faixa de tamanho, idade média das moedas quando foram gastas, em dias, ponderada pela quantidade de bitcoin e padronizada pela composição dos tipos de transação no conjunto do período 2014–2025
- **F25** (major, segment 291): “Mais bitcoin pode ter passado a ficar guardado” sugere uma decisão de guardar, enquanto a hipótese é que o estoque das moedas intermediárias aumentou sem que ninguém precisasse mudar sua frequência de gasto.  
  Proposed fix: Ou a quantidade de bitcoin contida nas moedas de tamanho intermediário pode ter aumentado, sem nenhuma mudança na frequência com que alguém gasta.
- **F26** (major, segment 292): “Quantia guardada” pode ser entendida como poupança. O segundo componente da medida é o estoque de bitcoin contido nas moedas, independentemente da finalidade.  
  Proposed fix: Alguns desses fatores alteram o bitcoin gasto, outros a quantidade de bitcoin contida nas moedas da faixa, e outros ambos; nenhum deles é testado aqui.
- **F27** (critical, segment 293): “As moedas passaram a conter mais bitcoin” pode significar que as moedas individuais aumentaram de tamanho ou que aumentou o tamanho médio das moedas. O achado é que cresceu a quantidade total de bitcoin contida nas moedas das faixas intermediárias.  
  Proposed fix: Nossa decomposição ajuda um pouco: nas faixas intermediárias, a frequência de gasto caiu em grande parte porque aumentou a quantidade total de bitcoin contida nas moedas dessas faixas; nas faixas superiores, caiu sobretudo porque menos bitcoin foi gasto.
- **F28** (major, segment 360): “As maiores moedas de bitcoin como proporção de todo o bitcoin gasto” pode ser lido como uma contagem de moedas dividida por uma quantidade de bitcoin. A proporção compara duas quantidades de bitcoin gasto.  
  Proposed fix: Parcela do bitcoin gasto a partir de moedas grandes de bitcoin que veio das moedas de maior tamanho; os dados são de moedas, não de pessoas
- **F29** (major, segment 380): “As moedas são gastas de novo” sugere um segundo gasto da mesma saída. A dificuldade é estimar o estoque das moedas que foram gastas poucas horas depois de criadas.  
  Proposed fix: Quando as moedas são gastas poucas horas depois de criadas, é difícil estimar quanto bitcoin elas representavam no estoque com base em registros datados por semana e por mês.
- **F30** (major, segment 384): “Cada tamanho de moeda foi gasto” faz do tamanho o objeto do gasto. O subtítulo precisa deixar claro que compara a frequência de gasto das moedas de cada tamanho, levando em conta o bitcoin contido nelas.  
  Proposed fix: Quantas vezes por ano as moedas de bitcoin de cada tamanho foram gastas, para a mesma quantidade de bitcoin, em três períodos
- **F31** (critical, segment 418): “Cresceu entre cerca de 2,7 e 4,6 vezes” pode ser lido como o acréscimo, e não como a razão entre o estoque final e o inicial. O número também se refere ao estoque total de cada faixa, não ao tamanho de uma moeda.  
  Proposed fix: Nas faixas de 0,001 a 1 BTC, a quantidade total de bitcoin contida nas moedas de cada faixa passou a ser de cerca de 2,7 a 4,6 vezes a quantidade inicial.
- **F32** (critical, segment 426): “O registro não mostra se uma moeda está sendo poupada ou gasta” pode afirmar que o registro nem sequer mostra se uma moeda foi gasta no sentido técnico. O estudo mede esse gasto; o registro é que não distingue poupança de uso econômico.  
  Proposed fix: No Bitcoin, o registro não permite distinguir poupança de gasto no sentido econômico, e a relação entre o tamanho das moedas e a frequência com que são gastas mudou ao longo do tempo.
- **F33** (major, segment 450): “Resultados” traduz “outputs” como um substantivo genérico, o que dificulta localizar o destino se “outputs” for o rótulo da seção ou da pasta indicada no link.  
  Proposed fix: <b>Código (MIT):</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#code">os scripts de análise congelados</a> e os scripts de reconstrução de cada tabela e gráfico em <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#outputs">outputs</a>.
- **F34** (major, segment 461): “O gradiente sobrevive à construção” não diz o que foi ajustado e não reproduz o rótulo da classe de resultado definido no segmento 289.  
  Proposed fix: Feito (12 de dezembro de 2026): o gradiente se mantém após o ajuste pela estrutura das transações

## Could not verify

- Segmento 232: “outside review” pode indicar uma revisão externa ou uma verificação feita fora da revisão. “Revisão externa” adota a primeira leitura; os segmentos fornecidos não estabelecem qual era a relação entre a verificação e a revisão. Se a segunda leitura for a pretendida, usar “Verificação posterior dos limites (fora da revisão)”.
- Segmento 450: o link identifica a âncora #outputs, mas o material fornecido não mostra se “outputs” é um rótulo visível ou um nome de pasta. Se for apenas um substantivo genérico, “resultados” não precisa ser corrigido.
- Não foi possível conferir a grafia dos títulos e dos nomes de seções nas páginas vinculadas que não foram fornecidas.

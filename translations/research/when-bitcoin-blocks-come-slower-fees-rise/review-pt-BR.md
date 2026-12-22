# Translation review: /pt/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8d7cd6c907ded514c7631f4cca1bc99298c9b2d826dd5d33d201b7bc40f9eced`; 40046 tokens in, 10683 out; about $0.09.

## Verdict

Only after the fixes below. The translation drops the title’s comparison, obscures what several chart numbers refer to, and misstates parts of the methods and limitations.

## Findings

- **F1** (major, segment 1): “As taxas subiram?” omits “when it did,” turning a question about fees during slowdowns into a question about whether fees rose at all.  
  Proposed fix: Às vezes, o Bitcoin funcionou mais devagar. As taxas subiram nessas ocasiões?
- **F2** (critical, segment 2): “Blocos cheios, mineradores: em aberto” drops “big” and does not say what remains unsettled. “Por espaço” omits the per-unit basis, and “blocos mais lentos” drops the explanation that blocks are batches of transactions and obscures that they arrived less often.  
  Proposed fix: De 2016 a 2024, as taxas do Bitcoin por unidade de espaço subiram quando os lotes de transações (blocos) chegaram com menor frequência e caíram quando chegaram com maior frequência. A variação foi maior no espaço mais barato. Não ficou estabelecido se blocos cheios ou grandes mineradores influenciaram essa relação.
- **F3** (major, segment 4): “As taxas subiram?” omits the condition “when it did.”  
  Proposed fix: Às vezes, o Bitcoin funcionou mais devagar. As taxas subiram nessas ocasiões?
- **F4** (major, segment 10): In the standalone finding, “blocos mais lentos andaram junto com taxas mais altas” does not make clear whether blocks arrived less often or took longer to process. It also drops the subject, Bitcoin, from the text as reused on its own.  
  Proposed fix: <b>De 2016 a 2024, na comparação entre períodos de duas semanas, as taxas do Bitcoin foram mais altas quando os blocos chegaram com menor frequência, e as taxas mais baixas foram as que mais subiram.</b>
- **F5** (major, segment 13): “Taxa por byte” replaces the standalone explanation “fee per unit of space” and can be read as a fee per ordinary byte rather than per unit of space in a block.  
  Proposed fix: Menos blocos (lotes de transações) por dia significaram uma taxa mais alta por unidade de espaço no Bitcoin, de 2016 a 2024, com a maior alta para o espaço mais barato.
- **F6** (major, segment 23): Read on its own, “o Bitcoin andou 10% mais devagar” can suggest slower transaction processing rather than 10% fewer blocks per day.  
  Proposed fix: Com 10% menos blocos por dia, a taxa típica do Bitcoin foi cerca de 36% mais alta
- **F7** (critical, segment 25): “Cada um com seu intervalo de 95%” reads as though each two-week period has an interval. The intervals belong to the three bar estimates.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de barras que mostra quanto as taxas foram mais altas em períodos de duas semanas com 10% menos blocos por dia, de 2016 a 2024. Cada estimativa tem seu intervalo de 95%: na faixa mais barata, +79% (46% a 104%); no meio do mercado, onde está a taxa típica, +36% (21% a 46%); na faixa mais cara, +16% (8% a 24%).
- **F8** (critical, segment 26): The feminine “10% mais baratas” points to the cheapest 10% of fees or transactions, not to the cheapest tenth of block space.  
  Proposed fix: 10% do espaço do bloco com as menores taxas
- **F9** (critical, segment 28): The feminine “10% mais caras” points to the most expensive 10% of fees or transactions, not to the most expensive tenth of block space.  
  Proposed fix: 10% do espaço do bloco com as maiores taxas
- **F10** (critical, segment 30): “Cada um com seu intervalo de 95%” attaches the intervals to the two-week periods rather than to the three bar estimates.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de barras que mostra quanto as taxas foram mais altas em períodos de duas semanas com 10% menos blocos por dia, de 2016 a 2024. Cada estimativa tem seu intervalo de 95%: na faixa mais barata, +79% (46% a 104%); no meio do mercado, onde está a taxa típica, +36% (21% a 46%); na faixa mais cara, +16% (8% a 24%).
- **F11** (critical, segment 31): “10% mais baratas” points to fees or transactions, not to the share of block space.  
  Proposed fix: 10% do espaço do bloco com as menores taxas
- **F12** (critical, segment 33): “10% mais caras” points to fees or transactions, not to the share of block space.  
  Proposed fix: 10% do espaço do bloco com as maiores taxas
- **F13** (major, segment 35): “Estimativas ajustadas” can read as estimates that were corrected afterward. “Fitted estimates” says that the figures come from a fitted model that accounts for price changes.  
  Proposed fix: Os números são estimativas de um modelo que leva em conta as variações no preço. As linhas finas mostram o intervalo de confiança de 95%.
- **F14** (major, segment 51): “Em que ele andou mais devagar” leaves the standalone chart title open to a reading about transaction speed instead of daily block production.  
  Proposed fix: A taxa típica do Bitcoin subiu em 78 de 124 períodos de duas semanas com menos blocos por dia
- **F15** (critical, segment 82): “Os pontos sobem para a direita” presents the rise as uniform. “Lean up to the right” describes the overall tendency of the point cloud.  
  Proposed fix: Os pontos tendem a subir da esquerda para a direita.
- **F16** (critical, segment 88): “Do que a do meio dos anos estudados” suggests a comparison with the middle year or years. The split is at the median share of full blocks across the study window.  
  Proposed fix: O efeito foi mais forte quando os blocos estavam mais cheios (quando a proporção de blocos cheios ficou acima da mediana do período estudado)?
- **F17** (major, segment 97): “Uma verificação planejada com 2027, que ninguém viu” makes 2027 itself the thing nobody has seen and leaves unclear what will remain unexamined until the rules are fixed.  
  Proposed fix: A verificação planejada com dados de 2027, que ninguém viu, ainda não foi executada; as regras serão fixadas antes de examinarmos esses dados.
- **F18** (critical, segment 112): “As taxas ... ficaram em sua maioria no piso” can mean that most individual fees were at the floor. The English describes how often the middle-of-market rate was at the floor across periods.  
  Proposed fix: Na maioria dos períodos, as taxas no meio do mercado ficaram no piso (a menor taxa observada nos dados), onde podem ter tido pouca margem para responder à oferta.
- **F19** (major, segment 136): “Não reservado” can mean that the test was not private or restricted. “Not held out” says that the data were not set aside from exploration.  
  Proposed fix: <b>Não foi um teste às cegas nem usou dados reservados:</b>
- **F20** (major, segment 139): “Transações ... que saem dos blocos confirmados” suggests transactions were removed after confirmation. The proposed mechanism is that lower-fee transactions are left out in the first place.  
  Proposed fix: Se transações com taxas mais baixas ficarem de fora dos blocos confirmados, o p10 do bloco pode subir mesmo que ninguém altere seu lance; tanto os lances quanto a seleção são mecanismos possíveis.
- **F21** (major, segment 141): “Padrões ... das carteiras” can mean observed wallet behavior rather than default fee settings. “Lotes de exchanges” suggests groups of exchanges rather than transactions batched by exchanges.  
  Proposed fix: <b>Alternativas não testadas:</b> configurações padrão e reajustes de taxas das carteiras, transações em lote das corretoras e demanda por serviços, aumentos de taxa e seleção de pacotes, e mudanças de protocolo como o SegWit podem alterar a composição das taxas por byte das transações confirmadas ou o quanto cabe em um bloco; algumas dessas alternativas afetam sobretudo a ponta barata.
- **F22** (major, segment 142): “Variantes de comprimento de bloco” can be read as variants in Bitcoin block size. Here the length is that of the time blocks used for bootstrap resampling.  
  Proposed fix: Uma auditoria que reexecutou as 2.000 reamostragens (e as variantes do tamanho dos blocos de reamostragem e da definição de ocupação) não encontrou reamostragens indefinidas nem com deficiência de posto, de modo que a regra do protocolo de 2,5% de reamostragens indefinidas não foi acionada e nenhuma classe mudou.
- **F23** (major, segment 145): At first use, “a cadeia” is left unexplained, so a reader unfamiliar with Bitcoin may not know what record the observation counts from.  
  Proposed fix: uma observação conta o que aparece na cadeia do Bitcoin (a blockchain, seu registro público de transações)
- **F24** (major, segment 154): “Uma verificação planejada com 2027, que ninguém viu” does not clearly identify the 2027 data as what nobody has seen and what will not be examined until the rules are fixed.  
  Proposed fix: A verificação planejada com dados de 2027, que ninguém viu, ainda não foi executada; as regras serão fixadas antes de examinarmos esses dados.
- **F25** (major, segment 164): “Em sats por byte virtual” gives no gloss for “sats” at its first use. The later definition does not help readers place the unit here.  
  Proposed fix: (calculados sobre o peso do bloco, excluída a coinbase, em sats por byte virtual; um sat é a cem milionésima parte de um bitcoin)
- **F26** (critical, segment 197): “Taxas por byte diárias” uses this study’s label for a measure the cited paper reports in USD per KB. “7,7% menos taxas” can also be read as fewer fees rather than lower fee levels.  
  Proposed fix: <a href="https://www.bankofcanada.ca/2022/01/staff-working-paper-2022-2/">Brown, Chiu e Koeppl (Bank of Canada, 2022)</a> estimam as taxas diárias em função do congestionamento, do preço e da adoção do SegWit de 2016 a 2021 e encontram taxas cerca de 7,7% menores para cada aumento de 1% no tamanho efetivo dos blocos; isso é uma mudança de capacidade de longo prazo, não as oscilações de curto prazo na chegada dos blocos que usamos, e a medida de taxa é diferente (USD por KB).
- **F27** (critical, segment 198): “Pares elegíveis de duas semanas” can mean that each pair spans two weeks. The two weeks refer to each period in the pair.  
  Proposed fix: nos pares elegíveis de períodos de duas semanas de 2016 a 2024
- **F28** (major, segment 219): “Os blocos por dia do Bitcoin subiram e caíram” sounds as though the blocks themselves moved. The standalone chart title should name the daily count as the measure.  
  Proposed fix: O número diário de blocos do Bitcoin subiu e caiu entre períodos de duas semanas
- **F29** (major, segment 220): In “a cada dez minutos, em média, por dia em cada período,” the placement of “por dia” obscures what the chart counts, and “em média” turns an approximate interval into an asserted average.  
  Proposed fix: Número de blocos por dia em cada período de duas semanas, 2016–2024. Blocos são os lotes de transações que o Bitcoin acrescenta aproximadamente a cada dez minutos.
- **F30** (major, segment 234): “Sensibilidades” does not match the heading “Análises de sensibilidade” in segment 189, making the referenced checks harder to locate.  
  Proposed fix: A diferença entre a ponta barata e a ponta cara se manteve em cada verificação extra listada em Análises de sensibilidade.
- **F31** (major, segment 235): “Os padrões das carteiras” can mean behavioral patterns, not default fee settings. “O agrupamento em lotes dos serviços” sounds as if the services themselves are grouped rather than their transactions.  
  Proposed fix: Não observamos lances, transações em espera nem atrasos, então estas são possibilidades, não achados. As configurações padrão de taxas das carteiras, as transações em lote feitas por serviços e outras alternativas (veja Alternativas não testadas nos métodos) também poderiam influir.
- **F32** (critical, segment 237): “Cerca de 26 pares de duas semanas” can mean 26 pairs lasting two weeks each. Each member of a pair is a two-week period; that is the unit behind the sample-size limitation.  
  Proposed fix: A primeira verificação realmente fora da amostra está planejada para 2027; ainda não foi executada, e um ano fornece apenas cerca de 26 pares de períodos de duas semanas, então a verificação pode não ser conclusiva.
- **F33** (critical, segment 239): “A resposta foi, se tanto, mais fraca” is an unclear rendering of “if anything” and can sound like a bound on the actual response. The English is qualifying the direction suggested by the estimates, not ruling out a stronger response.  
  Proposed fix: Nas duas medidas, as estimativas foram no sentido contrário ao previsto pela hipótese de restrição: se sugerem alguma direção, é a de uma resposta mais fraca quando a mineração era mais concentrada.
- **F34** (major, segment 240): “Não elevaram claramente mais as taxas” leaves the scope of “claramente” hard to parse in the standalone title. The English reports a lack of clear evidence for a greater rise, not clear evidence that no greater rise occurred.  
  Proposed fix: Não ficou claro se as taxas do Bitcoin subiram mais quando os blocos estavam mais cheios
- **F35** (major, segment 254): “A medida alta” and “a medida baixa” can mean the numerically larger and smaller estimates. They refer to the two concentration-assignment scenarios, not to the ordering of the estimated responses.  
  Proposed fix: O intervalo do cenário do limite superior fica todo à direita de zero (uma resposta mais fraca, o oposto do que a restrição prevê), mas o intervalo do cenário do limite inferior cruza o zero, então essa questão também continua em aberto.
- **F36** (major, segment 269): “Um piso estava limitando” leaves out what the floor would constrain, obscuring the distinction between observing rates near the floor and showing that the floor limited their response.  
  Proposed fix: Nenhuma das duas contagens mostra que o piso limitava a resposta das taxas. Isso não mostra que as taxas não pudessem reagir nem que o piso tenha causado a resposta quase nula.
- **F37** (major, segment 276): “Um termo de oferta por ano” can mean a yearly supply measure. “Supply-by-year term” refers to an interaction between supply and year, as described in segment 193.  
  Proposed fix: Nosso teste de concentração ficou em aberto, e uma verificação extra que acrescentou um termo de interação entre oferta e ano (o que não elimina os efeitos do tempo) apontou no sentido oposto ao previsto pela hipótese de restrição.
- **F38** (critical, segment 278): “Apontou respostas” can read as saying the exploratory work produced answers. “Pointed to answers” describes tentative indications the final test did not establish.  
  Proposed fix: Nossa exploração inicial indicava possíveis respostas sobre a ocupação dos blocos e a concentração da mineração; o teste final não estabeleceu nenhuma delas.

## Could not verify

- The exact titles and headings at linked destinations not supplied in the segments, including whether the methods-note link text is a formal page title or a descriptive label.
- How the translated chart text is placed and rendered in the published graphics, or whether any labels are clipped.

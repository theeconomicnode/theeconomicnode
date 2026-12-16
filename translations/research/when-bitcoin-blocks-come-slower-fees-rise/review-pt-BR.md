# Translation review: /pt/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `a9f39e77bb28c3a1fd88e86f589147c5dbdca76cbac9d9b10c84a01c35e20c6e`; 24094 tokens in, 7697 out; about $0.06.

## Verdict

Only after the fixes below. The description omits the strongest part of the main finding, and several passages change or obscure what was measured, how the concentration estimates were defined, or how strongly the study can state a result.

## Findings

- **F1** (major, segment 1): “Blocos de bitcoin mais lentos” can describe slower processing of individual blocks. The title is about blocks arriving less frequently, and “fees rise” describes a change rather than just a higher level.  
  Proposed fix: Quando os blocos de bitcoin chegam mais devagar, as taxas sobem
- **F2** (critical, segment 2): The description omits “most at the cheap end,” a main finding. “Ocupação e concentração” also leaves out what is occupied and what is concentrated in this standalone description.  
  Proposed fix: De 2016 a 2024, as taxas por byte do Bitcoin subiram quando os blocos chegaram mais devagar e caíram quando chegaram mais rápido, com as maiores variações na faixa mais barata do mercado. Ocupação dos blocos e concentração dos pools de mineração: em aberto.
- **F3** (major, segment 4): “Blocos de bitcoin mais lentos, taxas mais altas” does not clearly say that blocks arrive less frequently and fees rise when that happens.  
  Proposed fix: Quando os blocos de bitcoin chegam mais devagar, as taxas sobem
- **F4** (critical, segment 7): “Sobretudo nas transações mais baratas” can mean the change occurred chiefly among those transactions. “Most of all” specifies that their fee rates changed by the greatest amount.  
  Proposed fix: <b>De 2016 a 2024, as taxas por byte do bitcoin subiram quando os blocos chegaram mais devagar que o normal e caíram quando chegaram mais rápido. As maiores variações ocorreram nas taxas por byte das transações mais baratas.</b>
- **F5** (major, segment 11): “As transações mais baratas foram as que mais mudaram” reads as a change in the transactions themselves, and “79% a mais” and “16% a mais” leave the measured quantity implicit. The percentages refer to higher fee rates, not to more transactions.  
  Proposed fix: <b>As taxas por byte das transações mais baratas foram as que mais variaram:</b> ficaram cerca de 79% mais altas na faixa mais barata do mercado (<dfn>intervalo de 95%</dfn>: de 46% a 104%) e cerca de 16% mais altas na faixa mais cara (<dfn>intervalo de 95%</dfn>: de 8% a 24%).
- **F6** (critical, segment 13): “Isto não diz o que nenhum minerador pretendia” turns a limit on what the study can determine into a statement about what it does not say. The embedded negation also makes the scope hard to read.  
  Proposed fix: <b>Comportamento, não intenções:</b> este estudo não permite determinar a intenção de nenhum minerador e não descarta que pools individuais retenham espaço.
- **F7** (major, segment 48): “As transações mais baratas foram as que mais mudaram” suggests the transactions themselves changed. In this heading, “moved” refers to their fee rates.  
  Proposed fix: As taxas por byte das transações mais baratas foram as que mais variaram
- **F8** (critical, segment 49): “A taxa do décimo mais caro” can mean a total fee. As at the cheap end, the measure is the fee rate for a tenth of block space.  
  Proposed fix: e a ponta cara (a taxa por byte do décimo mais caro do espaço de cada bloco).
- **F9** (critical, segment 61): “O décimo mais barato das taxas” can indicate a ranking by total fees, whereas the English ranks fee rates.  
  Proposed fix: O décimo com as menores taxas por byte é o que mais responde; o décimo com as maiores taxas por byte é o que menos responde.
- **F10** (critical, segment 67): “Quando muito, mais fraca” can be read as setting a bound on the response. “If anything” qualifies the direction indicated by the estimates; a stronger response is still within the range for the first measure.  
  Proposed fix: Nas duas, as estimativas foram no sentido contrário ao da previsão de restrição: se indicaram alguma diferença, foi no sentido de uma resposta mais fraca quando a mineração estava mais concentrada.
- **F11** (major, segment 73): “Concentração (baixa)” labels a low-concentration condition rather than the lower-bound assignment scenario identified in the chart description.  
  Proposed fix: Concentração (limite inferior)
- **F12** (major, segment 74): “Concentração (alta)” labels a high-concentration condition rather than the upper-bound assignment scenario identified in the chart description.  
  Proposed fix: Concentração (limite superior)
- **F13** (major, segment 79): “Concentração (baixa)” can be read as low observed concentration, not the lower-bound assignment scenario.  
  Proposed fix: Concentração (limite inferior)
- **F14** (major, segment 80): “Concentração (alta)” can be read as high observed concentration, not the upper-bound assignment scenario.  
  Proposed fix: Concentração (limite superior)
- **F15** (critical, segment 82): “A medida alta fica inteira à direita do zero” and “a medida baixa cruza o zero” obscure the distinction between the two assignment scenarios and their intervals. It is the intervals that lie wholly on one side of zero or cross it.  
  Proposed fix: Para a concentração, nossa regra exigia que as duas medidas concordassem: o intervalo da estimativa no cenário de limite superior fica inteiramente à direita do zero (uma resposta mais fraca, o contrário do que a restrição prevê), mas o intervalo no cenário de limite inferior cruza o zero, então essa pergunta também continua em aberto.
- **F16** (critical, segment 84): “Um único pool que fizesse isso não apareceria necessariamente nesses totais” can be read as a statement about whether the pool itself is listed. The limitation is that the totals might not reveal the practice if a single pool withheld space.  
  Proposed fix: Esses dados não podem mostrar que os pools nunca retêm espaço, e, se um único pool retivesse espaço, isso não ficaria necessariamente visível nesses totais.
- **F17** (critical, segment 86): “Quase sempre” overstates “mostly”: almost always is stronger than most of the time.  
  Proposed fix: Em 2025 e 2026, as taxas no meio do mercado ficaram, na maior parte do tempo, no nível mais baixo que as carteiras costumam pagar.
- **F18** (major, segment 99): “Testadas nos períodos de 2027” grammatically makes the fees the object of the test. The question is whether the relationship still holds when tested on data from 2027 that nobody has seen yet.  
  Proposed fix: Ao testar essa relação com dados dos períodos de 2027, que ninguém viu ainda, as taxas ainda sobem quando os blocos chegam mais devagar?
- **F19** (critical, segment 108): “Para trazer o ritmo de volta a 144 por dia” states a return to the target. “Back towards” says the adjustment moves the pace toward it.  
  Proposed fix: A dificuldade se ajusta a cada 2.016 blocos para aproximar novamente o ritmo da meta de 144 blocos por dia, mas, entre os ajustes, a entrada ou a saída de mineradores acelera ou desacelera esse ritmo.
- **F20** (critical, segment 112): “Quase sempre no piso” overstates “mostly sat at the floor.”  
  Proposed fix: As taxas no meio do mercado ficaram no piso na maior parte do tempo, com possivelmente pouca margem para responder à oferta.
- **F21** (critical, segment 131): “Taxa q” and “Δlog taxa” use the term for a fee where the quantity defined and modeled is a fee rate. This makes the regression outcome read as a total fee.  
  Proposed fix: Use “taxa por byte q = mediana, entre os blocos do período, do percentil q da taxa por byte de cada bloco (q = 10, 50, 90)” in the definition and “Δlog taxa por byte<sub>q</sub>” on the left-hand side of the equation.
- **F22** (critical, segment 131): In “uma análise na mesma história congelada”, “congelada” can attach to “história”. The analysis was frozen after three exploration sessions on the same data; the history was not what was frozen.  
  Proposed fix: O protocolo P020, uma análise dos mesmos dados históricos que foi congelada após três sessões de exploração desses dados, define quatro hipóteses com regras de decisão
- **F23** (major, segment 139): “Saindo dos blocos confirmados” can suggest transactions were removed from blocks after confirmation. The selection mechanism is that lower-fee transactions cease to be included in confirmed blocks, which can shift p10 without any change in bids.  
  Proposed fix: Se transações com taxas mais baixas deixarem de ser incluídas nos blocos confirmados, o p10 do bloco pode subir mesmo que ninguém mude seu lance; tanto mudanças nos lances quanto a seleção de transações são mecanismos possíveis.
- **F24** (major, segment 141): “Padrões de taxa das carteiras” can mean observed fee patterns, not default fee settings, and “reajustes de preço” can be read as changes in the bitcoin price rather than in wallet fee pricing. “Taxas por byte confirmadas” also attaches confirmation to the rates rather than the transactions.  
  Proposed fix: <b>Alternativas não testadas:</b> valores padrão e reajustes das taxas nas carteiras, agrupamento de operações por corretoras e demanda de serviços, aumento de taxas e seleção de pacotes, e mudanças de protocolo como o SegWit podem alterar a composição das taxas por byte das transações confirmadas ou a capacidade de um bloco, algumas delas sobretudo na ponta barata.
- **F25** (major, segment 142): “Variantes de comprimento de bloco” can be read as variants of Bitcoin block length. The audit varied the length of the bootstrap resampling blocks.  
  Proposed fix: (e as variantes do comprimento dos blocos de reamostragem e da definição de ocupação)
- **F26** (critical, segment 160): “Mediana da janela da fração de blocos cheios (≥ 3.998.000 WU)” does not clearly distinguish the two cutoffs: the median fraction splits the periods, while the WU threshold applies to the weight of an individual block.  
  Proposed fix: H2: inclinação(mais cheios) − inclinação(menos cheios) como fração de |inclinação da mediana|. Os períodos são separados pela mediana, na janela de teste, da fração de blocos cheios (blocos com peso ≥ 3.998.000 WU). Sustentada se o limite superior ≤ −25%; outras classes no protocolo
- **F27** (critical, segment 163): “Na direção material de restrição” attaches materiality to the direction. The decision rule requires a materially sized effect in the direction predicted by restriction, not merely a result in that direction.  
  Proposed fix: no conjunto, "compatível" só se os dois limites indicarem um efeito de magnitude relevante na direção prevista pela hipótese de restrição
- **F28** (critical, segment 168): “O denominador da inclinação” sounds like a denominator used to compute the slope. The slope itself is the denominator held fixed when calculating the concentration ranges.  
  Proposed fix: As faixas de concentração são calculadas mantendo fixa a inclinação usada como denominador.
- **F29** (major, segment 178): “Uma lista de pools registrada” omits that the list was committed before any fee result. A generic record does not convey the version-control step used to establish provenance.  
  Proposed fix: uma lista de pools registrada em um commit antes de qualquer resultado sobre taxas
- **F30** (critical, segment 179): “Pouco informativo” weakens “uninformative”: it leaves the measure some interpretive value, whereas the English says it is uninformative as a supply measure because demand drives it.  
  Proposed fix: <b>Excluído da interpretação:</b> o peso de bloco usado por dia como medida de oferta (determinado pela demanda, portanto sem valor informativo como medida de oferta), registrado na exploração.
- **F31** (critical, segment 181): “Taxas por byte diárias” describes the cited study’s rate as per byte, but the same sentence specifies its distinct measure in USD per KB. The English introduces it as a daily fee rate without assigning a per-byte unit.  
  Proposed fix: estimam as taxas diárias por unidade de espaço de bloco em função do congestionamento, do preço e da adoção do SegWit em 2016–2021

## Could not verify

- The English in segment 86 does not explicitly give the unit for the approximate range “−1 to +1.” The translation preserves that omission.
- The supplied segments do not establish whether the linked labels in segments 120 and 208–209 are formal titles of the project's own pages or descriptive link text. The bilingual title rule applies if they are formal titles cited here.

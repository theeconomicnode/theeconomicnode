# Translation review: /pt/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2684b06878700473126dd85498199b9f4260c40cd6ef3d91c699b41658fadf08`; 39205 tokens in, 11648 out; about $0.10.

## Verdict

Only after the fixes below. Several passages blur the distinction between when blocks arrived and what times were written on them. Other passages change the scope of a result, the strength of a claim, or what the study’s records can establish.

## Findings

- **F1** (major, segment 1): The standalone question “Fizeram?” is clipped in Portuguese and leaves the action implicit.  
  Proposed fix: Os mineradores do Bitcoin poderiam desacelerar a rede se agissem juntos. Foi o que fizeram?
- **F2** (critical, segment 2): “Alterem horários” can mean changing schedules rather than changing the times recorded on blocks; “o próximo ajuste” omits that it is a difficulty adjustment. “Não se descartam” does not explicitly retain the limitation that the effects cannot be ruled out.  
  Proposed fix: De 2009 a 2026, não encontramos indícios de que os mineradores de Bitcoin tenham desacelerado a rede ou alterado os horários registrados nos blocos para facilitar a mineração após o próximo ajuste de dificuldade. Não é possível descartar efeitos pequenos ou isolados.
- **F3** (critical, segment 5): “Adiantamento dos horários registrados” can mean moving the recorded times earlier. The push being investigated is toward later recorded times.  
  Proposed fix: Em média, não encontramos desaceleração nem deslocamento dos horários registrados para mais tarde de magnitude suficiente para ser relevante.
- **F4** (major, segment 6): “Com base no tempo que as últimas duas semanas levaram” reads as if two calendar weeks can take more or less than two weeks. The reference is the actual duration of the preceding period of blocks.  
  Proposed fix: A cada duas semanas, mais ou menos, ele ajusta a dificuldade da mineração (a competição para adicionar blocos e ganhar recompensas) com base no tempo que levou a produção dos blocos do período anterior.
- **F5** (major, segment 12): In the standalone finding, “tempos dos blocos” can be read as another name for “horários escritos neles,” obscuring the distinction between the two measurements.  
  Proposed fix: <b>Em 235 períodos de duas semanas do Bitcoin, a média da rede como um todo não mostrou nenhum padrão relevante nos intervalos entre blocos nem nos horários registrados nos blocos.</b>
- **F6** (critical, segment 16): “Foi datado com 74 segundos de atraso” can mean the act of recording the time happened late. The 74 seconds refer to the value written on the block.  
  Proposed fix: Quanto mais tarde que o esperado eram os horários escritos nos blocos? Em média, o horário registrado no último bloco de cada período de duas semanas ficou 74 segundos além do esperado; tínhamos definido que uma diferença de 600 segundos seria relevante.
- **F7** (major, segment 17): “Um grupo de anos pareceu mais lento no último dia” makes the years themselves sound slower and leaves “último dia” open to being read as the last day of a year.  
  Proposed fix: Em um grupo de anos, os blocos pareceram chegar mais devagar no último dia de cada período de duas semanas: 5,1% na metade testada e 0,8% na outra metade. Não testamos esse grupo de anos separadamente.
- **F8** (critical, segment 23): “Adiantamento de horários” can be read as an earlier schedule rather than a shift toward later recorded times. “Visa fechar um deles” also obscures that BIP 54 is intended to prevent one specific kind of attack.  
  Proposed fix: Em toda a rede, em média, não encontramos desaceleração nem deslocamento para mais tarde dos horários registrados nos blocos de magnitude suficiente para ser relevante. Um grupo de mineradores ainda poderia ter alterado a média, mas estes dados não permitem dizer o que algum grupo fez. Isso também não significa que um ataque a essa regra seja impossível. Uma proposta de mudança na regra, o <a href="https://bips.dev/54">BIP 54</a>, busca impedir um tipo de ataque em que mineradores com a maior parte do poder computacional registram horários incorretos nos blocos. Este estudo não testa esse ataque nem se a mudança funcionaria.
- **F9** (major, segment 25): “Os lotes de transações [...] ficaram [...] mais lentos” can make a standalone reader think the transactions themselves took longer to process. The chart is about how far apart the batches arrived.  
  Proposed fix: No último dos 14 dias, os lotes de transações do Bitcoin chegaram com intervalos 1,4% maiores que o habitual
- **F10** (major, segment 26): “Os novos blocos ficaram mais lentos” does not tell a standalone reader what slowed: it was the arrival of new blocks.  
  Proposed fix: Os novos blocos do Bitcoin demoraram mais a chegar no fim dos períodos de duas semanas? Média de 235 períodos, dia a dia
- **F11** (critical, segment 45): “Subtrair a mesma comparação do meio do período” can be read as subtracting a comparison from the middle of the period. What is subtracted is the result of a separate comparison made in the middle of the period. “Foi −0,8%” also leaves the reported quantity without a clear subject.  
  Proposed fix: Depois de descontar o resultado da mesma comparação feita no meio do período, o desvio foi de −0,8% em uma metade e de +1,6% na outra, ambos dentro da margem de 2%.
- **F12** (critical, segment 46): “Todos os dias ficam a cerca de 1,5% da tendência” puts every day approximately 1,5% away from trend. The English gives an approximate bound, not a common distance.  
  Proposed fix: Visto dia a dia, o perfil das duas semanas é quase plano: em todos os dias, a diferença em relação à tendência do período ficou dentro de uma margem de cerca de 1,5%.
- **F13** (critical, segment 47): “Foi datado 74 segundos mais tarde” can describe when the block was dated rather than the difference between the recorded and expected time.  
  Proposed fix: Em média, o horário registrado no último bloco de um período ficou 74 segundos além do esperado, cerca de um oitavo dos 600 segundos que seriam relevantes.
- **F14** (critical, segment 48): “Os blocos [...] ficaram [...] atrasados” reads as a delay in the blocks themselves. The 32 to 131 seconds are differences in recorded times. The standalone English “ran [...] behind” is ambiguous on this point; segments 50 and 72 identify the measure.  
  Proposed fix: Os horários registrados nos blocos que encerraram os períodos de duas semanas do Bitcoin ficaram de 32 a 131 segundos além do esperado
- **F15** (major, segment 49): “Atraso médio em segundos” following “O bloco” leaves the standalone subtitle open to being read as average delay in block arrival rather than a difference in the time written on the block.  
  Proposed fix: No bloco que fecha cada período de duas semanas, quantos segundos o horário registrado ficou além do esperado, em média, por grupo de anos
- **F16** (critical, segment 50): “Foi datado com atraso médio” can refer to a delay in dating the block. The numbers describe how much later the recorded time was than expected.  
  Proposed fix: Gráfico de barras. No bloco que fecha cada período de duas semanas, o horário registrado ficou além do esperado, em média, por 35 segundos até 2012, 73 de 2013 a 2017, 32 de 2018 a 2021 e 131 de 2022 a 2026. Uma linha tracejada em 600 segundos indica a diferença que seria relevante. Todas as barras ficam bem abaixo dela.
- **F17** (critical, segment 61): “Foi datado com atraso médio” can refer to a delay in dating the block. The numbers describe how much later the recorded time was than expected.  
  Proposed fix: Gráfico de barras. No bloco que fecha cada período de duas semanas, o horário registrado ficou além do esperado, em média, por 35 segundos até 2012, 73 de 2013 a 2017, 32 de 2018 a 2021 e 131 de 2022 a 2026. Uma linha tracejada em 600 segundos indica a diferença que seria relevante. Todas as barras ficam bem abaixo dela.
- **F18** (major, segment 72): “Cada coluna é a média de um grupo de anos” says neither what is averaged nor that the groups were not tested separately; “ele” leaves the latter point less clear. “Tempo verdadeiro” is also unclear in the contrast with recorded times.  
  Proposed fix: Cada coluna mostra a média do deslocamento dos horários registrados em um grupo de anos da metade testada. Nenhum desses grupos foi testado separadamente, e a outra metade deu valores diferentes (−12 segundos para 2022–26). “Mais tarde do que o esperado” é medido em relação a horários registrados próximos, não ao horário real.
- **F19** (major, segment 81): “Adiantado os horários registrados” can suggest setting those times earlier, reversing the direction of the hypothetical push.  
  Proposed fix: Ou suponha que alguns grupos de mineradores tenham deslocado os horários registrados para mais tarde, enquanto a maioria não o fez.
- **F20** (major, segment 82): “O pequeno deslocamento [...] não precisa ser alguém” equates a measured shift with a person, obscuring the point that the shift need not come from anyone changing a clock.  
  Proposed fix: O pequeno deslocamento do carimbo de tempo também pode ocorrer sem que ninguém mexa em um relógio.
- **F21** (critical, segment 84): “Cronometramos” suggests direct timing despite the reliance on recorded times, and “subtraímos a mesma comparação do meio do período” obscures which result is subtracted.  
  Proposed fix: Para o teste de desaceleração, calculamos pelos horários registrados quanto tempo levaram os 144 blocos do último dia e comparamos esse ritmo com o dos cinco dias anteriores. Depois descontamos o resultado da mesma comparação feita no meio do período, quando não há um ajuste próximo (<a href="/glossary/#last-day-slowdown">definição</a>).
- **F22** (major, segment 95): “Escolhem [...] quando produzir seus blocos” implies that pools choose when blocks are produced. The question is about differences in block timing or recorded times, not direct control over when blocks are found.  
  Proposed fix: Os pools de mineração, considerados separadamente, diferem no ritmo de produção dos blocos ou nos horários que registram neles perto do ajuste que ocorre a cada duas semanas, de maneiras que a média de toda a rede esconde?
- **F23** (critical, segment 99): “Não necessariamente” says slowing down does not always pay. “Not obviously” says it is not clear that it pays.  
  Proposed fix: Não está claro que compensaria.
- **F24** (major, segment 101): “Fechar o ataque time-warp por mineradores” is a literal construction that obscures what the proposal is intended to prevent and who would carry out the attack.  
  Proposed fix: O <a href="https://bips.dev/54">BIP 54</a> foi proposto para impedir o ataque conhecido como time-warp, que mineradores com a maior parte do poder computacional poderiam realizar. Esse ataque poderia reduzir a dificuldade ao longo de muitos períodos. Este estudo não testa o ataque nem se a proposta funcionaria.
- **F25** (major, segment 119): “O quanto o último bloco foi datado mais tarde” can be read as measuring when someone dated the block rather than how much later the time on it was.  
  Proposed fix: Em palavras simples: para cada período de duas semanas, medimos quanto o último dia foi mais lento e quanto o horário registrado no último bloco ficou além do esperado. Comparamos cada medida com o menor efeito que seria relevante. Ambas ficaram bem abaixo desse valor.
- **F26** (critical, segment 121): “Os dados dos períodos pares não foram fisicamente retidos” can mean they were not kept. The limitation is that they were not physically set aside from the data available before confirmation.  
  Proposed fix: Nenhum resultado dos períodos pares foi calculado antes do congelamento, mas os dados desses períodos não foram fisicamente separados dos demais.
- **F27** (critical, segment 123): “A ordem registrada não mostra que ninguém olhou” makes the scope of the negation easy to reverse. The record does not establish that the data went unconsulted.  
  Proposed fix: (a ordem registrada não permite concluir que os dados de confirmação não foram consultados)
- **F28** (critical, segment 127): “O mesmo valor” claims numerical equality with 3,2% and 78 s. The English refers to calculating the same detection benchmark using the confirmation half, which gives different values.  
  Proposed fix: A análise congelada também informa os valores do mesmo indicador, calculados a partir da dispersão da própria metade de confirmação: 3,4% (0,033 em logaritmos) e 80 s.
- **F29** (major, segment 128): “Dois testes, decididos separadamente” could mean the decisions to run the tests were separate. The English refers to deciding each test’s outcome separately.  
  Proposed fix: <b>Dois testes,</b> com resultados classificados separadamente; nenhuma correção para múltiplos testes foi declarada ou aplicada.
- **F30** (major, segment 132): “O que a cadeia mostra” uses “cadeia” at its first appearance without identifying it as the Bitcoin blockchain, leaving the data source unclear for a general reader.  
  Proposed fix: uma observação conta o que a cadeia de blocos (blockchain) do Bitcoin mostra
- **F31** (major, segment 136): “Um comportamento compensatório” can imply that individual pools act to compensate for one another. The English leaves open whether their actions cancel out in the aggregate, without implying that motive.  
  Proposed fix: Continua em aberto se os comportamentos de diferentes pools se contrabalançam na média, ocultando efeitos menores ou isolados.
- **F32** (major, segment 140): “Quedas de preço” broadens “price crashes” to include price declines of any size.  
  Proposed fix: Quedas bruscas de preço, interrupções e paradas sazonais acrescentam ruído a todos os dias de um período, inclusive ao último.
- **F33** (major, segment 144): “Quanto mais tempo [...] a última janela levou que a tendência” compares a duration directly with a trend and obscures the defined comparison with the duration predicted by that trend.  
  Proposed fix: <b>Excesso final:</b> quanto a duração da última janela, em logaritmos, excedeu o valor estimado pela tendência das cinco janelas anteriores.
- **F34** (critical, segment 150): “Altura divisível por 2.016, menos um” leaves it unclear whether the last block’s height is itself divisible by 2.016. The last block is one height below a multiple of 2.016.  
  Proposed fix: Qualquer explorador de blocos mostra os horários do último bloco de um período (cuja altura é uma unidade a menos que um múltiplo de 2.016) e de seus dois vizinhos.
- **F35** (critical, segment 160): “Ela não mostra que ninguém olhou os dados” can be read in the opposite direction from the intended disclosure: the recorded order does not establish that no one consulted the data.  
  Proposed fix: A ordem dessas etapas está registrada, mas não permite concluir que os dados de confirmação não foram consultados.
- **F36** (critical, segment 208): “As eras são faixas de altura em 225.000, 500.000 e 700.000” does not identify those heights as boundaries. “O excesso médio [...] foi 5,1% mais lento” also describes the excess itself as slow rather than reporting a slowdown on the H1 measure.  
  Proposed fix: <b>Uma era acima de 5% na medida H1:</b> de 2018 a 2021 (blocos 500.000 a 699.999; as faixas de altura de bloco que definem as eras têm limites em 225.000, 500.000 e 700.000), o excesso médio do último dia na metade testada indicou uma desaceleração de 5,1% (49 períodos).
- **F37** (major, segment 210): “Mudanças de fronteira no poder computacional” and “mudanças de fronteira no espaçamento real” sound like changes to a boundary. The changes occur in computing power or block spacing at the transition between periods.  
  Proposed fix: Replace “mudanças de fronteira no poder computacional” with “mudanças no poder computacional na transição entre períodos” and “Mudanças de fronteira no espaçamento real dos blocos” with “Mudanças nos intervalos reais entre blocos na transição entre períodos”.
- **F38** (major, segment 215): “Sem encontrar nenhuma nas condições de 2026 e só depois de vários halvings a mais” does not supply a positive result for the second clause. It obscures that the model found gaps only after several more halvings.  
  Proposed fix: <a href="https://arxiv.org/abs/2610.22451">Kılıç e Akar</a> modelam quando surgiriam lacunas de mineração dependentes das taxas: não encontram nenhuma nas condições de 2026 e só encontram lacunas após vários halvings adicionais.
- **F39** (critical, segment 216): “Os menores efeitos significativos” can be read as statistically significant effects. The English refers to the minimum effect sizes judged economically relevant in advance.  
  Proposed fix: com os menores efeitos considerados economicamente relevantes definidos de antemão
- **F40** (major, segment 228): “Atraso nos horários registrados” can be read as a delay in recording the times. The standalone title needs to distinguish that from a shift in the recorded values.  
  Proposed fix: No Bitcoin, tanto a desaceleração quanto o deslocamento dos horários registrados para mais tarde ficaram bem abaixo do que seria relevante
- **F41** (major, segment 229): “Percentual do tamanho que importaria que cada resultado atingiu” is hard to parse and does not clearly tell the reader what the percentages are fractions of.  
  Proposed fix: Em 235 períodos testados, quanto cada resultado representou, em percentual, do menor efeito que seria relevante
- **F42** (critical, segment 230): “Blocos mais lentos chegaram a 32%” can be read as a share of blocks, and “horários atrasados nos blocos chegaram a 12%” has the same problem. Both percentages are shares of their respective thresholds.  
  Proposed fix: Cada barra mostra quanto o resultado representa do menor efeito considerado relevante de antemão, indicado pela linha tracejada em 100%. A desaceleração na chegada dos blocos atingiu 32% da magnitude relevante para essa medida. O deslocamento dos horários registrados nos blocos para mais tarde atingiu 12% da magnitude relevante para a outra medida. Como as unidades são diferentes, não compare os dois resultados entre si.
- **F43** (critical, segment 236): “Blocos mais lentos chegaram a 32%” and “horários atrasados nos blocos chegaram a 12%” can sound like shares of observations, rather than shares of separately defined thresholds.  
  Proposed fix: Cada barra mostra quanto o resultado representa do menor efeito considerado relevante de antemão, indicado pela linha tracejada em 100%. A desaceleração na chegada dos blocos atingiu 32% da magnitude relevante para essa medida. O deslocamento dos horários registrados nos blocos para mais tarde atingiu 12% da magnitude relevante para a outra medida. Como as unidades são diferentes, não compare os dois resultados entre si.
- **F44** (major, segment 246): “Compare cada ponto apenas com a sua própria barra” points to a graphical bar. Here “bar” means the relevance threshold for each measure, represented by the dashed line.  
  Proposed fix: Os dois testes usam unidades diferentes (a desaceleração em logaritmos, o deslocamento do carimbo de tempo em segundos). Por isso, compare cada ponto apenas com o limiar da sua própria medida.
- **F45** (critical, segment 268): “Todos os dias ficam a cerca de 1,5% da tendência” says the deviations are all approximately 1,5%. The English says they are all within approximately 1,5% of the trend.  
  Proposed fix: Visto dia a dia, o perfil das duas semanas é quase plano: em todos os dias, a diferença em relação à tendência do período ficou dentro de uma margem de cerca de 1,5%.
- **F46** (critical, segment 270): “O último bloco do período foi datado 74 segundos mais tarde” can be read as a claim about when the block was dated. The estimate concerns the recorded time itself.  
  Proposed fix: Em média, o horário registrado no último bloco do período ficou 74 segundos além do esperado (intervalo de bootstrap de 95% de 18 a 132 segundos, segundo as regras congeladas).
- **F47** (critical, segment 273): “A qual o próprio último dia puxa para cima (+1,4%)” makes +1,4% look like the amount by which the fitted line rises. The English parenthetical is ambiguous in the same place, but segment 39 establishes that +1,4% is the last day’s deviation from that line.  
  Proposed fix: Este perfil é descritivo e mede algo diferente do teste: aqui, o último dia ficou 1,4% acima da reta ajustada aos quatorze dias, que o próprio último dia puxa para cima. No teste, a diferença em relação à tendência dos cinco dias anteriores, descontada a mesma medida feita no meio do período, foi de +1,6%.
- **F48** (major, segment 276): “Empurrado os carimbos de tempo” is a literal calque that obscures what the pools hypothetically changed.  
  Proposed fix: Ou suponha que alguns pools tenham deslocado os horários registrados nos blocos para mais tarde, enquanto a maioria não o fez.
- **F49** (critical, segment 278): “Uma razão possível para a ausência de um efeito maior” treats the absence of a larger effect as given. The English hedges both the explanation and whether the larger effect is absent.  
  Proposed fix: Um problema de ação coletiva é uma possível explicação caso de fato não tenha havido um efeito maior.
- **F50** (critical, segment 283): “Desaceleração média da rede como um todo, nem adiantamento de carimbo de tempo” makes the network-wide average scope explicit only for the slowdown. It applies to both measures, and the recorded-time shift is toward later times.  
  Proposed fix: Na média de toda a rede, este estudo não encontrou desaceleração nem deslocamento dos horários registrados para mais tarde de magnitude suficiente para ser relevante.
- **F51** (major, segment 284): “Nem adiantamento” follows “desaceleração” without naming recorded times. It can read as a reference to blocks coming earlier or faster, rather than to the separate recorded-time measure.  
  Proposed fix: Nos períodos que testamos, a média de toda a rede não mostrou desaceleração nem deslocamento dos horários registrados para mais tarde de magnitude suficiente para ser relevante.
- **F52** (major, segment 305): “O código que executa de novo cada número” is not a meaningful description of what the code does. The code reruns the calculations that produce the reported numbers.  
  Proposed fix: Em palavras simples: esta parte reúne os horários dos blocos que usamos, o código que permite refazer todos os cálculos, o que fixamos antes do teste e as revisões. Com esse material, qualquer pessoa pode verificar os resultados.
- **F53** (major, segment 337): “Salvos em arquivos públicos independentes” can mean saved as separate public files, rather than deposited in independent public archives. That distinction matters to the preservation claim.  
  Proposed fix: No momento da publicação, a página, seus dados e seu código são preservados em acervos públicos independentes, para continuarem disponíveis mesmo se este site sair do ar.

## Could not verify

- The rendered charts, any labels not included in the numbered segments, and whether the translated text fits in the chart layouts were not supplied.
- The linked pages and files were not supplied, so heading and title matches beyond the excerpts, link destinations, and the contents of the cited materials could not be checked.

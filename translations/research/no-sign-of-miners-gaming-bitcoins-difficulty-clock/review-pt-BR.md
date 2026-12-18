# Translation review: /pt/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `99340c83cbebc5857b0d1769a9cc0cb4e84e812ceb5fc5444b53b9e0ca3b2c69`; 26807 tokens in, 10523 out; about $0.08.

## Verdict

Only after the fixes below. The Portuguese description drops the slowdown hypothesis, several result labels blur the distinction between practical importance and statistical significance, and some methods passages change what was measured, compared, or recorded.

## Findings

- **F1** (major, segment 1): “O ajuste do Bitcoin” does not identify the mining difficulty adjustment, and “sem sinal de ação” does not say whose action is at issue or what it would be in response to.  
  Proposed fix: O ajuste de dificuldade do Bitcoin é uma tentação para os mineradores. Não há sinal de que cedam a ela
- **F2** (critical, segment 2): “Atrasem ou adiantem o relógio” describes only clock changes, dropping the separate hypothesis that miners slow down mining. “Facilitar o ajuste” also drops “next” and can mean making the adjustment itself easier to perform.  
  Proposed fix: Não há evidência de que mineradores de Bitcoin desacelerem a mineração ou alterem os horários registrados nos blocos para reduzir a dificuldade no ajuste seguinte, de 2009 a 2026; não se podem descartar efeitos pequenos ou isolados.
- **F3** (major, segment 4): “Não há sinal de que ajam por causa dele” can deny any action prompted by the adjustment. The English denies signs that miners acted on the specific temptation.  
  Proposed fix: O ajuste de dificuldade do Bitcoin é uma tentação para os mineradores. Não há sinal de que cedam a ela
- **F4** (major, segment 5): “Todos os mineradores dividem a mineração mais fácil” can suggest that miners divide up the work. The English says they all receive the benefit of easier mining.  
  Proposed fix: enquanto todos os mineradores se beneficiam da redução de dificuldade que vem depois.
- **F5** (critical, segment 8): “Significativamente mais lentos” can be read as a claim about statistical significance, not the size of the slowdown. “Mal foram empurrados” also obscures what happened to the recorded times.  
  Proposed fix: <b>Em 235 períodos de duas semanas desde 2009, não encontramos sinal de que os mineradores tenham feito isso em conjunto: a chegada dos blocos não desacelerou de forma relevante antes dos ajustes, e o adiantamento dos horários registrados foi muito pequeno.</b>
- **F6** (critical, segment 11): “Nenhuma desaceleração significativa” can imply lack of statistical significance. The heading refers to the practical threshold fixed in advance.  
  Proposed fix: <b>Nenhuma desaceleração de magnitude relevante antes do ajuste:</b>
- **F7** (critical, segment 12): “Nenhum adiantamento significativo” can imply that the shift was not statistically distinguishable from zero. The English says the measurable shift was too small to matter. “Onde estaria de outra forma” obscures the comparison with the estimated time absent the shift.  
  Proposed fix: <b>Nenhum adiantamento de magnitude relevante no relógio:</b> o último carimbo de tempo do período ficou, em média, 74 segundos adiante do horário estimado para ele na ausência desse deslocamento, cerca de um oitavo dos 600 segundos que fariam diferença.
- **F8** (major, segment 26): “Datas baixas” is opaque in Portuguese and can be read as referring to calendar dates. “Um empurrão comum” also leaves it unclear that the text is referring to a timestamp.  
  Proposed fix: No primeiro trecho, substitua “datas” por “carimbos de tempo”. No segundo, substitua “Um empurrão comum” por “Um adiantamento normal do carimbo de tempo”.
- **F9** (critical, segment 30): “Menor efeito significativo” can identify a statistical significance threshold rather than the smallest effect considered practically relevant.  
  Proposed fix: cada estimativa como parcela do menor efeito considerado relevante
- **F10** (critical, segment 31): “Menor efeito significativo” makes the 100% reference line sound like a cutoff for statistical significance.  
  Proposed fix: 100% = menor efeito considerado relevante
- **F11** (critical, segment 36): “Menor efeito significativo” can identify a statistical significance threshold rather than the smallest effect considered practically relevant.  
  Proposed fix: cada estimativa como parcela do menor efeito considerado relevante
- **F12** (critical, segment 37): “Menor efeito significativo” makes the 100% reference line sound like a cutoff for statistical significance.  
  Proposed fix: 100% = menor efeito considerado relevante
- **F13** (critical, segment 48): “Parcela do menor efeito significativo” can give the table column the wrong denominator: a statistical significance threshold rather than the minimum effect considered relevant.  
  Proposed fix: Parcela do menor efeito considerado relevante
- **F14** (critical, segment 62): “Nenhuma desaceleração significativa” can imply that the slowdown failed a statistical significance test. The heading is about whether it approached the practical threshold.  
  Proposed fix: Nenhuma desaceleração de magnitude relevante antes do ajuste
- **F15** (critical, segment 64): “Todos os dias ficam a cerca de 1,5% da tendência” says that every day is approximately 1.5% away from trend. The English gives an approximate upper bound on the deviation.  
  Proposed fix: Visto dia a dia, o perfil das duas semanas é quase plano: em todos os dias, o desvio em relação à tendência do período é de até cerca de 1,5%.
- **F16** (critical, segment 65): “Nenhuma desaceleração significativa” can make the chart title read as a statement about statistical significance rather than practical magnitude.  
  Proposed fix: Nenhuma desaceleração de magnitude relevante antes do ajuste
- **F17** (major, segment 67): “Quanto mais lento ou mais rápido chegou cada um dos 14 dias” makes the days themselves the things that arrived. The chart measures how long it took to produce the blocks on each day.  
  Proposed fix: Substitua a abertura, até os dois-pontos, por: “Gráfico de linhas que mostra quanto o tempo de produção dos blocos em cada um dos 14 dias de um período de dificuldade ficou acima ou abaixo da tendência do período, na média de 235 períodos:”. Substitua a última frase por: “Uma linha tracejada marca uma duração 5% acima da tendência.”
- **F18** (major, segment 73): “Quanto mais lento ou mais rápido chegou cada um dos 14 dias” makes the days themselves the things that arrived. The chart measures how long it took to produce the blocks on each day.  
  Proposed fix: Substitua a abertura, até os dois-pontos, por: “Gráfico de linhas que mostra quanto o tempo de produção dos blocos em cada um dos 14 dias de um período de dificuldade ficou acima ou abaixo da tendência do período, na média de 235 períodos:”. Substitua a última frase por: “Uma linha tracejada marca uma duração 5% acima da tendência.”
- **F19** (critical, segment 79): “Leva em conta o crescimento do poder computacional” presupposes that computing power grew. The English says the fitted line allows for that possibility.  
  Proposed fix: em relação a uma reta ajustada aos catorze dias (o que permite levar em conta um eventual crescimento do poder computacional durante o período).
- **F20** (major, segment 85): “O mais provável é que entre 18 e 132 segundos” leaves the sentence incomplete and does not clearly identify what is most likely to fall in the range.  
  Proposed fix: (o mais provável é que o adiantamento esteja em algum ponto entre 18 e 132 segundos)
- **F21** (critical, segment 90): “Menor adiantamento significativo” can be read as the minimum statistically significant shift. The label identifies the practical threshold.  
  Proposed fix: 600 segundos = menor adiantamento considerado relevante
- **F22** (critical, segment 101): “Menor adiantamento significativo” can be read as the minimum statistically significant shift. The label identifies the practical threshold.  
  Proposed fix: 600 segundos = menor adiantamento considerado relevante
- **F23** (critical, segment 111): “A metade anterior” suggests an earlier chronological half. The periods alternate; the reference is to the half explored first.  
  Proposed fix: As eras foram descritas de antemão, mas não foram testadas separadamente, e a metade explorada primeiro apresentou valores diferentes por era.
- **F24** (critical, segment 120): “A menos de 2%” excludes the endpoint. “Within 2%” gives an inclusive bound on the deviation in either direction.  
  Proposed fix: o último dia antes do ajuste apresentou, em média, um desvio de no máximo 2% em relação à tendência nas duas metades dos dados
- **F25** (major, segment 123): “O pequeno deslocamento [...] não precisa ser alguém mexendo em um relógio” equates a measured quantity with a person acting. The point is that the shift can arise without anyone changing a clock.  
  Proposed fix: O pequeno deslocamento do carimbo de tempo também pode ocorrer sem que ninguém altere um relógio.
- **F26** (major, segment 125): The feminine “comparadas” points to “contagens” alone. The English proposes comparing both the block counts and the timestamps with independently recorded arrival times.  
  Proposed fix: O que permitiria distinguir as explicações: comparar as contagens de blocos e os carimbos de tempo de cada pool em torno de cada ajuste com os horários de chegada dos blocos registrados de forma independente por outros nós.
- **F27** (critical, segment 128): “Coordenação sistemática e significativa” can be read as a claim about statistical significance. The evidence is against systematic coordination of a practically relevant magnitude, not against all coordination whose effects might be statistically detectable.  
  Proposed fix: Os resultados são evidência contra uma coordenação sistemática de magnitude relevante em torno do relógio de dificuldade.
- **F28** (critical, segment 136): “O tempo era a causa” and “moldam o tempo” obscure the reference to block timing. “Sinal significativo” can also turn the conclusion into one about statistical significance rather than practical magnitude.  
  Proposed fix: Naquele estudo, o ritmo de chegada dos blocos era a causa. Aqui, a pergunta era se os próprios mineradores influenciam o ritmo de chegada dos blocos ou os horários registrados. Em média, não encontramos sinal de que o façam em grau relevante.
- **F29** (major, segment 139): “Cronometram seus blocos ou carimbos de tempo” asks whether pools measure elapsed time. The English asks whether pools change the timing of their blocks or the times they record.  
  Proposed fix: Perto do ajuste quinzenal, há pools de mineração que alteram o ritmo de produção dos blocos ou os horários que registram, de maneiras que a média da rede como um todo esconde?
- **F30** (critical, segment 145): “Não necessariamente” answers that the strategy does not always pay. “Not obviously” says it is not clear whether it pays.  
  Proposed fix: Não é evidente que compense.
- **F31** (critical, segment 147): “Nenhum empurrão médio significativo” can imply a lack of statistical significance rather than a lack of a practically relevant average shift.  
  Proposed fix: Examinamos o comportamento habitual ao longo da história do Bitcoin e não encontramos, em média, nenhum adiantamento de magnitude relevante.
- **F32** (critical, segment 168): “Fechado pelo bloco 977.760” does not clearly identify what that block closes. It closes the last confirmation period, not the full study range.  
  Proposed fix: períodos pares 16 a 484 para confirmação (235; até o bloco 977.759, em 27 de novembro de 2026; o último período de confirmação se encerra com o bloco 977.760).
- **F33** (critical, segment 168): “Menos uma reta ajustada às janelas 9 a 13 na janela 14” does not distinguish the windows used to fit the line from the window at which its predicted value is evaluated and subtracted.  
  Proposed fix: excesso final = ln da duração da última janela menos o valor, na janela 14, da reta ajustada às janelas 9 a 13; placebo = a mesma medida para a janela 7, com a reta ajustada às janelas 2 a 6; D1 = excesso final − placebo.
- **F34** (critical, segment 168): “A mesma quantidade (sem escala)” can imply a dimensionless quantity. The comparison quantity is in seconds; it is calculated without applying the scaling factor.  
  Proposed fix: D2 = S menos a média da mesma grandeza (sem aplicar o fator de escala) nos blocos 1 a h−2 do período.
- **F35** (critical, segment 168): “Atingiu o limite ¼–4” does not clearly say that the ratio had to be clamped to the permitted range, rather than merely lying within it or landing on an endpoint.  
  Proposed fix: não foi necessário limitar a razão ao intervalo de ¼ a 4 em nenhum período de confirmação; isso foi necessário em um período de exploração.
- **F36** (critical, segment 173): “O mesmo valor” says the numerical results are identical. The English refers to the same detection-capability measure calculated using the other half's spread, which gives different values.  
  Proposed fix: A análise congelada também informa a capacidade de detecção calculada a partir da dispersão da própria metade de confirmação: 3,4% (0,033 em logaritmos) e 80 s.
- **F37** (critical, segment 176): “Razão logarítmica” can be read as a ratio of logarithms, rather than the logarithm of a ratio. “Percentual de tempo” can be read as a share of elapsed time, not a percentage difference in duration.  
  Proposed fix: H1 é o logaritmo de uma razão (a página o converte em uma diferença percentual de duração: o limite superior de 0,0386 corresponde a 3,94%); H2 está em segundos.
- **F38** (major, segment 178): “Ordena os resultados” suggests ranking them. The English defines classification as assigning results to categories under rules set in advance.  
  Proposed fix: uma classificação enquadra os resultados em categorias segundo regras fixadas de antemão
- **F39** (major, segment 182): “Comportamento compensatório” can suggest that pools deliberately compensate for one another. The English leaves open whether their behavior happens to cancel out, without attributing intent.  
  Proposed fix: continua em aberto se comportamentos de pools individuais que se anulam entre si ocultam efeitos menores ou isolados.
- **F40** (critical, segment 184): “Um carimbo de tempo escrito depois da hora verdadeira” refers to when the timestamp is written. The definition concerns whether the time recorded in the timestamp is later than the true time.  
  Proposed fix: de modo que registrar um horário posterior ao horário real aumenta essa medida.
- **F41** (major, segment 191): “Por um portão” is a literal rendering of a software gate and obscures the automated check. “Antes de gravar resultados” is narrower than “before writing output.”  
  Proposed fix: primeira tentativa de execução na metade par, por meio de um mecanismo que verifica primeiro a atestação; a execução parou antes de gravar qualquer saída (faltava a pasta de saída).
- **F42** (critical, segment 192): “O único resultado de confirmação registrado” says there was one result. The English says there was one recorded run output, which contains the results.  
  Proposed fix: Essa foi a única saída registrada de uma execução de confirmação.
- **F43** (critical, segment 238): “Faixas de altura em 225.000, 500.000 e 700.000” obscures that those block heights delimit the eras. “O excesso [...] foi 5,1% mais lento” then assigns a speed to the excess rather than expressing what the measured excess corresponds to.  
  Proposed fix: <b>Uma era acima de 5% na medida H1:</b> de 2018 a 2021 (blocos 500.000 a 699.999; as eras são delimitadas pelas alturas de bloco 225.000, 500.000 e 700.000), o excesso médio do último dia na metade testada correspondeu a uma desaceleração de 5,1% (49 períodos).
- **F44** (critical, segment 242): “Antes de gravar qualquer resultado” says only that no results were written. The execution disclosure says nothing at all was written as output.  
  Proposed fix: parou antes de gravar qualquer saída porque a pasta de saída não existia; nada foi impresso nem visto.
- **F45** (critical, segment 245): In “sem encontrar nenhuma nas condições de 2026 e só após vários halvings a mais,” the missing affirmative clause can attach “só após” to the negative finding. The model found no gaps under 2026 conditions and did find gaps after several more halvings.  
  Proposed fix: modelam quando surgiriam lacunas de mineração dependentes das taxas. No modelo, não aparecem lacunas nas condições de 2026; elas só surgem depois de vários outros halvings.
- **F46** (critical, segment 246): “Acrescenta um, para cada ajuste elegível” invites a reading of one separate test per reset; the methods describe a test covering those resets, not separate tests at each one. “Menores efeitos significativos” also blurs practical relevance and statistical significance.  
  Proposed fix: este estudo acrescenta um teste que abrange todos os ajustes elegíveis de 30 de dezembro de 2009 a 12 de dezembro de 2026, com os menores efeitos considerados relevantes fixados de antemão.
- **F47** (major, segment 251): “Períodos ímpares exploram, períodos pares confirmam” can be read as saying the even periods confirmed a finding. The audit entry records the roles assigned to the two halves before analysis, not their results.  
  Proposed fix: Divisão em metades antes de qualquer análise (períodos ímpares para exploração, períodos pares para confirmação)

## Could not verify

- The linked pages and live rendering were not supplied. In particular, it was not possible to verify whether the internal link text in segment 157 is an official page title subject to the glossary’s citation rule or descriptive link text.

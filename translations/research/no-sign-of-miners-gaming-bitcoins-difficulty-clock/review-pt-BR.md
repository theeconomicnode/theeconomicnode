# Translation review: /pt/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `bc517fd54bff9114f8fc5027fc6e498dee838eb1466616a9dc8ea99340d20660`; 27606 tokens in, 8579 out; about $0.07.

## Verdict

Only after the fixes below. The title and description need to identify the difficulty adjustment and the behavior tested more precisely. The summary, chart descriptions and technical results also need corrections so readers can tell which way timestamps shifted, what the percentages measure and which effects the tests ruled out.

## Findings

- **F1** (major, segment 1): “O ajuste do Bitcoin” does not identify the mining difficulty adjustment, and “sem sinal de ação” does not say which action showed no sign of occurring: miners acting on the incentive.  
  Proposed fix: O ajuste de dificuldade da mineração do Bitcoin é uma tentação para os mineradores. Não há sinal de que ajam movidos por ela.
- **F2** (critical, segment 2): “Para facilitar o ajuste” says miners would make the adjustment itself easier. The English refers to a more favorable difficulty after the next reset, and explicitly identifies the miners as Bitcoin miners.  
  Proposed fix: De 2009 a 2026, não há evidência de que mineradores de Bitcoin reduzam o ritmo ou mexam no relógio para que o próximo ajuste de dificuldade torne a mineração mais fácil; não se podem descartar efeitos pequenos ou isolados.
- **F3** (critical, segment 8): “Os horários registrados mal foram adiantados” can mean the recorded times were moved earlier. The measured shift was small and in the opposite direction: toward later recorded times.  
  Proposed fix: <b>Em 235 períodos de duas semanas desde 2009, não encontramos sinal de que os mineradores, em conjunto, tenham facilitado a mineração do período seguinte: os blocos não ficaram mais lentos de forma relevante, e os horários registrados se deslocaram apenas um pouco para mais tarde.</b>
- **F4** (major, segment 42): “Um teste é ‘descartado’” reads as a decision to discard the test itself. The rule classifies the result: it rules out the specified effect when the entire interval is below the threshold.  
  Proposed fix: O teste classifica o efeito de magnitude especificada como “descartado” quando todo o intervalo fica à esquerda da linha tracejada.
- **F5** (critical, segment 67): “Quanto mais lento ou mais rápido cada um dos 14 dias […] chegou” makes the days themselves the things arriving. The percentages describe how much longer or shorter the blocks took on each day relative to the period trend.  
  Proposed fix: Reajustes de dificuldade do Bitcoin: gráfico de linhas que mostra quanto os blocos de cada um dos 14 dias de um período de dificuldade demoraram a mais ou a menos em relação à tendência do período, em média nos 235 períodos: dia 1 +1,2%, dia 2 -0,3%, dia 3 -0,1%, dia 4 +1,0%, dia 5 -0,4%, dia 6 -0,7%, dia 7 -0,6%, dia 8 -0,4%, dia 9 -0,5%, dia 10 +0,0%, dia 11 -0,1%, dia 12 +0,1%, dia 13 -0,3%, dia 14 +1,4%. Uma linha tracejada marca uma desaceleração de 5%.
- **F6** (critical, segment 73): “Quanto mais lento ou mais rápido cada um dos 14 dias […] chegou” makes the days themselves the things arriving. The percentages describe how much longer or shorter the blocks took on each day relative to the period trend.  
  Proposed fix: Reajustes de dificuldade do Bitcoin: gráfico de linhas que mostra quanto os blocos de cada um dos 14 dias de um período de dificuldade demoraram a mais ou a menos em relação à tendência do período, em média nos 235 períodos: dia 1 +1,2%, dia 2 -0,3%, dia 3 -0,1%, dia 4 +1,0%, dia 5 -0,4%, dia 6 -0,7%, dia 7 -0,6%, dia 8 -0,4%, dia 9 -0,5%, dia 10 +0,0%, dia 11 -0,1%, dia 12 +0,1%, dia 13 -0,3%, dia 14 +1,4%. Uma linha tracejada marca uma desaceleração de 5%.
- **F7** (major, segment 125): “Ambos comparados com os horários de chegada” explicitly says that block counts themselves would be compared directly with arrival times. The English does not specify that the counts and timestamps are each compared separately with arrival times.  
  Proposed fix: O que permitiria distinguir as explicações: contagens de blocos e carimbos de tempo por pool em torno de cada ajuste, em comparação com os horários de chegada dos blocos registrados de forma independente por outros nós.
- **F8** (major, segment 139): “Cronometram […] seus blocos ou seus carimbos de tempo” asks whether pools measure elapsed time differently. The English asks whether they vary when they mine or the times they record.  
  Proposed fix: Perto do ajuste que ocorre a cada duas semanas, pools de mineração individuais escolhem quando minerar seus blocos ou que horários registrar neles de maneiras que a média da rede como um todo não revela?
- **F9** (major, segment 168): The bare labels “descartado” and “ambos seriam lidos como descartados” follow the estimates and can be read as saying the estimates were discarded. The results rule out effects of the specified magnitude; the exploration estimates would receive the same classification under the rule.  
  Proposed fix: Resultados (confirmação): H1 D1 = 0,0155 (intervalo de 95% −0,0074 a 0,0386), desaceleração de 1,6%; efeito de magnitude especificada descartado. H2 D2 = 74 s (18 a 132 s); efeito de magnitude especificada descartado. Exploração: H1 −0,0080, H2 −48 s; pela mesma regra, o efeito de magnitude especificada seria descartado nos dois casos.
- **F10** (major, segment 182): “Um comportamento compensatório de pools individuais” can suggest that pools deliberately compensate for something. The English leaves open whether different pools’ behaviors cancel one another out in the aggregate, without implying intent.  
  Proposed fix: Nenhuma coordenação sistemática economicamente relevante em torno do relógio de dificuldade; continua em aberto se comportamentos de pools individuais que se anulam entre si escondem efeitos menores ou isolados.
- **F11** (major, segment 237): “As duas metades são lidas como ‘descartada’” makes it sound as though the two data halves were discarded. Both halves instead yield estimates classified as ruling out the specified effects, and the exploration half is not a second test.  
  Proposed fix: <b>Exploração em comparação com confirmação:</b> pela mesma regra, os efeitos de magnitude especificada ficam descartados para H1 e H2 em ambas as metades; a metade de exploração não constitui um segundo teste.
- **F12** (major, segment 295): “A conclusão em uma frase” replaces the glossary term “achado,” and “em que os mineradores foram testados” can suggest that the miners themselves underwent a test rather than that the study tested for a particular behavior.  
  Proposed fix: O achado em uma frase agora explicita o que o estudo testou: se os mineradores facilitaram a mineração do período seguinte. Assim, o texto é lido corretamente na página inicial e nos resultados de busca.
- **F13** (critical, segment 300): “Toda saída é reconstruída byte a byte” can describe a reconstruction method that processes one byte at a time. The English makes a reproducibility claim: each rebuilt output is byte-for-byte identical to the original.  
  Proposed fix: e cada saída reconstruída é idêntica à original, byte por byte.

## Could not verify

- The rendered charts, table cells not included in the segments, and citation text below “How to cite” were not supplied. Only the corresponding text and labels present in the segments could be checked.
- The linked materials and archive destinations were not inspected; the link markup was checked against the supplied English.

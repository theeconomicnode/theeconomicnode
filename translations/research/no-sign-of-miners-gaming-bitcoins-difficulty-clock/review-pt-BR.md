# Translation review: /pt/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `ed37fe84f059ed5af1a1c58e4f8bf6ea981380885e9c5196fc32023b2721481a`; 30496 tokens in, 7995 out; about $0.07.

## Verdict

Only after the fixes below. The title and description obscure what Bitcoin adjusts, several chart labels make the measured quantity or sample unclear, and the technical summary overstates what the exploratory results rule out.

## Findings

- **F1** (major, segment 1): “O ajuste do Bitcoin” does not identify mining difficulty, and “sem sinal de ação” can mean no miner activity at all rather than no sign that miners acted on the incentive.  
  Proposed fix: O ajuste da dificuldade de mineração do Bitcoin é uma tentação para os mineradores. Não há sinal de que cedam a ela
- **F2** (major, segment 2): “Alterem horários” can mean changing work schedules, and “facilitar o próximo ajuste” suggests making the adjustment itself easier rather than making mining easier after it. “Não se descartam” also leaves unclear whether the study chose not to rule those effects out or could not rule them out.  
  Proposed fix: De 2009 a 2026, não encontramos evidências de que mineradores de Bitcoin tenham desacelerado a mineração ou alterado os horários registrados nos blocos para torná-la mais fácil após o ajuste seguinte. Não é possível descartar efeitos pequenos ou isolados.
- **F3** (major, segment 24): “O último dia de um período levaria mais tempo” can be read as a claim about the length of a calendar day. The comparison is between the time blocks took to arrive on the last day and on earlier days.  
  Proposed fix: Se muitos mineradores diminuíssem o ritmo, os blocos do último dia de um período demorariam mais para chegar do que os dos dias anteriores.
- **F4** (major, segment 30): In standalone alt text, “Confirmação: último dia mais lento” can be read as confirmation that the slowdown occurred. “Confirmação” names the data used for the test, not the status of the finding; “metade de exploração” likewise needs to identify the other half of the data.  
  Proposed fix: Reajustes de dificuldade do Bitcoin: gráfico de pontos e intervalos que mostra cada estimativa como parcela do menor efeito considerado relevante. Na metade dos dados usada para confirmação: desaceleração dos blocos no último dia de +1,6% (−0,7% a +3,9%) e deslocamento do último carimbo de tempo de +74 s (+18 a +132 s). Na metade explorada primeiro, os valores foram, respectivamente, −0,8% e −48 s. Uma linha tracejada marca 100%.
- **F5** (major, segment 36): “Confirmação” can be mistaken for a finding status, and “metade de exploração” does not plainly identify the comparison sample in this standalone alt text.  
  Proposed fix: Reajustes de dificuldade do Bitcoin: gráfico de pontos e intervalos que mostra cada estimativa como parcela do menor efeito considerado relevante. Na metade dos dados usada para confirmação: desaceleração dos blocos no último dia de +1,6% (−0,7% a +3,9%) e deslocamento do último carimbo de tempo de +74 s (+18 a +132 s). Na metade explorada primeiro, os valores foram, respectivamente, −0,8% e −48 s. Uma linha tracejada marca 100%.
- **F6** (major, segment 42): “Nesse teste” makes the rule sound specific to one test, without saying which. The English gives a rule that applies to each test and uses “ruled out” as the result label.  
  Proposed fix: Em cada teste, o resultado recebe a classificação de "descartado" quando todo o intervalo fica à esquerda da linha tracejada.
- **F7** (major, segment 89): “Deslocamento médio para a frente do último carimbo de tempo por era” can be read as referring to the final timestamp of each era. Each column instead averages the shifts of the final timestamps of the individual difficulty periods in that group.  
  Proposed fix: Reajustes de dificuldade do Bitcoin: gráfico de colunas que agrupa os períodos por fase e mostra, em cada grupo, o adiantamento médio do carimbo de tempo do último bloco de cada período: até 2012, 35 segundos (48 períodos); 2013–17, 73 segundos (69 períodos); 2018–21, 32 segundos (49 períodos); 2022–26, 131 segundos (69 períodos). Uma linha tracejada marca 600 segundos.
- **F8** (major, segment 100): “Último carimbo de tempo por era” leaves the standalone alt text unclear about what is averaged: one final timestamp per difficulty period, not one per era.  
  Proposed fix: Reajustes de dificuldade do Bitcoin: gráfico de colunas que agrupa os períodos por fase e mostra, em cada grupo, o adiantamento médio do carimbo de tempo do último bloco de cada período: até 2012, 35 segundos (48 períodos); 2013–17, 73 segundos (69 períodos); 2018–21, 32 segundos (49 períodos); 2022–26, 131 segundos (69 períodos). Uma linha tracejada marca 600 segundos.
- **F9** (major, segment 132): “Tempos dos blocos” does not distinguish recorded timestamps from the elapsed times used to infer computing power. “Quedas de preço” also broadens “price crashes” to ordinary price declines.  
  Proposed fix: <b>Poder computacional exato.</b> Os blocos chegam ao acaso, por isso inferimos o poder computacional a partir dos intervalos entre blocos, em vez de observá-lo diretamente. Quedas acentuadas de preço, interrupções e paradas sazonais acrescentam ruído a todos os dias de um período, inclusive ao último.
- **F10** (major, segment 139): “Escolhem [...] quando produzir seus blocos” suggests that pools can choose when a block is produced. The question is whether they influence block timing or choose different recorded timestamps in ways that the network average hides.  
  Proposed fix: Perto do ajuste de dificuldade que ocorre a cada duas semanas, pools de mineração individuais influenciam de maneiras diferentes o ritmo de chegada de seus blocos ou registram horários diferentes neles, de formas que a média da rede não revela?
- **F11** (major, segment 154): “Os blocos chegam mais lentos” can suggest that individual blocks travel more slowly rather than that more time passes between arrivals. The same ambiguity appears in the bracketed title translation.  
  Proposed fix: Quando os blocos demoram mais para chegar perto do fim de um período por razões que os mineradores não controlam, as taxas sobem como depois de outras desacelerações? <span class="muted">Com <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">When bitcoin blocks came slower, fees were higher</a> [Quando os blocos do bitcoin demoraram mais para chegar, as taxas foram mais altas].</span>
- **F12** (critical, segment 167): “Ambas as hipóteses seriam classificadas como descartadas” can be read as ruling out the hypotheses in full. The English says the exploratory estimates would receive the same result label under the threshold rule; it does not say the exploratory half separately tested or ruled out either hypothesis.  
  Proposed fix: Exploração: H1 −0,0080, H2 −48 s; pela mesma regra, os dois resultados receberiam a classificação de "descartado".
- **F13** (major, segment 268): “Altura e hora do cabeçalho de cada bloco” can imply that both height and time are taken from the block header. In the English, only the time is described as a header field.  
  Proposed fix: a tabela de blocos (a altura de cada bloco e o horário registrado em seu cabeçalho, ambos dados públicos da blockchain)

## Could not verify

- The supplied segments do not show which charts are marked page-only or how the translated labels fit in the rendered charts.
- In segment 148, the English “no meaningful average push” may refer specifically to timestamp shifts or more broadly to both mechanisms. The translation chooses the timestamp-only reading.

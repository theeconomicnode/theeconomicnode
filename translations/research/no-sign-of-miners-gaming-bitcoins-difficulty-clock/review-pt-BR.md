# Translation review: /pt/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `d7fed94c058914260d178cca59dd587da45080eb423f72020f1006740ce3a71f`; 30412 tokens in, 8261 out; about $0.07.

## Verdict

Only after the fixes below. The title and description lose essential context, and several passages blur what was measured, what the tests ruled out, and what remains uncertain.

## Findings

- **F1** (major, segment 1): “O ajuste do Bitcoin” does not identify the mining difficulty adjustment, and “sem sinal de ação” leaves a standalone reader guessing what action the study looked for.  
  Proposed fix: O ajuste de dificuldade do Bitcoin é uma tentação para os mineradores. Não há sinal de que cedam a ela
- **F2** (critical, segment 2): “Mineradores” does not identify Bitcoin miners, “mexam no relógio” leaves the clock unexplained, and “para facilitar o ajuste” suggests making the adjustment itself easier. The English refers to making mining easier after the next difficulty adjustment.  
  Proposed fix: De 2009 a 2026, não houve evidência de que mineradores de Bitcoin tenham reduzido o ritmo ou alterado os horários registrados nos blocos para tornar a mineração mais fácil após o ajuste de dificuldade seguinte. Não é possível descartar efeitos pequenos ou isolados.
- **F3** (major, segment 5): “Se os blocos vieram devagar [...] minerar ficaria” mixes a past indicative with a conditional and can read as a supposition about what actually happened. The English is explaining a hypothetical mechanism.  
  Proposed fix: Assim, se os blocos demorassem mais a chegar antes de um ajuste, a mineração ficaria mais fácil para todos depois.
- **F4** (major, segment 8): “Os blocos não ficaram mais lentos” makes the blocks themselves sound slower rather than describing how often they arrived. “Horários registrados mal foram adiantados” can also be read as moving recorded times to earlier values.  
  Proposed fix: <b>Em 235 períodos de duas semanas desde 2009, não encontramos sinal de que os mineradores, em conjunto, tenham facilitado a mineração do período seguinte: o ritmo de chegada dos blocos não diminuiu de forma relevante, e os horários registrados ficaram só um pouco à frente do esperado.</b>
- **F5** (major, segment 11): “Os blocos do último dia vieram cerca de 1,6% mais lentos” leaves it unclear whether 1,6% refers to elapsed time or a lower production rate. The percentage refers to the longer time blocks took.  
  Proposed fix: os blocos do último dia demoraram cerca de 1,6% mais para chegar do que indicava a tendência.
- **F6** (major, segment 42): “Um teste é ‘descartado’” reads as discarding the test itself. The English uses “a test is ‘ruled out’” as shorthand; segment 169 clarifies that the result is evidence against the specified average effect.  
  Proposed fix: Nesse teste, o efeito médio especificado é considerado "descartado" quando todo o intervalo fica à esquerda da linha tracejada.
- **F7** (major, segment 63): “Os blocos vieram, em média, 1,6% mais lentos” can be read as a percentage change in production rate rather than in elapsed time.  
  Proposed fix: No último dia de um período, os blocos demoraram, em média, 1,6% mais para chegar do que indicava a tendência dos dias anteriores, em comparação com a mesma medida tomada no meio do período (faixa de −0,7% a +3,9%).
- **F8** (major, segment 66): “Quanto mais lentos ou mais rápidos os blocos chegaram” is a calque that obscures what the chart measures: the difference between the time the blocks took each day and the period’s trend.  
  Proposed fix: Quanto tempo a mais ou a menos os blocos de cada dia do período de duas semanas levaram para chegar em relação à tendência do próprio período, na média dos 235 períodos testados (um a cada dois, de dezembro de 2009 a novembro de 2026)
- **F9** (major, segment 67): “Cada um dos 14 dias de um período de dificuldade chegou” makes the standalone alt text sound as if the days themselves arrived. The chart shows how long that day’s blocks took relative to trend.  
  Proposed fix: Replace the opening through the colon before the day-by-day values with “Reajustes de dificuldade do Bitcoin: gráfico de linhas que mostra quanto tempo a mais ou a menos os blocos de cada um dos 14 dias levaram para chegar em relação à tendência do próprio período, na média de 235 períodos:”. Replace the final sentence with “Uma linha tracejada marca um tempo 5% acima da tendência.”
- **F10** (major, segment 73): “Cada um dos 14 dias de um período de dificuldade chegou” makes the standalone alt text sound as if the days themselves arrived. The chart shows how long that day’s blocks took relative to trend.  
  Proposed fix: Replace the opening through the colon before the day-by-day values with “Reajustes de dificuldade do Bitcoin: gráfico de linhas que mostra quanto tempo a mais ou a menos os blocos de cada um dos 14 dias levaram para chegar em relação à tendência do próprio período, na média de 235 períodos:”. Replace the final sentence with “Uma linha tracejada marca um tempo 5% acima da tendência.”
- **F11** (major, segment 125): “Ambos comparados” explicitly says that block counts and timestamps are each compared with arrival times. The English leaves the scope of “compared with” open and does not specify a direct comparison between counts and times.  
  Proposed fix: O que permitiria distinguir as explicações: contagens de blocos e carimbos de tempo por pool em torno de cada ajuste, em comparação com os horários de chegada dos blocos registrados de forma independente por outros nós.
- **F12** (major, segment 139): “Cronometram [...] seus blocos ou seus carimbos de tempo” means measuring their duration. The English asks whether pools differ in when they produce blocks or what times they record.  
  Proposed fix: Há diferenças na maneira como pools de mineração individuais escolhem quando produzir blocos ou que horários registrar neles perto do ajuste que ocorre a cada duas semanas, diferenças que a média de toda a rede esconde?
- **F13** (critical, segment 143): “Não encontramos nenhum sinal significativo” can be read as a claim about statistical significance. “No meaningful sign” refers to substantive relevance, not a significance test.  
  Proposed fix: Ao longo de dezessete anos, não encontramos, em média, nenhum sinal relevante de que os mineradores do Bitcoin tenham se contido em conjunto.
- **F14** (critical, segment 167): “H1 D1 = [...] descartado; H2 D2 = [...] descartado” can attach “descartado” to the estimates rather than the hypotheses. “Ambos seriam lidos como descartados” leaves the same distinction unclear for the exploratory results.  
  Proposed fix: Resultados (confirmação): H1 D1 = 0,0155 (intervalo de 95% −0,0074 a 0,0386), 1,6% mais lento; H1 descartada. H2 D2 = 74 s (18 a 132 s); H2 descartada. Exploração: H1 −0,0080, H2 −48 s; pela mesma regra, ambas as hipóteses seriam classificadas como descartadas.
- **F15** (major, segment 181): “Comportamento compensatório” can suggest that individual pools acted to compensate for something. The English leaves open whether actions by different pools simply canceled one another out.  
  Proposed fix: Permanece em aberto se ações de pools individuais que se anulam entre si escondem efeitos menores ou isolados.
- **F16** (critical, segment 236): “As duas metades são lidas como ‘descartada’” makes the classification apply to the data halves, suggesting that they were discarded. The English says the results from each half meet the rule for ruling out the two hypotheses.  
  Proposed fix: Em ambas as metades, os resultados correspondem à classificação "hipótese descartada" para H1 e H2; a metade de exploração não é um segundo teste.
- **F17** (major, segment 274): “Cada estudo que as usa em nossa página de medidas” makes it sound as though the studies use the definitions on that page. The English says the measures page lists each definition alongside the studies that use it.  
  Proposed fix: Em nossa <a href="/methods/measures/">página de medidas</a>, listamos essas definições compartilhadas e, para cada uma, todos os estudos que a usam.

## Could not verify

- The rendered charts and their shared or page-only status were not supplied.

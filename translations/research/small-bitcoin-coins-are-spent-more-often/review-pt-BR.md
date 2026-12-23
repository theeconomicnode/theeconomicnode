# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b4f597f734c59cd22459d762cacf18658946a20566537cc1a9a4c5dbaba8b568`; 14659 tokens in, 8942 out; about $0.12.

Segments reviewed this round: [2, 24, 69, 101, 105, 118, 125, 126, 194, 204, 205, 206, 214, 235, 236, 259, 260, 261, 270, 278] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The main publication blockers are ambiguities about what was measured, which periods and groups were compared, and what the analysis can establish. The H3 comparator and the chart scale also need to be checked against the underlying materials.

## Findings

- **F1** (critical, segment 2): In the standalone description, “moedas pequenas” does not identify bitcoin, and “foram gastas mais” can mean a greater amount was spent rather than that coins were spent more often. That reading clashes with the next sentence, which reports a smaller amount of bitcoin spent.  
  Proposed fix: Recentemente, moedas pequenas de bitcoin foram gastas com mais frequência do que moedas da mesma idade em 2013–16. Menos bitcoin foi gasto; ainda não está estabelecido quanto dessa redução se explica pela idade.
- **F2** (major, segment 24): “Quanto mais frequentemente ... do que em 2013–16, por tamanho da moeda” reads like an unfinished comparison. The label is meant to say that the chart compares spending frequency with 2013–16 separately for each coin size.  
  Proposed fix: Por tamanho da moeda: quanto aumentou a frequência com que as moedas de bitcoin são gastas em relação a 2013–16
- **F3** (critical, segment 69): “Sem que moedas semelhantes estejam sendo gastas mais depressa” describes faster spending as absent in the proposed scenario. The English contrasts two possible explanations for the result; it does not require faster spending to be absent for the composition explanation to apply.  
  Proposed fix: O resultado referente às moedas pequenas poderia se dever aos tipos de moedas pequenas que estão sendo criados, e não a uma maior rapidez no gasto de moedas semelhantes.
- **F4** (critical, segment 101): The bracketed title replaces “2014–25” with “Ao longo desses anos,” so the Portuguese title does not name the period. “Mas menos recentemente” can also be read as a decline in spending of big coins themselves, rather than a narrowing of their lead over smaller coins.  
  Proposed fix: Keep the link unchanged and replace the bracketed translation with: [Em 2014–25, as moedas grandes de bitcoin foram gastas mais do que as menores, mas a diferença diminuiu no período mais recente]
- **F5** (critical, segment 101): “Constata que as moedas pequenas são gastas com mais frequência na mesma idade” reads as a general rule in the present tense. The English reports what the study found in the observed data when comparing coins of the same age.  
  Proposed fix: Este estudo separa a idade das moedas existentes do gasto em cada idade e constata que, para uma mesma idade, as moedas pequenas foram gastas com mais frequência.
- **F6** (critical, segment 105): The bracketed title again replaces “2014–25” with “Ao longo desses anos” and makes the narrowing gap ambiguous with “mas menos recentemente.” The year 2022 in the question is a different time reference and cannot supply the missing period.  
  Proposed fix: Keep the link and span unchanged and replace the bracketed translation with: [Em 2014–25, as moedas grandes de bitcoin foram gastas mais do que as menores, mas a diferença diminuiu no período mais recente]
- **F7** (critical, segment 118): “Diferença em relação à maior das demais classes de tamanho” makes +0,22 a comparison with the class of physically larger outputs. “The larger of the other sizes” could instead mean the larger of the other classes’ residuals. Those are different comparators, and the sentence does not establish which is meant.  
  Proposed fix: Check the H3 specification. If +0,22 is relative to the higher residual, use “diferença em relação ao maior resíduo entre as demais classes de tamanho +0,22 (+0,14 a +0,33)”. If it is relative to the class with the largest outputs, use “diferença em relação à classe das saídas de maior valor +0,22 (+0,14 a +0,33)”.
- **F8** (major, segment 118): “Os intervalos descrevem a dependência de trimestres específicos” can sound like the intervals describe dependence between quarters. They describe how the estimates depend on the quarters included, not uncertainty from sampling a population.  
  Proposed fix: Os intervalos mostram quanto as estimativas dependem dos trimestres incluídos, e não a incerteza decorrente de amostragem da população.
- **F9** (major, segment 125): The added gloss “transação que cria bitcoin novo em cada bloco” implies that every coinbase transaction necessarily creates new bitcoin. The comparison groups outputs by whether they came from a coinbase transaction, not by whether new bitcoin was actually created.  
  Proposed fix: por faixa de criação, tamanho e indicador de origem em coinbase (a transação especial do bloco que pode incluir bitcoin recém-criado).
- **F10** (major, segment 125): “Uma conciliação no nível do nó dos limites dos trimestres” is hard to parse: it can attach “dos limites” to “nó” rather than to “conciliação,” obscuring what validation remains outstanding.  
  Proposed fix: Ainda falta conciliar, com os dados de um nó, os limites dos trimestres, as saídas anteriores e o instantâneo completo; se essa conciliação mudar algo relevante, será publicada uma nova versão.
- **F11** (major, segment 126): “As especificações alternativas e os intervalos eram novos na execução, não dados históricos novos” obscures the distinction between what was new in the analysis and the historical data it reused. “2026 é descritivo” also leaves the scope of that limitation implicit.  
  Proposed fix: O que houve de novo nessa execução foram as especificações alternativas e os intervalos, não os dados históricos. Os resultados de 2026 são descritivos.
- **F12** (critical, segment 194): “Menos bitcoin gasto” narrows “less spending” to a smaller absolute amount of bitcoin. The question is about a slower rate of spending versus an older mix of coins.  
  Proposed fix: Menor ritmo de gasto ou moedas de bitcoin mais antigas?
- **F13** (critical, segment 204): “Não foram gastas há quatro anos ou mais” can be read as negating a spend at a point in the past, rather than identifying coins that have remained unspent for at least four years.  
  Proposed fix: Hoje, as moedas de bitcoin que estão há quatro anos ou mais sem ser gastas contêm mais bitcoin
- **F14** (major, segment 205): “Proporção do bitcoin existente, agrupada por há quanto tempo cada moeda não era gasta, de 2012 a 2026” obscures what is grouped. The coins are grouped by time unspent, and the chart shows the share of existing bitcoin in those groups over 2012 to 2026.  
  Proposed fix: De 2012 a 2026, proporção do bitcoin existente em cada grupo de moedas, definido pelo tempo que elas estavam sem ser gastas.
- **F15** (critical, segment 206): “Moedas não gastas há quatro anos ou mais” can anchor the four-year test to the present, making the 2016 and 2025 shares look like retrospective measurements of today’s group. Each share uses the coins that had already been unspent for at least four years at the corresponding observation date.  
  Proposed fix: Gráfico de faixas em camadas, de 2012 a 2026. A proporção de todo o bitcoin em moedas que, na data de cada medição, estavam sem ser gastas havia quatro anos ou mais subiu de 21% em 2016 para 39% em 2025. São moedas de bitcoin, não pessoas.
- **F16** (critical, segment 214): “Moedas não gastas há quatro anos ou mais” can anchor the four-year test to the present. The shares for 2016 and 2025 each classify coins by how long they had been unspent at that observation date.  
  Proposed fix: Gráfico de faixas em camadas, de 2012 a 2026. A proporção de todo o bitcoin em moedas que, na data de cada medição, estavam sem ser gastas havia quatro anos ou mais subiu de 21% em 2016 para 39% em 2025. São moedas de bitcoin, não pessoas.
- **F17** (major, segment 235): The heading says “moedas mais velhas” without identifying them as bitcoin coins. “Em aberto” is the glossary’s result label for “unresolved”; this heading uses the prose qualification “Not settled.”  
  Proposed fix: Quanto da desaceleração se explica apenas pela maior idade das moedas de bitcoin? Ainda não está estabelecido
- **F18** (major, segment 236): “Ela também depende” most readily points back to “a resposta,” and “deu metade ou mais” leaves the quantity unstated. It is the estimated share of the slowdown explained by age, not the answer’s status, that reached at least half in 12 of 27 specifications.  
  Proposed fix: A estimativa também depende de como as moedas são agrupadas por idade: foi de pelo menos metade em 12 de 27 maneiras de executar o teste.
- **F19** (major, segment 259): “Primeiros 3 meses separados” can suggest that each month is a separate bin, and does not identify the months as coin ages.  
  Proposed fix: Primeiros 3 meses de idade tratados à parte
- **F20** (major, segment 260): “Primeiros 6 meses separados” can suggest that each month is a separate bin, and does not identify the months as coin ages.  
  Proposed fix: Primeiros 6 meses de idade tratados à parte
- **F21** (major, segment 261): “Menos de 1 ano combinado” does not say what is combined. The label means that coin ages below 1 year are pooled into one group.  
  Proposed fix: Idades abaixo de 1 ano em uma única faixa
- **F22** (critical, segment 270): “Proporção do valor gasto em um ano” can be read as a share of all value spent, rather than the share of each age group’s value that was spent. “Moedas ... que passaram de quatro a oito anos” can also suggest a completed spell rather than time already spent unspent at the observation.  
  Proposed fix: Replace the opening through “estavam sem ser gastas” with “Gráfico de linhas que compara três períodos. Para cada faixa de tempo em que as moedas de bitcoin estavam sem ser gastas, o gráfico mostra a parcela do valor daquela faixa que foi gasta em um ano”. Replace the final sentence with “Para as moedas que estavam havia quatro a oito anos sem ser gastas, essa parcela foi de cerca de 2% ao ano em 2013–16 e de 22% em 2022–25.”
- **F23** (critical, segment 278): “Proporção do valor gasto em um ano” leaves the wrong denominator available: all value spent, rather than the total value in the age group. “Passaram de quatro a oito anos sem ser gastas” can also suggest a completed spell rather than an age group at observation.  
  Proposed fix: Replace the opening through “estavam sem ser gastas” with “Gráfico de linhas que compara três períodos. Para cada faixa de tempo em que as moedas de bitcoin estavam sem ser gastas, o gráfico mostra a parcela do valor daquela faixa que foi gasta em um ano”. Replace the final sentence with “Para as moedas que estavam havia quatro a oito anos sem ser gastas, essa parcela foi de cerca de 2% ao ano em 2013–16 e de 22% em 2022–25.”

## Could not verify

- The H3 specification is needed to establish which comparator the +0,22 gap in segment 118 refers to.
- The labels in segments 259 and 260 do not specify whether the initial months form a single separate band or several bands. The proposed wording does not assume either.
- Without the chart or axis labels, I could not verify whether “jumps by ten” in segments 270 and 278 means a tenfold step, as the Portuguese states, or an additive step.
- The excerpts do not establish where glossary terms first occur on the full page, so first-use glosses could not be checked throughout.

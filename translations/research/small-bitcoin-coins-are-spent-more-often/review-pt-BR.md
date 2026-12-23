# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `58faf5e92932eb2fae3eeb70ae534d4083d48a86aad363b766860ba9a9078186`; 45372 tokens in, 12967 out; about $0.22.

## Verdict

Only after the fixes below. The search description blurs the distinction between how often coins were spent and how much bitcoin was spent, and the technical summary names the wrong comparator for H3. Several chart texts and two citations also need correction before publication.

## Findings

- **F1** (critical, segment 2): “Moedas pequenas foram gastas mais” can mean that a greater amount was spent, rather than that small bitcoin coins were spent more often. The standalone description also leaves “moedas pequenas” unqualified, and “quanto a idade explica” does not say what age might explain.  
  Proposed fix: Recentemente, moedas pequenas de bitcoin foram gastas com mais frequência do que moedas da mesma idade em 2013–16. Menos bitcoin foi gasto; ainda não está estabelecido quanto dessa queda se explica pela idade das moedas.
- **F2** (major, segment 24): “Quanto mais frequentemente as moedas de bitcoin são gastas do que em 2013–16” reads like the start of a correlative construction rather than a standalone description of the chart’s frequency comparison.  
  Proposed fix: Diferença na frequência com que as moedas de bitcoin são gastas em relação a 2013–16, por tamanho de moeda.
- **F3** (major, segment 69): “Sem que moedas semelhantes estejam sendo gastas mais depressa” makes the absence of faster spending part of the alternative hypothesis. The English contrasts two possible sources of the result without requiring faster spending to be absent.  
  Proposed fix: O resultado das moedas pequenas poderia se dever aos tipos de moedas pequenas que estão sendo criados, e não a um gasto mais rápido de moedas semelhantes.
- **F4** (critical, segment 101): “Ao longo desses anos” removes 2014–25 from the Portuguese title, and “mas menos recentemente” can mean that large coins were spent less in the recent period, rather than that the gap narrowed.  
  Proposed fix: Replace the bracketed translation with “[Em 2014–25, as moedas grandes de bitcoin foram mais gastas, mas a diferença diminuiu no período mais recente]”. Keep the linked English title unchanged.
- **F5** (critical, segment 105): The bracketed title again replaces 2014–25 with “Ao longo desses anos” and renders a narrower gap as the ambiguous “mas menos recentemente”.  
  Proposed fix: Replace the bracketed translation with “[Em 2014–25, as moedas grandes de bitcoin foram mais gastas, mas a diferença diminuiu no período mais recente]”. Keep the linked English title unchanged.
- **F6** (critical, segment 118): “Diferença em relação à maior das demais classes de tamanho” makes +0,22 a comparison with the largest size class. The H3 rule in segment 167 compares against whichever of the other two classes has the larger residual.  
  Proposed fix: diferença em relação ao maior dos resíduos das outras duas classes de tamanho: +0,22 (+0,14 a +0,33)
- **F7** (major, segment 125): The added gloss “transação que cria bitcoin novo em cada bloco” defines coinbase solely by new issuance and makes issuance sound unconditional. The validation grouping is by whether the output came from the block’s coinbase transaction.  
  Proposed fix: por faixa de criação, tamanho e indicador de origem em transação coinbase (a primeira transação do bloco, que registra a recompensa do minerador)
- **F8** (major, segment 126): “As especificações alternativas e os intervalos eram novos na execução, não dados históricos novos” can read as saying that the specifications and intervals were not themselves historical data. The disclosure is that the run did not use new historical data.  
  Proposed fix: O que havia de novo na execução eram as especificações alternativas e os intervalos. Não foram usados dados históricos novos.
- **F9** (major, segment 194): “Menos bitcoin gasto” makes the heading specifically about a smaller quantity of bitcoin spent. The English heading leaves the spending measure open; the section then distinguishes spending frequency, coin age and the amount moved.  
  Proposed fix: Menos gasto ou moedas de bitcoin mais antigas?
- **F10** (major, segment 204): “Não foram gastas há quatro anos ou mais” can place the non-spending at a past date. The title describes an uninterrupted period of at least four years without being spent.  
  Proposed fix: Moedas de bitcoin que passaram quatro anos ou mais sem ser gastas agora contêm mais bitcoin
- **F11** (major, segment 205): “Agrupada por há quanto tempo cada moeda não era gasta” obscures the grouping variable in the standalone chart description: the time the coins had gone without being spent.  
  Proposed fix: Parcela do bitcoin existente por tempo que as moedas passaram sem ser gastas, de 2012 a 2026.
- **F12** (major, segment 206): “Moedas não gastas há quatro anos ou mais” can anchor the four years to the present. The 2016 and 2025 shares use the age of the coins at each respective date.  
  Proposed fix: Gráfico de faixas em camadas, de 2012 a 2026. A parcela de todo o bitcoin em moedas que, na data da medição, estavam sem ser gastas havia pelo menos quatro anos subiu de 21% em 2016 para 39% em 2025. São moedas de bitcoin, não pessoas.
- **F13** (major, segment 214): The repeated alt text has the same time-reference problem: “não gastas há quatro anos ou mais” can be read relative to the present rather than to each date shown.  
  Proposed fix: Gráfico de faixas em camadas, de 2012 a 2026. A parcela de todo o bitcoin em moedas que, na data da medição, estavam sem ser gastas havia pelo menos quatro anos subiu de 21% em 2016 para 39% em 2025. São moedas de bitcoin, não pessoas.
- **F14** (major, segment 235): The heading says only “moedas mais velhas”, which can mean old currency coins when read on its own. A heading that uses “moedas” for this study’s units must identify them as bitcoin coins.  
  Proposed fix: Quanto da queda se deve apenas a moedas de bitcoin mais antigas? Ainda não está estabelecido
- **F15** (critical, segment 236): “Ela também depende” immediately follows “a resposta fica em aberto” and can make the 12 of 27 figure refer to test verdicts. The figure counts point estimates at or above half, not tests that passed.  
  Proposed fix: A estimativa também depende de como as moedas são agrupadas por idade: ficou em metade ou mais em 12 das 27 maneiras de executar o teste.
- **F16** (major, segment 259): “Primeiros 3 meses separados” can mean three separate monthly groups. It is one dedicated age band for all coins younger than three months.  
  Proposed fix: Menos de 3 meses: faixa própria
- **F17** (major, segment 260): “Primeiros 6 meses separados” can mean six separate monthly groups. It is one dedicated age band for all coins younger than six months.  
  Proposed fix: Menos de 6 meses: faixa própria
- **F18** (major, segment 261): “Menos de 1 ano combinado” does not make clear what is combined. All coins younger than one year are grouped in a single age band.  
  Proposed fix: Menos de 1 ano: uma só faixa
- **F19** (critical, segment 270): “Proporção do valor gasto em um ano” can mean the share of total spending attributable to each age group. The chart instead shows what share of each age group’s own bitcoin value was spent in a year.  
  Proposed fix: Gráfico de linhas com três períodos. Para cada faixa de tempo sem movimentação, o gráfico mostra que proporção do valor das moedas de bitcoin foi gasta em um ano. A escala aumenta por um fator de dez a cada linha da grade. Para as moedas que passaram de quatro a oito anos sem ser gastas, a proporção foi de cerca de 2% ao ano em 2013–16 e de 22% em 2022–25.
- **F20** (critical, segment 278): The repeated “proporção do valor gasto em um ano” has the same denominator ambiguity: the denominator is the value of the coins in the age group, not total spending.  
  Proposed fix: Gráfico de linhas com três períodos. Para cada faixa de tempo sem movimentação, o gráfico mostra que proporção do valor das moedas de bitcoin foi gasta em um ano. A escala aumenta por um fator de dez a cada linha da grade. Para as moedas que passaram de quatro a oito anos sem ser gastas, a proporção foi de cerca de 2% ao ano em 2013–16 e de 22% em 2022–25.

## Could not verify

- Segment 135 follows the English wording, but that wording appears to reverse the direction of the method change: segments 162–163, 184 and 187 assign 0.74 to the bin-start proxy and 0.54 to the exact quarter-start correction. The intended wording of segment 135 needs author confirmation.
- I could not verify the chart-title reference in segment 234: “Older coins explain part of the slowdown” does not appear as a chart title in the supplied segments.
- I could not verify the rendered chart scale or label placement from the supplied text alone.

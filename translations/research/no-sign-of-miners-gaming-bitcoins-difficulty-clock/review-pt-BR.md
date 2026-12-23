# Translation review: /pt/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6a633771e387ba79e132b3c8d4c5b2a56fec0e98b34997af18be2d2d70adc605`; 17188 tokens in, 8177 out; about $0.12.

Segments reviewed this round: [2, 5, 45, 46, 81, 95, 101, 121, 132, 136, 140, 210, 215, 216, 228, 229, 268, 270, 273, 276, 278, 281, 284, 286] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description obscures the purpose of the proposed behavior, and several passages need to distinguish what was measured from what was inferred or ruled out.

## Findings

- **F1** (critical, segment 2): “Alterem horários para facilitar o ajuste” leaves the recorded block times unnamed and suggests making the adjustment itself easier. The English asks whether miners acted to make mining easier at the next difficulty adjustment.  
  Proposed fix: De 2009 a 2026, não encontramos indícios de que os mineradores do Bitcoin tenham desacelerado a mineração ou alterado os horários registrados nos blocos para que o próximo ajuste de dificuldade tornasse a mineração mais fácil. Não é possível descartar efeitos pequenos ou isolados.
- **F2** (critical, segment 45): “Ritmo de chegada dos blocos” can be read as a rate, in which case a positive deviation would imply faster blocks. The percentages refer to deviations in the time the blocks took to arrive.  
  Proposed fix: Mesmo assim, nos 470 períodos elegíveis desde dezembro de 2009, o tempo que os blocos levaram para chegar no último dia antes do ajuste ficou perto da tendência do respectivo período nas duas metades dos dados.
- **F3** (major, segment 46): “Mais acima da tendência” implies that the last-day value would already be above trend without a slowdown. The English says only that a slowdown would tend to raise it.  
  Proposed fix: Uma desaceleração antes do ajuste tenderia a elevar o valor do último dia, embora a reta absorva parte dessa elevação.
- **F4** (major, segment 95): “Definem o ritmo de produção dos blocos” implies that pools set a production rate. The English asks more broadly whether individual pools act differently with respect to when their blocks are produced or what times are recorded on them.  
  Proposed fix: Os pools de mineração, considerados separadamente, agem de maneiras diferentes quanto ao momento em que produzem seus blocos ou aos horários que registram neles, em torno do ajuste de dificuldade que ocorre a cada duas semanas, sem que a média da rede revele essas diferenças?
- **F5** (critical, segment 101): “Medimos ... o deslocamento médio dos horários registrados” presents the shift itself as a direct measurement. The English says the study measured network-wide timing and found no meaningful average push.  
  Proposed fix: Nos períodos testados, medimos os intervalos entre blocos e analisamos os horários registrados neles, na média da rede como um todo. Não encontramos deslocamento médio relevante desses horários para mais tarde.
- **F6** (critical, segment 121): In “blocos até 977.759, 27 de novembro de 2026, fechado pelo bloco 977.760,” the referent of “fechado” is unclear. Block 977,760 closes the last confirmation period, not block 977,759.  
  Proposed fix: períodos pares 16 a 484 para confirmação (235; blocos até 977.759, 27 de novembro de 2026; o bloco 977.760 encerra o último desses períodos)
- **F7** (critical, segment 121): “Não foram fisicamente separados dos demais” describes how the data were grouped, not whether access was withheld. The disclosure distinguishes not computing the even-period results from not physically withholding the underlying data.  
  Proposed fix: nenhum resultado de período par foi calculado antes do congelamento, mas não se impediu fisicamente o acesso aos dados dos períodos pares.
- **F8** (major, segment 121): “Uma aproximação em segundos” can suggest an approximate measurement of an actual change, and “mudança medida de relógio” can sound like a change of clock. The English identifies S as a proxy, not a measurement of an actual clock adjustment.  
  Proposed fix: S é um indicador indireto expresso em segundos, não uma medição de uma alteração no relógio:
- **F9** (critical, segment 121): “Descartada” and “ambas seriam lidas como descartadas” can be read as rejecting the hypotheses outright. In context, “ruled out” is the classification against the predefined thresholds, not a finding that there was no effect at all.  
  Proposed fix: Resultados (confirmação): H1 D1 = 0,0155 (intervalo de 95% −0,0074 a 0,0386), tempo 1,6% maior, efeito de magnitude relevante descartado; H2 D2 = 74 s (18 a 132 s), efeito de magnitude relevante descartado. Exploração: H1 −0,0080, H2 −48 s; ambos os resultados receberiam a mesma classificação: efeito de magnitude relevante descartado.
- **F10** (major, segment 132): “Qualifica ... um achado” can mean characterizing or rating a finding. Here “qualifies” means that later evidence changes how the finding should be read by adding a qualification.  
  Proposed fix: O status muda apenas quando evidências posteriores reproduzem um achado, mostram que ele precisa de ressalvas ou o contradizem; este relatório nunca é reescrito.
- **F11** (major, segment 210): “Sem qualquer mudança de relógio” can mean without switching clocks. The point is that H2 can rise without anyone changing the clock time.  
  Proposed fix: um intervalo maior até o último bloco ou um menor depois dele eleva a medida sem que o horário do relógio tenha sido alterado.
- **F12** (major, segment 215): In “fechar o ataque time-warp por uma maioria do poder computacional,” the phrase beginning with “por” can attach to “fechar,” making the majority sound like the party preventing the attack rather than carrying it out.  
  Proposed fix: medida proposta para impedir que mineradores com a maior parte do poder computacional realizem o ataque time-warp; não testamos se ela funcionaria.
- **F13** (major, segment 216): “Economicamente relevantes” adds a qualification to “meaningful” that this sentence does not state. What was set in advance was the minimum size that would count as meaningful, not the effects themselves.  
  Proposed fix: com os tamanhos mínimos dos efeitos considerados relevantes definidos de antemão.
- **F14** (major, segment 228): In the standalone title, “atraso nos horários registrados” can be read as a delay in recording the times. The comparison concerns how much later the recorded times were, not how quickly they were entered.  
  Proposed fix: No Bitcoin, tanto a desaceleração na chegada dos blocos quanto o deslocamento dos horários registrados para mais tarde ficaram bem abaixo do que seria relevante.
- **F15** (major, segment 268): “Mais acima da tendência” implies that the last-day value would already be above trend without a slowdown. The English gives only the direction in which a slowdown would tend to move it.  
  Proposed fix: Uma desaceleração antes do ajuste tenderia a elevar o valor do último dia, embora a reta inclua esse dia e absorva parte de uma elevação restrita ao fim.
- **F16** (major, segment 273): “144 blocos, medidos pelos horários registrados” attaches the measurement to the blocks. The recorded times are used to measure how long the 144 blocks took to arrive.  
  Proposed fix: Cada ponto representa um dia do período: o tempo que 144 blocos levaram para chegar, calculado a partir dos horários registrados e comparado com uma reta ajustada aos dados dos quatorze dias (que leva em conta a possibilidade de aumento do poder computacional durante o período).
- **F1@r1@r2** (major, segment 1): The standalone question “Fizeram?” is clipped in Portuguese and leaves the action implicit.  
  Proposed fix: Os mineradores do Bitcoin poderiam desacelerar a rede se agissem juntos. Foi o que fizeram?

## Could not verify

- Segment 273: The English places “(+1.4%)” immediately after “pulls up,” so it is not unambiguous on its own whether the number refers to the last day's deviation from the fitted line or to how much the last day raises the line. The Portuguese chooses the former; the chart or underlying values were not supplied.

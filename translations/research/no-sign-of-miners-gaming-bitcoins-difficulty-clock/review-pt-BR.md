# Translation review: /pt/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `248f2e3cb386190aedd2edabc9d8556c98f9fabb73f0e88018675f241149d9a3`; 22507 tokens in, 8917 out; about $0.13.

Segments reviewed this round: [2, 5, 6, 12, 16, 17, 23, 25, 26, 45, 46, 47, 48, 49, 50, 61, 72, 81, 82, 84, 95, 99, 101, 119, 121, 123, 127, 128, 132, 136, 140, 144, 150, 160, 208, 210, 215, 216, 228, 229, 230, 236, 246, 268, 270, 273, 274, 276, 278, 281, 283, 284, 286, 305, 337] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description omits what the miners would be trying to influence and makes a key limitation ambiguous. The body also reverses the direction of the timestamp shift in one segment and sometimes describes the two timing measures as though both measured block pace.

## Findings

- **F1** (major, segment 2): The standalone description omits Bitcoin, and “mineradores freiem [...] para facilitar o ajuste” does not say what would slow down or that the aim is to make mining easier at the next difficulty adjustment.  
  Proposed fix: De 2009 a 2026, não houve indício de que mineradores do Bitcoin tenham desacelerado a produção de blocos ou alterado os horários registrados neles para que o próximo ajuste de dificuldade tornasse a mineração mais fácil
- **F2** (critical, segment 2): “Efeitos pequenos ou isolados não se excluem” can mean that the two kinds of effect are not mutually exclusive. The English says the evidence cannot rule them out.  
  Proposed fix: não se pode descartar a ocorrência de efeitos pequenos ou isolados.
- **F3** (major, segment 5): “Verificamos o ritmo da rede” names only block pace. The network-wide timing check also examined the times recorded on blocks.  
  Proposed fix: Verificamos, para a rede como um todo, o ritmo de chegada dos blocos e os horários registrados neles.
- **F4** (major, segment 45): In “o último dia antes do ajuste ficou perto de sua tendência”, “sua tendência” reads as a trend of the last day itself. The comparison is between the last day's pace and the trend for the period.  
  Proposed fix: Mesmo assim, nos 470 períodos elegíveis desde dezembro de 2009, o ritmo de chegada dos blocos no último dia antes do ajuste ficou perto da tendência do respectivo período nas duas metades dos dados.
- **F5** (major, segment 46): “Elevar o último dia” leaves unclear what would rise. It is the plotted value for that day relative to the trend, not the day itself or the rate at which blocks arrive.  
  Proposed fix: Uma desaceleração antes do ajuste tenderia a deixar o valor do último dia mais acima da tendência, embora a reta absorva parte dessa elevação.
- **F6** (critical, segment 81): The indicative “aceleraram” can present the other miners' acceleration as something that happened. Both groups' actions are part of the same hypothetical example.  
  Proposed fix: Suponha que alguns mineradores tenham desacelerado enquanto outros, vendo uma mineração mais fácil pela frente, tenham acelerado.
- **F7** (major, segment 95): “Diferem [...] nos horários que registram” can ask whether pools record different clock values, rather than whether they differ in how they time their blocks or assign timestamps around the reset.  
  Proposed fix: Os pools de mineração, considerados individualmente, definem o ritmo de produção dos blocos ou atribuem horários a eles de maneiras diferentes perto do ajuste de dificuldade que ocorre a cada duas semanas, sem que a média de toda a rede revele essas diferenças?
- **F8** (major, segment 101): “Medimos o ritmo médio da rede” describes a measurement of block pace, but the sentence reports a finding about recorded times. The English's “average timing” is not limited to pace.  
  Proposed fix: Nos períodos testados, medimos, para a rede como um todo, o ritmo médio de chegada dos blocos e o deslocamento médio dos horários registrados neles. Não encontramos nenhum deslocamento médio relevante.
- **F9** (critical, segment 121): “Sem escala” can mean the comparison quantity is dimensionless or has no scale. “Unscaled” says it is used without the scaling adjustment.  
  Proposed fix: D2 = S menos a média da mesma quantidade, sem aplicar o ajuste de escala, nos blocos 1 a h−2 do período (posições contadas a partir de 0 no primeiro bloco do período, de modo que h = 2.015).
- **F10** (major, segment 132): “Uma observação conta o que a cadeia [...] mostra” can mean that an observation recounts what happened. The English defines an observation as a count, in contrast to an interpretation.  
  Proposed fix: uma observação apresenta uma contagem do que a cadeia de blocos (blockchain) do Bitcoin mostra
- **F11** (major, segment 136): “Duas medidas de ritmo médio” classifies both measures as measures of pace. One concerns block pace; the other concerns the times recorded on blocks.  
  Proposed fix: Na metade testada, as duas medidas para a rede como um todo — uma do ritmo de chegada dos blocos e outra dos horários registrados neles — não mostraram, em média, desaceleração nem deslocamento dos horários para mais tarde de magnitude economicamente relevante
- **F12** (major, segment 140): “Tempos dos blocos” can be read as the recorded timestamps themselves. The inference about computing power is drawn from the intervals between blocks.  
  Proposed fix: Os blocos chegam em momentos aleatórios, por isso inferimos o poder computacional a partir dos intervalos entre os blocos, em vez de observá-lo diretamente.
- **F13** (critical, segment 210): “Eleva a medida [...] assim como mudanças [...] convenções [...] ou erros” extends the categorical present tense to the alternative explanations. The English introduces those explanations conditionally with “as would”.  
  Proposed fix: Um intervalo maior até o último bloco ou menor depois dele eleva a medida sem que o relógio mude. O mesmo ocorreria com mudanças no poder computacional na transição entre períodos, convenções de horário de pools ou de modelos de bloco, ou erros em qualquer um dos carimbos de tempo vizinhos.
- **F14** (major, segment 215): “Testamos diretamente a fronteira do período, pelas duas alavancas” can read as though the researchers operated two mechanisms. The English says they tested both kinds of timing behavior at the period boundary.  
  Proposed fix: Testamos diretamente a transição entre períodos, tanto para a desaceleração na chegada dos blocos quanto para o deslocamento dos horários registrados neles,
- **F15** (critical, segment 216): “Adiantamento de carimbos de tempo” normally means moving the recorded times earlier. The push studied here was toward later recorded times.  
  Proposed fix: Entre os trabalhos que revisamos, não encontramos nenhum teste, com dados da cadeia, de desaceleração ou de deslocamento dos carimbos de tempo para mais tarde nos ajustes de dificuldade do Bitcoin; este estudo acrescenta um, para os 235 períodos elegíveis de número par, de 30 de dezembro de 2009 a 27 de novembro de 2026, com os menores efeitos relevantes fixados de antemão.
- **F16** (major, segment 228): The standalone title leaves what slowed down implicit and uses the calque “ficaram bem aquém de importar” instead of stating plainly that both results fell well below the size that would matter.  
  Proposed fix: No Bitcoin, a desaceleração dos blocos e o atraso nos horários registrados neles ficaram bem abaixo do que seria relevante
- **F17** (major, segment 229): The word order in “quanto cada resultado atingiu, em percentual, do menor tamanho que importaria” obscures what the percentages are percentages of. Each result is shown relative to the size that would matter for that measure.  
  Proposed fix: Em 235 períodos testados, cada resultado como porcentagem do menor efeito que seria relevante para sua medida
- **F18** (major, segment 268): “Elevar o último dia” does not identify the value that would rise. The construction “embora [...] e [...] pudesse” also blurs the separate caveat that the trend could absorb a rise spread over earlier days.  
  Proposed fix: Uma desaceleração antes do ajuste tenderia a deixar o valor do último dia mais acima da tendência, embora a reta inclua esse dia e absorva parte de uma elevação restrita ao fim. Uma elevação distribuída pelos dias anteriores poderia ser absorvida pela tendência.
- **F19** (critical, segment 270): “Excluir zero não era uma decisão congelada à parte” can sound like a decision was put on hold. The limitation is that exclusion of zero was not fixed in advance as a separate decision criterion.  
  Proposed fix: O intervalo exclui zero, mas a exclusão de zero não foi fixada de antemão como critério de decisão separado, e a metade de exploração não mostrou o mesmo padrão (−48 segundos, intervalo que inclui zero).
- **F20** (major, segment 273): “Uma reta que passa pelos quatorze dias” can suggest that the line passes through all fourteen observed points. It is fitted using all fourteen days, and the last day's value is 1.4% above it.  
  Proposed fix: Use “uma reta ajustada aos dados dos quatorze dias” nas duas ocorrências de “uma reta que passa pelos quatorze dias”.
- **F21** (critical, segment 276): The indicative “aceleraram” can present the other miners' acceleration as observed. The English supposes both actions.  
  Proposed fix: Suponha que alguns mineradores tenham desacelerado enquanto outros, vendo uma mineração mais fácil pela frente, tenham acelerado.
- **F22** (major, segment 278): “Caso de fato não haja um efeito maior” adds “de fato” to a sentence that offers one possible reason for a possible absence. The study does not establish that a larger effect is absent.  
  Proposed fix: Um problema de ação coletiva é uma possível explicação para a eventual ausência de um efeito maior.
- **F23** (critical, segment 281): “Ritmo médio” covers block pace but not recorded times, and “um último carimbo de tempo 74 segundos mais tarde” can read as a single timestamp rather than the average result across the tested periods.  
  Proposed fix: Nos 235 períodos testados, não encontramos, em média para a rede como um todo, desaceleração na chegada dos blocos nem deslocamento dos horários registrados para mais tarde de magnitude economicamente relevante. O único efeito mensurável foi que o horário registrado no último bloco de cada período ficou, em média, 74 segundos mais tarde do que o esperado, cerca de um oitavo do limiar. Não identificamos uma causa.
- **F24** (major, segment 284): “O ritmo médio da rede [...] não mostrou [...] deslocamento dos horários registrados” makes pace sound like the measure used to assess both outcomes. The English summarizes two timing measures.  
  Proposed fix: Nos períodos que testamos, não encontramos, em média para a rede como um todo, desaceleração na chegada dos blocos nem deslocamento dos horários registrados para mais tarde grande o bastante para importar.
- **F25** (major, segment 286): “Se os próprios mineradores moldam o ritmo” narrows this study's question to block pace, dropping the question of whether miners also influence the times recorded on blocks.  
  Proposed fix: Aqui, a pergunta era se os próprios mineradores influenciavam o ritmo de chegada dos blocos ou os horários registrados neles.
- **F1@r1** (major, segment 1): The standalone question “Fizeram?” is clipped in Portuguese and leaves the action implicit.  
  Proposed fix: Os mineradores do Bitcoin poderiam desacelerar a rede se agissem juntos. Foi o que fizeram?

## Could not verify

- Whether required glossary explanations appear at first use on the full page, or whether terminology is consistent with the omitted segments.

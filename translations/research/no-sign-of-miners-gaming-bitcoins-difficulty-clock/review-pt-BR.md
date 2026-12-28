# Translation review: /pt/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c248c08879f8ee7bb3cd4e30ddf5bf74a2b9749a5fa1fc18d3af73c11dc9a362`; 15277 tokens in, 5940 out; about $0.09.

Segments reviewed this round: [2, 45, 46, 95, 101, 121, 132, 210, 215, 216, 228, 268, 273] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

A tradução só deve ser publicada após as correções abaixo. A descrição não identifica o Bitcoin nem o próximo ajuste de dificuldade, e dois trechos alteram a descrição da medição ou da separação dos dados.

## Findings

- **F1** (major, segment 2): Na descrição, “mineradores” não identifica os mineradores do Bitcoin, e “facilitar o ajuste” omite que se trata do próximo ajuste de dificuldade. Fora da página, o leitor não sabe a que ajuste o texto se refere.  
  Proposed fix: Não há indícios, nos dados de 2009 a 2026, de que mineradores do Bitcoin tenham desacelerado a produção de blocos ou alterado os horários registrados neles para facilitar o próximo ajuste de dificuldade. Não se podem descartar efeitos pequenos ou isolados.
- **F2** (major, segment 101): “Medimos os intervalos entre blocos e analisamos os horários registrados neles” descreve duas operações distintas onde o inglês resume a medição agregada dos tempos na rede. “Deslocamento [...] desses horários” também faz o resultado soar como uma medição direta da alteração dos horários registrados.  
  Proposed fix: Nos períodos testados, medimos os tempos relativos aos blocos na média de toda a rede e não encontramos um deslocamento médio relevante.
- **F3** (critical, segment 121): “Não se impediu fisicamente o acesso aos dados dos períodos pares” muda a ressalva metodológica. O inglês diz que esses dados não foram fisicamente mantidos à parte, não que faltou uma barreira física de acesso.  
  Proposed fix: Nenhum resultado de período par foi calculado antes do congelamento, mas os dados dos períodos pares não foram fisicamente mantidos à parte.
- **F1@r1@r2@r3** (major, segment 1): The standalone question “Fizeram?” is clipped in Portuguese and leaves the action implicit.  
  Proposed fix: Os mineradores do Bitcoin poderiam desacelerar a rede se agissem juntos. Foi o que fizeram?

## Could not verify

- No segmento 273, a posição de “(+1.4%)” no inglês permite duas leituras: o desvio do último dia em relação à reta, como diz a tradução, ou o quanto esse dia elevou a reta. Sem o gráfico, não pude confirmar a qual dos dois o número se refere.
- Com os trechos fornecidos, não foi possível verificar se as explicações de “cadeia” e “moeda” aparecem na primeira ocorrência de cada termo na página.

## Minimal-diff review, 2026-12-28

Segments [27, 33, 101, 104, 105, 106, 118, 124] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The chart descriptions need to make clear what was 1.4% slower, and the methods text needs to preserve the scope of the measurement, the limits of the data split, and the meaning of the result labels.

- **F5** (major, segment 27): In this standalone description, “os blocos desaceleraram” and “o dia 14 foi 1,4% mais lento” leave it unclear that the 1.4% refers to the time between blocks. “Uma ideia de tamanho” can also be read as referring to the size of the blocks rather than the scale of the slowdown.  
  Proposed fix: Os blocos do Bitcoin (lotes de pagamentos) demoraram um pouco mais a chegar no fim de cada período de duas semanas: em média, no dia 14, o intervalo entre blocos foi 1,4% maior que o normal e o maior dos 14 dias. A linha tracejada serve apenas como referência de escala.
- **F6** (major, segment 33): In this standalone description, “os blocos desaceleraram” and “o dia 14 foi 1,4% mais lento” leave it unclear that the 1.4% refers to the time between blocks. “Uma ideia de tamanho” can also be read as referring to the size of the blocks rather than the scale of the slowdown.  
  Proposed fix: Os blocos do Bitcoin (lotes de pagamentos) demoraram um pouco mais a chegar no fim de cada período de duas semanas: em média, no dia 14, o intervalo entre blocos foi 1,4% maior que o normal e o maior dos 14 dias. A linha tracejada serve apenas como referência de escala.
- **F7** (critical, segment 101): “Temporização média de toda a rede (intervalos entre blocos e horários registrados neles)” adds a specific account of which quantities were averaged. The English says only “the network-wide average timing” here; “temporização” can also suggest a timing mechanism rather than observed times.  
  Proposed fix: Nos períodos testados, medimos os tempos médios dos blocos na rede como um todo e não encontramos nenhum deslocamento médio de magnitude relevante.
- **F8** (major, segment 106): “Lentidão” describes a state, whereas “slowing” is a change in how quickly blocks arrived. “Redefinição” does not clearly refer to the difficulty adjustment already called “ajuste” on this page, and “carimbo de data e hora” departs from the fixed term “carimbo de tempo”.  
  Proposed fix: aqui testados para verificar se houve, no ajuste da dificuldade, desaceleração na chegada dos blocos e deslocamentos nos carimbos de tempo.
- **F9** (critical, segment 124): “Os dados dos períodos pares não foram fisicamente mantidos à parte” can be read as a statement about where the files were kept. The limitation is that access to those data was not physically restricted, even though no even-period result was computed before the freeze.  
  Proposed fix: nenhum resultado dos períodos pares foi calculado antes do congelamento, mas não houve restrição física de acesso aos dados desses períodos.
- **F10** (major, segment 124): “144 intervalos de bloco” does not clearly identify what each window counts: 144 intervals between successive blocks, not intervals within blocks.  
  Proposed fix: H1: por período, 14 janelas de 144 intervalos entre blocos;
- **F11** (major, segment 124): In “alvos de dificuldade nos cabeçalhos dos blocos, que não verificamos”, “que” can attach to the blocks or their headers. The limitation is specifically that the difficulty targets were not checked.  
  Proposed fix: A razão é calculada a partir dos horários dos cabeçalhos e da regra de consenso, e não obtida pela leitura dos alvos de dificuldade nos cabeçalhos dos blocos. Não verificamos esses alvos.
- **F12** (major, segment 124): “Bootstrap de percentis entre períodos” leaves the resampling unit unclear. The periods themselves were resampled; this was not a bootstrap of differences between periods.  
  Proposed fix: As estimativas são médias calculadas sobre os períodos; os intervalos de 95% foram obtidos pelo método percentil do bootstrap, reamostrando os períodos (10.000 reamostragens, semente 19).
- **F13** (critical, segment 124): “Efeito de magnitude relevante descartado” turns the result label “ruled out” into a broader claim about meaningful effects. The English gives a classification for each test against its stated threshold, and applies that classification only conditionally to the exploration results.  
  Proposed fix: Resultados (confirmação): H1 D1 = 0,0155 (intervalo de 95% −0,0074 a 0,0386), 1,6% mais lento, classificação: “descartado”; H2 D2 = 74 s (18 a 132 s), classificação: “descartado”. Exploração: H1 −0,0080, H2 −48 s; ambos receberiam a classificação “descartado”.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 15, 16, 27, 33, 44, 46, 48, 49, 50, 61, 72, 101, 124, 176, 211, 232] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The description needs to restore its subject and preserve the qualification on the finding, the chart text needs to distinguish recorded block times from delays in producing or dating blocks, and the methods text needs to state the data-separation limitation accurately.

- **F14** (critical, segment 2): The standalone description omits «Bitcoin», and «datas tardias» does not identify the times recorded on blocks. In «não achamos em média desaceleração nem datas tardias que importem», «que importem» can also be read as qualifying only the dates, leaving a claim of no average slowdown at all.  
  Proposed fix: Em 235 períodos de duas semanas do Bitcoin, de 2009 a 2026, não encontramos uma desaceleração média na chegada dos blocos que fosse grande o bastante para importar, nem um deslocamento médio relevante dos horários registrados nos blocos para mais tarde.
- **F15** (critical, segment 2): «Efeitos pequenos ou isolados são possíveis» states a possibility instead of preserving the study's limitation: its evidence cannot rule those effects out.  
  Proposed fix: Não podemos descartar efeitos pequenos ou isolados.
- **F16** (major, segment 27): In standalone alt text, «os blocos do Bitcoin [...] ficaram 1,4% mais lentos» can mean the blocks themselves took longer to process. The comparison is about how slowly blocks arrived.  
  Proposed fix: Na média dos períodos de duas semanas que testamos, o ritmo de chegada dos blocos do Bitcoin (lotes de transações) foi 1,4% mais lento do que o habitual no dia 14, o mais lento dos 14 dias. A linha tracejada só dá uma noção do tamanho da diferença.
- **F17** (major, segment 33): In standalone alt text, «os blocos do Bitcoin [...] ficaram 1,4% mais lentos» can mean the blocks themselves took longer to process. The comparison is about how slowly blocks arrived.  
  Proposed fix: Na média dos períodos de duas semanas que testamos, o ritmo de chegada dos blocos do Bitcoin (lotes de transações) foi 1,4% mais lento do que o habitual no dia 14, o mais lento dos 14 dias. A linha tracejada só dá uma noção do tamanho da diferença.
- **F18** (major, segment 48): «Foi datado um pouco tarde» can mean that the act of dating the block happened late. The chart title is about the time recorded on the block being slightly later than expected.  
  Proposed fix: Nos períodos de duas semanas testados, o horário registrado no último bloco do Bitcoin foi, em média, um pouco mais tarde que o esperado
- **F19** (major, segment 49): «Segundos a mais do que o esperado no bloco» leaves the seconds unattached to a recorded time and can be read as extra time taken to produce the block.  
  Proposed fix: Quantos segundos mais tarde que o esperado foi, em média, o horário registrado no bloco que encerra cada período de duas semanas, por grupo de anos, nos períodos que testamos
- **F20** (major, segment 50): «O bloco [...] foi datado mais tarde» can make the figures sound like delays in dating blocks, rather than differences between the recorded and expected times.  
  Proposed fix: O horário registrado no bloco que encerra cada período de duas semanas foi, em média, mais tarde que o esperado: 35 segundos até 2012, 73 de 2013 a 2017, 32 de 2018 a 2021 e 131 de 2022 a 2026 (anos aproximados).
- **F21** (major, segment 61): «O bloco [...] foi datado mais tarde» can make the figures sound like delays in dating blocks, rather than differences between the recorded and expected times.  
  Proposed fix: O horário registrado no bloco que encerra cada período de duas semanas foi, em média, mais tarde que o esperado: 35 segundos até 2012, 73 de 2013 a 2017, 32 de 2018 a 2021 e 131 de 2022 a 2026 (anos aproximados).
- **F22** (major, segment 72): The added phrase «média do deslocamento dos horários registrados em um grupo de anos» can be read as an average shift across all recorded times in those years. Each column summarizes the chart's last-block measure for one group of years.  
  Proposed fix: Cada coluna mostra a média para um grupo de anos na metade testada; esse grupo não foi testado isoladamente, e a outra metade deu números diferentes (−12 segundos para 2022–26).
- **F23** (major, segment 101): «Tempos médios dos blocos» can suggest average intervals between blocks, and «nenhum deslocamento médio de magnitude relevante» leaves unspecified what was shifted and in which direction. Here «push» refers to recorded block times being shifted later.  
  Proposed fix: Nos períodos testados, medimos o comportamento médio dos horários dos blocos na rede como um todo e não encontramos deslocamento médio relevante dos horários registrados para mais tarde.
- **F24** (critical, segment 124): «Não houve restrição física de acesso aos dados» turns a limitation about whether the even-period data were physically set aside into a statement about access controls. Those are not the same.  
  Proposed fix: Nenhum resultado dos períodos pares foi calculado antes do congelamento, mas os dados desses períodos não foram fisicamente separados dos demais.
- **F25** (major, segment 124): «Atingiu o limite de ¼–4» reads as though the range itself were a single limit. The English says whether the rule capping the ratio at either end of that range was triggered.  
  Proposed fix: A limitação ao intervalo de ¼ a 4 não foi acionada em nenhum período de confirmação; foi acionada em um período de exploração.
- **F26** (major, segment 211): «As eras são cortadas nas alturas [...] pelo primeiro bloco de cada período» does not clearly distinguish the cutoff heights from the first-block heights used to assign each period to an era.  
  Proposed fix: (as eras são delimitadas pelas alturas de bloco 225.000, 500.000 e 700.000, e cada período é agrupado pela altura de seu primeiro bloco; assim, esta era vai do bloco 501.984 ao 701.567)
- **F27** (critical, segment 211): «O excesso médio [...] indicou uma desaceleração de 5,1%» recasts the descriptive value of the H1 measure as evidence of a separate slowdown. The 5.1% is the slower pace on that measure, not an independently established slowdown.  
  Proposed fix: Na metade testada, o excesso médio do último dia na medida H1 correspondeu a um ritmo 5,1% mais lento (49 períodos).

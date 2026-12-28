# Translation review: /pt/work-with-us/sample-focused/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `e760c054798d2a2772fd5aceb1f716137d3dd56720b7be71a6ca89acd6ecc616`; 15875 tokens in, 7019 out; about $0.05.

## Verdict

Only after the fixes below. The translation drops the published status of the source study and the averaging qualifier on the 1.6% result. It also obscures the scope of the main finding and the claim that the rerun reproduced the published file exactly.

## Findings

- **F1** (major, segment 2): “Evidência: nosso estudo” leaves out that the study has been published, a source disclosure that matters when the description appears on its own.  
  Proposed fix: A evidência vem de um estudo que nós mesmos publicamos.
- **F2** (major, segment 5): “Ao encomendar uma pergunta de pesquisa” sounds as if the client pays to have a question formulated, rather than commissioning research to answer one.  
  Proposed fix: Mostra o que um cliente recebe quando encomenda uma pesquisa para responder a uma pergunta.
- **F3** (major, segment 5): “Veja os tamanhos e como funciona um trabalho” leaves readers guessing what is sized and does not clearly refer to how a commissioned project works.  
  Proposed fix: <a href="/work-with-us/">Veja as opções por porte de projeto e como funciona a contratação</a>.
- **F4** (major, segment 6): “A pergunta que um cliente encomendou” presents the question itself as the commissioned deliverable.  
  Proposed fix: A pergunta que o cliente pediu que a pesquisa respondesse
- **F5** (major, segment 9): “Cliente ilustrativo” can suggest a real client used as an example. The report credits a fictional client.  
  Proposed fix: Preparado pela The Economic Node para um cliente fictício
- **F6** (critical, segment 14): In “não encontramos sinal de desaceleração nem de horários registrados mais tardios grandes o bastante para importar,” the size qualifier appears to apply only to the recorded times. This can make the first half claim there was no sign of any slowdown, rather than no sign of a slowdown large enough to matter.  
  Proposed fix: Na média de toda a rede, não encontramos sinais de uma desaceleração relevante nem de um atraso relevante nos horários registrados.
- **F7** (critical, segment 17): “Gerou o arquivo de resultados publicado byte a byte” can describe how the file was generated. The English says the rerun produced a file identical to the one already published.  
  Proposed fix: Ao executar novamente o código congelado com os horários de bloco publicados, obtivemos um arquivo idêntico, byte por byte, ao arquivo de resultados publicado. Não fizemos aqui uma leitura independente da cadeia (blockchain).
- **F8** (critical, segment 18): “O último dia correu 1,6% mais devagar” omits “average,” so the figure can be read as applying to each stretch rather than as an average across the 235 stretches.  
  Proposed fix: Nos 235 trechos que testamos, o ritmo de produção de blocos no último dia foi, em média, 1,6% mais lento que nos cinco dias anteriores, após descontar a mesma comparação feita no meio de cada trecho
- **F9** (major, segment 19): “Dois resultados contra os tamanhos de efeito” and the repeated “contra” obscure the comparison in the standalone alt text: 5% and 600 seconds are values set in advance, not other observed results.  
  Proposed fix: Dois resultados comparados com valores definidos de antemão como os menores efeitos relevantes. Ritmo do último dia: 1,6% mais lento, com intervalo de −0,7% a +3,9%, em comparação com 5%. Horário registrado do último bloco: 74 segundos mais tarde, com intervalo de 18 a 132 segundos, em comparação com 600 segundos.
- **F10** (major, segment 31): “Tornaria o próximo ajuste de dificuldade mais fácil” reads as making the adjustment itself easier to perform. In context, the question is whether the next adjustment would make mining easier.  
  Proposed fix: <strong>Pergunta.</strong> Os blocos perto do fim de cada trecho de duas semanas mostram uma desaceleração ou horários registrados mais tardios que fariam o próximo ajuste de dificuldade deixar a mineração mais fácil? Se sim, em que medida? O teste considera a média de toda a rede, não um minerador em particular.
- **F11** (critical, segment 33): “Até o fim de novembro de 2026” can imply that the period ran through the end of the month. “Late November” places the cutoff late in the month without specifying its final day.  
  Proposed fix: <strong>Período.</strong> De dezembro de 2009 até uma data no fim de novembro de 2026, considerando um trecho de duas semanas a cada dois (235 dos 470 elegíveis).
- **F12** (major, segment 34): “Contra a tendência” can mean going against the trend rather than comparing with it. “O intervalo que chega ao último bloco e o que sai dele” also obscures which pairs of blocks define the two gaps.  
  Proposed fix: <strong>Métrica.</strong> O ritmo do último dia (definido como 144 blocos) em comparação com a tendência dos cinco dias anteriores, após descontar a mesma comparação feita no meio do trecho; e o deslocamento, em segundos, do horário registrado do último bloco: metade da diferença entre o intervalo do bloco anterior até o último bloco do trecho e o intervalo desse último bloco até o bloco seguinte, menos a média da mesma medida para os demais blocos do trecho.
- **F13** (major, segment 42): “O último dia correu 1,6% mais devagar” makes the day itself sound slower, rather than the pace at which blocks were produced during it.  
  Proposed fix: No último dia, o ritmo de produção de blocos foi 1,6% mais lento que nos cinco dias anteriores, após descontar a mesma comparação feita no meio do trecho, com um intervalo de −0,7% a +3,9%.
- **F14** (major, segment 43): “Nenhum empurrão nos horários registrados” reads like a physical or deliberate action. Here the finding concerns the size of the shift in the recorded times, not whether anyone caused it deliberately.  
  Proposed fix: <strong>Nenhum deslocamento relevante nos horários registrados.</strong>
- **F15** (major, segment 44): “Por anos” can suggest individual annual results or mean “for years.” The rows present groups of years.  
  Proposed fix: Deslocamento do horário registrado do último bloco de cada trecho, por faixa de anos (em segundos)
- **F16** (major, segment 52): “A outra metade foi executada” sounds like a phase of the work was carried out. The limitation concerns when the data in the other half were analyzed.  
  Proposed fix: Os dados da outra metade foram analisados antes de as regras serem congeladas. Essa metade é apresentada para comparação e não constitui evidência.
- **F17** (major, segment 53): “Um grupo de anos pareceu mais lento” and “o último dia correu” assign the slowdown to the years or the day instead of block production. “Medida líquida” obscures the adjustment used to calculate the figures, and “barra de 5%” can be mistaken for a chart element rather than the threshold.  
  Proposed fix: <strong>Em um grupo de anos, a produção de blocos pareceu mais lenta no último dia.</strong> De 2018 a 2021, o ritmo de produção de blocos no último dia foi 5,1% mais lento na metade testada (49 trechos) e 0,8% mais lento na outra metade, usando a mesma medida ajustada pela comparação no meio do trecho. Não testamos esse grupo isoladamente, por isso a estimativa não tem intervalo e não constitui um achado. Ela só supera o limiar de 5% na metade testada, para um único grupo de anos.
- **F18** (major, segment 54): “A metade testada pende para mais tarde em 74 segundos” does not clearly identify what was later. The 74 seconds refer to the recorded times of the last blocks relative to their expected times, not to when that half of the data was collected.  
  Proposed fix: Na metade testada, os horários registrados dos últimos blocos ficaram, em média, 74 segundos depois do esperado; na outra metade, ficaram antes do esperado.

## Could not verify

- Segment 32: “its frozen protocol, code and data” is ambiguous about whether “frozen” applies to the data as well as the protocol and code. Other segments explicitly describe the protocol and code as frozen, but do not establish whether the data were also frozen.

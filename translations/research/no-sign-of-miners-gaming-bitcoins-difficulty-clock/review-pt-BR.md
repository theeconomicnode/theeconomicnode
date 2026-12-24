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

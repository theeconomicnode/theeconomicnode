# Translation review: /pt/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `eb9a457a909fd01efd78bcb60d99b3c9e87ca1e11d1d7a39061b1812a3a6cceb`; 35276 tokens in, 8298 out; about $0.08.

## Verdict

Only after the fixes below. The title and description omit Bitcoin, the description turns an approximate result into an exact one, and several passages need to distinguish more clearly what was tested, what could explain the result, and what was inferred.

## Findings

- **F1** (major, segment 1): “Moedas grandes” omits “bitcoin,” leaving the subject unspecified in the standalone title.  
  Proposed fix: Moedas grandes de bitcoin se movem mais rápido, mas a diferença diminuiu
- **F2** (critical, segment 2): “O tamanho da moeda” omits that this is a bitcoin coin, and “de 54 vezes para 6,5” presents the starting estimate as exact and leaves the final multiplier implicit.  
  Proposed fix: O tamanho de uma moeda de bitcoin prevê com que frequência ela se move? Em 2014–2025, as moedas grandes tiveram rotatividade muito maior, mas a diferença caiu de cerca de 54 vezes para 6,5 vezes em 2023–25.
- **F3** (major, segment 21): “Envios mais simples, de uma única moeda” can read as a restriction on what is sent. The check is restricted to sends that use one coin as an input, as the technical sections specify.  
  Proposed fix: Em 2023–25, nos envios mais simples, que usam uma única moeda como entrada, as moedas pequenas deixaram de ser mais velhas do que as grandes no momento do gasto.
- **F4** (major, segment 136): “Da possibilidade de as taxas terem tornado” makes the possibility itself sound like a cause. After “sem nenhuma mudança na frequência com que alguém gasta,” “O mesmo vale” can carry that condition over to the remaining hypotheses. The English applies that condition only to the scenario in which more bitcoin is held in middle-sized coins.  
  Proposed fix: A redução da diferença pode decorrer de mudanças na forma como alguns grandes operadores gerenciam suas carteiras. Em anos diferentes, as taxas podem ter tornado mais caro ou mais barato movimentar moedas pequenas. Outra possibilidade é que mais bitcoin tenha passado a ficar guardado em moedas de tamanho intermediário, sem nenhuma mudança na frequência com que alguém gasta. A redução também pode decorrer das configurações padrão das carteiras para seleção de moedas e troco, dos envios em lote e da consolidação (juntar muitas moedas pequenas em uma), ou de variações de preço que deslocam quantias entre faixas fixas em bitcoin.
- **F5** (major, segment 177): “Previsão das cédulas” can sound like a prediction about banknotes. P09 tested a prediction about Bitcoin derived from the pattern observed for banknotes.  
  Proposed fix: o oposto da previsão baseada no padrão das cédulas
- **F6** (major, segment 179): The label “previsão das cédulas” does not make clear that banknotes were the basis for the prediction, not the subject of the test.  
  Proposed fix: P09 (previsão baseada no padrão das cédulas, não sustentada, sinais opostos)
- **F7** (major, segment 244): “O oposto da previsão das cédulas” can imply that P09 tested a prediction about banknotes rather than applying a banknote-based prediction to Bitcoin.  
  Proposed fix: o oposto da previsão baseada no padrão das cédulas
- **F8** (major, segment 293): “Agentes com maior riqueza, identificados por agrupamento” can suggest that the study identified actual holders. The comparison was among agents inferred by clustering.  
  Proposed fix: os agentes inferidos por agrupamento que detinham mais riqueza apresentavam maior velocidade de circulação das moedas

## Could not verify

- Segment 236: The English parenthetical “outside review” can denote an external review, as translated by “revisão externa,” or mean that the check was performed outside the review process. The supplied wording does not settle which is intended.

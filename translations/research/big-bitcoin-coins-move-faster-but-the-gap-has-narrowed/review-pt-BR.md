# Translation review: /pt/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `2ee6fbc062ec2942d47d7c66b4ee2fd918d2f1ffa946a2ba6a59fad3cf75a74f`; 35634 tokens in, 8734 out; about $0.08.

## Verdict

Only after the fixes below. The description drops an approximation and leaves the final multiplier implicit, and several passages obscure what was tested or how the results should be read.

## Findings

- **F1** (major, segment 1): “Moedas grandes” omits “bitcoin” from the title, leaving the subject unspecified when the title is shown on its own.  
  Proposed fix: Moedas grandes de bitcoin se movem mais rápido, mas a diferença diminuiu
- **F2** (critical, segment 2): “O tamanho da moeda” omits “bitcoin.” In “de 54 vezes para 6,5,” the first multiplier loses “about,” and the second is not explicitly labelled as a multiplier.  
  Proposed fix: O tamanho de uma moeda de bitcoin prevê com que frequência ela se move? Em 2014–2025, as moedas grandes tiveram rotatividade bem maior, mas a diferença caiu de cerca de 54 vezes para 6,5 vezes em 2023–25.
- **F3** (major, segment 141): “Os padrões das carteiras para seleção de moedas e troco” can mean observed wallet patterns or standards. The English points specifically to default wallet settings as an untested explanation.  
  Proposed fix: as configurações padrão das carteiras para a seleção de moedas e o troco
- **F4** (major, segment 240): “Na saída congelada” can be read as referring to a frozen transaction output in a paragraph about coins. Here the English means the frozen result of the analysis run.  
  Proposed fix: Os valores de 2026 para essas moedas no resultado congelado da execução não estão alinhados com a data de corte e não são usados.
- **F5** (major, segment 299): “Só as saídas de troco podem superestimar” can imply that only change outputs can cause overstatement. The English says that change outputs can produce the stated overstatement on their own, not that other causes are excluded.  
  Proposed fix: estima que as saídas de troco, por si sós, podem superestimar o valor transferido por um fator de cinco a dez
- **F6** (major, segment 300): “Protocolos carimbados no tempo” does not clearly convey that the protocols carry timestamps.  
  Proposed fix: os protocolos com carimbo de tempo
- **F7** (major, segment 307): In “H1 e H2 não sustentadas, na direção oposta,” the final phrase can be read as qualifying the lack of support rather than stating the direction of the observed results.  
  Proposed fix: Concluído (10 de dezembro de 2026): T0 aprovado; H1 e H2 não sustentadas: os resultados foram na direção oposta à prevista.

## Could not verify

- Rendered charts and table entries not included in the supplied segments.

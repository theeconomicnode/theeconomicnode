# Translation review: /pt/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `b07f325beded098b89de0857f179ae2b0bbf5967e2f06ccbf6585fd31679d623`; 8070 tokens in, 2053 out; about $0.02.

## Verdict

Only after the fixes below. The description should preserve the distinction between what can only be inferred and what the node cannot observe at all, and the scope disclosure should not resolve an ambiguous reference in the English.

## Findings

- **F1** (critical, segment 2): “O que só se infere” does not explicitly say that inference is the only way to know, and “o que nunca observa” says what the node never observes rather than what it is incapable of observing.  
  Proposed fix: O que um nó completo de Bitcoin registra com exatidão, o que só pode ser inferido, o que está fora de sua capacidade de observação e como nossos estudos rotulam cada tipo de evidência.
- **F2** (major, segment 35): “A máquina em que ela roda” points to “extração de dados” and rules out “nó completo” as the antecedent. The English “it” could refer to either, so the translation narrows the scope of the disclosure without support.  
  Proposed fix: Não descreve em detalhe como funciona nossa extração de dados e em nenhum momento descreve a máquina utilizada.

## Could not verify

- Segment 35: The English does not establish whether “it” refers to the full node or to the data extraction.
- Segment 26: The supplied material does not establish whether “how our methods work” is the title of the linked page, which would require keeping the English and adding the translation in brackets, or merely descriptive link text.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 16, 24, 27, 35, 38, 44, 45, 53] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

A tradução pode ser publicada como tradução identificada após os ajustes abaixo, que esclarecem o sentido de «moedas grandes» no título citado.

- **F3** (major, segment 16): No título traduzido, «No Bitcoin, as moedas grandes» pode sugerir tamanho físico ou criptomoedas de grande porte. O estudo compara moedas de bitcoin pela quantia de bitcoin que cada uma contém.  
  Proposed fix: Mantenha o título em inglês e o link como estão. Substitua apenas a tradução entre colchetes por «[Moedas com quantias maiores de bitcoin se movem mais rápido, mas a diferença diminuiu]».
- **F4** (major, segment 38): Na indicação de leitura, «as moedas grandes» não deixa claro, para quem lê o trecho isoladamente, que o tamanho se refere à quantia contida em cada moeda de bitcoin.  
  Proposed fix: Mantenha o título em inglês e o link como estão. Use a mesma tradução entre colchetes do segmento 16: «[Moedas com quantias maiores de bitcoin se movem mais rápido, mas a diferença diminuiu]».

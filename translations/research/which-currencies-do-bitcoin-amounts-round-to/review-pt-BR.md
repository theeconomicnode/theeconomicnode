# Translation review: /pt/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ac94e25705c96d85258b30c5169ac0ae07e6f978d0183ec2b91da360bc45d348`; 11389 tokens in, 1960 out; about $0.04.

Segments reviewed this round: [1, 69, 106, 299] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The title obscures the comparison, the measure shifts from round to near-round amounts, the translated citation omits its date range, and the euro paragraph adds methodological details not stated in the English.

## Findings

- **F1** (major, segment 1): “Batem com dólares redondos” makes it sound as though the comparison is with dollars themselves, rather than with round amounts expressed in dollars. The title should make that distinction clear on its own.  
  Proposed fix: Os valores em bitcoin coincidem com valores redondos em dólares, como US$ 50?
- **F2** (critical, segment 69): “Valores próximos de cifras redondas” adds a proximity criterion. The English measures the extra share at round dollar amounts, not at amounts near them.  
  Proposed fix: Quanto a proporção de saídas com valores redondos em dólares supera a esperada
- **F3** (critical, segment 106): “No período coberto pelo estudo vinculado (o do título em inglês)” replaces the explicit 2014–25 period with a reference back to the English title. The bracketed translation should state the period directly.  
  Proposed fix: [Em 2014–25, moedas de bitcoin de maior valor foram gastas com mais frequência, mas a diferença foi menor nos anos mais recentes]
- **F4** (critical, segment 299): “Resultados obtidos com todas as 16 taxas de câmbio inventadas” attaches the count of 16 to exchange rates. The English counts null comparison results and does not identify how they were generated here.  
  Proposed fix: acima de todos os 16 resultados de referência sob a hipótese nula
- **F5** (major, segment 299): “Os valores vizinhos davam uma base clara para estimar a contagem esperada” adds a specific procedure to the stricter measure's inclusion criterion. The English says only that the counted round points had a clear background for comparison.  
  Proposed fix: contando apenas os valores redondos para os quais havia uma base clara de comparação

## Could not verify

- The supplied excerpts do not establish whether the 16 null results came from artificial exchange rates or whether the stricter measure estimated expected counts from neighboring amounts.
- The excerpts do not establish whether segment 106 is the page's first use of the terms it glosses.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 7, 8, 12, 15, 16, 24, 25, 27, 33, 39, 53, 66, 69, 114, 310, 311, 312, 315, 334, 339, 368] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The description drops the comparison with four currencies, and several other passages obscure what was counted, how it was compared, or what the record cannot tell us.

- **F6** (critical, segment 2): “Sobretudo em números redondos em dólares” omits the explicit finding that the concentration was far greater at round dollar figures than at round figures in euros, yen, pounds or yuan.  
  Proposed fix: De 2020 a novembro de 2026, valores em Bitcoin abaixo de US$ 10.000 se concentraram muito mais em números redondos em dólares do que em números redondos em euros, ienes, libras ou yuans. Não se sabe quem fez a escolha.
- **F7** (major, segment 6): “Somados, números redondos” suggests adding the round figures themselves rather than looking at millions of cases together. “Contar os acúmulos” can likewise suggest counting distinct clusters rather than counting the values that make up each concentration.  
  Proposed fix: Agora imagine milhões de casos assim. Quando se consideram todos esses casos em conjunto, o uso de números redondos em uma moeda, como US$ 50 ou € 100, poderia fazer os valores se concentrarem nesses números. Um valor isolado não basta para identificar sua moeda. Mas o registro é público, então qualquer pessoa pode medir essas concentrações contando os valores. Foi o que fizemos para cinco moedas: o dólar, o euro, o iene, a libra e o yuan.
- **F8** (major, segment 7): “Do que os valores logo acima e abaixo dariam” leaves unclear what the neighboring amounts are used to estimate. The 2.7 is an excess count per 100, relative to the count expected from nearby amounts.  
  Proposed fix: De cada 100 valores abaixo de US$ 10.000, cerca de 2,7 a mais do que se esperaria com base nos valores logo acima e logo abaixo coincidiram com um número redondo em dólares, como US$ 50.
- **F9** (major, segment 12): “Caíram em números redondos” can sound like a drop in value, and “atraíram um excesso bem menor” does not make clear that the excess is in the number of matches, not in the amount of money.  
  Proposed fix: <b>De 2020 a novembro de 2026, os valores em Bitcoin abaixo de US$ 10.000 coincidiram mais vezes com números redondos em dólares do que com valores próximos; em euros, ienes, libras e yuans, o excesso de ocorrências nos números redondos foi bem menor.</b>
- **F10** (major, segment 69): “Proporção de saídas” introduces transaction outputs as the unit in a label that refers only to amounts. It also adds technical jargon that the English label does not require.  
  Proposed fix: Quanto a proporção de valores redondos em dólares ficou acima do esperado
- **F11** (major, segment 368): “O registro não permite saber qual” can point back to the currency rather than to the two possible sources of the choice. The limitation here is that the record cannot distinguish between the sender and the software.  
  Proposed fix: O registro não permite distinguir entre essas duas possibilidades: a escolha por quem enviou ou pelo software.

## Minimal-diff review, 2026-12-29

Segments [103] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 103 is faithful enough to publish as a labelled translation.

None.

## Minimal-diff review, 2027-01-01

Segments [107, 380, 381] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The Portuguese version of the linked study title in segment 107 omits the period covered by the finding. Segments 380 and 381 need no changes.

- **F12** (critical, segment 107): The bracketed translation starts with “As moedas grandes de bitcoin foram gastas” and omits “In 2014–25”. The years remain in the English link but are missing from the Portuguese statement of the finding.  
  Proposed fix: Replace only the bracketed translation with “[Em 2014–25, as moedas de bitcoin de maior valor foram gastas com mais frequência, mas a diferença diminuiu mais recentemente]”.

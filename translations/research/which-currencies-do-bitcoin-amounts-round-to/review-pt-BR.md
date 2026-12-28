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

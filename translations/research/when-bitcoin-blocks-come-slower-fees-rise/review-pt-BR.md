# Translation review: /pt/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `cc880ee700bbe89723e4b7a176ee96189c5876964ff7944469ad630ed5230e48`; 14609 tokens in, 6156 out; about $0.09.

Segments reviewed this round: [1, 2, 16, 25, 26, 28, 30, 31, 33, 136, 141, 164, 197, 217, 235, 271, 276] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The title and description need to preserve the comparison with slower block arrivals, and the description and methods need to state the study’s limitations and unresolved result explicitly.

## Findings

- **F1** (major, segment 1): “As taxas subiram?” drops “when it did.” The headline asks whether fees went up at all, rather than whether they went up when Bitcoin ran slowly.  
  Proposed fix: Às vezes, a rede Bitcoin ficou lenta. As taxas subiram nessas ocasiões?
- **F2** (critical, segment 2): “Taxa por espaço de bloco” omits Bitcoin and the per-unit basis of the measure. “Blocos (lotes) mais lentos” neither explains that blocks are batches of transactions nor makes clear that it was their arrival that slowed. “Mais no barato” does not identify the cheapest block space as the part of the market with the largest changes.  
  Proposed fix: Em 2016–2024, as taxas do Bitcoin por unidade de espaço nos blocos subiram quando os lotes de transações (blocos) chegaram mais devagar e caíram quando chegaram mais depressa. As variações foram maiores no espaço mais barato dos blocos.
- **F3** (critical, segment 2): “Blocos cheios e mineradores: em aberto” drops “big” and does not say what remains unsettled: whether full blocks or large miners mattered.  
  Proposed fix: Não está estabelecido se blocos cheios ou grandes mineradores tiveram influência.
- **F4** (major, segment 164): “Calculados sobre o peso do bloco” does not clearly say that the fee-rate percentiles are weighted by how much of the block’s weight each transaction accounts for. It can be read as a calculation using the block’s total weight.  
  Proposed fix: ponderados pelo peso das transações do bloco
- **F5** (major, segment 164): “Seu horário” can mean only the time of day, whereas “its time” here is the block’s recorded date and time.  
  Proposed fix: a data e a hora do bloco
- **F6** (major, segment 197): “Esta não é uma primeira estimativa” can be read as saying the estimate is not preliminary. In context, the English is disclaiming priority: the relationship had been estimated before.  
  Proposed fix: Esta não é a primeira estimativa da relação entre a oferta de blocos e as taxas.
- **F7** (major, segment 217): “Pessoas querem entrar nos próximos blocos” reads as though people themselves enter blocks. The English uses shorthand for people wanting their transactions included.  
  Proposed fix: Assim, a taxa por byte é um preço, definido por quantas pessoas querem que suas transações sejam incluídas nos próximos blocos e por quanto espaço esses blocos oferecem.
- **F8** (critical, segment 276): “Nosso teste de concentração não resolveu essa questão” can refer to the broader question of distinguishing the explanations, even if the concentration test itself had a clear result. The English explicitly says the result of that test was unresolved.  
  Proposed fix: O resultado do nosso teste de concentração ficou em aberto

## Could not verify

- Segment 136: The supplied English does not define the quantity behind “relative-fullness intervals,” so I could not verify whether “diferença relativa por ocupação” correctly identifies it as a relative difference.

# Translation review: /pt/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `25d7c262a7a0a99f6f9ea534ef85b032ede858d93d73506a5523838797bfed23`; 12743 tokens in, 3611 out; about $0.06.

Segments reviewed this round: [1, 2, 164, 197, 217, 276] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The search description needs to state the finding and its limitation in terms that make sense on their own. Two passages also need to make clearer how the evidence is interpreted.

## Findings

- **F1** (critical, segment 2): “taxa do Bitcoin por espaço” does not clearly say the fees were measured per unit of space, and “blocos (lotes) mais lentos” can describe slower blocks rather than blocks arriving less frequently. “Mais no barato” does not identify the cheapest block space as the category with the largest changes. “Blocos cheios, grandes mineradores: em aberto” names the two factors without saying what remains unsettled: whether they mattered to the relationship.  
  Proposed fix: Em 2016–2024, as taxas do Bitcoin por unidade de espaço subiram quando os lotes de transações (blocos) chegaram mais devagar e caíram quando chegaram mais rápido. As maiores variações ocorreram no espaço mais barato. Não ficou estabelecido se blocos cheios ou grandes mineradores influenciaram essa relação.
- **F2** (major, segment 197): “lido ao contrário” does not clearly convey that the fee response is obtained by taking the reciprocal of the elasticity. It can sound like an instruction to reverse the direction of the claim rather than to express the relationship in reciprocal terms.  
  Proposed fix: tomando o inverso dessa elasticidade, obtém-se uma resposta das taxas de cerca de 1,4–2,5% para cada 1% de mudança na capacidade.
- **F3** (major, segment 276): “os blocos ficam parcialmente vazios” describes only how full the blocks are. The English identifies the evidence to look for as block space being left unused while transactions are waiting, without claiming it was left unused deliberately.  
  Proposed fix: quando parte do espaço dos blocos é deixada sem uso enquanto há transações em espera

## Could not verify

- Whether the glossary-required explanations of “sats” and “coinbase” appear at their first occurrence on the page, because the intervening segments were not supplied.

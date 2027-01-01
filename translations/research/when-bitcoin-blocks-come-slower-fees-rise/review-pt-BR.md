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

## Minimal-diff review, 2026-12-28

Segments [2, 3, 10, 13, 14, 15, 17, 21, 23, 24, 26, 27, 28, 31, 32, 33, 35, 38, 40, 44, 48, 53, 68, 79, 87, 117, 118, 119, 120, 121, 122, 123, 124, 125, 133, 143, 166, 174, 214, 230, 232, 239, 241, 243, 249, 250, 251, 257, 278, 283, 284] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The search description obscures what remained unresolved, two follow-up questions change what was measured, and several chart labels can be misread.

- **F4** (critical, segment 2): “Em aberto: blocos cheios, grandes grupos” drops the question of whether those factors made a difference and does not identify the groups as miners. “Com blocos mais lentos” does not clearly refer to how often blocks arrived, and “as baixas” leaves the standalone reader to infer that it means low fees.  
  Proposed fix: De 2016 a 2024, as taxas do Bitcoin tenderam a ser mais altas quando os blocos chegavam mais devagar, e as taxas mais baixas foram as que mais subiram em termos percentuais. Não está estabelecido se blocos cheios ou grandes grupos de mineradores fizeram diferença.
- **F5** (major, segment 23): “A taxa mediana” introduces a statistical term in a standalone chart title where “mid-range fee” describes the middle of the fee range in plain language.  
  Proposed fix: A taxa típica do Bitcoin foi cerca de 36% mais alta com 10% menos lotes de transações por dia
- **F6** (major, segment 26): “Corte de 10%” can read as a 10% reduction rather than the mark separating the cheapest part of the block.  
  Proposed fix: Taxa no limite da faixa mais barata (marca de 10%)
- **F7** (major, segment 28): “Corte de 90%” can read as a 90% reduction rather than the mark separating the most expensive part of the block.  
  Proposed fix: Taxa no limite da faixa mais cara (marca de 90%)
- **F8** (major, segment 31): “Corte de 10%” can read as a 10% reduction rather than the mark separating the cheapest part of the block.  
  Proposed fix: Taxa no limite da faixa mais barata (marca de 10%)
- **F9** (major, segment 33): “Corte de 90%” can read as a 90% reduction rather than the mark separating the most expensive part of the block.  
  Proposed fix: Taxa no limite da faixa mais cara (marca de 90%)
- **F10** (major, segment 40): “Corte de 10%” can read as a 10% reduction rather than the mark separating the cheapest part of the block.  
  Proposed fix: Taxa no limite da faixa mais barata (marca de 10%)
- **F11** (major, segment 44): “Corte de 90%” can read as a 90% reduction rather than the mark separating the most expensive part of the block.  
  Proposed fix: Taxa no limite da faixa mais cara (marca de 90%)
- **F12** (major, segment 121): “(Não testadas)” adds an evidentiary qualification to the attribute label. The English gives that qualification in the visible heading [122], not in this label.  
  Proposed fix: Possíveis conexões
- **F13** (critical, segment 124): “Quando as taxas estavam perto do nível mais baixo” changes fee rates to unspecified fees, obscuring which measure defines the low-fee periods in the question.  
  Proposed fix: quando as taxas por byte estavam perto do nível mais baixo
- **F14** (critical, segment 124): “Ao longo de mais de uma década” replaces the cited title’s exact 2014–25 period with a vague duration.  
  Proposed fix: [Em 2014–25, as moedas grandes de bitcoin foram gastas com mais frequência, mas a diferença foi menor no período mais recente]
- **F15** (critical, segment 125): “As moedas com menos de 0,01 BTC” changes the object of the question and attaches the threshold to coins rather than transaction outputs.  
  Proposed fix: As saídas com menos de 0,01 BTC
- **F16** (critical, segment 125): “Quando as taxas estavam mais baixas” replaces fee rates with unspecified fees and can refer to periods with lower fees generally, rather than the periods with the lowest fee rates.  
  Proposed fix: nos períodos de duas semanas em que as taxas por byte estavam nos níveis mais baixos
- **F17** (major, segment 239): “Retirar cada ano [...] ainda deixou as taxas por byte mais altas” can read as if dropping a year made the fees higher. The English says the estimated relationship persisted when each year was omitted in turn.  
  Proposed fix: Mesmo quando excluímos da análise, um por vez, cada ano de 2016 a 2024, as estimativas ainda indicaram taxas por byte mais altas quando os blocos chegavam mais devagar; isso verifica a estimativa combinada e não é uma estimativa para cada ano.
- **F18** (major, segment 241): “A ponta barata foi a que mais se moveu” is a literal calque that obscures the heading’s subject: the rates at the low end changed the most in percentage terms.  
  Proposed fix: As taxas mais baixas foram as que mais variaram em termos percentuais
- **F19** (critical, segment 278): “Um piso limitava a resposta das taxas” changes the first limitation from whether a floor constrained fee levels at all to whether it constrained their response to block pace. The English treats those as separate questions.  
  Proposed fix: Nenhuma das contagens mostra que, sem um piso, as taxas teriam sido mais baixas.

## Minimal-diff review, 2027-01-01

Segments [121, 125, 294, 295] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 125 leaves out the period covered by the cited finding and does not clearly identify the group of bitcoin coins in the question.

- **F20** (major, segment 125): “As moedas menores” can mean smaller coins in general rather than “the smallest coins.” The question also does not identify them as bitcoin coins when read on its own.  
  Proposed fix: As menores moedas de bitcoin são movimentadas com mais frequência nos períodos em que as taxas por byte são mais baixas?
- **F21** (critical, segment 125): The bracketed title omits “In 2014–25,” leaving the finding undated. “Nos últimos anos” also makes “lately” more specific than the English does.  
  Proposed fix: [Em 2014–25, as moedas grandes de bitcoin foram gastas com mais frequência, mas a diferença foi menor na parte mais recente do período]

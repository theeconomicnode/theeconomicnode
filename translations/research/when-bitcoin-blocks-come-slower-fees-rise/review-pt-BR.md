# Translation review: /pt/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2dc921d48e65847c2c40c65a1185b284245b536b9c8003b7963cdad855dab79f`; 17515 tokens in, 7044 out; about $0.11.

Segments reviewed this round: [1, 2, 4, 10, 16, 23, 25, 26, 28, 30, 31, 33, 87, 88, 96, 116, 136, 141, 152, 158, 164, 165, 197, 217, 221, 223, 234, 235, 237, 239, 254, 271, 274, 276, 299] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description does not clearly state what was measured or compared, several chart labels add a meaning the English does not specify, and some methods passages change the scope or strength of the claims.

## Findings

- **F1** (major, segment 1): In a standalone headline, “Bitcoin às vezes andou devagar” can sound like a comment on Bitcoin’s market performance rather than the speed of the network. “Nessas fases” also suggests distinct phases rather than occasions when the network ran slowly.  
  Proposed fix: Às vezes, a rede Bitcoin funcionou mais devagar. As taxas subiram nesses momentos?
- **F2** (critical, segment 2): “Por espaço” does not identify a rate per unit of block space. “Com menos blocos (lotes) e caiu com mais” replaces the comparison of arrival speeds with unspecified counts and omits that the blocks are batches of transactions. “Mais no barato” leaves the reader guessing what was cheapest and where the largest changes occurred.  
  Proposed fix: No período de 2016–2024, as taxas do Bitcoin por unidade de espaço nos blocos subiram quando os lotes de transações (blocos) chegaram mais devagar e caíram quando chegaram mais rápido. As maiores variações ocorreram no espaço mais barato. Não ficou estabelecido se blocos cheios ou grandes mineradores tiveram influência.
- **F3** (major, segment 16): “Este estudo não sabe dizer” attributes a lack of knowledge to the study instead of stating the limit of what it can determine.  
  Proposed fix: Este estudo não permite dizer se algum minerador fez isso.
- **F4** (major, segment 25): “No meio do mercado, onde se mede a taxa por byte típica” makes the middle bar sound like a market segment in which a separate measurement was taken. The English identifies the middle value itself as the typical fee rate.  
  Proposed fix: No meio, para a taxa por byte típica, +36% (21% a 46%);
- **F5** (major, segment 26): “Do espaço do bloco” makes the label sound like a tenth of a block’s space rather than the low end of the fee-rate ranking.  
  Proposed fix: 10% com as menores taxas por byte
- **F6** (major, segment 28): “Do espaço do bloco” makes the label sound like a tenth of a block’s space rather than the high end of the fee-rate ranking.  
  Proposed fix: 10% com as maiores taxas por byte
- **F7** (major, segment 30): “No meio do mercado, onde se mede a taxa por byte típica” makes the middle bar sound like a market segment in which a separate measurement was taken. The English identifies the middle value itself as the typical fee rate.  
  Proposed fix: No meio, para a taxa por byte típica, +36% (21% a 46%);
- **F8** (major, segment 31): “Do espaço do bloco” makes the label sound like a tenth of a block’s space rather than the low end of the fee-rate ranking.  
  Proposed fix: 10% com as menores taxas por byte
- **F9** (major, segment 33): “Do espaço do bloco” makes the label sound like a tenth of a block’s space rather than the high end of the fee-rate ranking.  
  Proposed fix: 10% com as maiores taxas por byte
- **F10** (critical, segment 136): “Não um teste conclusivo garantido” leaves it unclear whether the test itself is not guaranteed or whether its result may not be conclusive. The English makes the latter qualification.  
  Proposed fix: O único teste fora da amostra é a verificação planejada para 2027. Não há garantia de que ela seja conclusiva: um ano dá cerca de 26 pares, bem menos do que estes 241.
- **F11** (major, segment 141): “Transações em lote das exchanges” can mean sending multiple transactions together rather than combining payments into one transaction. “Demanda de serviços” can mean demand from the services rather than demand for them, and “aumento de taxa” can mean a general increase in fees rather than fee-bumping on a transaction already sent.  
  Proposed fix: pagamentos em lote pelas exchanges (vários pagamentos numa só transação) e demanda por serviços, aumento da taxa associada a uma transação já enviada e seleção de pacotes
- **F12** (major, segment 141): “Quantidade de espaço disponível em um bloco” can mean the space left free rather than how much the block can hold. “Algumas delas” can refer only to the immediately preceding protocol changes, whereas the English qualification applies to the whole list of alternatives.  
  Proposed fix: podem alterar a composição das taxas por byte das transações confirmadas ou quanto cabe em um bloco. Para algumas dessas alternativas, o efeito pode ocorrer sobretudo na faixa mais barata.
- **F13** (major, segment 164): “Um centésimo de milionésimo de bitcoin” gives the right value but makes the unit harder to parse and does not use the required glossary definition.  
  Proposed fix: um sat é um cem milionésimo de um bitcoin
- **F14** (critical, segment 197): “Tem magnitude de 2,9” adds an absolute-value qualification where the English directly reports a slope of 2.9. “Para a taxa por byte mediana” also resolves the English phrase “median slope” to a specific interpretation rather than preserving it.  
  Proposed fix: Nossa inclinação mediana é de 2,9, acima dessa faixa (seu inverso, cerca de 0,35, é aritmética, não uma elasticidade da demanda identificada)
- **F15** (critical, segment 197): “Com dados diários” attaches the daily frequency to the input data in general. In the English, it describes the fee rates being estimated.  
  Proposed fix: estimam as taxas por unidade de espaço, medidas diariamente, em função do congestionamento, do preço e da adoção do SegWit em 2016–2021
- **F16** (major, segment 217): “Um centésimo de milionésimo de bitcoin” gives the right value but makes the unit harder to parse and does not use the required glossary definition.  
  Proposed fix: um sat é um cem milionésimo de um bitcoin
- **F17** (major, segment 235): “Empurradas para fora” and “das que permanecem” can suggest that transactions were removed after inclusion. The hypothesis is that the lowest offers may be the first to miss out on inclusion, changing the fee rates of the transactions that get in.  
  Proposed fix: Uma possibilidade: quando há pouco espaço, as transações que oferecem menos podem ser as primeiras a ficar de fora, o que eleva a taxa por byte das que entram no bloco, mesmo que ninguém mude seu lance.
- **F18** (major, segment 235): “Transações em lote feitas por serviços” can mean services sending batches of separate transactions. The alternative in the English is payment batching by services.  
  Proposed fix: os pagamentos em lote feitos por serviços (vários pagamentos numa só transação)
- **F19** (major, segment 271): “Os pontos pendem do canto inferior esquerdo para o superior direito” is a literal rendering that does not clearly describe the overall upward pattern of the dots.  
  Proposed fix: Os pontos tendem a se distribuir da parte inferior esquerda para a parte superior direita: taxas mais altas acompanharam a chegada menos frequente de blocos.
- **F20** (major, segment 276): “Evidências sobre duas questões” drops the explicit signal in “such as” that the two kinds of evidence are examples. “Nosso teste de concentração ficou em aberto” can also suggest that the test was left unfinished rather than that it did not settle the question.  
  Proposed fix: Distinguir essas leituras poderia se apoiar, por exemplo, em evidências de que as taxas sobem ou não quando há transações em espera e os blocos ficam parcialmente vazios (o que este estudo não testou), e de que o efeito aumenta ou não com a concentração dos pools. Nosso teste de concentração não resolveu essa questão,

## Could not verify

- Whether the required loanword glosses appear at their first use on the full page, because the intervening segments were not supplied.
- Whether “Análises de sensibilidade” in segment 234 exactly matches the destination heading, because that heading was not supplied.

# Translation review: /pt/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `4dbd51d1c6079d73437b3fe7ae40ad6283535aabb20f5fe629b52b03ca86aca5`; 26030 tokens in, 8034 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs to restore the scope of the summary, make clear that the main estimate pools data across periods, and preserve the safeguards and limitations that govern how the results should be read.

## Findings

- **F1** (major, segment 2): The standalone description omits “Bitcoin” and shortens “pool concentration” to “concentração,” leaving readers without the object of the concentration measure.  
  Proposed fix: De 2016 a 2024, as taxas por byte do Bitcoin subiram quando os blocos chegaram mais devagar e caíram quando chegaram mais rápido, com as maiores variações na faixa das menores taxas. Ocupação dos blocos e concentração dos pools de mineração: em aberto.
- **F2** (major, segment 45): “Os pontos descem” makes the scatter sound more orderly than “Dots lean,” which describes an overall tendency, not a descent followed by the individual points.  
  Proposed fix: A nuvem de pontos tende a descer do canto superior esquerdo para o canto inferior direito: blocos mais lentos vieram junto com taxas mais altas.
- **F3** (major, segment 65): “As regras do teste final” puts “final” on the test rather than the rules, and “conferiu essas regras na mesma história” obscures that the final rules were applied to the same historical data already explored.  
  Proposed fix: Já tínhamos explorado os dados desses mesmos anos antes de definir a versão final das regras do teste. Na execução final, aplicamos essas regras aos mesmos dados históricos; não foi um teste independente com dados ainda não examinados.
- **F4** (major, segment 86): “Resultado plano” is an opaque calque for the near-zero estimated response. It makes the limitation about what the fee floor may have caused harder to understand.  
  Proposed fix: Isso não mostra que as taxas não poderiam responder, nem que o piso tenha causado a resposta estimada próxima de zero.
- **F5** (major, segment 88): “Qual pool encontrou um bloco vem de rótulos” does not clearly distinguish who actually found the block from how the study attributes the block to a pool. The authors infer the attribution from self-reported labels.  
  Proposed fix: Para identificar o pool que encontrou um bloco, usamos rótulos escritos pelos próprios pools. Alguns blocos não trazem nenhum rótulo; delimitamos essa incerteza em vez de adivinhar.
- **F6** (critical, segment 96): “Apontava respostas” reads as if the exploration identified answers. “Pointed to answers” says the exploration suggested answers that the final test did not establish.  
  Proposed fix: Nossa exploração inicial sugeria possíveis respostas para as questões de ocupação e concentração; o teste final não estabeleceu nenhuma delas.
- **F7** (major, segment 97): “Mede a relação entre oferta e taxas em cada período” reads as if the study estimated a separate relationship for each two-week period. “Over every two-week period” describes the coverage of the data used to estimate the relationship.  
  Proposed fix: Este estudo mede a relação entre oferta e taxas com dados de todos os períodos de duas semanas de 2016 a 2024, em três pontos do mercado de taxas,
- **F8** (critical, segment 116): In “seu próprio script de execução e regras definidas antes”, the feminine “definidas” makes the timing safeguard apply only to the rules. The runner is also to be set before those periods are examined, as segment 136 makes explicit.  
  Proposed fix: Um teste com dados dos períodos de 2027, com script de execução próprio e regras, ambos definidos antes que esses períodos sejam examinados, será publicado como uma nova versão datada. Esta versão será mantida.
- **F9** (major, segment 133): “Análise congelada na mesma história” makes “na mesma história” sound like it describes when the analysis was frozen. “Same-history” describes the data used: the historical data already examined during exploration.  
  Proposed fix: Foi uma única análise congelada (P020), feita com os mesmos dados históricos já explorados, sem teste às cegas nem confirmação com dados reservados: todos os blocos tinham sido examinados na exploração.
- **F10** (major, segment 137): “Depois de as sessões 1–3 terem sido vistas” sounds like watching the sessions. The timing disclosure concerns what the researchers had already seen in the exploration before setting the thresholds.  
  Proposed fix: Os limiares de materialidade (−0,5 para H1; 25% da inclinação para H2 e H3) foram definidos depois de examinados os resultados das sessões de exploração 1–3.
- **F11** (major, segment 141): “Agrupamento de operações por corretoras” can be read as grouping trades or orders. “Exchange batching” refers here to combining payments in a single on-chain transaction.  
  Proposed fix: agrupamento de pagamentos em uma mesma transação por corretoras
- **F12** (major, segment 141): “Aumento de taxas” reads as a general rise in fees. “Fee-bumping” is the specific practice of raising the fee offer for a transaction that is already pending.  
  Proposed fix: aumento da taxa oferecida para transações pendentes (fee-bumping) e seleção de pacotes
- **F13** (critical, segment 179): “Determinado pela demanda” makes demand sound like it determines used block weight outright. “Driven by demand” says the measure is influenced by demand, which is why it was excluded as a measure of supply.  
  Proposed fix: <b>Excluído da interpretação:</b> o peso de bloco usado por dia como medida de oferta (por refletir a demanda, não é informativo como medida de oferta), registrado na exploração.
- **F14** (major, segment 181): “Medida em cada período de dificuldade de nove anos” suggests a separate slope for each period. The English describes one median fee-rate slope estimated using data spanning nine years of difficulty periods.  
  Proposed fix: Nossa inclinação da mediana de 2,9 (equivalente a uma elasticidade de cerca de 0,35) é mais acentuada que essa faixa. Foi estimada com dados de todos os períodos de dificuldade ao longo de nove anos, em vez de apenas dois episódios, e com medições separadas para as pontas barata e cara.
- **F15** (major, segment 181): “Esta não é uma primeira estimativa” can mean that the estimate is not preliminary. The English is disclaiming priority: the supply–fee relationship has been estimated before.  
  Proposed fix: Esta não é a primeira estimativa da relação entre oferta e taxas.
- **F16** (major, segment 182): “Mede a relação entre oferta e taxas em cada período” again suggests a separate estimate for each two-week period, rather than a relationship estimated using data spanning those periods.  
  Proposed fix: Este estudo mede a relação entre oferta e taxas com dados de todos os períodos de duas semanas de 2016 a 2024, em três pontos do mercado de taxas,

## Could not verify

- Segment 86: The English does not explicitly state the unit of the approximate −1 to +1 range. The translation preserves that omission.

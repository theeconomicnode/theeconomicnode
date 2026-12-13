# Translation review: /pt/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `2df70bb4461ecbe33d34cab312318711def3b1d7d0a76e3dedd1a8637ee1d287`; 6556 tokens in, 5242 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve the scope of the description, the eligibility rule, and the distinction between outputs valued in dollars and payments made in dollars.

## Findings

- **F1** (major, segment 2): “Como distorcem as medidas e como as tratamos” omits both “Bitcoin” and “our studies.” The feminine pronoun “as” also points to the measures rather than to the patterns the studies handle.  
  Proposed fix: Por que as saídas na cadeia não são pagamentos: troco, agrupamento em lotes, consolidação e autotransferências; como esses padrões distorcem as métricas do Bitcoin e como nossos estudos os tratam.
- **F2** (critical, segment 5): “Onde outros diriam” means “where others would say,” strengthening the source’s “where others might say.”  
  Proposed fix: em contextos em que outros talvez dissessem "pagamentos" ou "pessoas"
- **F3** (major, segment 11): “Uma moeda de 100.000 sats” can be read as a coin denomination. The example uses one existing unspent output worth 100,000 sats as the input.  
  Proposed fix: Para pagar 30.000 sats usando uma saída não gasta de 100.000 sats
- **F4** (major, segment 13): “Muitas moedas pequenas” can suggest small denominations or different currencies. Consolidation here combines multiple low-value unspent outputs into one output of greater value.  
  Proposed fix: Uma carteira com muitas saídas não gastas de baixo valor pode reuni-las em uma única saída de valor maior, normalmente quando as taxas estão baixas.
- **F5** (critical, segment 17): “Saída de dados” does not clearly identify the excluded output type: an output intended to carry data. That distinction determines which outputs enter the table.  
  Proposed fix: (1.000 sats ou mais, que não seja uma saída destinada a carregar dados nem esteja em uma transação coinbase)
- **F6** (major, segment 24): “Calculada como média de todas as saídas” can be read as averaging the output amounts themselves. The English applies to any measure averaged across the full set of outputs.  
  Proposed fix: Qualquer medida cuja média seja calculada considerando todas as saídas mistura esses grupos
- **F7** (critical, segment 24): “Saídas em dólares redondos” can suggest that the outputs are denominated in dollars. The observation is about Bitcoin outputs whose value is round when expressed in dollars.  
  Proposed fix: Um aumento nas "saídas com valor redondo em dólares"
- **F8** (major, segment 25): “Todos os tamanhos em dólares” obscures what the comparison pools: all ranges of output value expressed in dollars.  
  Proposed fix: considerando todas as faixas de valor em dólares
- **F9** (major, segment 26): “O formato estreita a mistura” is a literal rendering that leaves unclear what is narrowed. The structural classification restricts the mix of operations within a group without identifying any individual transaction’s purpose.  
  Proposed fix: O formato restringe a variedade de operações em cada grupo. Não identifica a finalidade da transação.
- **F10** (critical, segment 29): “Tanto a participação em dólares quanto a participação em bitcoin” presents both shares together where the English says either share may shift. It also leaves the shares open to being read as currency shares rather than proportions of outputs with round values.  
  Proposed fix: e diz claramente que o troco pode alterar a proporção de saídas com valores redondos em dólares ou a proporção de saídas com valores redondos em bitcoin, e que os dados não permitem separar o troco das demais saídas.
- **F11** (major, segment 37): “Faixa de tamanho em dólares” obscures the grouping variable in the data file: the range of each output’s monetary value in dollars, not its size as blockchain data.  
  Proposed fix: que conta as saídas por dia UTC, formato da transação e faixa de valor em dólares

## Could not verify

- The table’s data rows and the Python script body were not included in the supplied segments, so they could not be compared.

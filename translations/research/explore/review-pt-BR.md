# Translation review: /pt/research/explore/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-31; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d376ab81fa261bea0488cef456e44893d83a275038b3db6847596a0020ad858c`; 15608 tokens in, 8578 out; about $0.06.

## Verdict

Only after the fixes below. The translation changes what was compared in the repeated-amount finding, weakens the fee-rate comparison, and obscures what several of the studies measured.

## Findings

- **F1** (major, segment 26): “Segundo aquele estudo” means “according to that study” and introduces a claim. “From that study” labels the source of the material that follows.  
  Proposed fix: Daquele estudo:
- **F2** (major, segment 37): “Em um tamanho de passo” and “em um passo mais fino” do not tell a Brazilian reader what changes between the two comparisons: the spacing between values counted as round.  
  Proposed fix: Em 2025, com um determinado intervalo entre os valores considerados redondos em cada moeda, os valores redondos em dólares foram mais comuns do que os valores redondos em bitcoin. Com um intervalo menor, ocorreu o contrário.
- **F3** (major, segment 39): The first use of “gasto” lacks the required gloss. A reader can take it to mean bitcoin used for purchases rather than bitcoin moved on the network.  
  Proposed fix: O bitcoin é gasto (isto é, movimentado na rede, não necessariamente como pagamento) mais ou menos do que antes?
- **F4** (major, segment 40): The first use of “moedas pequenas de bitcoin” lacks the required gloss. The finding counts separate pieces of bitcoin, not whole bitcoins or different currencies.  
  Proposed fix: Replace “as moedas pequenas de bitcoin” with “as moedas de bitcoin de baixo valor (cada moeda é uma peça separada de bitcoin)”.
- **F5** (major, segment 55): In this question, “bloqueios” can suggest frozen or blocked funds rather than locks associated with keys.  
  Proposed fix: As moedas de bitcoin de maior valor têm travas com mais chaves?
- **F6** (critical, segment 56): “Sem outras moedas na mesma transação” can exclude coins created by the transaction as well as other coins spent in it. The English restricts the comparison to coins that were spent alone.  
  Proposed fix: Replace “entre as moedas gastas sem outras moedas na mesma transação” with “entre as moedas que foram as únicas gastas em suas respectivas transações”.
- **F7** (major, segment 57): “Proporção excessiva” suggests that the fees were higher than they should have been. The English asks about a disproportionate share, not whether that share was justified. “Arcou com” also makes the bitcoin sound like the payer.  
  Proposed fix: Uma parcela desproporcional das taxas foi atribuída ao bitcoin em pedaços pequenos?
- **F8** (critical, segment 62): “Os valores recebidos em ocasiões diferentes pelo mesmo endereço” includes any amounts received on separate occasions. The English finding concerns repeated amounts sent to that address.  
  Proposed fix: Entre os valores que se repetiram em envios para o mesmo endereço de Bitcoin, o valor em dólares se manteve apesar das oscilações de preço com mais frequência em 2024–26 do que em 2011–15, enquanto a quantidade de bitcoin se manteve com menos frequência.
- **F9** (critical, segment 65): “Cederam em taxas” is not in the submitted translation: the sentence ends at “uma proporção muito maior de seu valor” without stating that this proportion went to fees. That omits what the study measured.  
  Proposed fix: O estudo constata que as taxas representaram uma parcela muito maior do valor das transações pequenas.
- **F10** (major, segment 65): “Pagamentos pequenos terem saído do Bitcoin” can suggest that people stopped using bitcoin as a currency. The hypothesis is that small payments moved off the Bitcoin network.  
  Proposed fix: Replace “a de pagamentos pequenos terem saído do Bitcoin com a alta das taxas” with “a de que pagamentos de baixo valor tenham deixado de passar pela rede Bitcoin à medida que as taxas subiam”.
- **F11** (critical, segment 67): “Períodos de duas semanas em que as taxas por byte foram mais baixas” can mean periods with lower rates. The English specifies the periods with the lowest rates.  
  Proposed fix: As saídas de menos de 0,01 BTC são gastas com mais frequência nos períodos de duas semanas com as menores taxas por byte, levando em conta a idade das saídas?
- **F12** (critical, segment 69): “Gastos adicionais” normally means additional expenses in Brazilian Portuguese. Here the observation is an above-expected count of coins spent, not an increase in costs or in the amount spent.  
  Proposed fix: No Bitcoin, já se observou um número de moedas gastas acima do esperado cerca de uma hora, ou seis blocos, após a chegada dessas moedas. Quando seis blocos levam mais de uma hora, ainda se observa esse excesso? Ele aparece ao fim de seis blocos, ao fim de uma hora ou em nenhum desses dois momentos?
- **F13** (major, segment 70): “Valores quebrados” can mean amounts with cents. The comparison is with all non-round dollar amounts, which can include whole-dollar amounts.  
  Proposed fix: As moedas de bitcoin criadas com valores redondos em dólares são gastas em menos tempo do que as criadas com valores não redondos?
- **F14** (major, segment 71): “Cada taxa é repartida por valor” does not make clear that the value of each coin determines its proportional share of the fee. It can sound like the fees are grouped by value.  
  Proposed fix: Este estudo faz uma pergunta diferente: como as taxas se distribuem entre moedas de valores diferentes quando cada taxa é repartida proporcionalmente ao valor de cada moeda.
- **F15** (major, segment 72): “Um único preço fixo das taxas” can read as a flat fee rather than a fixed price used to calculate fees that vary with the space taken up by the signature.  
  Proposed fix: Replace “com um único preço fixo das taxas” with “com um único preço fixo para calcular as taxas”.
- **F16** (major, segment 72): “Com cada taxa repartida por valor” again leaves the allocation rule unclear: each fee is split in proportion to the values of the coins.  
  Proposed fix: Replace “com cada taxa repartida por valor” with “com cada taxa repartida proporcionalmente ao valor de cada moeda”.
- **F17** (major, segment 75): “Caíram em números redondos em dólares mais do que nos valores vizinhos” is an opaque calque and does not make clear that the study compares frequencies at round and neighboring amounts.  
  Proposed fix: Aquele estudo constata que valores individuais abaixo de US$ 10.000 coincidiram mais vezes com valores redondos em dólares do que com valores vizinhos.
- **F18** (major, segment 80): The first use of “na cadeia” lacks the required gloss. In the same question, “com pequenos valores em dólares” can sound like actual dollars moved on the chain rather than bitcoin amounts measured in dollars.  
  Proposed fix: Quando os blocos chegam devagar e as taxas são mais altas, a atividade na cadeia (a blockchain do Bitcoin) envolvendo valores baixos medidos em dólares é menor um ano depois do que era naquele momento?

## Could not verify

- In segment 56, “some may be hidden” does not specify whether it refers to locks or keys. The Portuguese chooses locks; the intended referent cannot be verified from the supplied text.
- The segment labels do not identify which entries marked “text” render as headings or are reused outside the map, so their interface context and reuse could not be verified.

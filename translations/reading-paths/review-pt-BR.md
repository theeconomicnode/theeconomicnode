# Translation review: /pt/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4852d303133b839bbbaa6619121d49b2bea9602f17793f8ddde8376249879411`; 15975 tokens in, 7042 out; about $0.05.

## Verdict

Only after the fixes below. The description and the introduction to coin movement weaken two limits on what the studies can observe or show. Several titles and summaries also need to distinguish individual bitcoin amounts from the price of bitcoin, and movement on the network from payment.

## Findings

- **F1** (critical, segment 2): «O que não mostram» says what the studies do not show, not what they cannot show. The standalone description also uses «gasto» without explaining that the studies count movement, not just payments.  
  Proposed fix: Primeira vez? Comece por uma pergunta simples sobre dinheiro, como «O bitcoin é gasto ou guardado?», e veja o que nossos estudos encontraram e o que não podem mostrar. Nos estudos, «gasto» quer dizer movimentado na rede, não necessariamente em um pagamento.
- **F2** (major, segment 8): At the first visible use of «gasto», there is no gloss to prevent readers from assuming the studies count only payments.  
  Proposed fix: <a href="#spent">O bitcoin é gasto ou guardado?</a> (Nos estudos, «gasto» quer dizer movimentado na rede, não necessariamente em um pagamento.)
- **F3** (major, segment 9): «Se aproveitar das regras» can mean simply benefiting from the rules. «Game» asks whether miners can manipulate how the rules work to their advantage.  
  Proposed fix: <a href="#miners">Os mineradores conseguem explorar brechas nas regras do Bitcoin?</a>
- **F4** (major, segment 10): «Valores registrados na rede do Bitcoin» drops the distinction between amounts expressed in bitcoin and the currency used to set them. «Divisa» can also suggest that only foreign currencies are in view.  
  Proposed fix: <a href="#dollars">Em que moeda são definidos os valores em bitcoin?</a>
- **F5** (critical, segment 19): «Não vemos pessoas» says that the researchers do not observe people, rather than that they cannot observe people in these data.  
  Proposed fix: Replace «Não vemos pessoas» with «Não podemos observar pessoas».
- **F6** (major, segment 19): «Só moedas» is the first visible use of «coin», but it does not explain that a coin is a separate piece of bitcoin of any size, not a whole bitcoin or a currency.  
  Proposed fix: Replace «só moedas: com que frequência elas se movem e qual é o tamanho delas» with «apenas moedas de bitcoin (porções separadas de bitcoin, de qualquer tamanho): com que frequência se movem e quanto bitcoin cada uma contém».
- **F7** (major, segment 24): In the standalone title, «No Bitcoin, as moedas grandes» names the network but does not clearly identify the coins themselves as individual pieces of bitcoin. The glossary requires «moedas de bitcoin» in titles.  
  Proposed fix: [Moedas grandes de bitcoin se movem mais rápido, mas a diferença diminuiu]
- **F8** (critical, segment 25): «Em relação ao valor mantido em cada grupo» can be read as normalizing by monetary value. The comparison is relative to the quantity of bitcoin in each group.  
  Proposed fix: Em relação à quantidade de bitcoin em cada grupo, o bitcoin em moedas grandes é gasto com muito mais frequência do que o bitcoin em moedas pequenas, mas a diferença diminuiu acentuadamente desde 2014–19.
- **F9** (major, segment 28): «O estoque total se move menos» introduces a supply-stock concept where the English describes movement of bitcoin in aggregate. The standalone title also needs «moedas de bitcoin», not bare «moedas pequenas».  
  Proposed fix: [Moedas pequenas de bitcoin se movem mais, e o bitcoin no total se move menos]
- **F10** (major, segment 30): «As moedas simplesmente envelheceram» presents ageing as something the coins do. The question is about a change in the measured age of the coins.  
  Proposed fix: <b>Por que está neste roteiro:</b> Examina com que frequência o bitcoin existente é gasto no total e pergunta se a idade das moedas simplesmente aumentou.
- **F11** (major, segment 32): «Em que divisa são definidos os valores registrados na rede do Bitcoin?» does not distinguish the unit used to set an amount from the bitcoin unit in which it is recorded.  
  Proposed fix: Em que moeda são definidos os valores em bitcoin?
- **F12** (major, segment 37): In the standalone title, «os valores do Bitcoin» can mean Bitcoin's market prices, rather than individual amounts recorded in bitcoin.  
  Proposed fix: [Em que moedas os valores registrados em bitcoin dão números redondos?]
- **F13** (critical, segment 38): «Os valores do Bitcoin abaixo de US$ 10.000» can make US$ 10,000 sound like a cutoff on the market price of bitcoin. Both dollar cutoffs and the count of 2.7 per 100 refer to individual recorded amounts.  
  Proposed fix: Entre os valores registrados em bitcoin equivalentes a menos de US$ 10.000, há cerca de 2,7 valores redondos em dólares americanos a mais a cada 100 do que se esperaria ao acaso. Esse excesso se concentra principalmente abaixo de US$ 3.000; o euro, o yuan, o iene e a libra deixam pouco ou nenhum vestígio.
- **F14** (major, segment 48): The repeated title again uses «estoque total» for aggregate bitcoin movement and bare «moedas pequenas» for individual bitcoin coins.  
  Proposed fix: [Moedas pequenas de bitcoin se movem mais, e o bitcoin no total se move menos]
- **F15** (major, segment 49): «Cada gasto paga uma taxa» reads as if each purchase incurs a fee. The English refers to an on-chain spend, whether or not it is a payment.  
  Proposed fix: <b>Por que está neste roteiro:</b> Mostra com que frequência as moedas pequenas são gastas. Cada vez que uma moeda é gasta, há uma taxa, mas este estudo não mede taxas.
- **F16** (major, segment 52): «Se aproveitar das regras» can mean simply benefiting from them, rather than gaming them.  
  Proposed fix: Os mineradores conseguem explorar brechas nas regras do Bitcoin?

## Could not verify

- Whether the Portuguese tooltips in segments 13–15 replace the English title attributes shown in segment 12 on the rendered page.
- Whether the bracketed study titles and quoted section labels match the published Portuguese versions on the linked pages.

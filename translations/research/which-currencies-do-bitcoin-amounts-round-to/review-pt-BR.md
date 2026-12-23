# Translation review: /pt/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `54c6f03163eccdba4323475294cb8da01fbe6d6ea52b3f49b0fe7656551f1113`; 23908 tokens in, 8906 out; about $0.14.

Segments reviewed this round: [1, 2, 4, 7, 12, 15, 16, 17, 23, 27, 33, 39, 46, 52, 56, 61, 66, 76, 80, 102, 106, 120, 126, 127, 130, 131, 133, 136, 145, 150, 154, 160, 186, 297, 301, 303, 304, 305, 307, 318, 329, 344, 347, 348, 349, 364, 365, 366, 368, 370, 371, 392, 403, 414] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The title drops the dollar comparison, and several passages could misstate what was counted, how the comparison was made, or what the evidence supports.

## Findings

- **F1** (major, segment 1): “Números redondos” omits “dollar figures.” In the standalone title, US$ 50 can read as just one example of roundness in any currency rather than an example of the dollar comparison the study makes.  
  Proposed fix: Valores em Bitcoin coincidem com números redondos em dólares, como US$ 50?
- **F2** (major, segment 106): “Não necessariamente pagas” describes the coins as paid or unpaid rather than explaining that moving them need not constitute a payment. In the cited title, “são gastas mais” can mean that a greater quantity is spent rather than that the coins are spent more often.  
  Proposed fix: Moedas (peças separadas de bitcoin) criadas em valores redondos em dólares são gastas (movidas, sem que isso implique necessariamente um pagamento) mais cedo do que moedas criadas em valores não redondos em dólares? <span class="muted">Com <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins are spent more, but the gap shrank</a> [Moedas de bitcoin de maior valor são gastas com mais frequência, mas a diferença diminuiu].</span>
- **F3** (critical, segment 120): “Excluindo o piso de 1.000 sats” can mean discarding the cutoff or excluding outputs exactly at 1,000 sats. The cutoff is inclusive: it is the part of the bands below 1,000 sats that is excluded from the usable widths.  
  Proposed fix: contagem esperada na banda próxima = contagem nas bandas de fundo × razão entre as larguras utilizáveis, descontando a parte das bandas abaixo de 1.000 sats e, para as moedas que não são o dólar, as zonas a até 5% de um valor redondo em dólares (as saídas cujo valor é múltiplo de 0,001 BTC também são retiradas do conjunto dessas moedas).
- **F4** (major, segment 120): “Acima delas e do piso” adds an explanation not present in “meets it” and appears to compare the euro estimate to the invented exchange rates themselves, rather than to the results obtained with those rates. It also makes the minimum sound like a strict greater-than requirement.  
  Proposed fix: Secundário, descritivo (2.000 sorteios cada): para cada moeda, por período (2020–22, 2023–26) e faixa de tamanho, comparação com os resultados obtidos com 16 taxas de câmbio inventadas que acompanham a taxa real, com um piso de 0,1 ponto percentual; o euro abaixo de US$ 10 mil em 2023–26 atende ao critério (0,19 ponto, intervalo de 95% de 0,12 a 0,27); nenhuma outra célula atende ao critério; o resultado do euro em 2020–22 não é interpretado porque o método deixa ali um artefato conhecido.
- **F5** (major, segment 127): “Nova execução de atualidade do protocolo” does not clearly say that the analysis was rerun on more recent data under the existing protocol. It can sound like an update to the protocol itself.  
  Proposed fix: Atualização datada, 14 de dezembro de 2026: a análise foi repetida, conforme previsto no protocolo, para incluir dados mais recentes, com o mesmo código congelado e as mesmas regras, alterando apenas a data final para 13 de dezembro de 2026 (2.539 dias). Os resultados foram H1: 2,72; H2: 2,47; e H3: 2,76 pontos;
- **F6** (critical, segment 130): “Do total de saídas” can be read as including every output under US$ 10.000. The reported percentage-point excess uses eligible outputs as its denominator.  
  Proposed fix: Abaixo de US$ 10.000, de 2020 a novembro de 2026, o excesso de saídas com valores redondos em dólares, em relação ao total de saídas elegíveis, foi de 2,72 pontos percentuais (intervalo de 95% de 2,57 a 2,88).
- **F7** (major, segment 297): “O yuan ... é de 0,154 ponto” and “A libra ... é de −0,095 ponto” make the currencies, rather than the estimated excesses, the quantities measured in points. “Nenhum detectado” can then be read as no excess detected, although the yuan estimate was positive and the study did not identify a pattern under its three-part rule.  
  Proposed fix: Para o yuan, abaixo de US$ 10.000 em 2023–26, o excesso estimado é de 0,154 ponto, com intervalo de 0,053 a 0,264, acima de zero. Ainda assim, 3 dos 16 placebos tiveram resultado igual ou maior (faixa dos placebos de −0,262 a 0,394), por isso a classificação é “nenhum padrão detectado”. Para a libra, abaixo de US$ 10.000 em 2023–26, o excesso estimado é de −0,095 ponto, com intervalo de −0,169 a −0,019, inteiramente abaixo de zero, e todos os 16 placebos tiveram resultados maiores: houve menos valores redondos em libras do que os valores vizinhos preveem.
- **F8** (major, segment 329): “A moeda era conhecida pela corretora” reads as though the exchange knew the currency. The English says the currency could be identified from the exchange where the trade took place.  
  Proposed fix: de modo que era possível identificar a moeda a partir da corretora em que a negociação ocorreu.
- **F9** (critical, segment 364): In “cerca de 2,6 em cada 100 caíram em um valor redondo em dólares a mais do que o acaso poria ali,” the placement of “a mais” makes 2,6 in 100 sound like the overall count of round-dollar amounts. It is the excess above the expected count.  
  Proposed fix: 2,57% significa que, de cada 100 valores abaixo de US$ 10.000, cerca de 2,6 a mais do que seria esperado pelo acaso coincidiram com números redondos em dólares.
- **F10** (critical, segment 366): “Superam o acaso em todos os anos” reads as a general rule rather than a finding for the years studied. “Foram redondos além do que o acaso daria” also obscures that each dot shows a difference in proportions, not a degree of roundness or a separately identified set of amounts.  
  Proposed fix: <b>Os valores redondos em dólares foram mais frequentes do que o esperado pelo acaso em todos os anos analisados.</b> Cada ponto mostra, para um ano, a diferença entre a proporção observada de valores redondos e a proporção esperada pelo acaso.
- **F11** (major, segment 371): “Variariam junto com os padrões” can refer to patterns in the amounts rather than to wallet defaults. The limitation is that wallets with different default currencies would also differ in their users and services.  
  Proposed fix: Distinguir essas explicações exigiria comparar valores de carteiras com moedas padrão diferentes. Mesmo nessa comparação, as carteiras difeririam não só nas moedas padrão, mas também nos usuários e serviços.
- **F12** (major, segment 403): “Com a configuração congelada” narrows “as frozen” to what can be read as the software settings. The disclosure is that the confirmation was run once under the frozen protocol, not just with unchanged settings.  
  Proposed fix: Execução de confirmação nos 99% fora da amostra de descoberta, uma única vez, conforme o protocolo congelado (dois esclarecimentos de redação registrados acima)

## Could not verify

- Whether the glossary explanations appear at the actual first use of each loanword on the full page, because intervening segments were not supplied.
- Whether “Métodos e resultados completos” in segment 80 matches the localized destination heading verbatim, or whether the quoted labels in segment 297 match the localized table.

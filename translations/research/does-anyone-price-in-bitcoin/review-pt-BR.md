# Translation review: /pt/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `1d552e30f7418076eb96a28d9504745936405ae40d8b0461cb5d38d6ede4c657`; 38258 tokens in, 8766 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to distinguish amounts recorded by transactions from payments, make the scope of the main comparison clear in standalone text, and identify 2025 as the start of a lasting dollar lead, not the first year dollars ever led.

## Findings

- **F1** (major, segment 5): “Cada valor que suas transações já pagaram” makes every recorded amount sound like a payment. “Paid out” covers all transaction outputs here, including change and transfers between someone's own wallets.  
  Proposed fix: O registro público do Bitcoin guarda todos os valores das saídas de suas transações, sejam eles pagamentos, troco ou transferências entre carteiras da mesma pessoa.
- **F2** (major, segment 8): “Nas principais unidades redondas do bitcoin” is opaque on its own and can suggest that dollars lead under several bitcoin rounding criteria. The study's headline comparison uses exact multiples of 10,000 sats; the finer criterion gives the opposite ordering.  
  Proposed fix: <b>Entre os valores pequenos registrados na rede do Bitcoin, é hoje mais comum encontrar valores redondos em dólares do que múltiplos exatos de 0,0001 BTC, sobretudo porque os valores redondos em bitcoin ficaram muito mais raros.</b>
- **F3** (major, segment 12): “Onde estão os valores pequenos” reads as a question about where the amounts are located. The heading introduces the 2025 comparison of how often those amounts were round.  
  Proposed fix: <b>Valores pequenos registrados no Bitcoin em 2025:</b>
- **F4** (major, segment 16): In the standalone title, “saídas pequenas” can read as small outflows. The term refers to outputs created by Bitcoin transactions, and “small” refers to their monetary value.  
  Proposed fix: Valores redondos em bitcoin ficaram mais raros entre as saídas de pequeno valor das transações da rede Bitcoin
- **F5** (major, segment 18): “Redondo em dólares fica entre 1,7% e 5,1%” does not name what the percentages measure, and “Ultrapassa” leaves the series doing the overtaking implicit. The alt text needs to identify the share of outputs with dollar-round amounts.  
  Proposed fix: A parcela de saídas com valores redondos em dólares fica entre 1,7% e 5,1%, sem tendência clara. Essa parcela supera a de saídas com valores que são múltiplos de 10.000 sats em 2021–22, fica abaixo dela em 2023–24 e volta a superá-la em 2025 e 2026.
- **F6** (major, segment 25): “As pequenas pendem para os dólares” can sound as if the chart shows a preference for using dollars. It compares how often recorded amounts are round, not what currency anyone prefers.  
  Proposed fix: Nas saídas de transações do Bitcoin, valores altos eram mais frequentemente redondos em bitcoin do que em dólares; entre os valores baixos, a comparação tendia a favorecer os valores redondos em dólares
- **F7** (major, segment 73): “Não permitem identificar esses protocolos” can imply that the study detected token activity and just could not name the protocols. The timing is consistent with token activity, but the data do not identify that activity.  
  Proposed fix: O momento é compatível com a atividade de protocolos de tokens, mas estes dados não permitem identificar essa atividade.
- **F8** (major, segment 99): “Em que moedas os valores em bitcoin são redondos?” replaces the title of a cited study from the same site. The glossary requires the original title followed by its translation in square brackets.  
  Proposed fix: <b>Estudo que dá continuidade a este:</b> <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Which currencies do Bitcoin amounts round to? [Em que moedas os valores registrados no Bitcoin são redondos?]</a>.
- **F9** (critical, segment 129): “Lideram pela primeira vez em 2025” reads as a first-ever lead and contradicts the earlier leads reported in the same sentence. The surrounding sections define 2025 as the start of the lead that holds in every subsequent year covered.  
  Proposed fix: <span class="fmeta"><a href="#finding-I4">Achado 6</a> · Inferência · <b>Sustentado</b></span><br>A liderança duradoura dos dólares começa em 2025, tanto considerando todos os dias quanto considerando apenas os dias calmos. Nos dias calmos, os dólares também estavam à frente em 2020–22, e o resultado foi classificado como “empate” em 2023–24.
- **F10** (major, segment 132): “Sem resposta” suggests that no answer was given. “Unresolved” is the status of an interpretation that remains open: the data are consistent with several explanations but cannot distinguish them.  
  Proposed fix: <b>Em aberto</b>
- **F11** (critical, segment 262): “Nenhuma das duas alterou o resultado de um teste” can be read as a statement about one particular test. The English disclosure says that neither review changed any test result.  
  Proposed fix: Nenhuma das duas revisões alterou nenhum resultado de teste.

## Could not verify

- Segment 73: “them” does not explicitly distinguish the protocols from their associated outputs. The proposed wording preserves the limitation without specifying which level of identification was attempted.
- Segment 291: The supplied text does not establish whether “challenger and edit” names reviewer roles or parts of the second review round.

## Minimal-diff review, 2026-12-20

Segments [5, 8, 11, 12, 16, 18, 25, 73, 84, 100, 106, 108, 130, 133, 263] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation changes the main comparison, blurs the definition of a simple transaction, and adds a claim that the dollar lead lasted.

- **F12** (critical, segment 8): “Mais frequência do que valores redondos em bitcoin pelo critério principal” makes the sentence compare small amounts with a separate group of bitcoin-round amounts. The English compares how often the same small amounts were round in dollars versus in bitcoin’s main round units. “Critério principal” also introduces an unexplained study label.  
  Proposed fix: <b>Hoje, os pequenos valores registrados na rede do Bitcoin são redondos com mais frequência em dólares do que nas principais unidades em que se expressam valores redondos em bitcoin, sobretudo porque os valores redondos em bitcoin ficaram muito mais raros.</b>
- **F13** (major, segment 11): “As que pagam um ou dois valores” can be read as defining simple transactions by the number of payments. The English defines them by the number of output amounts, which can also include change or transfers between a person’s own wallets.  
  Proposed fix: transações simples (as que geram uma ou duas saídas)
- **F14** (major, segment 25): In this standalone title, “saídas grandes” and “as pequenas” can be read as referring to the size of the outputs or to large and small outflows. The comparison is between Bitcoin transaction outputs grouped by their monetary value.  
  Proposed fix: Nas saídas de transações do Bitcoin, valores altos são redondos em bitcoin com mais frequência; entre os valores baixos, é mais comum que sejam redondos em dólares
- **F15** (critical, segment 73): “Não permitem identificar essa atividade” shifts the limitation from identifying the token protocols, the antecedent of “them,” to identifying token activity in general.  
  Proposed fix: O momento é compatível com protocolos de tokens, mas estes dados não permitem identificá-los.
- **F16** (critical, segment 130): “A liderança duradoura dos dólares começa em 2025” adds persistence and replaces the stated result: 2025 was the first year the dollars were ahead in both comparisons. “Foi classificado como ‘empate’” also adds a classification step where the English simply reports a tie.  
  Proposed fix: <span class="fmeta"><a href="#finding-I4">Achado 6</a> · Inferência · <b>Sustentado</b></span><br>2025 foi o primeiro ano em que os dólares ficaram à frente tanto na análise de todos os dias quanto na análise apenas dos dias calmos; nos dias calmos, os dólares também estiveram à frente em 2020–22, e houve empate em 2023–24.

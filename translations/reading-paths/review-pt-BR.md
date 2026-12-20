# Translation review: /pt/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `27666b0e760252c7ffe0712abe583cc4d3ad5ae2f846c35d2a85d5131cd377b5`; 13696 tokens in, 5837 out; about $0.04.

## Verdict

Only after the fixes below. The description weakens a disclosure about what the studies can show, and two summaries need to distinguish an excess over chance from a raw count and a larger fee-rate increase from greater variability.

## Findings

- **F1** (critical, segment 2): “O que achamos” can read as the authors’ opinion and omits that the findings come from their studies. “O que não conseguimos mostrar” suggests something the authors failed to demonstrate, rather than what the studies cannot show. The phrasing “como se o bitcoin é gasto” also obscures the example question.  
  Proposed fix: É sua primeira vez aqui? Comece com uma pergunta simples sobre dinheiro, por exemplo: “O bitcoin é gasto ou guardado?” Veja o que nossos estudos descobriram e o que eles não podem mostrar.
- **F2** (major, segment 5): “Forçá-las” does not clearly mean bending the rules to gain an advantage and can be read as imposing them. That obscures the contrast with following the rules.  
  Proposed fix: Os mineradores seguem as regras quando seria vantajoso contorná-las?
- **F3** (major, segment 8): In “O que a cadeia mostra”, “cadeia” by itself does not identify Bitcoin’s public record for a Brazilian reader unfamiliar with the topic.  
  Proposed fix: Replace the button text “O que a cadeia mostra” with “O que o registro público do Bitcoin mostra”, leaving the markup unchanged.
- **F4** (major, segment 11): “As regras se mantêm” can ask whether the rules stay in place unchanged, rather than whether they are observed when there is an incentive to break them.  
  Proposed fix: As regras são respeitadas quando compensa violá-las?
- **F5** (major, segment 16): “Valores em bitcoin” makes the amounts sound as though they were already set in bitcoin, preempting the question about which currency was used to set them.  
  Proposed fix: <a href="#dollars">Em que moeda são definidos os valores registrados na rede do Bitcoin?</a>
- **F6** (major, segment 33): “Valores em bitcoin” implies that bitcoin is already the unit in which the amounts were set. The English asks which currency was used to set amounts recorded on the Bitcoin network.  
  Proposed fix: Em que moeda são definidos os valores registrados na rede do Bitcoin?
- **F7** (major, segment 34): “Na moeda em que contam” reads like an incomplete reference to counting rather than a reference to the currency people use as the unit for their calculations.  
  Proposed fix: As pessoas tendem a escolher valores redondos na moeda que usam como referência para fazer contas.
- **F8** (major, segment 38): “São arredondados” suggests that someone or something rounds the recorded amounts. The title asks in which currencies those amounts come out round.  
  Proposed fix: Replace only the bracketed translation with “[Em quais moedas os valores registrados na rede do Bitcoin ficam redondos?]”.
- **F9** (critical, segment 39): “São redondos em dólares americanos além do acaso” does not clearly say that 2.7 in 100 is the excess above the frequency expected by chance, not the total frequency or a count of individually identified nonrandom amounts. “Principalmente abaixo de US$ 3.000” describes where that excess is concentrated.  
  Proposed fix: Entre os valores abaixo de US$ 10.000 registrados na rede do Bitcoin, a frequência de valores redondos em dólares americanos supera em cerca de 2,7 a cada 100 o que se esperaria ao acaso. Esse excesso se concentra principalmente abaixo de US$ 3.000; o euro, o yuan, o iene e a libra deixam pouco ou nenhum vestígio.
- **F10** (major, segment 44): “Os usuários pequenos” does not clearly identify people who use bitcoin on a small scale, and “mais do que a sua parte” does not clearly convey a disproportionate share of fees.  
  Proposed fix: Quem usa bitcoin em pequena escala acaba arcando com uma parcela desproporcional das taxas?
- **F11** (critical, segment 46): “Foram as que mais variaram” can mean that fee rates for the cheapest transactions were more volatile. The finding is that their fee rates increased the most when blocks came more slowly.  
  Proposed fix: De 2016 a 2024, quando os blocos chegavam 10% mais devagar, a taxa típica por unidade de tamanho era cerca de 36% maior, e as taxas por unidade de tamanho das transações mais baratas foram as que mais subiram.
- **F12** (major, segment 52): “As regras se mantêm” can suggest that the question is whether the rules remain unchanged, not whether they are observed when breaking them pays.  
  Proposed fix: As regras são respeitadas quando compensa violá-las?
- **F13** (major, segment 55): “Tenta os mineradores” is a literal rendering that leaves the incentive unclear in Brazilian Portuguese, and “ajam nesse sentido” does not clearly identify the action for which the study found no sign.  
  Proposed fix: Replace only the bracketed translation with “[O reajuste da dificuldade de mineração do Bitcoin dá aos mineradores um incentivo para manipulá-lo. Não encontramos sinal de que tenham feito isso]”.

## Could not verify

- Whether the rendered Portuguese page uses the localized strings in segments 9–11 for the three button tooltips: the title attributes shown in segment 8 remain in English.

# Translation review: /pt/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `637d48b7a6591a468168a687cf6150247615fb91a119677107393f866583e22c`; 43511 tokens in, 9451 out; about $0.18.

## Verdict

Only after the fixes below. The main publication blockers are wording that can obscure the denominator of a headline result, misstate what the tests compared, or misidentify why some euro estimates cannot be trusted.

## Findings

- **F1** (major, segment 1): “São redondos em dólares” blurs the distinction between Bitcoin amounts and the round dollar figures they may match. The standalone title should make that comparison explicit, as the translated heading in segment 4 does.  
  Proposed fix: Valores em Bitcoin coincidem com números redondos em dólares, como US$ 50?
- **F2** (critical, segment 66): “É maior abaixo de US$ 3.000” can mean merely higher than in the largest range. The English says the excess share is highest in the under-US$ 3,000 range among all ranges.  
  Proposed fix: <b>Como ler:</b> a proporção extra de valores redondos em dólares atinge seu máximo na faixa abaixo de US$ 3.000 e fica perto de zero a partir de US$ 30.000.
- **F3** (major, segment 69): “Proporção extra em valores redondos em dólares” does not clearly say that the excess is expressed as a share of all amounts in the size range, rather than as a share of the round amounts.  
  Proposed fix: Excesso de valores redondos em dólares, como proporção de todos os valores da faixa
- **F4** (major, segment 106): The translated citation title replaces “In 2014–25” with “nesse período,” which depends on the reader consulting the English title to identify the period. “Moedas grandes” also drops the Bitcoin label required for a title and can suggest physical size rather than value.  
  Proposed fix: Replace the bracketed title with: [Em 2014–25, moedas de bitcoin de maior valor foram gastas com mais frequência, mas essa diferença diminuiu nos últimos anos].
- **F5** (major, segment 120): “Cada moeda por período [...] e tamanho com 16 taxas” leaves it unclear whether the invented rates were included in the estimate or used as separate benchmarks. The English explicitly compares each result against them.  
  Proposed fix: Resultados secundários, descritivos (2.000 sorteios cada): para cada combinação de moeda, período (2020–22, 2023–26) e faixa de tamanho, o resultado foi comparado aos obtidos com 16 taxas de câmbio inventadas pareadas com a taxa real, com um piso de 0,1 ponto percentual para a classificação;
- **F6** (critical, segment 122): “Quatro testes pareados separados” says the tests were not paired, which is a different statistical distinction. The English says H2 is not four separate comparisons of the dollar with one other currency at a time.  
  Proposed fix: portanto, H2 não consiste em quatro testes separados, um para cada comparação do dólar com outra moeda;
- **F7** (critical, segment 122): “Não um gradiente contínuo” substitutes continuity for the limitation in “not a steady gradient.” H3 does not test whether the result changes steadily across the size ranges.  
  Proposed fix: H3 compara apenas a menor e a maior faixa de valores; não testa se o excesso varia de forma regular ao longo das faixas.
- **F8** (major, segment 129): “Qualificam [...] um achado” can be read as validating or rating a finding. Here “qualifies” means that later evidence calls for a qualification or narrows what can be concluded.  
  Proposed fix: O status só muda quando evidências posteriores replicam um achado, mostram que ele precisa de ressalvas ou o contradizem; este relatório nunca é reescrito.
- **F9** (critical, segment 130): “Em relação ao total de saídas elegíveis” can be read as using the study-wide total as the denominator. The 2.72 percentage points refer to the under-US$ 10,000 range.  
  Proposed fix: Na faixa abaixo de US$ 10.000, de 2020 a novembro de 2026, o excesso de saídas com valores redondos em dólares foi de 2,72 pontos percentuais em relação às saídas elegíveis dessa faixa (intervalo de 95% de 2,57 a 2,88).
- **F10** (major, segment 158): “Os nulos” could mean null results or null hypotheses. The items fixed in advance here were the invented comparison rates.  
  Proposed fix: Replace “os nulos” with “as taxas de câmbio inventadas para comparação”.
- **F11** (major, segment 299): “Acima de todos os 16 nulos” obscures the comparison with the results from invented rates. “Pontos redondos com um fundo claro” can be read as marks on a light chart background; the English is describing which round values were counted in the stricter analysis.  
  Proposed fix: Replace “acima de todos os 16 nulos” with “acima dos resultados obtidos com todas as 16 taxas de câmbio inventadas” and “contando só pontos redondos com um fundo claro” with “contando apenas números redondos para os quais era possível estimar claramente a contagem esperada a partir dos valores vizinhos”.
- **F12** (major, segment 300): “Acima de todos os nulos” can be read as a comparison with null results rather than with estimates obtained using invented rates.  
  Proposed fix: Replace “acima de todos os nulos” with “acima dos resultados obtidos com todas as taxas de câmbio inventadas”.
- **F13** (critical, segment 312): “Instáveis demais para confiar” attributes the problem to instability in the plotted estimates. The English alt text says they are too unreliable to trust without identifying instability as the reason.  
  Proposed fix: A linha dos valores redondos em euro fica abaixo de 0,4, e seus pontos de 2020 a 2022 não são confiáveis o suficiente para serem interpretados.
- **F14** (critical, segment 315): “Instáveis demais para confiar” attributes the problem to instability in the plotted estimates. The English alt text says they are too unreliable to trust without identifying instability as the reason.  
  Proposed fix: A linha dos valores redondos em euro fica abaixo de 0,4, e seus pontos de 2020 a 2022 não são confiáveis o suficiente para serem interpretados.
- **F15** (major, segment 329): “Na moeda regulatória da própria corretora” can sound like a currency belonging to the exchange. The English refers to the currency in which the regulatory threshold applicable to that exchange was set.  
  Proposed fix: Replace “cada um na moeda regulatória da própria corretora” with “cada um expresso na moeda usada para aplicar as regras à respectiva corretora”.
- **F16** (major, segment 344): “Dentro da dispersão” can suggest a comparison with a statistical measure of dispersion. The chart note says the estimates lie within the range of results produced by the invented rates for each currency.  
  Proposed fix: O resultado do yuan, de 0,15%, fica dentro da faixa de resultados das suas taxas inventadas (três delas deram resultado igual ou maior). O do iene, de -0,01%, também fica dentro da sua faixa, enquanto o da libra, de -0,09%, está abaixo dos resultados de todas as suas 16 taxas inventadas.
- **F17** (critical, segment 403): “Conforme o protocolo congelado” says the run followed the frozen protocol as written. “As frozen” refers to the frozen implementation; the study explicitly records a deviation from the protocol's wording.  
  Proposed fix: Execução de confirmação nos 99% fora da amostra de descoberta, uma única vez, com o código e as regras tal como foram congelados (dois esclarecimentos de redação registrados acima)

## Could not verify

- Whether the bracketed translations of cited study titles match the titles on the corresponding Portuguese pages.
- Whether the rendered charts and embeds use the supplied titles, captions, and alt text unchanged.

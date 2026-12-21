# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d81bcf56c774a1417c2ee43fad5d167f5a878be88d9110c7a2fc71656de4d500`; 45001 tokens in, 10974 out; about $0.10.

## Verdict

Only after the fixes below. The description and several standalone chart texts do not clearly distinguish how often individual bitcoin coins were moved from how much bitcoin was moved. The technical text also needs to preserve a conditional comparison and clarify which outputs counted toward the starting stock.

## Findings

- **F1** (critical, segment 2): “Moedas pequenas” drops the explicit Bitcoin context, “gastas mais” can mean a greater amount rather than more often, and “quanto é só envelhecimento” does not say what the unresolved share is a share of.  
  Proposed fix: Na rede Bitcoin, moedas de bitcoin de pequeno valor (menos de 0,01 BTC) são gastas, isto é, movidas sem que haja necessariamente um pagamento, com mais frequência do que moedas da mesma idade em 2013–16. O bitcoin no total é gasto menos; está em aberto quanto dessa redução se deve apenas à maior presença de moedas mais antigas.
- **F2** (major, segment 5): “Cada moeda” is the first use in the article but does not explain that a moeda is a separate piece of bitcoin, not a currency or one whole bitcoin.  
  Proposed fix: Com o Bitcoin, é possível conferir, porque todo movimento de cada moeda — um pedaço separado de bitcoin — fica em um registro público.
- **F3** (major, segment 6): “O gasto a partir do bitcoin” begins reporting the study's result before explaining that “gasto” includes moves that are not payments. The explanation only arrives in segment 17.  
  Proposed fix: Então fomos conferir. A movimentação do bitcoin que já existia desacelerou, mas não parou. E as moedas pequenas foram gastas com mais frequência. Aqui, “gastar” uma moeda significa movê-la, sem necessariamente pagar a alguém.
- **F4** (major, segment 11): In the standalone finding, “No Bitcoin, as moedas pequenas” names the network but leaves “moedas pequenas” open to a reading as currencies rather than separate pieces of bitcoin.  
  Proposed fix: <b>Na rede Bitcoin, as moedas de bitcoin de pequeno valor foram gastas com mais frequência em 2023–25 do que moedas da mesma idade em 2013–16, enquanto o bitcoin que já existia foi gasto menos. Está em aberto quanto dessa redução se deve apenas à maior presença de moedas mais antigas.</b>
- **F5** (major, segment 23): “Virasse economia antiga” reads like a reference to an old economy, not to a larger share of someone's money becoming savings that have gone untouched for years.  
  Proposed fix: Se uma parte maior do seu dinheiro passasse a ficar guardada por anos sem ser tocada, seu dinheiro como um todo circularia mais devagar, mesmo que você gastasse o dinheiro da carteira exatamente como antes.
- **F6** (major, segment 24): The standalone chart title “No Bitcoin, as moedas pequenas” does not identify the pieces measured as “moedas de bitcoin,” leaving “moedas pequenas” open to a currency reading.  
  Proposed fix: As moedas de bitcoin de pequeno valor são gastas com mais frequência do que antes
- **F7** (major, segment 26): In standalone alt text, “resíduo da contagem” sounds like a leftover count or a counting discrepancy. It does not tell readers that zero is the spending frequency for coins of the same age in the reference period.  
  Proposed fix: Gráfico de linhas do gasto de moedas de bitcoin por tamanho, de 2014 a 2026: número de gastos por moeda por ano acima ou abaixo da taxa para moedas da mesma idade em 2013–16. Moedas com menos de 0,01 BTC ficaram acima de zero a partir de 2018, em cerca de +0,18 em 2023–25; as maiores ficaram perto de zero ou abaixo.
- **F8** (major, segment 31): The duplicated alt text also uses “resíduo da contagem” without identifying the reference rate, leaving the meaning of zero and +0,18 unclear.  
  Proposed fix: Gráfico de linhas do gasto de moedas de bitcoin por tamanho, de 2014 a 2026: número de gastos por moeda por ano acima ou abaixo da taxa para moedas da mesma idade em 2013–16. Moedas com menos de 0,01 BTC ficaram acima de zero a partir de 2018, em cerca de +0,18 em 2023–25; as maiores ficaram perto de zero ou abaixo.
- **F9** (critical, segment 43): “O valor real menos o que moedas da mesma idade fizeram” makes a difference between count rates sound like a difference in monetary value, and never names the reference rate.  
  Proposed fix: Número de gastos por moeda por ano: taxa observada menos a taxa para moedas da mesma idade em 2013–16.
- **F10** (major, segment 48): In the standalone title, “as moedas são gastas menos” can be read as saying that fewer individual coins were moved. The chart measures the share of the existing bitcoin amount moved, not the number of coins.  
  Proposed fix: Uma parcela menor do bitcoin que já existia é gasta, em parte porque aumentou a participação das moedas mais antigas
- **F11** (critical, segment 50): “Velocidade em valor real” suggests inflation-adjusted value. “Actual” distinguishes the observed rate from the two comparisons; it does not qualify the unit of value.  
  Proposed fix: Gráfico de linhas do gasto de moedas de bitcoin, de 2012 a 2026: a proporção anual observada do valor das moedas existentes que foi gasto caiu de cerca de 0,99 (2016–17) para 0,63 (2023–25). Se só a composição por idade tivesse mudado, a taxa teria caído de 0,79 para 0,60; com a composição por idade mantida fixa, teria caído menos.
- **F12** (critical, segment 55): The duplicated alt text also uses “velocidade em valor real,” suggesting an inflation adjustment instead of the observed rate measured by amount of bitcoin.  
  Proposed fix: Gráfico de linhas do gasto de moedas de bitcoin, de 2012 a 2026: a proporção anual observada do valor das moedas existentes que foi gasto caiu de cerca de 0,99 (2016–17) para 0,63 (2023–25). Se só a composição por idade tivesse mudado, a taxa teria caído de 0,79 para 0,60; com a composição por idade mantida fixa, teria caído menos.
- **F13** (critical, segment 79): “Por quanto tempo alguém ficou com as moedas” points back to the specific recorded pieces. The limitation concerns how long a person held bitcoin, which can continue even if those pieces are moved. This is also the first use of “cadeia,” without its required gloss.  
  Proposed fix: <b>A idade de uma moeda não é um período de posse.</b> Uma moeda movida entre carteiras de um mesmo dono volta à idade zero, e a cadeia (o registro público do Bitcoin) não mostra por quanto tempo alguém manteve seu bitcoin.
- **F14** (critical, segment 122): “Preveem” turns “would predict” into a plain present-tense statement. The definition describes a counterfactual: what the reference rates would predict if applied to a later age mix.  
  Proposed fix: “Só envelhecimento” é o que as taxas de gasto por idade de 2013–16 preveriam se fossem aplicadas a uma composição de idades posterior.
- **F15** (major, segment 161): “Pode estar até cerca de 1% alta demais” is a calque that obscures what the 1% refers to: the possible relative overstatement of the last quarter's rate.  
  Proposed fix: O bloco 979.718 veio mais tarde naquele dia, por isso a taxa do último trimestre pode estar superestimada em até cerca de 1%.
- **F16** (major, segment 181): “Pertencimento ao início do trimestre” does not identify what belonged to what. The review finding was about which outputs counted toward the stock at the start of the quarter.  
  Proposed fix: 13 de dezembro de 2026: revisão externa study-16-v1-r1 (17 achados; achado 11: quais saídas integravam o estoque no início do trimestre).
- **F17** (major, segment 182): “Não estabelece o pertencimento a cada trimestre” leaves the object of the validation limitation unstated: the snapshot check cannot establish the quarter to which each output was assigned.  
  Proposed fix: As revisões também mostraram que H3 passa por pouco e depende do comprimento dos blocos do bootstrap, que a comparação com o instantâneo não permite verificar a qual trimestre cada saída foi atribuída e que o período de exposição do último trimestre terminava três dias antes da data até a qual seus gastos foram contados.
- **F18** (major, segment 186): “Um centésimo de milionésimo” is mathematically equivalent, but it replaces the fixed sat definition used in segment 73 with a different, harder-to-parse fraction. The same unit needs the same definition on the page.  
  Proposed fix: Cobrimos todas as moedas de 1.000 sats ou mais (um sat é um cem milionésimo de um bitcoin) desde o início do Bitcoin.
- **F19** (major, segment 187): The bare heading “Moedas pequenas” can be read as small-denomination currency and omits the required identification as pieces of bitcoin.  
  Proposed fix: Moedas de bitcoin de pequeno valor são gastas com mais frequência do que antes
- **F20** (major, segment 193): “As moedas envelheceram” can read as the trivial passage of time for individual coins. The chart title needs to identify the change shown: a larger share of bitcoin was in older coins.  
  Proposed fix: Aumentou a parcela do bitcoin em moedas mais antigas
- **F21** (major, segment 221): “Mantida em moedas” can suggest that someone chose to hold the bitcoin. The chart reports where the existing value fell by coin age, not anyone's holding behavior.  
  Proposed fix: Parcela do valor do bitcoin existente contida nas moedas de cada faixa de idade.
- **F22** (major, segment 235): “Três períodos iniciais” can be mistaken for three variants of the study's early comparison window, also called “período inicial.” The dots vary the reference period.  
  Proposed fix: Pontos: três períodos-base. Faixa sombreada: intervalo de 95% para o agrupamento principal.
- **F23** (major, segment 241): The duplicated note also uses “três períodos iniciais” for the three reference periods, making them easy to confuse with the earlier comparison window.  
  Proposed fix: Pontos: três períodos-base. Faixa sombreada: intervalo de 95% para o agrupamento principal.
- **F24** (major, segment 258): “Moedas antigas são gastas mais” leaves both the subject and the measure ambiguous: it can suggest old currency or more frequent moves. The passage describes a greater share of the bitcoin value in those coins being moved.  
  Proposed fix: A parcela gasta do valor das moedas de bitcoin mais antigas é maior do que antes
- **F25** (major, segment 260): The standalone chart title “as moedas antigas são gastas mais [...] muito menos do que as novas” can be read as a comparison of movement frequency. The chart compares the shares of bitcoin value moved in each age group.  
  Proposed fix: A parcela gasta do valor das moedas de bitcoin mais antigas aumentou, mas ainda é bem menor que a das mais novas
- **F26** (critical, segment 261): “Proporção do bitcoin gasto a cada ano, pela idade da sua moeda” can mean the age breakdown of all bitcoin spent. The denominator is instead the value of the coins in each age group.  
  Proposed fix: Parcela do valor das moedas de bitcoin de cada faixa de idade que é gasta por ano, em três períodos
- **F27** (major, segment 262): “Valor mantido” does not name the denominator in the standalone alt text and can suggest an amount that people chose to hold. The denominator is the total value of the coins in each age group.  
  Proposed fix: Gasto de moedas de bitcoin por idade: linhas em escala logarítmica da parcela do valor total das moedas de cada faixa de idade que foi gasta por ano, em 2013–16, 2017–21 e 2022–25. Para moedas de quatro a oito anos, cerca de 2% ao ano em 2013–16 e 22% em 2022–25.
- **F28** (major, segment 270): The duplicated alt text also calls the denominator “valor mantido,” rather than the total value of the coins in the relevant age group.  
  Proposed fix: Gasto de moedas de bitcoin por idade: linhas em escala logarítmica da parcela do valor total das moedas de cada faixa de idade que foi gasta por ano, em 2013–16, 2017–21 e 2022–25. Para moedas de quatro a oito anos, cerca de 2% ao ano em 2013–16 e 22% em 2022–25.
- **F29** (major, segment 288): “Dividido pelo valor mantido” can imply that the denominator is the value people kept or the value left unspent. It is the total value of the coins in the age group.  
  Proposed fix: Para cada faixa de idade, valor gasto por ano dividido pelo valor total das moedas da faixa.
- **F30** (major, segment 291): The reusable chart note opens with “As moedas pequenas” and never identifies them as pieces of bitcoin. Without the page, readers can mistake the chart for one about small-denomination currency.  
  Proposed fix: <b>As moedas de bitcoin de pequeno valor são gastas com mais frequência do que moedas da mesma idade eram antes.</b>
- **F31** (critical, segment 303): “Por quanto tempo alguém a manteve” explicitly refers to holding the particular coin. The source's limitation is that coin age does not reveal how long a person held bitcoin.  
  Proposed fix: <b>A idade de uma moeda não é um período de posse.</b> Uma moeda movida entre carteiras de um mesmo dono volta à idade zero, e a cadeia não mostra por quanto tempo alguém manteve seu bitcoin.

## Could not verify

- Whether the bracketed Portuguese title in segments 102 and 106 matches the title on the linked study, or whether the table title quoted in segment 179 matches the actual table heading. Those target texts were not supplied.
- Which chart label segment 223 is meant to quote: the English wording matches the note in segment 292, but not the chart heading in segment 48.

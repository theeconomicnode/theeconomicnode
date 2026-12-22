# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0ef20a385271b86c865e5a38a6e72c043dde8b5a34458d5be0997079d9f3ba23`; 45146 tokens in, 12291 out; about $0.11.

## Verdict

Only after the fixes below. Several standalone texts blur the distinction between how often coins moved and how much bitcoin moved. The translation also needs to make the denominators, the conditional comparison, and the limits of the validation clear before publication as a labelled translation.

## Findings

- **F1** (critical, segment 2): “Foram mais gastas” can mean that a greater amount was spent, rather than that small coins moved more often. “Menos bitcoin é gasto” also turns the source’s past observation into a present claim.  
  Proposed fix: Recentemente, moedas pequenas de bitcoin foram gastas com mais frequência do que moedas da mesma idade em 2013–16. No total, menos bitcoin foi gasto; ainda não se sabe quanto dessa queda a idade das moedas explica.
- **F2** (major, segment 5): “Cada gasto de cada moeda” reads like a record of expenditures. The first body use defines “moeda” but does not explain that a spend is a recorded movement, not necessarily an expenditure.  
  Proposed fix: Com o Bitcoin, dá para verificar parte dessa afirmação: o registro público mostra cada vez que uma moeda (um pedaço separado de bitcoin) é gasta, ou seja, movimentada. Essa movimentação nem sempre é um pagamento.
- **F3** (critical, segment 12): “São gastas mais” can refer to a larger amount spent, obscuring the contrast between higher spending frequency for small coins and less bitcoin spent overall.  
  Proposed fix: Recentemente, moedas pequenas de bitcoin são gastas com mais frequência do que moedas da mesma idade em 2013–16, embora menos bitcoin seja gasto no total; o motivo não está estabelecido.
- **F4** (major, segment 16): “Não necessariamente paga” makes the coin sound like the thing being paid for, and “uma pessoa [...] também conta” suggests the study counts the person rather than the movement.  
  Proposed fix: <b>O que não mostra:</b> quem moveu as moedas, nem por quê. Uma moeda gasta foi movimentada, <a href="/methods/notes/when-a-transaction-is-not-a-payment/">não necessariamente usada para pagar alguém</a>. Movimentar as próprias moedas também entra na contagem.
- **F5** (critical, segment 23): In this standalone chart title, “são gastas mais” can mean that a larger amount of bitcoin is spent. The chart compares frequency.  
  Proposed fix: Moedas pequenas de bitcoin com dois anos são gastas com mais frequência agora do que em 2013–16
- **F6** (major, segment 24): “Por tamanho da moeda de bitcoin, quanto mais frequentemente [...] do que” is hard to parse as a standalone subtitle. It does not clearly identify that the groups are defined by the amount of bitcoin in each coin.  
  Proposed fix: Quanto aumentou a frequência com que as moedas de bitcoin foram gastas em relação a 2013–16, por faixa de valor
- **F7** (major, segment 25): “Quantas vezes a mais por ano cada moeda foi gasta do que moedas” is hard to parse and can suggest repeated spends of a single coin. The alt text needs to make the per-coin rate and the same-age comparison clear.  
  Proposed fix: Gráfico de linhas de 2014 a 2026. Por faixa de valor das moedas de bitcoin, mostra a diferença no número anual de gastos por moeda em relação a moedas da mesma idade em 2013–16. Para moedas de menos de 0,01 bitcoin, a diferença fica acima de zero a partir de 2018 e é de cerca de +0,18 gasto por moeda por ano em 2023–25. Para as moedas maiores, fica perto de zero ou abaixo.
- **F8** (major, segment 30): “Quantas vezes a mais por ano cada moeda foi gasta do que moedas” is hard to parse and can suggest repeated spends of a single coin. The alt text needs to make the per-coin rate and the same-age comparison clear.  
  Proposed fix: Gráfico de linhas de 2014 a 2026. Por faixa de valor das moedas de bitcoin, mostra a diferença no número anual de gastos por moeda em relação a moedas da mesma idade em 2013–16. Para moedas de menos de 0,01 bitcoin, a diferença fica acima de zero a partir de 2018 e é de cerca de +0,18 gasto por moeda por ano em 2023–25. Para as moedas maiores, fica perto de zero ou abaixo.
- **F9** (critical, segment 42): “Gastos por moeda [...] o valor real menos o que moedas [...] fizeram” can be read as a subtraction of monetary amounts. Both terms are spending counts expressed per coin per year.  
  Proposed fix: Número de gastos por moeda a cada ano: taxa observada menos a taxa de moedas da mesma idade em 2013–16.
- **F10** (major, segment 49): “Apenas moedas” in standalone alt text does not clearly identify the units of observation and can be read as a reference to currencies.  
  Proposed fix: A análise observa apenas moedas de bitcoin, não pessoas.
- **F11** (major, segment 54): “Apenas moedas” in standalone alt text does not clearly identify the units of observation and can be read as a reference to currencies.  
  Proposed fix: A análise observa apenas moedas de bitcoin, não pessoas.
- **F12** (major, segment 69): “Poderia vir de quais tipos [...] e não de moedas como elas serem gastas” obscures the distinction between a change in the kinds of coins created and faster spending of comparable coins.  
  Proposed fix: O resultado para as moedas pequenas poderia se dever aos tipos de moedas pequenas que estão sendo criadas, em vez de refletir um gasto mais rápido de moedas dos mesmos tipos.
- **F13** (major, segment 78): “A cadeia” is introduced without the required first-use gloss. “Ficou com as moedas” can also suggest that the limitation is only about keeping those particular coins, rather than about how long anyone held bitcoin.  
  Proposed fix: Uma moeda movida entre carteiras de um mesmo dono recomeça com idade zero, e o registro público do Bitcoin, chamado de cadeia, não mostra por quanto tempo alguém manteve bitcoin.
- **F14** (major, segment 84): “Para os meses seguintes” can mean immediately after the first weeks. The question contrasts the first weeks with later months within the coin’s first year.  
  Proposed fix: No primeiro ano de uma moeda, o gasto se deslocou das primeiras semanas para meses mais adiante nesse mesmo ano?
- **F15** (major, segment 87): “O que é uma moeda aqui?” leaves the subject unidentified when the heading is read on its own. The glossary requires headings that use “moeda” in this sense to name bitcoin.  
  Proposed fix: O que é uma moeda de bitcoin neste estudo?
- **F16** (major, segment 89): “O bitcoin muda de mãos” uses the prohibited wording that makes bitcoin the subject of a change of hands. The parenthesis is describing transfers between holders as understood by the other measure.  
  Proposed fix: Isso é o mesmo que os números de <dfn>velocidade</dfn> (a rapidez das transferências de bitcoin entre detentores) que vejo em outros lugares?
- **F17** (major, segment 101): “Mede quanto cada tamanho de moeda se move” makes the size category itself the thing that moves. The other study measures movement of coins in each size group.  
  Proposed fix: Aquele estudo mede quanto se movimentam as moedas de cada faixa de valor;
- **F18** (major, segment 105): “O aumento de quanto se movem os menores tamanhos de moeda” makes the size categories the things being moved and obscures what rose after 2022.  
  Proposed fix: O aumento, depois de 2022, na movimentação das moedas de menor valor é a mesma mudança observada quando as moedas pequenas são gastas com mais frequência do que seria de esperar pela idade delas?
- **F19** (major, segment 118): “1.000 sats ou mais” is the first use of “sats” on the page, but the unit is not explained here.  
  Proposed fix: para saídas de 1.000 sats ou mais (um sat é um cem milionésimo de um bitcoin).
- **F20** (critical, segment 120): “Saídas maiores não se distinguiam de zero” attaches the comparison with zero to the outputs themselves. The statistical qualification applies to the difference between observed and predicted spending rates for larger outputs.  
  Proposed fix: para as saídas maiores, a diferença em relação às taxas previstas não era distinguível de zero
- **F21** (critical, segment 121): “Preveem” drops the conditional in “would predict.” In the same definition, “o real menos o envelhecimento sozinho” also obscures that the subtracted quantity is the rate predicted under the aging-only comparison, not age itself.  
  Proposed fix: "Só envelhecimento" é o que as taxas de gasto por idade de 2013–16 preveriam para uma composição de idades posterior; "composição fixa" é o inverso, com taxas posteriores aplicadas à composição de idades de 2013–16; o "resíduo" é a taxa observada menos a taxa prevista considerando apenas o envelhecimento.
- **F22** (major, segment 133): “O critério [...] não é atingido nem contrariado” can sound like a rule was neither satisfied nor violated. The result is that the evidence neither meets the threshold nor rules out the hypothesis.  
  Proposed fix: o limite inferior não atinge o limiar de 0,5, mas o intervalo também não descarta que o envelhecimento explique pelo menos metade da queda
- **F23** (major, segment 138): “Por quanto tempo alguém a manteve” explicitly refers to the particular coin. The limitation is that the chain does not reveal how long anyone held bitcoin.  
  Proposed fix: e a cadeia não mostra por quanto tempo alguém manteve bitcoin.
- **F24** (major, segment 184): “Pertencimento ao início do trimestre” does not say what belonged to what. The review finding concerned which outputs belonged in the stock at the start of a quarter.  
  Proposed fix: achado 11: quais saídas faziam parte do estoque no início do trimestre
- **F25** (major, segment 185): “Não estabelece o pertencimento a cada trimestre” leaves the object of the validation limit unclear. The snapshot comparison cannot verify which quarter an output was assigned to.  
  Proposed fix: que a comparação com o instantâneo não permite verificar a qual trimestre cada saída foi atribuída
- **F26** (major, segment 192): “Ligaram a cadeia do Bitcoin a corretoras” can read as connecting the blockchain itself to exchanges, rather than linking blockchain activity to these intermediaries in an analysis. “Volume real” can also be read as inflation-adjusted volume rather than economically meaningful volume.  
  Proposed fix: associaram movimentações registradas na cadeia do Bitcoin a corretoras e outros intermediários: cerca de 90% do volume na cadeia não está ligado a transações economicamente significativas, cerca de 75% do volume economicamente significativo está ligado a corretoras ou intermediários semelhantes
- **F27** (major, segment 194): “Menos gasto, ou moedas mais velhas?” can be read as a question about spending or currencies in general. The glossary requires headings that use “moedas” in this sense to name bitcoin.  
  Proposed fix: Menos gasto de bitcoin ou moedas mais velhas?
- **F28** (major, segment 195): “O bitcoin troca de mãos” uses the prohibited wording that makes bitcoin the subject of a change of hands. This is a reported claim about transfers, not the study’s measure of movement.  
  Proposed fix: Talvez você tenha lido que as transferências de bitcoin entre detentores estão cada vez menos frequentes.
- **F29** (critical, segment 197): “Um décimo dessas moedas” and “40% delas” can be read as fractions of the coin count, rather than fractions of the total bitcoin in those coins. “Cada moeda continua sendo gasta uma única vez” can imply every coin is eventually spent. The sat definition also does not use the required “cem milionésimo” wording.  
  Proposed fix: Por exemplo, se a quantidade de bitcoin gasta no trimestre corresponder a um décimo do total de bitcoin contido nessas moedas, a taxa anual é de 0,4. Nesse ritmo, em um ano seria gasta uma quantidade de bitcoin equivalente a 40% desse total. A taxa mede quanto bitcoin é gasto; cada moeda só pode ser gasta uma vez. Cobrimos todas as moedas de 1.000 sats ou mais (um sat é um cem milionésimo de um bitcoin) desde o início do Bitcoin.
- **F30** (major, segment 198): The standalone heading “Moedas pequenas” can refer to physical coins or currencies. The glossary requires the heading to name bitcoin.  
  Proposed fix: Moedas pequenas de bitcoin são gastas com mais frequência do que antes
- **F31** (major, segment 204): “Moedas sem gasto” can refer to a lack of expenditures associated with the coins rather than to the coins themselves not having been moved.  
  Proposed fix: Moedas de bitcoin que não foram gastas por quatro anos ou mais agora contêm mais bitcoin
- **F32** (major, segment 206): “A proporção de todo o bitcoin em moedas sem gasto” obscures what the share is taken of and makes “sem gasto” sound like a lack of expenditures.  
  Proposed fix: Gráfico de faixas em camadas, de 2012 a 2026. A parcela de todo o bitcoin que estava em moedas que não haviam sido gastas por quatro anos ou mais subiu de 21% em 2016 para 39% em 2025. São moedas de bitcoin, não pessoas.
- **F33** (major, segment 214): “A proporção de todo o bitcoin em moedas sem gasto” obscures what the share is taken of and makes “sem gasto” sound like a lack of expenditures.  
  Proposed fix: Gráfico de faixas em camadas, de 2012 a 2026. A parcela de todo o bitcoin que estava em moedas que não haviam sido gastas por quatro anos ou mais subiu de 21% em 2016 para 39% em 2025. São moedas de bitcoin, não pessoas.
- **F34** (major, segment 241): “A proporção da queda do bitcoin gasto que o fato de” is hard to parse in standalone alt text. It can sound like a fall in bitcoin itself rather than a fall in the amount moved.  
  Proposed fix: Gráfico com um ponto para cada uma das 27 maneiras de classificar as moedas de bitcoin por idade. Todos os pontos ficam entre 37% e 60% e mostram que parcela da redução na quantidade de bitcoin gasto poderia ser explicada pelo fato de as moedas passarem mais tempo sem ser gastas.
- **F35** (major, segment 246): “Três períodos iniciais” can be confused with the early test window. The dots vary the reference period, as segment 253 explains.  
  Proposed fix: Pontos: três períodos-base. Sombreado: intervalo de 95% do agrupamento principal.
- **F36** (major, segment 247): “A proporção da queda do bitcoin gasto que o fato de” is hard to parse in standalone alt text. It can sound like a fall in bitcoin itself rather than a fall in the amount moved.  
  Proposed fix: Gráfico com um ponto para cada uma das 27 maneiras de classificar as moedas de bitcoin por idade. Todos os pontos ficam entre 37% e 60% e mostram que parcela da redução na quantidade de bitcoin gasto poderia ser explicada pelo fato de as moedas passarem mais tempo sem ser gastas.
- **F37** (major, segment 252): “Três períodos iniciais” can be confused with the early test window. The dots vary the reference period, as segment 253 explains.  
  Proposed fix: Pontos: três períodos-base. Sombreado: intervalo de 95% do agrupamento principal.
- **F38** (major, segment 266): “Moedas antigas são gastas mais” neither identifies bitcoin nor makes clear that the result is about the share of bitcoin spent, not the number of coins spent.  
  Proposed fix: Gasta-se uma parcela maior do bitcoin contido em moedas mais velhas do que antes
- **F39** (major, segment 268): “O bitcoin sem gasto há anos é gasto mais” can be read as an increase in absolute spending. The chart compares the share of bitcoin spent within each age group.  
  Proposed fix: A parcela gasta do bitcoin que passou anos sem ser gasto aumentou, mas ainda é menor que a do bitcoin novo
- **F40** (critical, segment 269): “Proporção do bitcoin gasto em um ano, para moedas” can make all bitcoin spent in a year the denominator. The denominator is the bitcoin contained in the specified coins.  
  Proposed fix: Parcela gasta em um ano do bitcoin contido em moedas que passaram de quatro a oito anos sem ser gastas.
- **F41** (critical, segment 270): “Avança de dez em dez” specifies additive steps of ten, whereas the chart explanation in segment 286 describes a factor of ten. These descriptions cannot both apply to the same scale.  
  Proposed fix: em uma escala em que cada linha de grade representa um valor dez vezes maior que o da linha anterior
- **F42** (critical, segment 278): “Avança de dez em dez” specifies additive steps of ten, whereas the chart explanation in segment 286 describes a factor of ten. These descriptions cannot both apply to the same scale.  
  Proposed fix: em uma escala em que cada linha de grade representa um valor dez vezes maior que o da linha anterior
- **F43** (critical, segment 296): “Dividido pelo valor mantido” can be read as dividing by what was kept unspent. The denominator is the value contained in the coins of that age, not the amount remaining after spending.  
  Proposed fix: Para as moedas de cada idade, valor gasto por ano dividido pelo valor total contido nessas moedas.
- **F44** (critical, segment 299): The repeated chart title “são gastas mais” can refer to a larger amount of bitcoin spent rather than to higher spending frequency.  
  Proposed fix: <b>Moedas pequenas de bitcoin com dois anos são gastas com mais frequência agora do que em 2013–16.</b>

## Could not verify

- The rendered chart axes were not supplied. The proposed scale wording in segments 270 and 278 follows the factor-of-ten reading in segment 286; the English phrase “jumps by ten” does not by itself distinguish an additive step from a multiplicative one.
- Segment 135’s English “instead of” construction is unclear about the direction of the method change. Segments 161–163 give 0.74 for the first-run proxy and 0.54 for the exact quarter-start method, but the intended wording of segment 135 could not be verified.
- Exact heading matches could not be checked for references whose destination text was not supplied, including “What survives the alternatives” in segment 182 and “Older coins explain part of the slowdown” in segment 234.

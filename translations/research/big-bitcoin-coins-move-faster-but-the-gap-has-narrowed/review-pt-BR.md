# Translation review: /pt/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `283b2c340c484085d2c73e2f9987302548a30ffb098cfca6b502f082d404dc6b`; 36731 tokens in, 6601 out; about $0.07.

## Verdict

Only after the fixes below. The main results and limitations are preserved overall, but several passages blur the distinction between spending frequency and movement speed, between coin size and turnover, or between spending a newly created output and spending the same output twice.

## Findings

- **F1** (major, segment 1): “Giram mais” does not make clear that large coins move more frequently, rather than accounting for a greater volume of movement.  
  Proposed fix: Moedas grandes de bitcoin se movem com mais frequência, mas a diferença diminuiu
- **F2** (major, segment 2): “O tamanho de uma moeda” drops “bitcoin” from the standalone description, and “as grandes giraram bem mais” leaves unclear whether the comparison is about frequency or volume.  
  Proposed fix: O tamanho de uma moeda de bitcoin prevê com que frequência ela se move? De 2014 a 2025, as moedas grandes foram gastas com muito mais frequência, mas a diferença caiu de cerca de 54 vezes para 6,5 vezes em 2023–25.
- **F3** (major, segment 74): “Os tamanhos ficam muito mais próximos” can be read as a change in the coin sizes themselves. The chart shows that the turnover values for the size bands are closer together.  
  Proposed fix: Em 2023–25 (pontos escuros), as taxas de rotatividade das diferentes faixas de tamanho ficam muito mais próximas entre si do que antes.
- **F4** (major, segment 79): “Moedas de tamanho extremo” does not specify the upper end of the size range; the heading refers only to the largest coins.  
  Proposed fix: As maiores moedas: um breve aumento nos gastos logo após a criação
- **F5** (major, segment 93): “Moedas regastas em poucas horas” can suggest that the same output was spent twice. The limitation concerns coins spent within hours of their creation.  
  Proposed fix: Moedas gastas poucas horas após a criação dificultam determinar o saldo desse grupo com base em registros datados por semana e por mês.
- **F6** (major, segment 95): “Os tamanhos de moeda se aproximaram uns dos outros” reads as though the sizes themselves changed. It was the turnover rates across size bands that converged.  
  Proposed fix: Depois de 2022, as taxas de rotatividade das diferentes faixas de tamanho se aproximaram, e não apenas entre as faixas de maior tamanho.
- **F7** (major, segment 138): “Moedas que são regastas rapidamente” suggests a second spend of the same coin, even though the sentence is describing outputs created and spent on the same day.  
  Proposed fix: o que eleva a taxa de rotatividade das moedas gastas logo após a criação.
- **F8** (major, segment 147): “Moedas de tamanho extremo” can include either end of the size distribution. The bound is specifically about the very largest coins.  
  Proposed fix: e delimita quanto do pico de 2020–22 depende das moedas de maior tamanho.
- **F9** (critical, segment 160): “Moedas de 10.000 BTC” reads as coins worth exactly 10,000 BTC. The English FAQ uses shorthand for the previously defined cohort of coins worth 10,000 BTC or more, which is the cohort addressed in the answer.  
  Proposed fix: Então as moedas de 10.000 BTC ou mais não eram importantes?
- **F10** (major, segment 196): “4,78 vezes mais velhas” can be read as an increase over the larger coins’ age rather than a ratio of 4.78 between the ages. The same issue carries over to “4,40 vezes”.  
  Proposed fix: Com a mesma composição de tipos de transação, a idade média no momento do gasto das moedas de 1.000–9.999 sats era 4,78 vezes a das moedas de 100 BTC ou mais (intervalo de 95%: 3,91–5,99; razão sem ajuste: 13,9). Nos envios simples com uma única entrada, a razão era de 4,40 (2,89–7,16). O período analisado foi 2014–2025.
- **F11** (major, segment 241): “Moedas gastas novamente em até um dia após a criação” suggests that an output was spent twice after it was created. The stock-bound problem concerns an output’s single spend within a day of creation.  
  Proposed fix: no caso das moedas gastas em até um dia após a criação
- **F12** (major, segment 244): “Moedas criadas e regastas dentro de uma faixa” suggests repeated spending of a single output. It also leaves “faixa” easy to mistake for a coin-size band rather than the 1,000-block bin used for dating.  
  Proposed fix: moedas criadas e gastas dentro do mesmo intervalo de 1.000 blocos
- **F13** (major, segment 298): “Moedas de tamanho extremo” does not identify which end of the size distribution was tested. The study bounds the contribution of the very largest coins, not both extremes.  
  Proposed fix: e delimita quanto do pico de 2020–22 depende das moedas de maior tamanho.

## Could not verify

- The rendered charts and any text embedded in the images beyond the supplied segments.
- The contents or availability of linked pages, files, and archives.

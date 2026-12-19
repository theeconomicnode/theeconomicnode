# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `246355eaffa02433f9bc2377ee334f974cd2b70f593d352cd112aff69e72acc1`; 37835 tokens in, 7951 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to clarify what the spending percentages measure, which version of the analysis produced each result, and what the study says about holding time and reproducibility.

## Findings

- **F1** (critical, segment 2): “Quanto é efeito da idade” drops “just older coins.” The unresolved question is how much of the overall slowdown is explained by the coins getting older alone, not how much age matters in general.  
  Proposed fix: O bitcoin como um todo é gasto menos; ainda não se sabe quanto dessa queda se deve apenas ao envelhecimento das moedas.
- **F2** (critical, segment 12): “Dois terços desse valor” can point back to the total value of the 2016–17 stock. The two-thirds figure is relative to the stock in 2023–25, not the earlier stock.  
  Proposed fix: <b>O bitcoin como um todo é gasto menos:</b> a parcela do valor das moedas existentes gasta a cada ano caiu de cerca da totalidade em 2016–17 para cerca de dois terços em 2023–25.
- **F3** (critical, segment 20): “No valor de um décimo dessas moedas” and “no valor de 40% delas” can be read as the value of a subset selected by coin count. The example takes both fractions of the coins’ total bitcoin value.  
  Proposed fix: Por exemplo, se durante o trimestre for gasto bitcoin equivalente a um décimo do valor total dessas moedas, a taxa anual é 0,4. Nesse ritmo, seria gasto em um ano o equivalente a 40% do valor total dessas moedas.
- **F4** (critical, segment 100): “352.633 bitcoins que já não existiam, mais do que todo o bitcoin já criado” makes it sound as if the 352.633 BTC alone exceeded total issuance. The English has the same attachment ambiguity, but the technical summary establishes that it was the inflated stock totals that exceeded issuance.  
  Proposed fix: Moedas já gastas em 2009 nunca tinham sido retiradas dos totais iniciais. Por isso, todos os totais a partir de 2010 incluíam 352.633 bitcoins que já não existiam e superavam a quantidade total de bitcoin criada até então.
- **F5** (critical, segment 190): “21% do seu valor” can refer to the older outputs’ own value. Both 21% and 39% refer to the value of the entire existing stock.  
  Proposed fix: Saídas com quatro anos ou mais detinham 21% do valor do estoque existente em 2016 e 39% em 2025.
- **F6** (critical, segment 193): “Datar as saídas pelo início da sua faixa [...] em vez de exatamente nos inícios de trimestre, mudou [...] de 0,74 [...] para 0,54” reads as if adopting the approximation produced 0.54. The English syntax also points in that direction, but the results table establishes the opposite: 0.74 came from the approximation, and 0.54 from the corrected data.  
  Proposed fix: A parcela atribuível ao envelhecimento passou de 0,74 (sustentada) com a datação pelo início da faixa de 1.000 blocos para 0,54 (em aberto) com os dados obtidos por cortes exatos nos inícios de trimestre: a leitura econômica do resultado em valor depende dessa escolha de medição.
- **F7** (critical, segment 317): “O tempo que uma pessoa a guardou” makes the limitation about how long someone held that particular coin. The English distinguishes the age of an output from how long a person held bitcoin.  
  Proposed fix: A idade de uma moeda não é uma medida de quanto tempo uma pessoa manteve bitcoin.
- **F8** (major, segment 322): “Cada resultado é reconstruído byte a byte” can describe how the reconstruction proceeds. The English says the reconstructed output is identical to the original, byte for byte.  
  Proposed fix: E a reconstrução reproduz cada resultado de forma idêntica, byte por byte.

## Could not verify

- The supplied segments allow comparison of the chart text and alt text, but not verification of how the labels appear in the rendered images or of the contents of linked files and archives.

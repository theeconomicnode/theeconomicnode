# Translation review: /pt/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `40a9f8b616453253cb9eb1eb840eae8c80239b4f23406dfc870d9160e2a829a8`; translation sha256 `97e08a66a332139139e73cc7288aaaef788895ce0a471ac16b6662d43e2c6007`; 34224 tokens in, 7731 out; about $0.07.

## Verdict

Publicável como tradução identificada somente após as correções abaixo. É preciso preservar a distinção entre um empate estatístico e a igualdade das parcelas, deixar claro o que as porcentagens em dólares medem e manter a transferência como unidade de análise na comparação com o estudo anterior.

## Findings

- **F1** (major, segment 19): “A parcela em dólares variou entre 1,7% e 5,1%” pode ser lido como a parcela denominada em dólares. A faixa anual se refere às saídas com valores classificados como redondos em dólares.  
  Proposed fix: A parcela de saídas com valores redondos em dólares variou entre 1,7% e 5,1% ao ano, um pouco mais alta em média do que em 2015–19.
- **F2** (major, segment 43): “A parcela em dólares” e “a parcela em bitcoin” podem sugerir uma divisão das saídas por moeda. A verificação compara dois critérios de arredondamento aplicados às mesmas saídas.  
  Proposed fix: A parcela de saídas com valores redondos em dólares está fortemente associada à amplitude de preço do dia, mas o ano de cruzamento não se altera. Nos dias calmos, essa parcela é muito maior: em 2025, foi de 5,5% nos dias mais calmos e de 1,2% nos mais voláteis. A parcela de saídas com valores redondos em bitcoin também foi um pouco maior nos dias voláteis, 2,8% ante 1,9%.
- **F3** (critical, segment 125): “Houve empate entre as duas medidas em cada ano de 2023–24” sugere que as parcelas foram iguais. “Tied” é a classificação definida no segmento 199: o intervalo da diferença inclui zero, sem implicar igualdade.  
  Proposed fix: Nos dias calmos, os dólares também estavam à frente em 2020–22 entre as transações simples, e o resultado foi classificado como “empate” em 2023 e 2024.
- **F4** (critical, segment 133): “Houve empate entre as duas medidas em cada ano de 2023–24” apresenta como igualdade das medidas o que o inglês relata como uma classificação estatística.  
  Proposed fix: Nos dias calmos, os dólares também estavam à frente em 2020–22, e o resultado foi classificado como “empate” em 2023 e 2024.
- **F5** (critical, segment 247): “Anos em que houve empate entre as duas medidas” perde a distinção entre os anos classificados como “tied” e anos em que as parcelas teriam sido iguais.  
  Proposed fix: E os dois anos classificados como “empate”, 2023–24, são justamente aqueles em que suspeitamos de distorção.
- **F6** (major, segment 266): “A parcela em dólares de 2024 (1,7%)” não deixa claro que 1,7% mede a frequência de valores redondos em dólares, e não a proporção de saídas denominadas em dólares.  
  Proposed fix: Em 2024, a parcela de saídas com valores redondos em dólares (1,7%) foi a mais baixa dos últimos anos.
- **F7** (critical, segment 270): “Valores em dólares inteiros muito mais frequentes nas transações com uma única transferência do que nas transações com várias transferências” permite ler a comparação como uma frequência por transação. O inglês compara transferências individuais nos dois grupos.  
  Proposed fix: cerca de 187 milhões de transferências, 23,7% delas em dólares inteiros em média, com uma proporção muito maior de valores em dólares inteiros entre as transferências feitas isoladamente do que entre as transferências incluídas em transações com várias transferências.

## Could not verify

- No segmento 271, o inglês não deixa claro se a comparação com o critério de 1.000 sats também se aplica aos dias calmos. A tradução mantém essa ambiguidade.

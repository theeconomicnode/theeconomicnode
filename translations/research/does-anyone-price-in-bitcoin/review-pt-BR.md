# Translation review: /pt/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `5ad6ba5d5ba39edff98f664061458386bf84aa249a4413758af27ec7476f6b14`; 38791 tokens in, 7808 out; about $0.08.

## Verdict

Publicável como tradução identificada somente após as correções abaixo. Elas esclarecem o que foi contado, a que se referem algumas porcentagens e o que o estudo afirma sobre seus resultados e suas revisões.

## Findings

- **F1** (major, segment 5): “Cada valor que suas transações já pagaram” sugere que o registro contém apenas valores pagos. O inglês se refere a todos os valores que saem das transações e distingue pagamentos, troco e transferências entre carteiras da mesma pessoa.  
  Proposed fix: O registro público do Bitcoin guarda cada valor que saiu de uma transação, seja um pagamento, um troco ou uma transferência entre carteiras da mesma pessoa.
- **F2** (major, segment 11): “Variou entre 1,7% e 5,1% ao ano” pode ser lido como uma taxa anual. Os extremos são as porcentagens observadas nos diferentes anos, não uma taxa anual de variação.  
  Proposed fix: A parcela anual de valores redondos em dólares ficou entre 1,7% e 5,1% e foi, em média, um pouco maior do que em 2015–19.
- **F3** (major, segment 12): “Onde estão os valores pequenos” soa como uma pergunta sobre a localização dos valores. O título inglês anuncia um panorama dos resultados de 2025.  
  Proposed fix: <b>Panorama dos valores pequenos em 2025:</b>
- **F4** (major, segment 55): “Máxima e mínima diárias da Kraken XBTUSD” não deixa clara a relação entre a fonte e o par negociado: XBTUSD é o par cujas máximas e mínimas foram obtidas na Kraken.  
  Proposed fix: Máxima e mínima diárias do par XBTUSD na <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a>.
- **F5** (major, segment 131): “Sem resposta” pode indicar que ninguém respondeu ao achado. “Unresolved” é o status da interpretação: a questão permanece em aberto.  
  Proposed fix: <b>Em aberto</b>
- **F6** (major, segment 155): “Não muda [...] a ordem das medidas” pode se referir à ordem em que as medidas são apresentadas. O inglês diz que a correção não muda a posição relativa das parcelas comparadas.  
  Proposed fix: Usar a razão exata reduz a parcela em dólares de cada ano em cerca de 0,1 ponto percentual (2025: de 3,94% para 3,82%) e não altera o resultado de nenhum teste nem muda qual parcela fica à frente nas comparações.
- **F7** (critical, segment 264): “A parcela escrita até o último satoshi” não identifica com clareza o que as porcentagens de 40%, 70% e 60,1% medem: a parcela de saídas cujos valores foram expressos com precisão de um satoshi.  
  Proposed fix: A parcela de saídas com valores expressos com precisão de um satoshi subiu de cerca de 40% em 2012 para mais de 70% nos anos recentes (60,1% no conjunto de todos os anos)
- **F8** (major, segment 273): “Uma equipe vermelha [...] e duas rodadas [...] foram respondidas” faz da equipe e das rodadas o objeto da resposta. A informação da trilha de auditoria é que os autores responderam a todos os achados dessas revisões.  
  Proposed fix: Respondemos aos achados de uma equipe vermelha (red team) de IA e de duas rodadas de revisão externa por IA (revisão por IA, não revisão por pares); cada achado e nossa respectiva resposta estão na pasta de revisões.
- **F9** (major, segment 354): “Cada fonte lida agora também diz” atribui às próprias fontes anteriores uma comparação com este estudo. No contexto do registro de revisões, a comparação foi acrescentada à apresentação de cada fonte neste estudo.  
  Proposed fix: Para cada fonte lida, o estudo agora também explica como seu resultado se relaciona com o trabalho citado (verificação de publicação 29, mostrada no índice de pesquisa).

## Could not verify

- Segmento 100: o material não permite determinar se o texto do link é o título oficial da página citada, caso em que o glossário exige manter o título em inglês e acrescentar a tradução entre colchetes.
- Segmento 290: o material não esclarece se “challenger” designa um agente, uma função ou uma etapa da revisão.

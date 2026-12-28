# Translation review: /pt/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `43d3b1c2db8f00c67a2d59bac368184d725bc6da726c125da5c8e8fc2c2c7851`; 16236 tokens in, 3716 out; about $0.07.

## Verdict

Only after the fixes below. The Portuguese needs to distinguish the three column totals, explain what the reported 3,9% measures, and state the study’s valuation method and limitations unambiguously.

## Findings

- **F1** (major, segment 6): “Some três colunas” can be read as adding the three columns together. The example needs a separate total for each column before the final calculation.  
  Proposed fix: Em uma planilha, separe as linhas de 2025 referentes a valores pequenos, some os valores de cada uma das três colunas separadamente, faça uma pequena conta e você chega a 3,9%, o mesmo número que o estudo informa.
- **F2** (major, segment 12): “Some as colunas” can be read as an instruction to add the columns together rather than to calculate a separate total for each one.  
  Proposed fix: Some separadamente os valores de cada uma destas colunas: <code>n</code>, <code>usd_near</code> e <code>usd_bg</code>.
- **F3** (critical, segment 13): “Moedas que eram redondas em dólares, depois de corrigir pelo acaso” obscures what the 3,9% measures. It is the amounts that were round in dollars, and the calculation discounts the effect of chance; it is not a correction made by chance. “Moedas” also lacks the required first-use gloss distinguishing pieces of bitcoin from currencies or whole bitcoins.  
  Proposed fix: Calcule (<code>usd_near</code> menos metade de <code>usd_bg</code>) dividido por <code>n</code>. Você deve obter 3,9%: a proporção dessas moedas (cada uma é uma porção separada de bitcoin, de qualquer tamanho) com valores redondos em dólares, descontado o efeito do acaso. Esse é o número informado no estudo.
- **F4** (major, segment 25): “10.000 sats” is the first use of “sats” on the page, but the translation does not explain what the unit measures.  
  Proposed fix: Antes de “Múltiplo de 10.000 sats”, acrescente: “Um sat é um cem milionésimo de um bitcoin.”
- **F5** (critical, segment 44): “As valoriza pelo preço de fechamento diário” can suggest that the table increases the outputs’ value. The English states a measurement convention: the table uses the daily closing price to calculate their value.  
  Proposed fix: Substitua “as valoriza pelo preço de fechamento diário” por “calcula o valor dessas saídas com base no preço de fechamento diário”.
- **F6** (major, segment 44): “Fora da cadeia” introduces “cadeia” without the required first-use gloss. “A partir dela” can also point to the quoted section rather than to the data, obscuring what the limitations apply to.  
  Proposed fix: Use “pagamentos feitos pela Lightning (rede de pagamentos fora da cadeia, ou seja, fora do registro público de transações do Bitcoin) ou dentro de contas de custódia”. Na última frase, substitua “a partir dela” por “a partir desses dados”.

## Could not verify

- Whether “O que não mostra” in segment 44 exactly matches the heading on the Portuguese study page; that heading was not supplied.
- Whether the full code examples were preserved; only inline code was supplied.

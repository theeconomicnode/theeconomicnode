# Translation review: /pt/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e4d7f4113dd4fdf4a9c85f612b5f2ceb6ad0b87825cfa5bb806989879785f1ad`; 22608 tokens in, 8566 out; about $0.07.

## Verdict

Only after the fixes below. The translation changes protected formulas and obscures several distinctions the glossary is meant to establish, including which transactions enter a measure, what is adjusted for chance, and how a fee rate differs from a total fee.

## Findings

- **F1** (major, segment 6): “Nunca muda no mesmo lugar” reads as a statement about where the wording appears. The English says the wording of an existing version is never overwritten.  
  Proposed fix: A redação de uma medida nunca é alterada na versão existente: uma mudança na definição dá origem a uma nova versão, datada, em nosso <a href="/methods/measures/">registro de medidas</a>.
- **F2** (major, segment 22): “Os blocos do bitcoin ficam mais lentos” can mean that blocks take longer to process. The title refers to blocks arriving less frequently.  
  Proposed fix: [Quando os blocos do bitcoin demoram mais para chegar, as taxas sobem]
- **F3** (major, segment 29): In “um acúmulo de moedas mais antigas não pareça menos gasto,” “gasto” can read as a participle describing the accumulation. The point is that a larger stock of older coins should not create the impression that there is less spending.  
  Proposed fix: Uma taxa de gasto que mantém fixa a composição por idade das moedas, para que o acúmulo de moedas mais antigas não dê a impressão de que há menos gasto.
- **F4** (major, segment 52): “Os blocos do bitcoin ficam mais lentos” can mean slower block processing rather than slower block arrivals.  
  Proposed fix: [Quando os blocos do bitcoin demoram mais para chegar, as taxas sobem]
- **F5** (critical, segment 63): “0,03” replaces “0.03” inside protected inline code. The decimal comma belongs in the Portuguese prose, not in the unchanged formula.  
  Proposed fix: <code class="f">ln(high ÷ low) ≤ 0.03 on the Kraken XBTUSD daily bar</code>
- **F6** (critical, segment 89): “100.000.000” and “10.000” replace “100,000,000” and “10,000” inside protected inline code, changing the notation of the divisor and the class cutoffs.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F7** (major, segment 120): “Tenta os mineradores” is unclear in this construction, and “eles o aproveitem” refers to making use of the reset. The English says there is no sign that miners act on the temptation the reset creates.  
  Proposed fix: [O reajuste da dificuldade de mineração do Bitcoin cria uma tentação para os mineradores. Não há sinal de que cedam a ela]
- **F8** (major, segment 133): “Eles o aproveitem” makes the reset itself the thing miners might use, rather than saying they might act on the temptation it creates.  
  Proposed fix: [O reajuste da dificuldade de mineração do Bitcoin cria uma tentação para os mineradores. Não há sinal de que cedam a ela]
- **F9** (major, segment 140): “Quanto mais lentos os blocos chegaram” describes the blocks as slower and leaves the comparison grammatically unclear. The measure compares the pace of block arrivals.  
  Proposed fix: Quanto a chegada dos blocos foi mais lenta no último dia de um período de dificuldade do que nos dias anteriores.
- **F10** (major, segment 148): “Eles o aproveitem” makes the reset itself the thing miners might use, rather than saying they might act on the temptation it creates.  
  Proposed fix: [O reajuste da dificuldade de mineração do Bitcoin cria uma tentação para os mineradores. Não há sinal de que cedam a ela]
- **F11** (major, segment 162): “Eles o aproveitem” makes the reset itself the thing miners might use, rather than saying they might act on the temptation it creates.  
  Proposed fix: [O reajuste da dificuldade de mineração do Bitcoin cria uma tentação para os mineradores. Não há sinal de que cedam a ela]
- **F12** (critical, segment 188): “mod 1.000 sats” changes the notation of the modulus inside protected inline code; read as a decimal, “1.000” would mean one rather than one thousand.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F13** (critical, segment 202): “mod 10.000 sats” changes the notation of the modulus inside protected inline code; read as a decimal, “10.000” would mean ten rather than ten thousand.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F14** (major, segment 209): “Líquido do acaso” is an opaque calque for a measure that subtracts the estimated share attributable to chance.  
  Proposed fix: Redondo em dólares (com desconto da parcela atribuída ao acaso)<a class="perm" href="#round-in-dollars" aria-label="Link to Round in dollars (net of chance)">#</a>
- **F15** (major, segment 210): “Líquido do acaso” makes the adjustment unclear and should match the corrected entry label.  
  Proposed fix: Link para Redondo em dólares (com desconto da parcela atribuída ao acaso)
- **F16** (critical, segment 214): “Que representa o acaso” does not make clear that half the share in the 3–5% band is used as a proxy for what chance would give, not as a direct measurement of chance.  
  Proposed fix: Para estimar a parcela atribuível ao acaso, usamos metade da proporção de moedas encontradas a 3–5% de distância dos valores de referência e subtraímos essa estimativa.
- **F17** (critical, segment 216): “0,5,” “2,5” and “$0,50” replace the source notation inside protected inline code. In particular, “2,5” blurs the distinction between a decimal and the comma-separated round points.  
  Proposed fix: <code class="f">near(±1%) − 0.5 × band(3–5% away), each as a share of counted outputs, over the round points 1, 2, 2.5, 5 × 10ⁿ dollars from $0.50</code>
- **F18** (critical, segment 218): “Deixam passar alguns valores redondos” can mean that the daily prices let some amounts pass the roundness test. The limitation is the opposite: some genuinely round amounts are missed.  
  Proposed fix: Com preços diários, alguns valores redondos não são identificados em dias de muita volatilidade.
- **F19** (critical, segment 227): “Um cem-milionésimo” does not clearly express one part in a hundred million and can be misread as one hundred millionths.  
  Proposed fix: A pequena unidade do bitcoin: um sat equivale a uma parte de um bitcoin dividido em cem milhões de partes iguais.
- **F20** (major, segment 237): “Usam estas” can point to “saídas,” the nearest feminine plural noun. The English refers to simple transactions as the basis for the main round-amount figures.  
  Proposed fix: Uma transação com uma ou duas saídas que não é uma consolidação. Nossos principais números sobre valores redondos se baseiam nessas transações.
- **F21** (major, segment 239): “Lotes têm dez ou mais saídas” can be read as applying the threshold to a group of separate transactions. It applies to transactions in the batch category.  
  Proposed fix: Transações em lote têm dez ou mais saídas e são apresentadas separadamente.
- **F22** (critical, segment 265): “O definem depois do fato” says the older protocols set the threshold after the fact. “State it” says they report it after the fact, without saying when they decided on it.  
  Proposed fix: Alguns protocolos mais antigos registram esse limite depois do teste e deixam isso explícito.
- **F23** (major, segment 267): “Eles o aproveitem” makes the reset itself the thing miners might use, rather than saying they might act on the temptation it creates.  
  Proposed fix: [O reajuste da dificuldade de mineração do Bitcoin cria uma tentação para os mineradores. Não há sinal de que cedam a ela]
- **F24** (major, segment 307): “Os blocos do bitcoin ficam mais lentos” can mean slower block processing rather than slower block arrivals.  
  Proposed fix: [Quando os blocos do bitcoin demoram mais para chegar, as taxas sobem]
- **F25** (major, segment 311): “Taxa por espaço” can mean a fee charged for space, rather than a rate per unit of block space.  
  Proposed fix: Taxa típica por unidade de espaço no bloco em um período<a class="perm" href="#fee-rate-percentile" aria-label="Link to Typical fee rate in a period">#</a>
- **F26** (major, segment 312): “Taxa por espaço” does not distinguish a fee rate from a fee. The link label should match the corrected entry label.  
  Proposed fix: Link para Taxa típica por unidade de espaço no bloco em um período
- **F27** (critical, segment 314): “O décimo mais barato” and “o décimo mais caro” can denote the single tenth-ranked transaction at each end, rather than a tenth of the transactions at each end of the distribution.  
  Proposed fix: Quanto se pagou por espaço em bloco, em um período de duas semanas, na décima parte das transações com as menores taxas por unidade de espaço, no meio da distribuição ou na décima parte com as maiores taxas por unidade de espaço.
- **F28** (critical, segment 316): “Da taxa de cada bloco” and “As taxas” can be read as monetary fees. The measure takes the median of the blocks’ percentile fee rates, expressed in sats per virtual byte.  
  Proposed fix: Para um período de dificuldade e um percentil (10º, 50º ou 90º): o valor mediano, entre os blocos do período com pelo menos duas transações, da taxa por unidade de espaço de cada bloco nesse percentil. Essas taxas são expressas em sats por byte virtual, uma unidade de espaço no bloco.
- **F29** (critical, segment 320): “Taxas oferecidas pelo espaço” does not preserve the distinction that the limitation makes: the measure shows rates per unit of space, not total fees paid by individual users.  
  Proposed fix: Mostra as taxas oferecidas por unidade de espaço no bloco, não quanto cada usuário pagou no total. Os percentis contam transações, não o tamanho delas.
- **F30** (major, segment 322): “Os blocos do bitcoin ficam mais lentos” can mean slower block processing rather than slower block arrivals.  
  Proposed fix: [Quando os blocos do bitcoin demoram mais para chegar, as taxas sobem]
- **F31** (major, segment 335): “Um saldo de trabalho o aumenta” is unclear: “saldo de trabalho” does not identify an operating balance, and “o” can refer to the balance rather than to turnover.  
  Proposed fix: Giro de moedas, não de pessoas. Quando um mesmo dono movimenta muitas vezes um saldo que usa no dia a dia, o giro aumenta.

## Could not verify

- Whether the rendered page applies the separately supplied Portuguese accessibility labels to the permalink anchors. The inline HTML supplied for review retains the English aria-label values.

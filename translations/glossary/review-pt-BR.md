# Translation review: /pt/glossary/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8b243fb2f684e2de587dd72df3e2499e4db9c14cc8a31b8124ead253109c09c0`; 22665 tokens in, 6862 out; about $0.06.

## Verdict

Publicar como tradução identificada somente após as correções abaixo. Três fórmulas não preservam o código original, e alguns trechos deixam ambíguos a unidade do sat, os critérios de contagem ou as limitações metodológicas.

## Findings

- **F1** (major, segment 10): «Ir para uma letra» faz o leitor esperar um índice pelas iniciais em português. O índice do segmento 11 mantém as iniciais inglesas: por exemplo, «Taxa de gasto padronizada por idade» aparece sob A.  
  Proposed fix: Ir para a letra inicial do verbete em inglês
- **F2** (major, segment 75): Em «uma saída de transação não gasta», «não gasta» pode qualificar a transação. O inglês diz que é a saída que ainda não foi gasta.  
  Proposed fix: Tecnicamente, é uma saída de transação que ainda não foi gasta.
- **F3** (critical, segment 89): «100.000.000» e «10.000» alteram os literais da fórmula. A regra de localização dos separadores não se aplica ao código inline, que deve permanecer intacto.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F4** (major, segment 156): «Diferença entre o último bloco e seus vizinhos» não identifica a diferença como um intervalo de tempo; pode ser entendida como uma diferença entre os próprios blocos.  
  Proposed fix: Medido em segundos por período, a partir do intervalo de tempo entre o último bloco e seus vizinhos, em comparação com o mesmo valor calculado para os demais blocos do período.
- **F5** (critical, segment 188): «mod 1.000» altera o literal «mod 1,000» no código inline e permite ler o divisor como 1 em vez de mil.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F6** (major, segment 200): «Não podem passar» pode ser lido como uma restrição à movimentação das moedas. O inglês só diz que elas não satisfazem o critério de valor redondo.  
  Proposed fix: Moedas com valor inferior a 10.000 sats não podem ser classificadas como redondas por esse critério.
- **F7** (critical, segment 202): «mod 10.000» altera o literal «mod 10,000» no código inline e permite ler o divisor como 10 em vez de dez mil.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F8** (critical, segment 227): «Cem-milionésimo» pode ser lido como «cem milionésimos». O inglês define um sat como uma parte em cem milhões de um bitcoin.  
  Proposed fix: A pequena unidade do bitcoin: um sat é uma de cem milhões de partes iguais de um bitcoin.
- **F9** (critical, segment 265): Em «os declaram depois do teste», o pronome plural não retoma «o limite», e «depois do teste» especifica um marco temporal que o inglês não nomeia. A ressalva é que alguns protocolos antigos registram o limite retrospectivamente e informam que fizeram isso.  
  Proposed fix: Alguns protocolos mais antigos registram esse limite retrospectivamente e deixam isso explícito.
- **F10** (major, segment 289): A sequência «sats gastos durante o trimestre de moedas que existiam no início» não liga claramente os sats gastos ao conjunto de moedas elegíveis. O numerador inclui apenas sats provenientes das moedas que já existiam no início do trimestre; o denominador inclui todos os sats desse conjunto inicial.  
  Proposed fix: Para cada trimestre de três meses: 4 × (sats gastos durante o trimestre provenientes das moedas que já existiam no início do trimestre) ÷ (total de sats nas moedas que existiam no início do trimestre).
- **F11** (major, segment 314): Em «a mediana [...] das transações pagou», uma estatística aparece como se fosse quem pagou. O inglês se refere ao que foi pago no meio da distribuição, em contraste com os décimos mais barato e mais caro.  
  Proposed fix: Quanto se pagou por espaço em um bloco, em um período de duas semanas, no décimo mais barato das transações, no meio da distribuição ou no décimo mais caro.
- **F12** (major, segment 331): «A faixa gastou dez vezes suas posses médias» pode sugerir dez atos de gasto. O valor 10 compara o total de sats gastos com o saldo médio da faixa, sem contar quantas vezes cada moeda se moveu.  
  Proposed fix: Um giro de 10 significa que o total de sats gastos no ano foi dez vezes o saldo médio da faixa.

## Could not verify

- O funcionamento do índice por letras, dos filtros, dos links e dos botões de cópia na página renderizada.

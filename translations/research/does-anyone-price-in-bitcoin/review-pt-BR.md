# Translation review: /pt/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `40a9f8b616453253cb9eb1eb840eae8c80239b4f23406dfc870d9160e2a829a8`; translation sha256 `6d512191e1f9ca5414cb68a231f30e2be799f11b09ac720931553c1371159b98`; 31712 tokens in, 10765 out; about $0.09.

## Verdict

Somente após as correções abaixo. A tradução precisa distinguir com clareza os múltiplos exatos de sats de valores únicos ou limites de contagem, preservar a diferença entre queda de frequência e desaparecimento e esclarecer trechos sobre o alcance dos resultados e as regras do estudo.

## Findings

- **F1** (major, segment 2): «Cada bloco desde 2010, testando previsões» deixa o gerúndio ligado a «cada bloco» e não diz claramente que o estudo analisou todos os blocos e testou as previsões congeladas.  
  Proposed fix: Analisamos todos os blocos desde 2010 e testamos previsões congeladas antes da abertura dos dados.
- **F2** (critical, segment 6): «Desaparecimento gradual» sugere que os valores redondos em bitcoin estão deixando de existir. «Fading» descreve uma perda de frequência, não o desaparecimento.  
  Proposed fix: A maior parte da mudança de longo prazo vem da queda na frequência dos valores redondos em bitcoin.
- **F3** (critical, segment 19): «A parcela redonda em 1.000 sats» não deixa claro que as médias se referem a saídas com valores que são múltiplos exatos de 1.000 sats, não apenas a saídas de 1.000 sats.  
  Proposed fix: A parcela de saídas com valores que eram múltiplos exatos de 1.000 sats teve média de 21,5% em 2015–19 e de 6,7% em 2022–26.
- **F4** (major, segment 49): «Faixa de fundo» pode ser entendida como uma faixa inferior de valores. A expressão se refere à faixa usada como referência para estimar quantas saídas cairiam perto de um valor redondo por acaso.  
  Proposed fix: O troco pode ser contado como redondo em bitcoin, ficar perto de um valor redondo em dólares ou cair na faixa de referência usada para estimar o acaso, então pode alterar qualquer uma das parcelas.
- **F5** (major, segment 50): «À medida que as taxas subiam» pode remeter a juros ou a outras taxas. O inglês se refere às taxas de transação, e o glossário fixa «taxa» para «fee».  
  Proposed fix: à medida que as taxas de transação subiam
- **F6** (major, segment 51): «Dedução da taxa do valor enviado» acrescenta que a taxa é deduzida especificamente do valor enviado. Neste trecho, o inglês menciona a dedução de taxas sem especificar de onde são deduzidas.  
  Proposed fix: dedução de taxas e seleção de moedas
- **F7** (major, segment 103): «Uma classificação ordena os resultados» sugere que os resultados são postos em ordem. Aqui, as regras definem em que categoria cada resultado se enquadra.  
  Proposed fix: uma classificação agrupa os resultados em categorias segundo regras fixadas de antemão
- **F8** (major, segment 103): «Qualificam» pode sugerir que evidências posteriores validam um achado. «Qualify» significa, nesse contexto, que elas introduzem ressalvas ao achado.  
  Proposed fix: O status só muda quando evidências posteriores reproduzem um achado, introduzem ressalvas a ele ou o contradizem; este relatório nunca é reescrito.
- **F9** (critical, segment 104): «2,0% eram redondas em 10.000 sats» deixa ambíguo se a porcentagem se refere ao valor de 10.000 sats ou aos seus múltiplos exatos. O achado usa os múltiplos.  
  Proposed fix: e 2,0% tinham valores que eram múltiplos exatos de 10.000 sats.
- **F10** (critical, segment 105): «Contando até 1.000 sats» faz de 1.000 sats um possível limite superior de contagem. O critério usa múltiplos exatos de 1.000 sats, inclusive acima desse valor.  
  Proposed fix: Pelo critério dos múltiplos exatos de 1.000 sats, 5,6% das mesmas saídas eram redondas em bitcoin, então o arredondamento em bitcoin ainda lidera nesse nível mais fino.
- **F11** (critical, segment 106): «Saídas simples pequenas redondas em 1.000 sats» atribui a categoria «simples» às saídas, não às transações, e não identifica 1.000 sats como o passo de uma série de múltiplos exatos.  
  Proposed fix: Entre as saídas pequenas em transações simples, a parcela com valores que eram múltiplos exatos de 1.000 sats teve média de 21,5% em 2015–19 e de 6,7% em 2022–26.
- **F12** (critical, segment 108): «10,9% eram redondas em 10.000 sats» deixa ambíguo se a porcentagem se refere ao valor de 10.000 sats ou aos seus múltiplos exatos. O achado usa os múltiplos.  
  Proposed fix: 10,9% tinham valores que eram múltiplos exatos de 10.000 sats, contra 0,4% com valores redondos em dólares.
- **F13** (critical, segment 109): «Pela primeira vez em 2025» afirma que nunca houve uma vantagem anterior, mas a mesma frase registra uma vantagem em 2020–22 nos dias calmos. O inglês «first lead» é ambíguo aqui; a regra explicitada no segmento 223 aponta para o início da vantagem que se mantém nos anos seguintes.  
  Proposed fix: A vantagem duradoura dos dólares começa em 2025, tanto considerando todos os dias quanto considerando apenas os dias calmos; nos dias calmos, os dólares também estavam à frente em 2020–22, e 2023–24 ficaram empatados.
- **F14** (critical, segment 112): «Não é evidência de preços» pode ser lido como uma afirmação sobre a existência de preços. A limitação é que o padrão não permite tirar conclusões sobre a definição de preços.  
  Proposed fix: O arredondamento em bitcoin das saídas grandes é compatível com movimentações de custódia, de corretoras e de tesouraria, mas não constitui evidência sobre a definição de preços; os dados não conseguem distinguir essas movimentações.
- **F15** (major, segment 132): «A pressão das taxas» não identifica as taxas de transação e pode ser lida como referência a juros.  
  Proposed fix: A pressão das taxas de transação e a Lightning podem ter tirado da cadeia usuários que fazem as contas em sats.
- **F16** (major, segment 133): «Ajuste uniforme de acaso» pode sugerir que o ajuste é uniforme, embora as duas subtrações sejam diferentes. A uniformidade é uma hipótese sobre o acaso. «Ponto percentual» também deixa explícita a unidade das subtrações e da diferença restante.  
  Proposed fix: O ajuste do protocolo para o acaso nos sats, sob a hipótese de uma distribuição uniforme (subtrair 0,01 ponto percentual da parcela de 10.000 sats e 0,1 ponto percentual da de 1.000), não inverte nenhum resultado, mas reduz para 0,03 ponto percentual a vantagem, em 2026, dos múltiplos de 1.000 sats sobre os valores redondos em dólares.
- **F17** (critical, segment 240): «Os dólares também lideram a 10.000 sats» pode ser lido como um resultado para saídas no valor de 10.000 sats. O resultado compara a parcela redonda em dólares com a parcela de valores múltiplos exatos de 10.000 sats.  
  Proposed fix: Agrupando todos os formatos, a parcela redonda em dólares também supera a parcela de múltiplos exatos de 10.000 sats em 2025 (3,66% contra 2,34%) e em 2026 (2,63% contra 1,65%).
- **F18** (major, segment 242): «Picos de taxas após o halving» não identifica as taxas de transação e pode levar o leitor a entender outra taxa como uma das possíveis causas.  
  Proposed fix: os picos nas taxas de transação após o halving de abril de 2024 e carteiras que deduzem as taxas de transação do valor enviado
- **F19** (critical, segment 245): «Saídas não nulas» não explicita o que deve ser diferente de zero. O estudo citado selecionou saídas pelo valor monetário, não por uma classificação da saída como nula ou não nula.  
  Proposed fix: O estudo mediu a precisão decimal de cerca de 1,28 bilhão de saídas com valor diferente de zero até o bloco 613.999.
- **F20** (major, segment 302): «Para facilitar a leitura e abrir os links» apresenta a abertura dos links como finalidade da revisão. O inglês diz que a revisão verificou a legibilidade e se os links eram acessíveis.  
  Proposed fix: <span class="muted">Motivo: revisão da página publicada pelo fundador para verificar a legibilidade e se os links podiam ser abertos.</span>
- **F21** (major, segment 306): «Com esse trabalho vinculado» pode significar apenas que o trabalho anterior foi associado ao estudo. O padrão exige que haja um link para o trabalho anterior mencionado.  
  Proposed fix: <span class="muted">Por quê: padrão de originalidade (decisão do fundador, 12 de dezembro de 2026): cada estudo informa na camada de métodos o que acrescenta a trabalhos anteriores e inclui links para esses trabalhos.</span>

## Could not verify

- Os títulos oficiais das páginas internas vinculadas nos segmentos 81 e 82 não foram fornecidos. Não foi possível verificar se o texto dos links cita esses títulos e, portanto, se deve manter o inglês seguido da tradução entre colchetes.
- No segmento 224, o material não permite confirmar se «committed» se refere especificamente a um commit no repositório, como diz a tradução, ou se indica apenas que a escolha foi formalmente fixada antes da execução.

# Translation review: /pt/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `426228772ecd8a000d8ebb4cd05185a16122381790381e575d5dbb7fe2493471`; 16400 tokens in, 5474 out; about $0.09.

## Verdict

Only after the fixes below. The Portuguese changes the comparison in the 2025 finding, drops the study period from a translated title, and obscures several distinctions about what the studies measured.

## Findings

- **F1** (major, segment 2): In the standalone description, «gasto» can be read as spending on purchases because the explanation appears only in the page body. «Os estudos» also drops the source's identification of the studies as ours.  
  Proposed fix: Primeira vez por aqui? Comece por uma pergunta simples sobre dinheiro, como «O bitcoin é gasto ou guardado?» («gasto» quer dizer movimentado na rede, não necessariamente pago a alguém), e veja o que nossos estudos encontraram e o que não podem mostrar.
- **F2** (major, segment 9): «Manipular as regras» can mean tampering with the rules themselves. The question is whether miners can take advantage of the rules as they exist.  
  Proposed fix: <a href="#miners">Os mineradores podem se aproveitar das regras do Bitcoin?</a>
- **F3** (major, segment 10): «Divisa» can imply a foreign currency, and «valores registrados na rede do Bitcoin» shifts the question from the currency used to set bitcoin amounts to how values are recorded on the network.  
  Proposed fix: <a href="#dollars">Em que moeda são definidos os valores em bitcoin?</a>
- **F4** (critical, segment 21): «Valores redondos em dólares inteiros» conflates whole-dollar values with round dollar figures. «Eram igualmente redondas em bitcoin» compares how round the amounts were, not how often they were round.  
  Proposed fix: Em 2025, as moedas pequenas (abaixo de US$ 100) muitas vezes tinham valores em dólares inteiros, sem centavos, mas era igualmente frequente que tivessem valores redondos em bitcoin.
- **F5** (critical, segment 24): The bracketed Portuguese title omits «2014–25» and leaves out bitcoin, so «moedas grandes» does not name the subject on its own. «Mas menos nos últimos tempos» can also suggest an absolute decline in spending rather than a narrowing of the difference.  
  Proposed fix: [Em 2014–25, as moedas grandes de bitcoin foram gastas com mais frequência, mas a diferença diminuiu nos últimos tempos]
- **F6** (major, segment 32): «Divisa» can imply a foreign currency, and «valores registrados na rede do Bitcoin» shifts the question from the currency used to set bitcoin amounts to how values are recorded on the network.  
  Proposed fix: Em que moeda são definidos os valores em bitcoin?
- **F7** (major, segment 37): «Cinquenta dólares» preserves the value but removes the displayed example of a round figure from the Portuguese title. Keep the figure in digits.  
  Proposed fix: [Os valores em bitcoin coincidem com números redondos em dólares, como US$ 50?]
- **F8** (major, segment 46): «Taxas por unidade de tamanho» leaves the denominator unspecified instead of using the fixed term for fee rates, «taxas por byte».  
  Proposed fix: <b>Por que está neste roteiro:</b> Mostra que as taxas por byte subiram quando os blocos vinham mais devagar do que o normal, e que o aumento foi maior nas transações mais baratas.
- **F9** (major, segment 47): «Um grupo que o fizesse poderia não aparecer nesses totais» can be read as a limitation on identifying the group. The limitation is that the totals might not reveal that a single group withheld block space.  
  Proposed fix: <b>O que não mostra:</b> O estudo não permite concluir que grupos de mineradores nunca deixem espaço nos blocos sem uso de propósito; se um único grupo fizesse isso, o efeito poderia não aparecer nesses totais.
- **F10** (major, segment 52): «Manipular as regras» can mean tampering with the rules themselves. The question is whether miners can take advantage of the rules as they exist.  
  Proposed fix: Os mineradores podem se aproveitar das regras do Bitcoin?
- **F11** (major, segment 55): «Tempos de bloco» does not tell a general reader that the first measure is the interval between blocks, distinct from the times written on the blocks. The placement of «grande o bastante» also makes it harder to see that the relevance threshold applies to both measures.  
  Proposed fix: Em 235 períodos de duas semanas do Bitcoin, a média da rede como um todo não mostrou nenhum padrão grande o bastante para ser relevante, nem nos intervalos entre blocos nem nos horários registrados nos blocos.
- **F12** (major, segment 56): «Distorcer a regra» suggests changing the rule itself. The study tests whether miners worked together to influence the result of the adjustment under that rule.  
  Proposed fix: <b>Por que está neste roteiro:</b> Testa se os mineradores agiram em conjunto para manipular o resultado do reajuste de dificuldade da mineração que ocorre a cada duas semanas.
- **F13** (major, segment 59): «Taxas por unidade de tamanho» leaves the denominator unspecified instead of using the fixed term for fee rates, «taxas por byte».  
  Proposed fix: <b>Por que está neste roteiro:</b> Examina o ritmo de chegada dos blocos do ponto de vista do usuário: as taxas por byte foram mais altas quando os blocos chegavam mais devagar.

## Could not verify

- Whether the label «O que não mostra» matches the corresponding section headings on the linked Portuguese study pages, which were not supplied.

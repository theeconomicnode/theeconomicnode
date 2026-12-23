# Translation review: /pt/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `679b243c49df169ec29c1f4b211b1d44e201137398928ba616dd8a25c8a3ed6a`; 16045 tokens in, 6014 out; about $0.05.

## Verdict

Only after the fixes below. The main publication blockers are wording that obscures what was measured, what the studies cannot show, and the distinction between moving bitcoin and paying someone.

## Findings

- **F1** (major, segment 2): In the standalone description, «O bitcoin é gasto ou guardado?» leaves the first use of «gasto» unexplained, so readers can take it to mean purchases. The gloss later on the page will not travel with the description. «Os estudos» also drops «our».  
  Proposed fix: É sua primeira vez aqui? Comece por uma pergunta simples sobre dinheiro, como «O bitcoin é gasto (isto é, movimentado na rede, não necessariamente usado para pagar alguém) ou guardado?», e veja o que nossos estudos encontraram e o que não podem mostrar.
- **F2** (major, segment 9): «Manipular as regras» can mean changing the rules themselves. «Game Bitcoin’s rules» asks whether miners can take advantage of the rules as they exist.  
  Proposed fix: <a href="#miners">Os mineradores podem se aproveitar das regras do Bitcoin?</a>
- **F3** (major, segment 10): «Valores registrados na rede do Bitcoin» says where the values are recorded, but not that they are bitcoin amounts. «Divisa» can also suggest foreign currencies only, whereas the question includes bitcoin as a possible unit.  
  Proposed fix: <a href="#dollars">Em que moeda são definidos os valores registrados em bitcoin?</a>
- **F4** (major, segment 16): «Cada estudo se sustenta por si só» can read as an assurance that each study’s evidence is sufficient on its own. In this reading instruction, «stands on its own» means that the studies do not have to be read as a sequence.  
  Proposed fix: <b>Como ler um roteiro.</b> Os números indicam uma ordem de leitura sugerida, não uma sequência de etapas comprovadas. Cada estudo pode ser lido de forma independente.
- **F5** (major, segment 21): «Nas principais unidades redondas do bitcoin» sounds as if the units themselves are round. The comparison is between amounts that are round in dollars and amounts that are round on the main bitcoin scales.  
  Proposed fix: Hoje, entre os valores pequenos registrados na rede do Bitcoin, é mais comum encontrar valores redondos em dólares do que valores redondos nas principais escalas em bitcoin, sobretudo porque os valores redondos em bitcoin se tornaram muito mais raros.
- **F6** (major, segment 32): «Valores registrados na rede do Bitcoin» omits that the recorded amounts are in bitcoin, and «divisa» can make the question sound limited to foreign currencies.  
  Proposed fix: Em que moeda são definidos os valores registrados em bitcoin?
- **F7** (major, segment 40): «Em que divisa essa pessoa pensa» can be read as referring only to foreign currencies. The limitation applies to any currency the sender might think in, including bitcoin.  
  Proposed fix: <b>O que não mostra:</b> Valores redondos em dólares são uma pista da unidade em que um valor foi definido, não uma prova. Eles não mostram onde mora quem enviou, em que moeda pensa, nem se foi uma pessoa ou um software que escolheu o dólar.
- **F8** (major, segment 45): «A faixa barata do mercado de taxas foi a que mais subiu» makes the range itself sound like what rose. The finding is that fee rates rose most at the low end.  
  Proposed fix: De 2016 a 2024, as taxas por unidade de tamanho da transação foram mais altas nos períodos em que o Bitcoin produziu menos blocos por dia, e as taxas mais baixas foram as que mais subiram.
- **F9** (critical, segment 47): «Retêm espaço» does not clearly convey deliberately leaving block space unused, and «um grupo que o fizesse poderia não aparecer» makes the group sound like what might go undetected. The limitation is that the group’s behavior might not be visible in the totals.  
  Proposed fix: <b>O que não mostra:</b> O estudo não permite concluir que grupos de mineradores nunca deixem de usar, de propósito, parte do espaço disponível nos blocos. Se um grupo fizer isso, essa prática pode não aparecer nesses totais.
- **F10** (major, segment 52): «Manipular as regras» can mean altering the rules themselves, rather than taking advantage of how the existing rules work.  
  Proposed fix: Os mineradores podem se aproveitar das regras do Bitcoin?
- **F11** (major, segment 55): «Os blocos não ficaram sensivelmente mais lentos» can be read as a claim about the speed of processing individual blocks. The finding concerns whether the pace at which blocks were produced slowed meaningfully.  
  Proposed fix: Em 235 períodos de duas semanas desde 2009, não encontramos sinal de que os mineradores, em conjunto, tenham facilitado a mineração do período seguinte: o ritmo de produção dos blocos não diminuiu de forma relevante, e os horários registrados foram deslocados muito pouco.

## Could not verify

- Whether the cited titles and repeated section labels match the exact titles and headings on the linked study pages; those pages were not supplied.
- Whether the localized title attributes from segments 13–15 replace the English values shown in segment 12 when the HTML is assembled.

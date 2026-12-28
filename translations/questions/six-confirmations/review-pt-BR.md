# Translation review: /pt/questions/six-confirmations/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `fb21d61bb34c7ed951452871f3e7181221350835ff70dd782fd675f246825226`; 11783 tokens in, 4139 out; about $0.03.

## Verdict

Only after the fixes below. The description weakens the study’s main limitation and drops the comparison that defines the finding. The translation also needs to distinguish waiting from expecting and explain that spending a coin means moving it on the blockchain, not necessarily making a payment.

## Findings

- **F1** (major, segment 1): In the standalone title, “esperam seis confirmações” can mean that people expect six confirmations. The English asks whether they wait until there are six.  
  Proposed fix: As pessoas esperam até que haja seis confirmações no Bitcoin?
- **F2** (critical, segment 2): “A blockchain não mostra” says the blockchain does not show whether anyone waited. The English states a limitation: the blockchain cannot show it.  
  Proposed fix: A blockchain não permite saber se alguém esperou.
- **F3** (critical, segment 2): “Mais moedas de bitcoin foram gastas” leaves out what the count was higher than. The English fragment starts that comparison, and segment 8 supplies it in full: there were more coins spent around the one-hour mark than just before or just after.  
  Proposed fix: De 2015 a 2018, mais moedas de bitcoin foram gastas cerca de uma hora (seis a sete blocos) depois de chegarem do que pouco antes ou pouco depois dessa marca.
- **F4** (major, segment 2): In the standalone description, “moedas de bitcoin foram gastas” can be read as whole bitcoins used to pay for something. The count is of separate pieces of bitcoin of any size that were moved, whether or not there was a payment.  
  Proposed fix: mais moedas de bitcoin (porções separadas de qualquer tamanho) foram gastas (isto é, movidas na blockchain, não necessariamente em um pagamento)
- **F5** (major, segment 5): “Esperam seis confirmações” again leaves open whether people expect six confirmations or wait for them.  
  Proposed fix: As pessoas esperam até que haja seis confirmações no Bitcoin?
- **F6** (major, segment 6): “Uma peça de bitcoin esperando para ser gasta” makes the coin sound like it is doing the waiting and does not explain “gasta” at its first use in the body. In this study, it means moved on the blockchain, not necessarily used to pay.  
  Proposed fix: Uma moeda é uma porção separada de bitcoin disponível para ser gasta (isto é, movida na blockchain, não necessariamente em um pagamento).
- **F7** (major, segment 7): “O que o estudo achou” can read as what the study thought rather than what it found. The heading introduces empirical findings, not an opinion.  
  Proposed fix: O que o estudo encontrou
- **F8** (major, segment 12): “Quanto esperar” can mean how much to expect, and “cada serviço escolhe a sua espera” does not clearly say that each service sets the length of its waiting period.  
  Proposed fix: Isto é sobre como ler a blockchain, não sobre quanto tempo esperar. Nenhuma regra do Bitcoin diz quando um pagamento passa a valer como definitivo: cada serviço define seu próprio tempo de espera.

## Could not verify

- Segment 2’s English description is cut off after “than just before o”. Segment 8 supplies the full comparison, but the exact continuation of the description cannot be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description loses the approximation around one hour and overstates how much the pattern faded. The service copy also needs to clarify what the analyses use, what clients receive, and what the link leads to.

- **F9** (critical, segment 2): “uma hora” drops “about,” making the timing sound exact.  
  Proposed fix: cerca de uma hora (seis a sete blocos)
- **F10** (critical, segment 2): “quase tudo sumiu” says almost all of something vanished, which is stronger than “mostly faded” and leaves unclear that what faded was the difference in coin counts.  
  Proposed fix: ; essa diferença depois diminuiu em grande parte.
- **F11** (major, segment 2): In the standalone description, “foram gastas” can be read as purchases. The count is of coins moved on the blockchain, not necessarily used in payments.  
  Proposed fix: foram gastas (ou seja, movimentadas na blockchain, não necessariamente em pagamentos)
- **F12** (major, segment 14): “sobre a blockchain pública do Bitcoin” makes the blockchain the subject of the analyses; the English says the analyses use the public blockchain.  
  Proposed fix: Fazemos análises de uma única pergunta com dados da blockchain pública do Bitcoin.
- **F13** (major, segment 14): “uma nota curta sobre o método, os dados e o código” can read as a note about all three. The English lists the methods note, data, and code as separate deliverables.  
  Proposed fix: Uma análise focada trata de uma única pergunta, segue um único método explicitado e é entregue com uma breve nota metodológica, além dos dados e do código.
- **F14** (major, segment 15): “os tamanhos” does not tell readers that the link shows the available scopes of commissioned analyses; it reads like a reference to physical sizes.  
  Proposed fix: <a href="/work-with-us/">Veja as opções de escopo e exemplos de perguntas</a>

## Minimal-diff review, 2026-12-28

Segments [2, 8, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

A tradução pode ser publicada como tradução identificada somente após as correções abaixo. A descrição torna exato um intervalo aproximado e exagera quanto do excedente desapareceu; o texto também precisa preservar o marco temporal do período posterior e distinguir o porte dos serviços oferecidos de seu escopo.

- **F15** (critical, segment 2): “Uma hora” omite “about” e faz parecer exato o intervalo em que mais moedas foram gastas.  
  Proposed fix: De 2015 a 2018, mais moedas de bitcoin foram gastas cerca de uma hora (seis a sete blocos) depois de chegarem do que logo antes ou logo depois.
- **F16** (critical, segment 2): “Quase todo o extra sumiu” transforma “most” em “almost all”. Além disso, “o extra” não deixa claro, em uma descrição lida isoladamente, que se trata de um excedente na contagem de moedas gastas.  
  Proposed fix: Anos depois, a maior parte desse excedente na contagem de moedas gastas havia desaparecido.
- **F17** (major, segment 2): Lido isoladamente, “moedas de bitcoin foram gastas” pode sugerir uma contagem de bitcoins inteiros usados em compras. O glossário pede que o primeiro uso esclareça que cada moeda é uma porção separada de bitcoin e que gastar, aqui, não implica pagamento.  
  Proposed fix: Mais moedas de bitcoin (porções separadas de bitcoin) foram gastas (isto é, movidas na blockchain, sem necessariamente haver um pagamento)
- **F18** (critical, segment 8): “Em 2022 a 2025” não preserva com clareza o marco de “By 2022 to 2025”: no período posterior, a maior parte do excedente já havia desaparecido.  
  Proposed fix: No período de 2022 a 2025, a maior parte desse excedente na contagem de moedas gastas já havia desaparecido.
- **F19** (major, segment 15): “Valor” substitui o termo fixo “taxa” para “fee” e deixa implícito que se trata do valor cobrado pelo serviço.  
  Proposed fix: O escopo final e a taxa final são combinados por escrito.
- **F20** (major, segment 15): “Opções de escopo” sugere diferentes recortes para a análise, enquanto “sizes” remete às opções de serviço por porte.  
  Proposed fix: <a href="/work-with-us/">Veja as opções de análise por porte e exemplos de perguntas</a>

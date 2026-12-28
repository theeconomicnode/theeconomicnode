# Translation review: /pt/questions/small-coins-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6ad741b493b06b65bfbea604e9ee01de5688b36f8d5fe073471cdbdb560a825b`; 11912 tokens in, 4163 out; about $0.03.

## Verdict

Only after the fixes below. The title and heading need to identify the coins as pieces of bitcoin, and the explanation must distinguish how fees were assigned from who actually bore them. The missing end of the English description must also be recovered before the translation can be finalized.

## Findings

- **F1** (major, segment 1): “As menores moedas” can read as the smallest denominations of a currency. The standalone title must identify them as pieces of bitcoin.  
  Proposed fix: Que parcela das taxas do Bitcoin vem das menores moedas de bitcoin?
- **F2** (major, segment 2): The translation stops after “todo o bitcoin,” omitting the start of the second sentence (“That shows where”). It also leaves the year of the comparison implicit rather than retaining “that year.”  
  Proposed fix: Em 2025, cerca de 57% das taxas do Bitcoin foram atribuídas às moedas de menos de 0,01 bitcoin, embora elas contivessem menos de meio por cento de todo o bitcoin naquele ano. [Completar a tradução da segunda frase, que começa com «Isso mostra onde», após recuperar o restante do original.]
- **F3** (major, segment 5): “As menores moedas” does not identify the coins as pieces of bitcoin and can be read as referring to currency denominations.  
  Proposed fix: Que parcela das taxas do Bitcoin vem das menores moedas de bitcoin?
- **F4** (major, segment 6): “Esperando para ser gasta” leaves the first use of “gasta” open to the everyday reading that someone used the coin to make a purchase. The required gloss distinguishes movement from payment.  
  Proposed fix: Uma moeda é uma porção separada de bitcoin que ainda não foi gasta (isto é, movimentada, não necessariamente em um pagamento).
- **F5** (major, segment 7): “O que o estudo achou” can read as what the study thought, rather than what it found.  
  Proposed fix: Achados do estudo
- **F6** (major, segment 12): “Onde as taxas recaem por tamanho de moeda” can suggest that the study measured who ultimately bore the fees. The sentence is about how fees were assigned by coin size, not who paid more.  
  Proposed fix: Interprete o resultado como uma atribuição de taxas por tamanho de moeda, não como uma indicação de que os pequenos detentores tenham pago mais.
- **F7** (major, segment 13): “Carregam muito mais taxas do que valor” can imply that the fees exceeded the value of the coins. The cited title compares the share of fees assigned to small coins with their share of all bitcoin.  
  Proposed fix: [A parcela das taxas do Bitcoin atribuída às moedas de bitcoin de baixo valor é muito maior que a parcela de todo o bitcoin que elas contêm]

## Could not verify

- Segment 2: The English description ends mid-sentence after “That shows where,” so the content and scope of the rest of that sentence cannot be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The standalone description needs to identify what the coins are, and the offer needs to make clear what can be tested, what is delivered, and what the link leads to.

- **F8** (major, segment 2): In the standalone description, “as moedas abaixo de 0,01 bitcoin” can be read as currencies priced in bitcoin rather than separate pieces of bitcoin. Bitcoin is named as the unit and the network, but not explicitly as what the coins consist of.  
  Proposed fix: Em 2025, cerca de 57% das taxas do Bitcoin foram atribuídas a moedas de bitcoin (porções separadas de bitcoin) com valor inferior a 0,01 bitcoin, embora essas moedas detivessem menos de meio por cento de todo o bitcoin naquele ano.
- **F9** (major, segment 13): “Testado em outro período” can mean performing the test at another time, whereas the English offers to test data from a different period.  
  Proposed fix: Quer que isso seja testado com dados de outro período ou com outro recorte dos dados?
- **F10** (major, segment 14): “Uma única pergunta sobre a blockchain pública do Bitcoin” makes the blockchain the topic of the question. The English identifies it as the source of data for the analysis.  
  Proposed fix: Fazemos análises com dados da blockchain pública do Bitcoin, cada uma voltada a uma única pergunta.
- **F11** (major, segment 14): “Uma nota curta sobre o método, os dados e o código” reads as a note covering three topics rather than a short methods note delivered alongside the data and code. It also misses the glossary term “nota metodológica”.  
  Proposed fix: Uma análise focada trata de uma única pergunta, segue um único método explicitado e é entregue com uma breve nota metodológica, além dos dados e do código.
- **F12** (major, segment 15): “Veja os tamanhos” does not tell Brazilian readers that the link shows options for the scope of the commissioned work.  
  Proposed fix: <a href="/work-with-us/">Veja as opções de escopo e exemplos de perguntas</a>

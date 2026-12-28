# Translation review: /pt/questions/amounts-round-currency/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5db45af44599a96e46edd11e26361b92cd9b649e36bb9e7fce9b4e4287c6a668`; 11782 tokens in, 3083 out; about $0.03.

## Verdict

Only after the fixes below. The description’s closing comparison must be recovered from the complete English source before publication, and the Portuguese wording must make clear what the counts were compared with and what “gasta” means here.

## Findings

- **F1** (critical, segment 2): The translation ends at “os valores próximos dariam” and omits the comparison that begins “Far less for eu”. The English is cut off, but it clearly says the excess was much smaller in the comparison that follows.  
  Proposed fix: Recover the complete English sentence and translate it. If it names the same four currencies as segment 8, append: “O excesso foi bem menor para o euro, o iene, a libra e o yuan.”
- **F2** (major, segment 2): “Do que os valores próximos dariam” does not make clear that nearby amounts are used to estimate how many round dollar figures would be expected. As a standalone description, it also leaves the amounts unnamed.  
  Proposed fix: De 2020 a novembro de 2026, entre os valores de bitcoin abaixo de US$ 10.000, houve, a cada 100, cerca de 2,7 valores redondos em dólares a mais do que se esperaria com base nos valores próximos.
- **F3** (major, segment 6): “Uma peça de bitcoin esperando para ser gasta” can suggest a physical coin and leaves “gasta” open to its ordinary reading as money used for a purchase. The first-use definition must distinguish a separate portion of bitcoin from a whole bitcoin and movement from payment.  
  Proposed fix: Uma moeda é uma porção separada de bitcoin que ainda não foi gasta. Aqui, gastar significa movimentar essa porção, não necessariamente usá-la para fazer um pagamento.
- **F4** (major, segment 8): “Do que os valores logo acima e logo abaixo dariam” obscures the benchmark: the amounts just above and below the round figures are used to estimate the expected count, not compared directly with a count.  
  Proposed fix: De 2020 a novembro de 2026, entre os valores de bitcoin abaixo de US$ 10.000, houve, a cada 100, cerca de 2,7 valores redondos em dólares (como US$ 50) a mais do que se esperaria com base nos valores logo acima e logo abaixo desses valores redondos. O excesso foi bem menor para o euro, o iene, a libra e o yuan.
- **F5** (major, segment 13): The citation gives only “Do Bitcoin amounts match round dollar figures, like $50?”. The glossary requires the exact English title followed by its Portuguese translation in square brackets so Portuguese readers can identify the study.  
  Proposed fix: Escrito a partir do estudo <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Do Bitcoin amounts match round dollar figures, like $50?</a> [Os valores de bitcoin correspondem a valores redondos em dólares, como US$ 50?], 19 de dezembro de 2026.

## Could not verify

- Segment 2: the exact wording and currencies in the closing comparison cannot be verified because the English ends at “Far less for eu”.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description needs to make the comparison clear, and the service offer needs to distinguish the data source, the materials delivered, and the available scopes of work.

- **F6** (major, segment 2): “Do que os valores próximos dariam” leaves the benchmark unclear in Portuguese. Nearby amounts are used to estimate how many round dollar figures would be expected; they are not themselves the comparison count.  
  Proposed fix: De 2020 a novembro de 2026, entre os valores abaixo de US$ 10.000, houve cerca de 2,7 valores redondos em dólares a mais a cada 100 do que se esperaria com base nos valores logo acima e logo abaixo.
- **F7** (major, segment 14): “Análises de uma única pergunta sobre a blockchain pública do Bitcoin” makes the blockchain sound like the required topic of the question rather than the source of the data used to answer it.  
  Proposed fix: Usamos dados da blockchain pública do Bitcoin para analisar uma pergunta por vez.
- **F8** (major, segment 14): “Uma nota curta sobre o método, os dados e o código” reads as one note covering all three topics. The English says the short methods note, the data and the code are separate deliverables.  
  Proposed fix: Uma análise focada aborda uma única pergunta com um único método explicitado. A entrega inclui uma breve nota metodológica, além dos dados e do código.
- **F9** (major, segment 15): “Veja os tamanhos” does not tell readers what comes in different sizes. The link refers to the available scopes of commissioned analysis.  
  Proposed fix: <a href="/work-with-us/">Veja as opções de escopo e exemplos de perguntas</a>

# Translation review: /pt/questions/bitcoin-spent-less/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f5e7b0649f4e6c34929032706a2afd8f3da33840a6dcfdbf79521260bfe4fa95`; 11844 tokens in, 4205 out; about $0.03.

## Verdict

Only after the fixes below and verification of the missing end of the English description.

## Findings

- **F1** (critical, segment 2): “Mas uma proporção menor de todo o bitcoin foi gasta” omits “each year” and does not explicitly preserve “existing.” The English describes a yearly share of the bitcoin already in existence, not one share for the period as a whole.  
  Proposed fix: Replace “Mas uma proporção menor de todo o bitcoin” with “Mas, a cada ano, uma proporção menor de todo o bitcoin existente”.
- **F2** (major, segment 2): The standalone description opens with “Moedas pequenas foram gastas,” which can read as ordinary small-denomination money being used for purchases. It does not identify the coins as separate pieces of bitcoin or explain what “gastas” means here.  
  Proposed fix: Moedas pequenas de bitcoin (porções separadas de bitcoin) foram gastas (movidas, não necessariamente em pagamentos) com frequência um pouco maior recentemente do que as da mesma idade no período de 2013 a 2016.
- **F3** (major, segment 6): “Uma peça de bitcoin esperando para ser gasta” does not clearly identify the unit as a separate portion of bitcoin, and leaves “gasta” open to the ordinary reading of being used to pay for something.  
  Proposed fix: Uma moeda de bitcoin é uma porção separada de bitcoin que ainda não foi gasta (ou seja, movida, não necessariamente em um pagamento).
- **F4** (critical, segment 8): “Um resultado estreito” does not convey that the finding is limited in scope. It can instead suggest that the result was close to a cutoff.  
  Proposed fix: um resultado de alcance restrito
- **F5** (major, segment 12): “Quanto da oferta existente se moveu” can read as how much the supply itself changed. The English refers to how much of the bitcoin already in existence was moved.  
  Proposed fix: Entenda isso como uma medida de quanto do bitcoin já existente foi movimentado a cada ano, e não como sinal de que menos pessoas usaram o Bitcoin.
- **F6** (major, segment 12): “Se a idade explica a maior parte, isso não está estabelecido” can be read as a conditional. In the English, whether age explains most of the decline is itself the unresolved question.  
  Proposed fix: Não está estabelecido se a idade explica a maior parte da queda.

## Could not verify

- Segment 2: The English ends after “was,” so the final verb and any comparison or qualification that follows cannot be verified from the supplied text.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The standalone description needs to identify what was measured, and the offer text needs to distinguish the data source, the deliverables, and the available scopes of analysis.

- **F7** (major, segment 2): On its own, “Moedas pequenas foram gastas” can read as ordinary small-denomination coins used for purchases. The description needs to identify separate pieces of bitcoin and make clear that spending means movement, not necessarily payment.  
  Proposed fix: Moedas pequenas de bitcoin (porções separadas de bitcoin) foram gastas (isto é, movidas, não necessariamente em pagamentos) com um pouco mais de frequência recentemente do que moedas pequenas de bitcoin da mesma idade no período de 2013 a 2016.
- **F8** (major, segment 14): “Sobre a blockchain pública do Bitcoin” makes the blockchain the subject of every analysis rather than identifying it as the source of the data.  
  Proposed fix: Fazemos análises com dados da blockchain pública do Bitcoin, cada uma voltada a uma única pergunta.
- **F9** (major, segment 14): “Uma nota curta sobre o método, os dados e o código” can be read as one note covering all three topics. The English lists three deliverables: a short methods note, the data, and the code. The note also needs the glossary term “nota metodológica”.  
  Proposed fix: Uma análise focada aborda uma única pergunta com um único método explicitado. A entrega inclui uma breve nota metodológica, além dos dados e do código.
- **F10** (major, segment 15): “Veja os tamanhos” does not tell readers that “sizes” refers to the available scopes of commissioned analyses, not to physical sizes.  
  Proposed fix: <a href="/work-with-us/">Veja as opções de escopo das análises e exemplos de perguntas</a>

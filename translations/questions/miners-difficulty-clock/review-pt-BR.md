# Translation review: /pt/questions/miners-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b22ab101c05b78a312d810966615a61316e092e1320c1bba90653592c3a635b8`; 11800 tokens in, 2712 out; about $0.03.

## Verdict

Only after the fixes below and recovery of the complete English description. The translation omits the start of a limitation, blurs what the 74 seconds measure, and weakens a statement about what the data cannot show.

## Findings

- **F1** (major, segment 2): “A dificuldade dos blocos” does not say what becomes harder or easier. The English specifies the difficulty of finding blocks, which matters in a standalone description.  
  Proposed fix: O Bitcoin ajusta a dificuldade de encontrar blocos a cada duas semanas.
- **F2** (critical, segment 2): The translation ends at “em média” and omits the limitation that begins “This cannot rule out is”. The supplied English is cut off, so the scope of the limitation cannot be verified.  
  Proposed fix: Recover the complete English sentence and translate it after “em média”. Begin with “Isso não permite descartar” and use the recovered source to complete the limitation.
- **F3** (major, segment 6): “Esperando para ser gasta” leaves the first use of “gasta” open to the everyday reading of spending money on a purchase. Here it means the coin is moved, not necessarily used in a payment.  
  Proposed fix: Uma moeda é uma porção separada de bitcoin que ainda não foi gasta. Aqui, “gasta” significa movimentada, não necessariamente usada em um pagamento.
- **F4** (critical, segment 8): “Foi marcado com cerca de 74 segundos a mais do que o esperado” does not identify the 74 seconds as the difference between the time recorded in the block timestamp and the expected time.  
  Proposed fix: Na metade testada, o carimbo de tempo do último bloco de cada período indicava um horário cerca de 74 segundos posterior ao esperado. Essa diferença ficou bem abaixo dos 600 segundos que definimos como relevantes.
- **F5** (major, segment 10): “Não consegue excluir um minerador ou um grupo agindo sozinho” can be read as an inability to exclude miners from the analysis, rather than an inability to rule out independent action. “O tamanho que definimos” also leaves the effect-size threshold unclear.  
  Proposed fix: O estudo não permite descartar a possibilidade de que um minerador ou um grupo tenha agido sozinho, nem a possibilidade de efeitos menores do que o limiar que definimos de antemão.
- **F6** (major, segment 12): “Isto olha todos os mineradores juntos” is an unnatural calque, and “mineradores juntos” can suggest that the miners acted together. The English says they were analyzed together.  
  Proposed fix: O estudo analisa todos os mineradores em conjunto.
- **F7** (critical, segment 12): “Estes dados não mostram o que um grupo fez” says what the data do not show, rather than what they cannot show. It also fails to make clear that the limitation applies to any individual group.  
  Proposed fix: Esses dados não permitem determinar o que fez nenhum grupo em particular.

## Could not verify

- Segment 2: The English description ends mid-sentence at “This cannot rule out is”, so the full limitation cannot be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description needs to make clear what was averaged, and the service text needs to distinguish the data source, the deliverables, and the available scopes.

- **F8** (critical, segment 2): In “não achamos, em média, desaceleração”, “em média” can modify the act of finding. The English says that the average slowdown across the 235 periods was not large enough to matter.  
  Proposed fix: O Bitcoin ajusta a dificuldade de encontrar blocos a cada duas semanas. Em 235 desses períodos, não encontramos uma desaceleração média na produção de blocos grande o bastante para ser relevante.
- **F9** (major, segment 14): “Análises de uma única pergunta sobre a blockchain pública do Bitcoin” makes the blockchain sound like the subject of the question rather than the source of the data used to investigate it.  
  Proposed fix: Fazemos análises com dados da blockchain pública do Bitcoin, cada uma voltada a uma única pergunta.
- **F10** (major, segment 14): In “entregue com uma nota curta sobre o método, os dados e o código”, “entregue” appears to modify “método”, and the data and code can read as topics covered by the note rather than separate deliverables. The fixed term for the note is “nota metodológica”.  
  Proposed fix: Uma análise focada trata de uma única pergunta e usa um único método, que é explicitado. A análise é entregue com uma breve nota metodológica, além dos dados e do código.
- **F11** (major, segment 15): “Veja os tamanhos” does not tell readers that the link leads to different scopes of commissioned analysis; “tamanhos” reads like a reference to physical sizes.  
  Proposed fix: <a href="/work-with-us/">Veja as opções de escopo e exemplos de perguntas</a>

## Minimal-diff review, 2026-12-28

Segments [2, 8, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description presupposes an average slowdown, and the body does not clearly identify the 74 seconds as a difference between the recorded and expected timestamps.

- **F12** (critical, segment 2): “A desaceleração média não foi grande o bastante” takes an average slowdown as given. The English reports that the study found no slowdown large enough to matter on average.  
  Proposed fix: Em 235 períodos de ajuste, não encontramos uma desaceleração média grande o bastante para ser relevante.
- **F13** (critical, segment 8): “Foi marcado com cerca de 74 segundos a mais” can be read as an extra duration rather than a later recorded time. The 74 seconds refer to how much later the block’s timestamp was than expected, not to how much longer the block took to find.  
  Proposed fix: Em média, na metade testada, o carimbo de tempo do último bloco de um período indicou um horário cerca de 74 segundos mais tarde do que o esperado.

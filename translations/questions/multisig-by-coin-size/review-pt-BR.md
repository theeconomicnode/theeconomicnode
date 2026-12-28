# Translation review: /pt/questions/multisig-by-coin-size/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `bf96be86de1cf4242df00e88073f48b0f2765ad5fb8f24716c056be525ee2e9e`; 11885 tokens in, 4806 out; about $0.04.

## Verdict

Only after the fixes below. The description omits a limitation, the fourfold comparison is ambiguous in two segments, and the conditional result does not clearly identify what could be hidden. The description also ends mid-sentence in the supplied English, so its final wording cannot be verified until the source is complete.

## Findings

- **F1** (major, segment 1): The standalone title leaves “multisig” unexplained. A general reader cannot tell that the question is about locks that indicate several keys, not necessarily locks that require several signatures.  
  Proposed fix: É mais comum que moedas maiores de bitcoin tenham bloqueios que indicam várias chaves?
- **F2** (critical, segment 2): “Mais de quatro vezes mais do que” does not clearly express a ratio of frequencies and can be read as an increase over the comparison group. The wording also omits “at once.”  
  Proposed fix: De 2017 a 2025, a proporção de moedas de bitcoin de tamanho médio com bloqueios vinculados a várias chaves ao mesmo tempo foi superior a quatro vezes a proporção entre as moedas minúsculas.
- **F3** (critical, segment 2): The translation ends at “as minúsculas” and drops the limitation “A newer kind of coin can hide this.” It also omits the unfinished fragment “This counts,” whose continuation is needed for a faithful translation.  
  Proposed fix: After the comparison, add “Um tipo mais recente de moeda de bitcoin pode ocultar esse padrão.” Obtain the rest of the English sentence beginning “This counts” before translating it.
- **F4** (major, segment 5): The repeated page heading also leaves “multisig” unexplained, so the reader cannot tell what property of the coins is being compared.  
  Proposed fix: É mais comum que moedas maiores de bitcoin tenham bloqueios que indicam várias chaves?
- **F5** (major, segment 6): At first use, “esperando para ser gasta” leaves “gasta” open to the ordinary reading that the bitcoin was used to pay for something. Here it means moved, not necessarily paid to anyone.  
  Proposed fix: Uma moeda é uma porção separada de bitcoin ainda não gasta (aqui, gastar significa mover, não necessariamente pagar).
- **F6** (critical, segment 8): “Mais de quatro vezes mais do que” leaves unclear that the study compares the proportion of coins in each size group, not absolute counts or an additive increase. “Bloqueio que nomeia várias chaves” can also suggest that the lock assigns names to keys rather than indicating which keys are listed.  
  Proposed fix: Entre as moedas gastas individualmente de 2017 a 2025, a proporção de moedas de 0,1 a 1 bitcoin com bloqueios que indicavam várias chaves foi superior a quatro vezes a proporção entre as moedas com menos de 0,01 bitcoin.
- **F7** (critical, segment 8): In “escondesse um em cada gasto de uma chave,” “um” does not clearly refer to a lock indicating several keys, and “gasto de uma chave” can sound as if a key is being spent. The condition concerns coins spent with a lock that showed only one key; only the point estimate would reverse.  
  Proposed fix: Se um tipo mais recente de moeda ocultasse um bloqueio com várias chaves em cada caso em que uma moeda gasta mostrasse um bloqueio com uma só chave, a estimativa pontual da diferença de 2023 a 2025 teria sinal oposto.
- **F8** (major, segment 10): “Nomear várias chaves” can mean assigning names to the keys. The limitation distinguishes the keys a lock indicates from the number needed to sign.  
  Proposed fix: Um bloqueio pode indicar várias chaves e, ainda assim, exigir apenas uma delas para a assinatura.
- **F9** (major, segment 12): “Retrato datado” can imply that the picture is outdated. The English limits the picture to the period observed; it does not dismiss the finding as obsolete.  
  Proposed fix: É um retrato de um período específico: mostra como moedas de tamanhos diferentes estavam bloqueadas quando foram gastas.

## Could not verify

- Segment 2: the English ends at “This counts,” so what the final clause says cannot be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description needs to state exactly what was counted and compared, and the offer needs to make clear what the analysis includes and what the link leads to.

- **F10** (critical, segment 2): “Trava com várias chaves” can imply that several keys were required, whereas the study counted locks that listed several keys. It also switches from the page’s term “bloqueio.” The phrase “mais de quatro vezes mais que” leaves the frequency comparison implicit and makes the multiplier ambiguous.  
  Proposed fix: De 2017 a 2025, bloqueios que listavam várias chaves apareceram em moedas de bitcoin de tamanho intermediário com mais de quatro vezes a frequência observada nas moedas muito pequenas.
- **F11** (major, segment 14): “Sobre a blockchain pública do Bitcoin” makes the blockchain sound like the required topic rather than the data source. In “uma nota curta sobre o método, os dados e o código,” the data and code read as topics covered by the note, not as separate deliverables. The note should also use the glossary term “nota metodológica.”  
  Proposed fix: Fazemos análises com base na blockchain pública do Bitcoin, cada uma voltada para uma única pergunta. Uma análise focada responde a uma pergunta, segue um único método explicitado e é entregue com uma nota metodológica breve, além dos dados e do código.
- **F12** (major, segment 15): “Veja os tamanhos” does not identify what comes in different sizes. On a page about coin size, readers can mistake the link for more information about coins rather than the available scopes of commissioned work.  
  Proposed fix: <a href="/work-with-us/">Veja as opções de escopo e exemplos de perguntas</a>

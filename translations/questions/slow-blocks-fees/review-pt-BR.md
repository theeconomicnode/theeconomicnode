# Translation review: /pt/questions/slow-blocks-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `cb3e49d3d205753e968459d32949891e0f1a77a66c17ce0b16137709721ffaae`; 11876 tokens in, 2869 out; about $0.03.

## Verdict

A tradução pode ser publicada como tradução identificada somente após as correções abaixo. Os títulos devem deixar claro que a pergunta é sobre a frequência de produção dos blocos, e a descrição deve preservar a limitação do estudo sobre o motivo do padrão observado.

## Findings

- **F1** (major, segment 1): Isolada como título, a expressão “os blocos estão lentos” pode sugerir que cada bloco demora mais para ser processado. A pergunta é sobre o que acontece quando os blocos são produzidos com menos frequência.  
  Proposed fix: As taxas do Bitcoin sobem quando os blocos são produzidos com menos frequência?
- **F2** (critical, segment 2): “Não sabemos dizer por quê” expressa desconhecimento no presente. “We could not settle why” informa que a análise não conseguiu determinar o motivo do padrão observado.  
  Proposed fix: Não conseguimos determinar o motivo.
- **F3** (major, segment 5): “Os blocos estão lentos” pode ser entendido como lentidão no processamento de cada bloco, em vez de menor frequência de produção de blocos.  
  Proposed fix: As taxas do Bitcoin sobem quando os blocos são produzidos com menos frequência?
- **F4** (major, segment 6): “Uma peça de bitcoin” não deixa claro que se trata de uma porção separada, e “ser gasta” não traz a explicação exigida no primeiro uso. O leitor pode entender que a moeda está à espera de ser usada em uma compra, quando o termo indica apenas movimentação.  
  Proposed fix: Uma moeda é uma porção separada de bitcoin que ainda não foi gasta (aqui, gastar significa mover, não necessariamente fazer um pagamento).
- **F5** (major, segment 10): “Tenham retido espaço nos blocos” pode sugerir que os mineradores reservaram espaço para uso próprio. O inglês diz que o estudo não pode descartar que eles tenham deixado de disponibilizar parte desse espaço.  
  Proposed fix: O estudo não pode descartar que alguns mineradores tenham deixado de disponibilizar parte do espaço nos blocos.

## Could not verify

- Não foi possível verificar se o título em português entre colchetes no segmento 13 coincide com o título da versão traduzida do estudo citado, caso ela exista.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description should use the same wording for the unresolved explanation as the body, and the offer should make clear which data can be tested, what the analysis includes, and what the linked options are.

- **F6** (major, segment 2): “Não pudemos apurar por quê” can suggest that the authors could not investigate the reason, rather than that they could not settle it. The same English sentence is rendered more clearly in segment 8.  
  Proposed fix: Não conseguimos esclarecer o porquê.
- **F7** (major, segment 13): “Testado em outro período” can refer to when the test would be run. “Tested for a different period” refers to the period covered by the data.  
  Proposed fix: Quer que isso seja testado com dados de outro período ou com outro recorte dos dados?
- **F8** (major, segment 14): “Análises de uma única pergunta sobre a blockchain pública do Bitcoin” makes the blockchain sound like the required topic of the question. The English identifies it as the source of the data used for the analysis.  
  Proposed fix: Fazemos análises com dados da blockchain pública do Bitcoin, uma pergunta por análise.
- **F9** (major, segment 14): In “um método declarado, entregue com uma nota curta sobre o método, os dados e o código”, “entregue” appears to modify the method, and the data and code read as topics of the note rather than separate deliverables. “Nota curta sobre o método” also misses the glossary term “nota metodológica”.  
  Proposed fix: Uma análise focada trata de uma única pergunta, usa um único método explicitado e é entregue com uma breve nota metodológica, além dos dados e do código.
- **F10** (major, segment 15): “Veja os tamanhos” suggests physical dimensions or leaves readers guessing what is sized. In the English, “sizes” refers to the scopes of analysis on offer.  
  Proposed fix: <a href="/work-with-us/">Veja as opções de escopo e exemplos de perguntas</a>

# Translation review: /pt/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `cf6a6fef0e223429aa5f80a7e549ee5175bdcc8c5a654fdffa1d4647a00c658d`; 9771 tokens in, 1494 out; about $0.02.

## Verdict

Only after the fix below. The description needs to make clear that the note explains how readers can apply the framework to any on-chain claim.

## Findings

- **F1** (major, segment 2): In “como o usamos antes de planejar um estudo e aplicá-lo a alegações on-chain,” “aplicá-lo” reads as another action governed by “antes de,” rather than a separate explanation of how to apply the map. The translation also omits the scope of “any.”  
  Proposed fix: Um mapa em quatro partes do que o registro público do Bitcoin pode ou não responder, de como o usamos antes de planejar um estudo e de como aplicá-lo a qualquer alegação on-chain.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 30, 35, 38, 42, 55, 61, 62, 70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The title and its repeated forms should ask what the public record can answer, and several passages need to distinguish more clearly between the data available, what was measured, and what the study can conclude.

- **F2** (major, segment 1): “O registro público responde” asks what the record does answer, rather than what it can answer.  
  Proposed fix: A que perguntas sobre Bitcoin o registro público pode responder?
- **F3** (major, segment 4): “O registro público responde” drops the distinction between what the record answers and what it can answer.  
  Proposed fix: A que perguntas sobre Bitcoin o registro público pode responder?
- **F4** (major, segment 30): In “uma medida da cadeia parece respondê-los,” the masculine pronoun points to “limites,” not to the underlying questions. Readers are left with a measure that appears to answer limits.  
  Proposed fix: Alguns desses limites são fáceis de deixar passar, porque uma medida da cadeia parece responder às perguntas em questão.
- **F5** (major, segment 35): “Estudo das moedas pequenas” uses the bare phrase the glossary forbids. It can suggest physically small coins rather than separate pieces of bitcoin with small amounts.  
  Proposed fix: O estudo sobre moedas de bitcoin de baixo valor citado acima
- **F6** (major, segment 35): “O extrato do estudo” can read as a summary or excerpt of the publication. The limitation is that the data extracted for the study do not contain what the test needs.  
  Proposed fix: precisa de dados que o conjunto de dados extraído para o estudo não contém
- **F7** (major, segment 38): “Avalia cada saída pelo preço” can mean that the study assesses or classifies outputs using the price. The English says the closing price is used to calculate the value of each output.  
  Proposed fix: então calcula o valor em dólares de cada saída usando o preço de fechamento diário de uma fonte externa
- **F8** (major, segment 38): “Ambos são rotulados” leaves it unclear whether the two external sources of price data are meant or whether the calm-day check itself is being called external data.  
  Proposed fix: Os dois conjuntos de preços são identificados na página como dados externos, com suas limitações.
- **F9** (major, segment 42): “Parte dessa diferença é detecção perdida” obscures what went undetected: some amounts were not recognized as round in dollars, rather than missing from the transaction record.  
  Proposed fix: Parte dessa diferença se deve a não detectar que certos valores eram redondos em dólares, e parte se deve a diferenças na atividade, já que a proporção de saídas redondas em bitcoin também subiu nos dias voláteis.
- **F10** (major, segment 42): After “os dois efeitos não podem ser separados,” the bare “preços de cada hora, ou de cada bloco, poderiam” leaves the action unstated and can be read as saying the prices themselves could be separated.  
  Proposed fix: Com preços diários, não é possível separar por completo os dois efeitos; preços por hora ou por bloco poderiam permitir essa separação.
- **F11** (major, segment 55): “Não pode falar sobre pessoas” can read as a restriction on what the study may discuss. This standalone reading recommendation needs to make clear that the evidence does not support conclusions about people.  
  Proposed fix: O estudo mede com que frequência o bitcoin é gasto e deixa claro que essa medição não permite tirar conclusões sobre pessoas.
- **F12** (major, segment 70): The bracketed title “Que perguntas sobre Bitcoin o registro público responde?” drops the question about what the record can answer.  
  Proposed fix: [A que perguntas sobre Bitcoin o registro público pode responder?]

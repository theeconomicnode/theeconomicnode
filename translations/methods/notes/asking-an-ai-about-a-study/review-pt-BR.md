# Translation review: /pt/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `48231d7e0c5ca3bcfd7982f9621bbc6c35711c9af1b0f47d9146f6814d96f09e`; 7266 tokens in, 3772 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to make clear what must stay faithful to the study, distinguish the study briefing from a script, and preserve the meaning of the dollar-rounding example and the two answer checks.

## Findings

- **F1** (critical, segment 2): In “com uma IA, fiel ao estudo,” the singular “fiel” can describe the AI or the reader. The English says that the answers must stay faithful to the study.  
  Proposed fix: Peça a uma IA que explique um estudo sobre Bitcoin do jeito que você preferir. Com ela, faça perguntas, explore os dados do estudo e busque suas próprias descobertas, mantendo as respostas fiéis ao estudo.
- **F2** (major, segment 5): In “Peça que ele explique do seu jeito,” “seu” can refer to the assistant. The English puts the explanation in the reader’s own terms.  
  Proposed fix: Peça que ele explique o estudo nos termos que você preferir
- **F3** (major, segment 5): “Um breve roteiro” suggests a script for the conversation. The English refers to a short briefing that gives the assistant background on the study.  
  Proposed fix: Cada estudo vem com um breve documento de referência para o seu assistente, para que a conversa permaneça fiel ao que realmente encontramos.
- **F4** (major, segment 14): “O estudo e seu roteiro” makes the second resource sound like a script. The prompt points to the study and to its separate briefing.  
  Proposed fix: O prompt indica ao assistente o estudo e o respectivo documento de referência, pede um resumo curto em linguagem simples e depois deixa você conduzir.
- **F5** (major, segment 15): “O que o roteiro contém” suggests the note will explain a script, rather than the contents of the study briefing that readers can give to an assistant.  
  Proposed fix: O restante desta nota explica o que o documento de referência contém, como usá-lo com assistentes que não conseguem abrir links da web e como conferir uma resposta.
- **F6** (major, segment 36): “O resultado do arredondamento em dólares” sounds like the result of a rounding operation. The English refers to a research result about amounts that are round in dollars.  
  Proposed fix: "Por que o resultado sobre valores redondos em dólares não mostra que os preços são definidos em dólares?"
- **F7** (major, segment 42): “Cada achado citado pelo identificador” can be read as referring only to findings that already have an ID citation. The check is whether every finding mentioned in the answer has one.  
  Proposed fix: <b>Todos os achados mencionados na resposta são citados pelo identificador?</b> Siga o identificador até a página (por exemplo <a href="/research/does-anyone-price-in-bitcoin/#finding-F1">#finding-F1</a>) e compare a redação.
- **F8** (major, segment 43): “Cada número, publicado” does not clearly state the check: whether every number in the answer was published in the study.  
  Proposed fix: <b>Todos os números da resposta foram publicados no estudo?</b>

## Could not verify

- The Python script and the example answer referred to in segments 43–45 were not supplied. The command and output shown in the supplied segments could be compared, but the script and example answer could not.

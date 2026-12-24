# Translation review: /pt/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a6f101c80f3b20a5d3599e1be566f881ed25c1320a55da4a03a6e71f356b9079`; 16649 tokens in, 3893 out; about $0.07.

## Verdict

Only after the fixes below. The translation weakens a limitation about what a study can tell readers and makes several instructions and evidence labels less clear than the English.

## Findings

- **F1** (major, segment 6): "Um breve resumo" presents the assistant’s briefing as merely a summary of the study. It is the reference document that also sets rules for the assistant, as the rest of the guide explains.  
  Proposed fix: O assistente responde com base em um breve documento de referência que publicamos com cada estudo, para que a resposta se mantenha próxima do que o estudo encontrou.
- **F2** (critical, segment 10): "O que ele não nos diz" means what the study does not say, which could be a matter of omission. The English asks what the study cannot tell us, a limit on what the evidence supports.  
  Proposed fix: o que o estudo não pode nos dizer
- **F3** (major, segment 27): In the example evidence label, "apoiado" on its own can read as an endorsement rather than as support from the evidence.  
  Proposed fix: <b>Cada achado com seu rótulo,</b> por exemplo "Achado 1 [confirmatório; observação; com respaldo nas evidências; com seu teste]", e um link para ele na página.
- **F4** (major, segment 29): "Testado contra uma previsão e regras de decisão especificadas" obscures the role of the prediction and rules as the basis for the test. It also leaves room to read "especificadas" as applying only to the rules, although the timing applies to both.  
  Proposed fix: <b>Confirmatório</b> significa testado com base em uma previsão e em regras de decisão, ambas especificadas antes da execução do teste de confirmação.
- **F5** (major, segment 49): "Siga o número até a página" does not clearly tell readers to use the cited number to locate the corresponding finding on the study page. It can suggest that the number in the assistant’s answer is itself a clickable link.  
  Proposed fix: <b>Cada achado citado pelo seu número.</b> Use o número para localizar o achado na página do estudo (por exemplo, <a href="/research/does-anyone-price-in-bitcoin/#finding-F1">Achado 1 do estudo sobre arredondamento em bitcoin</a>) e compare a redação.

## Could not verify

- Whether the Portuguese glosses for the interface labels match the labels shown on the live site.
- In segment 31, whether "many of which" refers to the models or the tools. The Portuguese takes it to refer to the models.
- The example answer introduced in segment 51 is not included, so the references to its first and second sentences in segment 52 could not be checked against it.

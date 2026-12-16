# Translation review: /pt/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `c37238bd3f0ec0ad121649ef3874498d0ff2945a609ecc28365ee01340510591`; 7533 tokens in, 3092 out; about $0.02.

## Verdict

Only after the fixes below. The translation blurs who is meant to ask questions and explore the data, obscures the scope of the cross-study section, and weakens the statement that the published study takes precedence over an assistant’s answer.

## Findings

- **F1** (major, segment 2): In “Peça a uma IA que explique […] do seu jeito, faça perguntas, explore os dados e busque suas descobertas,” the later verbs can be read as instructions to the AI rather than actions the reader takes with its help. “Suas descobertas” also leaves unclear whose discoveries they are.  
  Proposed fix: Peça a uma IA que explique um estudo sobre Bitcoin do jeito que você prefere. Com a ajuda dela, faça perguntas, explore os dados e tente fazer suas próprias descobertas, mantendo as respostas fiéis ao estudo.
- **F2** (major, segment 5): In “Peça que ele explique o estudo nos termos que você preferir, faça as perguntas,” “faça” can still be read as governed by “Peça que ele,” making the assistant rather than the reader the one asking the questions.  
  Proposed fix: Peça uma explicação nos termos que você preferir. Faça as perguntas que a página deixou sem resposta para você, aprofunde-se nos dados e procure padrões por conta própria.
- **F3** (major, segment 47): “Em todos os nossos estudos” can suggest something that occurs in each study individually. The heading introduces resources for consulting studies together.  
  Proposed fix: Consultas ao conjunto dos nossos estudos
- **F4** (critical, segment 50): “A página do estudo é sempre a referência” can mean it is the place to consult. “Is always the authority” explicitly says the study page takes precedence over the assistant’s answer.  
  Proposed fix: A resposta de um assistente é do assistente, não nossa: não a revisamos, e o que está na página do estudo sempre prevalece sobre a resposta do assistente.

## Could not verify

- The full prompt introduced in segment 30, the Python script introduced in segment 43, and the example answer referred to in segments 44–45 are not included in the supplied segments.
- In segment 24, the English “which cannot browse the web” could refer to the locally run models or to the tools used to run them. The translation explicitly selects the models.

# Translation review: /pt/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `c7dcf70ab7680efd289680780be9c5b0d2d5ed5b2e78f93101a87dbb2b470e77`; 7486 tokens in, 2056 out; about $0.02.

## Verdict

Only after the fixes below. The translation should distinguish the study’s reference document from the prompt and make clear that the assistant must give a finding’s identifier whenever it presents that finding.

## Findings

- **F1** (major, segment 14): “O estudo e seu roteiro” makes the briefing sound like a script or set of steps to follow. The prompt points to a separate reference document, called “documento de referência” in segments 5 and 15.  
  Proposed fix: O prompt direciona o assistente para o estudo e seu documento de referência, pede um resumo curto em linguagem simples e depois deixa você conduzir.
- **F2** (major, segment 18): “Ao citá-lo” can be read as requiring the identifier only when the assistant explicitly cites a finding. “When stating it” requires the identifier whenever the assistant presents the finding, including in a paraphrase.  
  Proposed fix: informar o identificador de cada achado ao apresentá-lo

## Could not verify

- The Python script and example answer referenced in segments 43–45 are not included in the supplied material, so their preservation in the translation could not be checked.

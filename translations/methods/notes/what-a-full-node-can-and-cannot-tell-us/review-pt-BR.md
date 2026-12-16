# Translation review: /pt/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `9117245bd7b1ce24cee0d7407beda8361987f1c087aea4fa0919389bed6d2334`; 6516 tokens in, 4510 out; about $0.03.

## Verdict

Only after the fixes below. The description omits that the evidence labels are used in the studies, and several passages need clearer wording to preserve the distinctions made in the English.

## Findings

- **F1** (major, segment 2): “Como rotulamos cada tipo de evidência” omits “our studies,” changing a description of how evidence is labelled in the studies into a statement about the project’s practice in general.  
  Proposed fix: e como nossos estudos rotulam cada tipo de evidência.
- **F2** (major, segment 5): “Um registro excepcionalmente estreito” is a literal rendering that does not clearly convey the contrast: the record is unusually complete, but the range of things it records is unusually limited.  
  Proposed fix: Isso fornece um registro incomumente completo de uma economia. Esse registro também tem um escopo incomumente restrito.
- **F3** (major, segment 16): After “o mantêm dentro de limites,” the fragment “mas não exato” can be read as saying the rules keep the timestamp inexact. The point is that the rules constrain the timestamp without ensuring its accuracy.  
  Proposed fix: Replace “mas não exato” with “mas não garantem sua exatidão”.
- **F4** (major, segment 22): The heading “Posse” reads as another label for ownership or control. Here “Holding” introduces holding duration, which the paragraph distinguishes from the observable age of a coin.  
  Proposed fix: <b>Tempo de posse.</b>

## Could not verify

- Segment 31: The Portuguese versions of the studies were not provided, so the quoted section heading “O que ele não mostra” could not be checked against the heading those studies use.
- Segment 35: The English does not unambiguously identify whether “it” in “the machine it runs on” refers to the data extraction process or the full node. “Ela” selects the data extraction process.
